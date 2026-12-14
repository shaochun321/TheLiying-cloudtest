"""Six-degree-of-freedom rigid body and co-oriented inertial sensor pairs."""

from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation


@dataclass(frozen=True)
class RigidBody:
    mass_kg: float
    cuboid_side_m: tuple[float, float, float]
    sensor_radius_m: float

    @property
    def inertia(self):
        x, y, z = np.square(self.cuboid_side_m)
        return self.mass_kg / 12 * np.array([y + z, z + x, x + y])


def integrate(body, time, world_force, body_torque, gravity):
    """Solve translation and body angular momentum with an xyzw attitude quaternion."""
    inertia = body.inertia
    assert np.all(inertia > 0) and body.sensor_radius_m > 0
    assert time[0] == 0 and np.all(np.diff(time) > 0)
    assert world_force.shape == body_torque.shape == (len(time), 3)

    def interpolate(stamp, vector):
        return np.array([np.interp(stamp, time, column) for column in vector.T])

    def derivative(stamp, state):
        acceleration = interpolate(stamp, world_force) / body.mass_kg + gravity
        omega = state[6:9]
        vector, scalar = state[9:12], state[12]
        angular_acceleration = (interpolate(stamp, body_torque) - np.cross(omega, inertia * omega)) / inertia
        attitude_rate = np.r_[scalar * omega + np.cross(vector, omega), -np.dot(vector, omega)] / 2
        return np.r_[state[3:6], acceleration, angular_acceleration, attitude_rate]

    initial = np.zeros(13)
    initial[-1] = 1
    run = solve_ivp(derivative, (time[0], time[-1]), initial, t_eval=time,
                    max_step=float(np.min(np.diff(time))), rtol=2e-10, atol=1e-12)
    if not run.success:
        raise RuntimeError(run.message)
    values = run.y.T
    omega = values[:, 6:9]
    alpha = (body_torque - np.cross(omega, inertia * omega)) / inertia
    attitude = Rotation.from_quat(values[:, 9:13])
    translational_specific_force = attitude.inv().apply(world_force / body.mass_kg)
    return dict(position_m=values[:, :3], velocity_m_s=values[:, 3:6],
                attitude_xyzw=attitude.as_quat(), omega_rad_s=omega, alpha_rad_s2=alpha,
                specific_force_body_m_s2=translational_specific_force)


def accelerometer_layout(radius):
    """Each diametrically opposed pair has the same tangential sensitive axis."""
    axes = np.eye(3)
    return [(f"{axis}{letter}", sign * radius * axes[index], axes[(index + 1) % 3])
            for index, axis in enumerate("xyz") for letter, sign in (("plus", 1), ("minus", -1))]


def point_specific_force(kinematics, position, direction):
    omega = kinematics["omega_rad_s"]
    alpha = kinematics["alpha_rad_s2"]
    at_point = kinematics["specific_force_body_m_s2"] + np.cross(alpha, position)
    return (at_point + np.cross(omega, np.cross(omega, position))) @ direction


def gyro_inputs(kinematics, axis):
    """Project force, acceleration and rate into the fork's drive, sense and rotation axes."""
    indices = [(axis + 1) % 3, (axis + 2) % 3, axis]
    return np.column_stack([kinematics[name][:, indices] for name in
                           ("specific_force_body_m_s2", "alpha_rad_s2", "omega_rad_s")])
