/* Keep the calibrated drive, capacitors and demodulator of the original fork.
 * The tines are constrained to their local drive/sense plane. Project the
 * rotating-frame inertia terms and the body's specific force into that plane.
 */
#include "mems_tuning_fork.c"

enum { FX = 1, FY, FZ, AX, AY, AZ, WX, WY, WZ, SPATIAL_COLUMNS };

static void
derivatives_3d(const struct geometry *g, const double state[STATES],
               const double sample[SPATIAL_COLUMNS], double time, double deriv[STATES])
{
    const struct coupling links = {1., 1.};
    derivatives(g, links, state, sample[FY], sample[AZ], sample[WZ], time, deriv);
    const double wx = sample[WX], wy = sample[WY];
    for (size_t tine = 0; tine < 2; ++tine) {
        size_t row = TINE_STATES * tine;
        double x = state[row+DISPLACEMENT_X] + (tine == 0 ? g->radius : -g->radius);
        double y = state[row+DISPLACEMENT_Y];
        deriv[row+VELOCITY_X] += -sample[FX] + wy*wy*x - wx*wy*y;
        deriv[row+VELOCITY_Y] += wx*wx*y - wx*wy*x;
    }
}

static void
spatial_input(const double *input, size_t count, size_t *left, double time,
              double result[SPATIAL_COLUMNS])
{
    while (*left+2 < count && input[(*left+1)*SPATIAL_COLUMNS+TIME] < time)
        ++*left;
    const double *a = input + *left * SPATIAL_COLUMNS;
    const double *b = a + SPATIAL_COLUMNS;
    double fraction = (time-a[TIME]) / (b[TIME]-a[TIME]);
    for (size_t i = FX; i < SPATIAL_COLUMNS; ++i)
        result[i] = a[i] + fraction*(b[i]-a[i]);
}

int
simulate_fork_3d(const struct geometry *g, const double *input, size_t count,
                 size_t cycles, size_t steps, double *samples)
{
    if (count < 2 || steps < 1)
        return 3;
    double state[STATES] = {0};
    double stages[4][STATES], adjusted[STATES], motion[SPATIAL_COLUMNS];
    double cycle_rate[steps];
    double previous_rate = 0., low = 0., high = 0.;
    const double dt = 2*acos(-1.) / (g->carrier*steps);
    size_t left = 0;
    observe(g, state, 0., samples);
    samples[CYCLE_MIN] = samples[CYCLE_MAX] = samples[CYCLE_LINEAR_ERROR] = 0.;
    for (size_t i = 0; i < cycles*steps; ++i) {
        double t = i*dt;
        spatial_input(input, count, &left, t, motion);
        derivatives_3d(g, state, motion, t, stages[0]);
        spatial_input(input, count, &left, t+dt/2, motion);
        for (size_t j = 0; j < STATES; ++j)
            adjusted[j] = state[j] + dt*stages[0][j]/2;
        derivatives_3d(g, adjusted, motion, t+dt/2, stages[1]);
        for (size_t j = 0; j < STATES; ++j)
            adjusted[j] = state[j] + dt*stages[1][j]/2;
        derivatives_3d(g, adjusted, motion, t+dt/2, stages[2]);
        for (size_t j = 0; j < STATES; ++j)
            adjusted[j] = state[j] + dt*stages[2][j];
        spatial_input(input, count, &left, t+dt, motion);
        derivatives_3d(g, adjusted, motion, t+dt, stages[3]);
        for (size_t j = 0; j < STATES; ++j)
            state[j] += dt*(stages[0][j]+2*stages[1][j]+2*stages[2][j]+stages[3][j])/6;
        const double rate = state[FILTER_TWO];
        cycle_rate[i%steps] = rate;
        low = fmin(low, rate);
        high = fmax(high, rate);
        if ((i+1)%steps != 0)
            continue;
        for (size_t j = 0; j < STATES; ++j)
            if (!isfinite(state[j]))
                return 1;
        if (fabs(state[DISPLACEMENT_Y]) >= g->plate_gap/4 ||
            fabs(state[TINE_STATES+DISPLACEMENT_Y]) >= g->plate_gap/4)
            return 2;
        double *record = samples + OUTPUT_COLUMNS*((i+1)/steps);
        observe(g, state, g->sense_bias*fmin((t+dt)/g->supply_ramp_s, 1.), record);
        double error = 0.;
        for (size_t j = 0; j < steps; ++j) {
            double interpolated = previous_rate + (rate-previous_rate)*(j+1)/steps;
            error = fmax(error, fabs(cycle_rate[j]-interpolated));
        }
        record[CYCLE_MIN] = low;
        record[CYCLE_MAX] = high;
        record[CYCLE_LINEAR_ERROR] = error;
        previous_rate = low = high = rate;
    }
    return 0;
}
