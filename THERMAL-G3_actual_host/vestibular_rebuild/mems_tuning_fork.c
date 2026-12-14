#include <math.h>
#include <stddef.h>

/* SI coordinates. Frame rotation enters only the mechanical force equations. */
enum { DISPLACEMENT_X, VELOCITY_X, DISPLACEMENT_Y, VELOCITY_Y, TINE_STATES };
enum { FILTER_ONE = 2*TINE_STATES, FILTER_TWO, STATES };
enum { TIME, BODY_FORCE_PER_MASS, ALPHA, OMEGA, INPUT_COLUMNS };
enum { RATE, DRIVE_DIFF, SENSE_DIFF, SENSE_COMMON, CHARGE_DIFF, MIXER, CYCLE_MIN, CYCLE_MAX,
       CYCLE_LINEAR_ERROR, OUTPUT_COLUMNS };

struct geometry {
    double mass, carrier, decay, filter_rate, radius;
    double comb_capacitance_gradient, drive_bias, drive_ac;
    double plate_permittivity_area, plate_gap, sense_bias, supply_ramp_s;
};

struct coupling {
    double drive_on, coriolis_on;
};

static void observe(const struct geometry *g, const double q[STATES], double sense_bias,
                    double output[OUTPUT_COLUMNS])
{
    const double gap2 = g->plate_gap*g->plate_gap;
    const double left = q[DISPLACEMENT_Y];
    const double right = q[TINE_STATES+DISPLACEMENT_Y];
    const double capacitance_difference = g->plate_permittivity_area*
        (left/(gap2-left*left)-right/(gap2-right*right));
    const double drive_force_amp = 2*g->comb_capacitance_gradient*g->drive_bias*g->drive_ac;
    const double drive_amplitude = drive_force_amp/(g->mass*2*g->decay*g->carrier);
    const double signal_charge_per_rad_s =
        2*g->plate_permittivity_area*g->sense_bias*drive_amplitude/(gap2*g->decay);
    const double drive = (q[DISPLACEMENT_X]-q[TINE_STATES+DISPLACEMENT_X])/2;
    output[RATE] = q[FILTER_TWO];
    output[DRIVE_DIFF] = drive;
    output[SENSE_DIFF] = (left-right)/2;
    output[SENSE_COMMON] = (left+right)/2;
    output[CHARGE_DIFF] = sense_bias*capacitance_difference;
    output[MIXER] = -2*drive*output[CHARGE_DIFF]/(drive_amplitude*signal_charge_per_rad_s);
}

static void derivatives(const struct geometry *g, struct coupling links, const double state[STATES],
                        double f, double alpha, double omega, double time, double deriv[STATES])
{
    double drive = links.drive_on*g->drive_ac*sin(g->carrier*time);
    double supply_fraction = fmin(time/g->supply_ramp_s,1.0);
    double drive_pos = supply_fraction*(g->drive_bias+drive);
    double drive_neg = supply_fraction*(g->drive_bias-drive);
    double force = g->comb_capacitance_gradient*(drive_pos*drive_pos-drive_neg*drive_neg)/2;
    double omega2 = omega*omega;
    double stiffness_per_mass = g->carrier*g->carrier;
    double sense_bias = supply_fraction*g->sense_bias;

    for (size_t tine=0; tine<2; ++tine) {
        size_t row = TINE_STATES*tine;
        double direction = tine==0 ? 1.0 : -1.0;
        double x = state[row+DISPLACEMENT_X];
        double vx = state[row+VELOCITY_X];
        double y = state[row+DISPLACEMENT_Y];
        double vy = state[row+VELOCITY_Y];
        double position_x = direction*g->radius+x;
        double positive_gap = g->plate_gap-y;
        double negative_gap = g->plate_gap+y;
        double electrostatic_force = g->plate_permittivity_area*sense_bias*sense_bias/2 *
            (1/(positive_gap*positive_gap)-1/(negative_gap*negative_gap));
        deriv[row+DISPLACEMENT_X] = vx;
        deriv[row+VELOCITY_X] = direction*force/g->mass-stiffness_per_mass*x-2*g->decay*vx
                             + 2*links.coriolis_on*omega*vy+alpha*y+omega2*position_x;
        deriv[row+DISPLACEMENT_Y] = vy;
        deriv[row+VELOCITY_Y] = electrostatic_force/g->mass-stiffness_per_mass*y-2*g->decay*vy
                             - 2*links.coriolis_on*omega*vx-alpha*position_x+omega2*y-f;
    }
    double output[OUTPUT_COLUMNS];
    observe(g,state,sense_bias,output);
    deriv[FILTER_ONE] = g->filter_rate*(output[MIXER]-state[FILTER_ONE]);
    deriv[FILTER_TWO] = g->filter_rate*(state[FILTER_ONE]-state[FILTER_TWO]);
}

static void input_at(const double *input, size_t count, size_t *left, double time, double values[INPUT_COLUMNS])
{
    while (*left+2<count && input[(*left+1)*INPUT_COLUMNS+TIME]<time)
        ++*left;
    const double *a = input+*left*INPUT_COLUMNS;
    const double *b = a+INPUT_COLUMNS;
    double part = (time-a[TIME])/(b[TIME]-a[TIME]);
    for (size_t k=BODY_FORCE_PER_MASS; k<INPUT_COLUMNS; ++k)
        values[k] = a[k]+part*(b[k]-a[k]);
}

int simulate_fork(const struct geometry *g, double drive_on, double coriolis_on,
                  const double *input, size_t count, size_t cycles, size_t steps_per_cycle, double *samples)
{
    double state[STATES] = {0};
    double stage[4][STATES], adjusted[STATES], motion[INPUT_COLUMNS];
    struct coupling links = {drive_on,coriolis_on};
    size_t left = 0;
    const double dt = 2*acos(-1.0)/(g->carrier*steps_per_cycle);
    double low = 0.0, high = 0.0;
    double previous_rate = 0.0;
    double cycle_rate[steps_per_cycle];
    observe(g,state,0.0,samples);
    samples[CYCLE_MIN] = 0.0;
    samples[CYCLE_MAX] = 0.0;
    samples[CYCLE_LINEAR_ERROR] = 0.0;
    for (size_t i=0; i<cycles*steps_per_cycle; ++i) {
        const double t = i*dt;
        input_at(input,count,&left,t,motion);
        derivatives(g,links,state,motion[BODY_FORCE_PER_MASS],motion[ALPHA],motion[OMEGA],t,stage[0]);
        input_at(input,count,&left,t+dt/2,motion);
        for (size_t j=0; j<STATES; ++j)
            adjusted[j]=state[j]+dt*stage[0][j]/2;
        derivatives(g,links,adjusted,motion[BODY_FORCE_PER_MASS],motion[ALPHA],motion[OMEGA],t+dt/2,stage[1]);
        for (size_t j=0; j<STATES; ++j)
            adjusted[j]=state[j]+dt*stage[1][j]/2;
        derivatives(g,links,adjusted,motion[BODY_FORCE_PER_MASS],motion[ALPHA],motion[OMEGA],t+dt/2,stage[2]);
        for (size_t j=0; j<STATES; ++j)
            adjusted[j]=state[j]+dt*stage[2][j];
        input_at(input,count,&left,t+dt,motion);
        derivatives(g,links,adjusted,motion[BODY_FORCE_PER_MASS],motion[ALPHA],motion[OMEGA],t+dt,stage[3]);
        for (size_t j=0; j<STATES; ++j)
            state[j]+=dt*(stage[0][j]+2*stage[1][j]+2*stage[2][j]+stage[3][j])/6;
        low = fmin(low,state[FILTER_TWO]);
        high = fmax(high,state[FILTER_TWO]);
        cycle_rate[i%steps_per_cycle] = state[FILTER_TWO];
        if ((i+1)%steps_per_cycle==0) {
            for (size_t j=0; j<STATES; ++j)
                if (!isfinite(state[j]))
                    return 1;
            if (fabs(state[DISPLACEMENT_Y]) >= g->plate_gap/4 ||
                fabs(state[TINE_STATES+DISPLACEMENT_Y]) >= g->plate_gap/4)
                return 2;
            double bias = g->sense_bias*fmin((t+dt)/g->supply_ramp_s,1.0);
            double *record = samples+OUTPUT_COLUMNS*((i+1)/steps_per_cycle);
            observe(g,state,bias,record);
            record[CYCLE_MIN] = low;
            record[CYCLE_MAX] = high;
            double maximum_error = 0.0;
            double change = state[FILTER_TWO]-previous_rate;
            for (size_t j=0; j<steps_per_cycle; ++j) {
                double interpolated = previous_rate + change*(j+1)/steps_per_cycle;
                maximum_error = fmax(maximum_error,fabs(cycle_rate[j]-interpolated));
            }
            record[CYCLE_LINEAR_ERROR] = maximum_error;
            previous_rate = state[FILTER_TWO];
            low = state[FILTER_TWO];
            high = state[FILTER_TWO];
        }
    }
    return 0;
}
