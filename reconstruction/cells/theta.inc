.subckt theta_core a b rail h1 h2 tm trip tq load mid rest vsrc vthr por reverse_iref_n
nreverse_full_hp_sw reverse_full_hp_sd a rail vsrc pch W=4e-06 L=5e-07
rreverse_full_hp_rr reverse_full_hp_sd h1 100000
creverse_full_hp_c1 h1 0 8e-8
rreverse_full_hp_r2 h1 h2 1e+06
creverse_full_hp_c2 h2 0 3.76e-8
rreverse_full_hp_rl h2 0 4.7e+06
nreverse_full_pn_st_mh reverse_full_pn_mi h2 reverse_full_pn_st_x 0 nch W=2e-06 L=4e-06
nreverse_full_pn_st_mp reverse_full_pn_st_x b 0 0 nch W=4e-06 L=1e-06
creverse_full_pn_cm tm 0 7.5e-08
rreverse_full_pn_rm tm rest 1e+06
rreverse_full_pn_kb rail reverse_full_pn_knb 1e+06
nreverse_full_pn_kmb reverse_full_pn_knb reverse_full_pn_knb 0 0 nch W=4e-06 L=4e-06
nreverse_full_pn_kmt reverse_full_pn_ktail reverse_full_pn_knb 0 0 nch W=4e-06 L=4e-06
nreverse_full_pn_km1 reverse_full_pn_kd1 tm reverse_full_pn_ktail 0 nch W=4e-06 L=4e-06
nreverse_full_pn_km2 reverse_full_pn_ko1 trip reverse_full_pn_ktail 0 nch W=4e-06 L=4e-06
nreverse_full_pn_km3 reverse_full_pn_kd1 reverse_full_pn_kd1 rail vsrc pch W=4e-06 L=4e-06
nreverse_full_pn_km4 reverse_full_pn_ko1 reverse_full_pn_kd1 rail vsrc pch W=4e-06 L=4e-06
nreverse_full_pn_kporclamp reverse_full_pn_ko1 por 0 0 nch W=4e-06 L=1e-06
nreverse_full_pn_ki1p reverse_full_pn_qb reverse_full_pn_ko1 rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_ki1n reverse_full_pn_qb reverse_full_pn_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_pn_ki2p tq reverse_full_pn_qb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_ki2n tq reverse_full_pn_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_pn_hra trip vthr 1e+06
rreverse_full_pn_hrf trip reverse_full_pn_qb 1.9e+07
creverse_full_pn_hc trip 0 1.05e-10
nreverse_full_pn_dis tm tq reverse_full_pn_vmd 0 nch W=4e-06 L=1e-06
rreverse_full_pn_rdis reverse_full_pn_vmd rest 12000
nreverse_full_pn_rp reverse_full_pn_rt reverse_full_pn_qb rail vsrc pch W=2e-06 L=1e-06
rreverse_full_pn_rrc reverse_full_pn_rt reverse_full_pn_rec 10000
creverse_full_pn_rc reverse_full_pn_rec 0 5e-09
rreverse_full_pn_rr reverse_full_pn_rec 0 8.2e+06
nreverse_full_pn_sh1 tm reverse_full_pn_rec reverse_full_pn_vms 0 nch W=2e-06 L=1e-06
nreverse_full_pn_sh2 reverse_full_pn_vms reverse_full_pn_qb rest 0 nch W=2e-06 L=1e-06
nreverse_full_pn_porh trip por vthr 0 nch W=2e-06 L=1e-06
nreverse_full_pn_porm tm por rest 0 nch W=2e-06 L=1e-06
nreverse_full_pn_op_tsw reverse_full_pn_op_tt reverse_full_pn_qb rail vsrc pch W=2e-06 L=1e-06
rreverse_full_pn_op_trc reverse_full_pn_op_tt reverse_full_pn_op_at 10000
creverse_full_pn_op_tc reverse_full_pn_op_at 0 5e-09
rreverse_full_pn_op_trl reverse_full_pn_op_at 0 2.2e+07
nreverse_full_pn_op_sh1p reverse_full_pn_op_an reverse_full_pn_op_at rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_op_sh1n reverse_full_pn_op_an reverse_full_pn_op_at 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_pn_op_sh2p reverse_full_pn_op_aq reverse_full_pn_op_an rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_op_sh2n reverse_full_pn_op_aq reverse_full_pn_op_an 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_pn_op_abp reverse_full_pn_op_aqb reverse_full_pn_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_op_abn reverse_full_pn_op_aqb reverse_full_pn_op_aq 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_pn_op_dr reverse_full_pn_op_aq reverse_full_pn_op_ad 1e+06
creverse_full_pn_op_dc reverse_full_pn_op_ad 0 1.65e-08
nreverse_full_pn_op_d2p reverse_full_pn_op_adn reverse_full_pn_op_ad rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_op_d2n reverse_full_pn_op_adn reverse_full_pn_op_ad 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_pn_op_gpa reverse_full_pn_op_pb reverse_full_pn_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_op_gpb reverse_full_pn_op_pb reverse_full_pn_op_adn rail vsrc pch W=2.4e-06 L=5e-07
rreverse_full_pn_op_grpd reverse_full_pn_op_pb 0 1e+06
nreverse_full_pn_op_op reverse_full_pn_op_p reverse_full_pn_op_pb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_op_on reverse_full_pn_op_p reverse_full_pn_op_pb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_pn_rm_md reverse_full_pn_mi reverse_full_pn_mi rail vsrc pch W=4e-06 L=2e-06
nreverse_full_pn_rm_mo tm reverse_full_pn_mi rail vsrc pch W=1e-06 L=8e-06
nreverse_full_pn_drive_refn reverse_full_pn_drive_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_pn_drive_refp reverse_full_pn_drive_local_p reverse_full_pn_drive_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_pn_drive_eni_p reverse_full_pn_drive_ena reverse_full_pn_op_aqb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_drive_eni_n reverse_full_pn_drive_ena reverse_full_pn_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_pn_drive_cp load reverse_full_pn_drive_cg rail vsrc pch W=4e-06 L=4e-06
nreverse_full_pn_drive_bias reverse_full_pn_drive_local_p reverse_full_pn_op_aqb reverse_full_pn_drive_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_pn_drive_off reverse_full_pn_drive_cg reverse_full_pn_drive_ena rail vsrc pch W=2.4e-06 L=1e-06
rreverse_full_pn_load load mid 100000
creverse_full_pn_load load mid 1e-07
cpar_reverse_full_hp h2 0 5e-14
cpar_reverse_full_hp_h1 h1 0 5e-14
cpar_reverse_full_hp_sd reverse_full_hp_sd 0 5e-14
cpar_reverse_full_pn_drive_cg reverse_full_pn_drive_cg 0 5e-14
cpar_reverse_full_pn_drive_ena reverse_full_pn_drive_ena 0 5e-14
cpar_reverse_full_pn_drive_local_p reverse_full_pn_drive_local_p 0 5e-14
cpar_reverse_full_pn_h trip 0 5e-14
cpar_reverse_full_pn_kd1 reverse_full_pn_kd1 0 5e-14
cpar_reverse_full_pn_knb reverse_full_pn_knb 0 5e-14
cpar_reverse_full_pn_ko1 reverse_full_pn_ko1 0 5e-14
cpar_reverse_full_pn_ktail reverse_full_pn_ktail 0 5e-14
cpar_reverse_full_pn_load load 0 5e-14
cpar_reverse_full_pn_mi reverse_full_pn_mi 0 5e-14
cpar_reverse_full_pn_op_ad reverse_full_pn_op_ad 0 5e-14
cpar_reverse_full_pn_op_adn reverse_full_pn_op_adn 0 5e-14
cpar_reverse_full_pn_op_an reverse_full_pn_op_an 0 5e-14
cpar_reverse_full_pn_op_aq reverse_full_pn_op_aq 0 5e-14
cpar_reverse_full_pn_op_aqb reverse_full_pn_op_aqb 0 5e-14
cpar_reverse_full_pn_op_at reverse_full_pn_op_at 0 5e-14
cpar_reverse_full_pn_op_p reverse_full_pn_op_p 0 5e-14
cpar_reverse_full_pn_op_pb reverse_full_pn_op_pb 0 5e-14
cpar_reverse_full_pn_op_tt reverse_full_pn_op_tt 0 5e-14
cpar_reverse_full_pn_q tq 0 5e-14
cpar_reverse_full_pn_qb reverse_full_pn_qb 0 5e-14
cpar_reverse_full_pn_rec reverse_full_pn_rec 0 5e-14
cpar_reverse_full_pn_rt reverse_full_pn_rt 0 5e-14
cpar_reverse_full_pn_st_x reverse_full_pn_st_x 0 5e-14
cpar_reverse_full_pn_vm tm 0 5e-14
cpar_reverse_full_pn_vmd reverse_full_pn_vmd 0 5e-14
cpar_reverse_full_pn_vms reverse_full_pn_vms 0 5e-14
.ends theta_core
