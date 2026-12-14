"""Planar inertial sensing with explicit mechanical states and analog G0 ports."""

from dataclasses import dataclass
from math import pi


@dataclass(frozen=True)
class ProofMass:
    mass_kg: float = 1e-9
    spring_hz: float = 1_000.0
    damping_ratio: float = 1.0
    gap_m: float = 2e-6

    @property
    def natural_rate(self):
        return 2 * pi * self.spring_hz

    @property
    def stiffness(self):
        return self.mass_kg * self.natural_rate**2

    @property
    def damping(self):
        return 2 * self.damping_ratio * self.mass_kg * self.natural_rate


@dataclass(frozen=True)
class VibratoryGyro:
    carrier_hz: float = 20_000.0
    sense_quality_factor: float = 40.0
    drive_displacement_m: float = 1e-6

    @property
    def decay_rate(self):
        return pi * self.carrier_hz / self.sense_quality_factor


def planar_actuation(rows, mass_kg, inertia_kg_m2, subdivisions):
    """Integrate angular momentum from linear torque on each force knot span.

    Output rows carry seconds, body-y force [N], yaw torque [N m], rate [rad/s]
    and body orientation [rad]. The integrator has no yaw drag in this fixture.
    """
    t0, a0, alpha0, rate0 = rows[0]
    assert t0 == 0 and subdivisions >= 1 and mass_kg > 0 and inertia_kg_m2 > 0
    moment = inertia_kg_m2 * rate0
    yaw = 0.0
    result = [(t0, mass_kg*a0, inertia_kg_m2*alpha0, rate0, yaw)]
    for (t, a, alpha, _), (next_t, next_a, next_alpha, _) in zip(rows, rows[1:]):
        width = next_t-t
        assert width > 0
        force = mass_kg*a
        torque = inertia_kg_m2*alpha
        force_slope = mass_kg*(next_a-a)/width
        torque_slope = inertia_kg_m2*(next_alpha-alpha)/width
        for i in range(1, subdivisions+1):
            h = width * i / subdivisions
            sample_moment = moment + h*(torque + h*torque_slope/2)
            sample_yaw = yaw + h*(moment + h*(torque/2 + h*torque_slope/6))/inertia_kg_m2
            result.append((t+h, force + h*force_slope, torque + h*torque_slope,
                           sample_moment/inertia_kg_m2, sample_yaw))
        moment = sample_moment
        yaw = sample_yaw
    return result


def pwl(name, samples):
    points = " ".join(f"{t:.17g} {x:.17g}" for t,x in samples)
    return f"v{name} {name} 0 PWL({points})"


def proof_mass_cards(stem, acceleration, sensor, state_capacitance):
    """KCL integrators for displacement/gap and velocity/(gap*natural rate)."""
    x = f"{stem}_displacement"
    u = f"{stem}_velocity"
    plus = f"{stem}_cap_plus"
    minus = f"{stem}_cap_minus"
    w = sensor.natural_rate
    c = state_capacitance
    return [
        f"c{x} {x} 0 {c:.17g}",
        f"b{x} 0 {x} I={{{c*w:.17g}*v({u})}}",
        f"c{u} {u} 0 {c:.17g}",
        f"b{u} 0 {u} I={{-{c*w:.17g}*(v({x})+{2*sensor.damping_ratio:.17g}*v({u}))"
        f"-{c/(w*sensor.gap_m):.17g}*v({acceleration})}}",
        # Bridge outputs are normalized capacitances, not extra electrical energy stores.
        f"b{plus} {plus} 0 V={{1/(1-v({x}))}}",
        f"b{minus} {minus} 0 V={{1/(1+v({x}))}}",
        f"b{stem}_sensed {stem}_sensed 0 V={{-({w*w*sensor.gap_m:.17g})*"
        f"(v({plus})-v({minus}))/(v({plus})+v({minus}))}}",
    ]


def gyro_cards(stem, angular_rate, sensor, state_capacitance):
    """In-phase envelope of a tuned Coriolis sense resonator.

    Drive displacement amplitude A gives I' + gamma*I = A*omega in metres.
    The saved state is calibrated as gamma*I/A in rad/s.
    """
    envelope = f"{stem}_envelope"
    decay_resistance = 1 / (sensor.decay_rate * state_capacitance)
    return [f"r{stem}_decay {angular_rate} {envelope} {decay_resistance:.17g}",
            f"c{stem}_sense {envelope} 0 {state_capacitance:.17g}"]


def loaded_readout(name, output, zero, supply, quantity, gain, resistance, rated_supply):
    """A calibrated analog driver with an explicit finite series resistance."""
    drive = f"{output}_drive"
    return [f"b{name} {drive} {zero} V={{{gain/rated_supply:.17g}*v({supply})*v({quantity})}}",
            f"r{name}_output {drive} {output} {resistance:.17g}"]
