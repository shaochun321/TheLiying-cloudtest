import numpy as np, ctypes as ct
from math import pi
OUTPUT_COLUMNS = ("rate_after_demod_rad_s", "differential_drive_m", "differential_sense_m",
                  "common_sense_m", "differential_electrode_charge_C", "mixed_before_filter_rad_s",
                  "cycle_rate_min_rad_s", "cycle_rate_max_rad_s", "cycle_linear_interpolation_error_rad_s")
NOMINAL_STEPS = 64
RAMP_S = .02  # Same power ramp as the inherited electrical bench.


class Geometry(ct.Structure):
    _fields_ = [(name,ct.c_double) for name in (
        "mass","carrier","decay","filter_rate","radius","comb_capacitance_gradient","drive_bias","drive_ac",
        "plate_permittivity_area","plate_gap","sense_bias","supply_ramp_s")]


def reference_geometry():
    vacuum_permittivity = 8.8541878128e-12
    thickness = 25e-6
    density = 2330.0
    proof_mass_width = 130e-6
    fin_count = 100
    gap = 2e-6
    sense_plate_width = 100e-6
    drive_frequency_hz = 20_000.0
    modal_quality = 40.0
    low_pass_hz = 600.0
    geometry = Geometry(density*proof_mass_width**2*thickness,
                        2*pi*drive_frequency_hz,pi*drive_frequency_hz/modal_quality,2*pi*low_pass_hz,
                        50e-6,2*fin_count*vacuum_permittivity*thickness/gap,1.5,1.0,
                        vacuum_permittivity*sense_plate_width**2,gap,0.5,RAMP_S)
    record = dict(proof_mass_width_m=proof_mass_width, silicon_density_kg_m3=density, thickness_m=thickness,
                  comb_fin_count=fin_count, sense_plate_width_m=sense_plate_width, electrode_gap_m=gap,
                  nominal_mode_frequency_Hz=drive_frequency_hz, modal_quality_factor=modal_quality,
                  nominal_stiffness_N_m=geometry.mass*geometry.carrier**2,
                  nominal_damping_N_s_m=2*geometry.mass*geometry.decay, demodulation_filter_Hz=low_pass_hz,
                  coefficients_SI={k:getattr(geometry,k) for k,_ in Geometry._fields_})
    return geometry,record


def reduce_boundary(t, y, tolerance):
    """Use as few input breakpoints as possible while checking all carrier-cycle samples."""
    chosen = {0,len(t)-1}
    segments = [(0,len(t)-1)]
    while segments:
        a,b = segments.pop()
        if b-a <= 1:
            continue
        j = slice(a+1,b)
        estimate = y[a]+(y[b]-y[a])*(t[j]-t[a])/(t[b]-t[a])
        error = abs(estimate-y[j])
        maximum = int(np.argmax(error))
        if error[maximum]>tolerance:
            idx = a+1+maximum
            chosen.add(idx)
            segments.extend(((a,idx),(idx,b)))
    return np.array(sorted(chosen),dtype=np.int64)


