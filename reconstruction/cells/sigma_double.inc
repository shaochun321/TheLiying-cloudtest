.subckt sigma_pair rail vsrc rest vthr mid por reverse_iref_n space_plus space_minus space_div sigma_q sigma_p sigma_vm sigma_r_q sigma_r_p sigma_r_vm sigma_f_aqb sigma_r_aqb irefp_n
creverse_full_spwc1 space_plus 0 5e-9
rreverse_full_spwl1 space_plus mid 1e+06
creverse_full_spwc2 space_minus 0 5e-9
rreverse_full_spwl2 space_minus mid 1e+06
rreverse_full_spwrs12 space_plus space_div 200000
creverse_full_spwcs12 space_div 0 1e-12
creverse_full_sgw12f_cm sigma_vm 0 5e-9
rreverse_full_sgw12f_rm sigma_vm rest 1e+06
rreverse_full_sgw12f_kb rail reverse_full_sgw12f_knb 1e+06
nreverse_full_sgw12f_kmb reverse_full_sgw12f_knb reverse_full_sgw12f_knb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12f_kmt reverse_full_sgw12f_ktail reverse_full_sgw12f_knb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12f_km1 reverse_full_sgw12f_kd1 sigma_vm reverse_full_sgw12f_ktail 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12f_km2 reverse_full_sgw12f_ko1 reverse_full_sgw12f_h reverse_full_sgw12f_ktail 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12f_km3 reverse_full_sgw12f_kd1 reverse_full_sgw12f_kd1 rail vsrc pch W=4e-06 L=4e-06
nreverse_full_sgw12f_km4 reverse_full_sgw12f_ko1 reverse_full_sgw12f_kd1 rail vsrc pch W=4e-06 L=4e-06
nreverse_full_sgw12f_kporclamp reverse_full_sgw12f_ko1 por 0 0 nch W=4e-06 L=1e-06
nreverse_full_sgw12f_ki1p reverse_full_sgw12f_qb reverse_full_sgw12f_ko1 rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_ki1n reverse_full_sgw12f_qb reverse_full_sgw12f_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12f_ki2p sigma_q reverse_full_sgw12f_qb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_ki2n sigma_q reverse_full_sgw12f_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_sgw12f_hra reverse_full_sgw12f_h vthr 1e+06
rreverse_full_sgw12f_hrf reverse_full_sgw12f_h reverse_full_sgw12f_qb 1.9e+07
creverse_full_sgw12f_hc reverse_full_sgw12f_h 0 1.05e-10
nreverse_full_sgw12f_dis sigma_vm sigma_q reverse_full_sgw12f_vmd 0 nch W=4e-06 L=1e-06
rreverse_full_sgw12f_rdis reverse_full_sgw12f_vmd rest 75000
nreverse_full_sgw12f_rp reverse_full_sgw12f_rt reverse_full_sgw12f_qb rail vsrc pch W=2e-06 L=1e-06
rreverse_full_sgw12f_rrc reverse_full_sgw12f_rt reverse_full_sgw12f_rec 10000
creverse_full_sgw12f_rc reverse_full_sgw12f_rec 0 5e-9
rreverse_full_sgw12f_rr reverse_full_sgw12f_rec 0 8.2e+06
nreverse_full_sgw12f_sh1 sigma_vm reverse_full_sgw12f_rec reverse_full_sgw12f_vms 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12f_sh2 reverse_full_sgw12f_vms reverse_full_sgw12f_qb rest 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12f_porh reverse_full_sgw12f_h por vthr 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12f_porm sigma_vm por rest 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12f_op_tsw reverse_full_sgw12f_op_tt reverse_full_sgw12f_qb rail vsrc pch W=2e-06 L=1e-06
rreverse_full_sgw12f_op_trc reverse_full_sgw12f_op_tt reverse_full_sgw12f_op_at 10000
creverse_full_sgw12f_op_tc reverse_full_sgw12f_op_at 0 5e-9
rreverse_full_sgw12f_op_trl reverse_full_sgw12f_op_at 0 2.2e+07
nreverse_full_sgw12f_op_sh1p reverse_full_sgw12f_op_an reverse_full_sgw12f_op_at rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_sh1n reverse_full_sgw12f_op_an reverse_full_sgw12f_op_at 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12f_op_sh2p reverse_full_sgw12f_op_aq reverse_full_sgw12f_op_an rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_sh2n reverse_full_sgw12f_op_aq reverse_full_sgw12f_op_an 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12f_op_abp sigma_f_aqb reverse_full_sgw12f_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_abn sigma_f_aqb reverse_full_sgw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_sgw12f_op_dr reverse_full_sgw12f_op_aq reverse_full_sgw12f_op_ad 1e+06
creverse_full_sgw12f_op_dc reverse_full_sgw12f_op_ad 0 1.65e-8
nreverse_full_sgw12f_op_d2p reverse_full_sgw12f_op_adn reverse_full_sgw12f_op_ad rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_d2n reverse_full_sgw12f_op_adn reverse_full_sgw12f_op_ad 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12f_op_gpa reverse_full_sgw12f_op_pb reverse_full_sgw12f_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_gpb reverse_full_sgw12f_op_pb reverse_full_sgw12f_op_adn rail vsrc pch W=2.4e-06 L=5e-07
rreverse_full_sgw12f_op_grpd reverse_full_sgw12f_op_pb 0 1e+06
nreverse_full_sgw12f_op_op sigma_p reverse_full_sgw12f_op_pb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_on sigma_p reverse_full_sgw12f_op_pb 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_sgw12f_ota_b rail reverse_full_sgw12f_ota_nb 3.3e+06
nreverse_full_sgw12f_ota_mb reverse_full_sgw12f_ota_nb reverse_full_sgw12f_ota_nb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12f_ota_mt reverse_full_sgw12f_ota_tail reverse_full_sgw12f_ota_nb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12f_ota_m1 reverse_full_sgw12f_ota_d1 adapted_p reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12f_ota_m2 sigma_vm adapted_m reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12f_ota_m3 reverse_full_sgw12f_ota_d1 reverse_full_sgw12f_ota_d1 rail vsrc pch W=1e-05 L=2e-06
nreverse_full_sgw12f_ota_m4 sigma_vm reverse_full_sgw12f_ota_d1 rail vsrc pch W=1e-05 L=2e-06
cpar_reverse_full_sgw12f_h reverse_full_sgw12f_h 0 5e-14
cpar_reverse_full_sgw12f_kd1 reverse_full_sgw12f_kd1 0 5e-14
cpar_reverse_full_sgw12f_knb reverse_full_sgw12f_knb 0 5e-14
cpar_reverse_full_sgw12f_ko1 reverse_full_sgw12f_ko1 0 5e-14
cpar_reverse_full_sgw12f_ktail reverse_full_sgw12f_ktail 0 5e-14
cpar_reverse_full_sgw12f_op_ad reverse_full_sgw12f_op_ad 0 5e-14
cpar_reverse_full_sgw12f_op_adn reverse_full_sgw12f_op_adn 0 5e-14
cpar_reverse_full_sgw12f_op_an reverse_full_sgw12f_op_an 0 5e-14
cpar_reverse_full_sgw12f_op_aq reverse_full_sgw12f_op_aq 0 5e-14
cpar_reverse_full_sgw12f_op_aqb sigma_f_aqb 0 5e-14
cpar_reverse_full_sgw12f_op_at reverse_full_sgw12f_op_at 0 5e-14
cpar_reverse_full_sgw12f_op_p sigma_p 0 5e-14
cpar_reverse_full_sgw12f_op_pb reverse_full_sgw12f_op_pb 0 5e-14
cpar_reverse_full_sgw12f_op_tt reverse_full_sgw12f_op_tt 0 5e-14
cpar_reverse_full_sgw12f_ota_d1 reverse_full_sgw12f_ota_d1 0 5e-14
cpar_reverse_full_sgw12f_ota_nb reverse_full_sgw12f_ota_nb 0 5e-14
cpar_reverse_full_sgw12f_ota_tail reverse_full_sgw12f_ota_tail 0 5e-14
cpar_reverse_full_sgw12f_q sigma_q 0 5e-14
cpar_reverse_full_sgw12f_qb reverse_full_sgw12f_qb 0 5e-14
cpar_reverse_full_sgw12f_rec reverse_full_sgw12f_rec 0 5e-14
cpar_reverse_full_sgw12f_rt reverse_full_sgw12f_rt 0 5e-14
cpar_reverse_full_sgw12f_vm sigma_vm 0 5e-14
cpar_reverse_full_sgw12f_vmd reverse_full_sgw12f_vmd 0 5e-14
cpar_reverse_full_sgw12f_vms reverse_full_sgw12f_vms 0 5e-14
cpar_reverse_full_spw1 space_plus 0 5e-14
cpar_reverse_full_spw2 space_minus 0 5e-14
cpar_reverse_full_spws12 space_div 0 5e-14
rreverse_full_spwrt12 space_div space_minus 800000
creverse_full_sgw12r_cm sigma_r_vm 0 5e-9
rreverse_full_sgw12r_rm sigma_r_vm rest 1e+06
rreverse_full_sgw12r_kb rail reverse_full_sgw12r_knb 1e+06
nreverse_full_sgw12r_kmb reverse_full_sgw12r_knb reverse_full_sgw12r_knb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12r_kmt reverse_full_sgw12r_ktail reverse_full_sgw12r_knb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12r_km1 reverse_full_sgw12r_kd1 sigma_r_vm reverse_full_sgw12r_ktail 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12r_km2 reverse_full_sgw12r_ko1 reverse_full_sgw12r_h reverse_full_sgw12r_ktail 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12r_km3 reverse_full_sgw12r_kd1 reverse_full_sgw12r_kd1 rail vsrc pch W=4e-06 L=4e-06
nreverse_full_sgw12r_km4 reverse_full_sgw12r_ko1 reverse_full_sgw12r_kd1 rail vsrc pch W=4e-06 L=4e-06
nreverse_full_sgw12r_kporclamp reverse_full_sgw12r_ko1 por 0 0 nch W=4e-06 L=1e-06
nreverse_full_sgw12r_ki1p reverse_full_sgw12r_qb reverse_full_sgw12r_ko1 rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_ki1n reverse_full_sgw12r_qb reverse_full_sgw12r_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12r_ki2p sigma_r_q reverse_full_sgw12r_qb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_ki2n sigma_r_q reverse_full_sgw12r_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_sgw12r_hra reverse_full_sgw12r_h vthr 1e+06
rreverse_full_sgw12r_hrf reverse_full_sgw12r_h reverse_full_sgw12r_qb 1.9e+07
creverse_full_sgw12r_hc reverse_full_sgw12r_h 0 1.05e-10
nreverse_full_sgw12r_dis sigma_r_vm sigma_r_q reverse_full_sgw12r_vmd 0 nch W=4e-06 L=1e-06
rreverse_full_sgw12r_rdis reverse_full_sgw12r_vmd rest 75000
nreverse_full_sgw12r_rp reverse_full_sgw12r_rt reverse_full_sgw12r_qb rail vsrc pch W=2e-06 L=1e-06
rreverse_full_sgw12r_rrc reverse_full_sgw12r_rt reverse_full_sgw12r_rec 10000
creverse_full_sgw12r_rc reverse_full_sgw12r_rec 0 5e-9
rreverse_full_sgw12r_rr reverse_full_sgw12r_rec 0 8.2e+06
nreverse_full_sgw12r_sh1 sigma_r_vm reverse_full_sgw12r_rec reverse_full_sgw12r_vms 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12r_sh2 reverse_full_sgw12r_vms reverse_full_sgw12r_qb rest 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12r_porh reverse_full_sgw12r_h por vthr 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12r_porm sigma_r_vm por rest 0 nch W=2e-06 L=1e-06
nreverse_full_sgw12r_op_tsw reverse_full_sgw12r_op_tt reverse_full_sgw12r_qb rail vsrc pch W=2e-06 L=1e-06
rreverse_full_sgw12r_op_trc reverse_full_sgw12r_op_tt reverse_full_sgw12r_op_at 10000
creverse_full_sgw12r_op_tc reverse_full_sgw12r_op_at 0 5e-9
rreverse_full_sgw12r_op_trl reverse_full_sgw12r_op_at 0 2.2e+07
nreverse_full_sgw12r_op_sh1p reverse_full_sgw12r_op_an reverse_full_sgw12r_op_at rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_sh1n reverse_full_sgw12r_op_an reverse_full_sgw12r_op_at 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12r_op_sh2p reverse_full_sgw12r_op_aq reverse_full_sgw12r_op_an rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_sh2n reverse_full_sgw12r_op_aq reverse_full_sgw12r_op_an 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12r_op_abp sigma_r_aqb reverse_full_sgw12r_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_abn sigma_r_aqb reverse_full_sgw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_sgw12r_op_dr reverse_full_sgw12r_op_aq reverse_full_sgw12r_op_ad 1e+06
creverse_full_sgw12r_op_dc reverse_full_sgw12r_op_ad 0 1.65e-8
nreverse_full_sgw12r_op_d2p reverse_full_sgw12r_op_adn reverse_full_sgw12r_op_ad rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_d2n reverse_full_sgw12r_op_adn reverse_full_sgw12r_op_ad 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_sgw12r_op_gpa reverse_full_sgw12r_op_pb reverse_full_sgw12r_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_gpb reverse_full_sgw12r_op_pb reverse_full_sgw12r_op_adn rail vsrc pch W=2.4e-06 L=5e-07
rreverse_full_sgw12r_op_grpd reverse_full_sgw12r_op_pb 0 1e+06
nreverse_full_sgw12r_op_op sigma_r_p reverse_full_sgw12r_op_pb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_on sigma_r_p reverse_full_sgw12r_op_pb 0 0 nch W=1.2e-06 L=5e-07
rreverse_full_sgw12r_ota_b rail reverse_full_sgw12r_ota_nb 3.3e+06
nreverse_full_sgw12r_ota_mb reverse_full_sgw12r_ota_nb reverse_full_sgw12r_ota_nb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12r_ota_mt reverse_full_sgw12r_ota_tail reverse_full_sgw12r_ota_nb 0 0 nch W=4e-06 L=4e-06
nreverse_full_sgw12r_ota_m1 reverse_full_sgw12r_ota_d1 adapted_m reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12r_ota_m2 sigma_r_vm adapted_p reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12r_ota_m3 reverse_full_sgw12r_ota_d1 reverse_full_sgw12r_ota_d1 rail vsrc pch W=1e-05 L=2e-06
nreverse_full_sgw12r_ota_m4 sigma_r_vm reverse_full_sgw12r_ota_d1 rail vsrc pch W=1e-05 L=2e-06
cpar_reverse_full_sgw12r_h reverse_full_sgw12r_h 0 5e-14
cpar_reverse_full_sgw12r_kd1 reverse_full_sgw12r_kd1 0 5e-14
cpar_reverse_full_sgw12r_knb reverse_full_sgw12r_knb 0 5e-14
cpar_reverse_full_sgw12r_ko1 reverse_full_sgw12r_ko1 0 5e-14
cpar_reverse_full_sgw12r_ktail reverse_full_sgw12r_ktail 0 5e-14
cpar_reverse_full_sgw12r_op_ad reverse_full_sgw12r_op_ad 0 5e-14
cpar_reverse_full_sgw12r_op_adn reverse_full_sgw12r_op_adn 0 5e-14
cpar_reverse_full_sgw12r_op_an reverse_full_sgw12r_op_an 0 5e-14
cpar_reverse_full_sgw12r_op_aq reverse_full_sgw12r_op_aq 0 5e-14
cpar_reverse_full_sgw12r_op_aqb sigma_r_aqb 0 5e-14
cpar_reverse_full_sgw12r_op_at reverse_full_sgw12r_op_at 0 5e-14
cpar_reverse_full_sgw12r_op_p sigma_r_p 0 5e-14
cpar_reverse_full_sgw12r_op_pb reverse_full_sgw12r_op_pb 0 5e-14
cpar_reverse_full_sgw12r_op_tt reverse_full_sgw12r_op_tt 0 5e-14
cpar_reverse_full_sgw12r_ota_d1 reverse_full_sgw12r_ota_d1 0 5e-14
cpar_reverse_full_sgw12r_ota_nb reverse_full_sgw12r_ota_nb 0 5e-14
cpar_reverse_full_sgw12r_ota_tail reverse_full_sgw12r_ota_tail 0 5e-14
cpar_reverse_full_sgw12r_q sigma_r_q 0 5e-14
cpar_reverse_full_sgw12r_qb reverse_full_sgw12r_qb 0 5e-14
cpar_reverse_full_sgw12r_rec reverse_full_sgw12r_rec 0 5e-14
cpar_reverse_full_sgw12r_rt reverse_full_sgw12r_rt 0 5e-14
cpar_reverse_full_sgw12r_vm sigma_r_vm 0 5e-14
cpar_reverse_full_sgw12r_vmd reverse_full_sgw12r_vmd 0 5e-14
cpar_reverse_full_sgw12r_vms reverse_full_sgw12r_vms 0 5e-14
Xcm space_plus space_div adapted_p adapted_m rail vsrc mid reverse_iref_n irefp_n cm_adapter
.ends sigma_pair
