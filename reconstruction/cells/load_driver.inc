.subckt load_driver trigger rail vsrc mid reverse_iref_n load
nreverse_full_pn_drive_refn reverse_full_pn_drive_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_pn_drive_refp reverse_full_pn_drive_local_p reverse_full_pn_drive_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_pn_drive_eni_p reverse_full_pn_drive_ena trigger rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_drive_eni_n reverse_full_pn_drive_ena trigger 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_pn_drive_cp load reverse_full_pn_drive_cg rail vsrc pch W=4e-06 L=4e-06
nreverse_full_pn_drive_bias reverse_full_pn_drive_local_p trigger reverse_full_pn_drive_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_pn_drive_off reverse_full_pn_drive_cg reverse_full_pn_drive_ena rail vsrc pch W=2.4e-06 L=1e-06
rreverse_full_pn_load load mid 100000
creverse_full_pn_load load mid 1e-07
cpar_reverse_full_pn_drive_cg reverse_full_pn_drive_cg 0 5e-14
cpar_reverse_full_pn_drive_ena reverse_full_pn_drive_ena 0 5e-14
cpar_reverse_full_pn_drive_local_p reverse_full_pn_drive_local_p 0 5e-14
cpar_reverse_full_pn_load load 0 5e-14
.ends load_driver
