* C-1 offline, bind model and one matching six-channel input externally
.subckt g0_sensor reverse_front_x_s reverse_front_p_op_p reverse_vsrc reverse_vdd reverse_vrest reverse_vthr reverse_por_hold reverse_front_p_op_aqb reverse_vmid reverse_sensor_zero reverse_front_p_op_at reverse_front_n_op_at
vreverse_src reverse_vsrc 0 DC 3.0
rreverse_int reverse_vsrc reverse_vdd 1
creverse_dec reverse_vdd 0 1e-05
rreverse_vrestt reverse_vdd reverse_vrest 1000
rreverse_vrestb reverse_vrest 0 500
creverse_vrestc reverse_vrest 0 1e-05
rreverse_vrest_rf_top reverse_vsrc reverse_vrest_rf 1000
rreverse_vrest_rf_bottom reverse_vrest_rf 0 500
creverse_vrest_rf reverse_vrest_rf 0 1e-05
cpar_reverse_vrest_rf reverse_vrest_rf 0 5e-14
rreverse_vthet reverse_vdd reverse_vthe 2000
rreverse_vtheb reverse_vthe 0 1800
creverse_vthec reverse_vthe 0 1e-05
rreverse_vthrt reverse_vdd reverse_vthr 2400
rreverse_vthrb reverse_vthr 0 1500
creverse_vthrc reverse_vthr 0 1e-05
rreverse_vmidt reverse_vdd reverse_vmid 2000
rreverse_vmidb reverse_vmid 0 2000
creverse_vmidc reverse_vmid 0 1e-05
rreverse_porr reverse_vdd reverse_porc 2.2e+06
creverse_porc reverse_porc 0 1e-06
rreverse_porra reverse_porc reverse_porx 1e+06
rreverse_porrf reverse_por_ok reverse_porx 4e+06
nreverse_pori1p reverse_por_hold reverse_porx reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_pori1n reverse_por_hold reverse_porx 0 0 nch W=1.2e-06 L=5e-07
nreverse_pori2p reverse_por_ok reverse_por_hold reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_pori2n reverse_por_ok reverse_por_hold 0 0 nch W=1.2e-06 L=5e-07
rreverse_iref reverse_vdd reverse_iref_n 2.2e+06
nreverse_irefd reverse_iref_n reverse_iref_n 0 0 nch W=4e-06 L=4e-06
rreverse_istep reverse_vdd reverse_istep_n 5.6e+07
nreverse_istepd reverse_istep_n reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_irefm reverse_irefp_n reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_irefpd reverse_irefp_n reverse_irefp_n reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
rreverse_ilim reverse_vdd reverse_ilim_n 1.85e+06
nreverse_ilimd reverse_ilim_n reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_ilimm reverse_ilimp_n reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_ilimpd reverse_ilimp_n reverse_ilimp_n reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
vreverse_yaw_vzero reverse_yaw_vzero 0 DC 1.9
cpar_reverse_ilim_n reverse_ilim_n 0 5e-14
cpar_reverse_ilimp_n reverse_ilimp_n 0 5e-14
cpar_reverse_iref_n reverse_iref_n 0 5e-14
cpar_reverse_irefp_n reverse_irefp_n 0 5e-14
cpar_reverse_istep_n reverse_istep_n 0 5e-14
cpar_reverse_por_hold reverse_por_hold 0 5e-14
cpar_reverse_por_ok reverse_por_ok 0 5e-14
cpar_reverse_porc reverse_porc 0 5e-14
cpar_reverse_porx reverse_porx 0 5e-14
cpar_reverse_vdd reverse_vdd 0 5e-14
cpar_reverse_vmid reverse_vmid 0 5e-14
cpar_reverse_vrest reverse_vrest 0 5e-14
cpar_reverse_vthe reverse_vthe 0 5e-14
cpar_reverse_vthr reverse_vthr 0 5e-14
rreverse_front_x_ravg reverse_front_x_s reverse_front_x_m 2e+06
creverse_front_x_cavg reverse_front_x_m 0 2e-06
nreverse_front_x_mpor reverse_front_x_m reverse_por_ok reverse_front_x_s reverse_vsrc pch W=4e-06 L=1e-06
rreverse_front_x_ab reverse_vdd reverse_front_x_anb 750000
nreverse_front_x_amb reverse_front_x_anb reverse_front_x_anb 0 0 nch W=4e-06 L=4e-06
nreverse_front_x_amt reverse_front_x_atl reverse_front_x_anb 0 0 nch W=4e-06 L=4e-06
nreverse_front_x_am1 reverse_front_x_da reverse_front_x_s reverse_front_x_atl 0 nch W=1e-06 L=4e-06
nreverse_front_x_am2 reverse_front_x_db reverse_sensor_zero reverse_front_x_atl 0 nch W=1e-06 L=4e-06
rreverse_front_x_ara reverse_vdd reverse_front_x_da 680000
rreverse_front_x_arb reverse_vdd reverse_front_x_db 680000
nreverse_front_x_tt reverse_front_x_tl reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_x_ta reverse_front_x_ya reverse_front_x_db reverse_front_x_tl 0 nch W=1e-05 L=2e-06
nreverse_front_x_tb reverse_front_x_yb reverse_front_x_da reverse_front_x_tl 0 nch W=1e-05 L=2e-06
nreverse_front_x_la reverse_front_x_ya reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_x_lb reverse_front_x_yb reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_x_ca reverse_front_x_za reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_x_na reverse_front_x_za reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_x_cb reverse_front_x_zb reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_x_nb reverse_front_x_zb reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
creverse_front_p_e1_cm reverse_front_p_e1_vm 0 5e-09
rreverse_front_p_e1_rm reverse_front_p_e1_vm reverse_vrest 1e+06
nreverse_front_p_e1_bias0 reverse_front_p_e1_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e1_kb reverse_vdd reverse_front_p_e1_knb 1e+06
nreverse_front_p_e1_kmb reverse_front_p_e1_knb reverse_front_p_e1_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e1_kmt reverse_front_p_e1_ktail reverse_front_p_e1_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e1_km1 reverse_front_p_e1_kd1 reverse_front_p_e1_vm reverse_front_p_e1_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e1_km2 reverse_front_p_e1_ko1 reverse_front_p_e1_h reverse_front_p_e1_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e1_km3 reverse_front_p_e1_kd1 reverse_front_p_e1_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e1_km4 reverse_front_p_e1_ko1 reverse_front_p_e1_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e1_kporclamp reverse_front_p_e1_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e1_ki1p reverse_front_p_e1_qb reverse_front_p_e1_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e1_ki1n reverse_front_p_e1_qb reverse_front_p_e1_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e1_ki2p reverse_front_p_e1_q reverse_front_p_e1_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e1_ki2n reverse_front_p_e1_q reverse_front_p_e1_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e1_hra reverse_front_p_e1_h reverse_vthe 1e+06
rreverse_front_p_e1_hrf reverse_front_p_e1_h reverse_front_p_e1_qb 1.9e+07
creverse_front_p_e1_hc reverse_front_p_e1_h 0 1.05e-10
nreverse_front_p_e1_dis reverse_front_p_e1_vm reverse_front_p_e1_q reverse_front_p_e1_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e1_rdis reverse_front_p_e1_vmd reverse_vrest 220000
nreverse_front_p_e1_rp reverse_front_p_e1_rt reverse_front_p_e1_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e1_rrc reverse_front_p_e1_rt reverse_front_p_e1_rec 10000
creverse_front_p_e1_rc reverse_front_p_e1_rec 0 5e-09
rreverse_front_p_e1_rr reverse_front_p_e1_rec 0 8.2e+06
nreverse_front_p_e1_sh1 reverse_front_p_e1_vm reverse_front_p_e1_rec reverse_front_p_e1_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e1_sh2 reverse_front_p_e1_vms reverse_front_p_e1_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e1_porh reverse_front_p_e1_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e1_porm reverse_front_p_e1_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e1_ip reverse_front_p_e1_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e1_in reverse_front_p_e1_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b1_sw reverse_front_p_b1_t reverse_front_p_e1_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b1_rc reverse_front_p_b1_t reverse_front_p_b1 10000
creverse_front_p_b1_c reverse_front_p_b1 0 5e-09
rreverse_front_p_b1_rl reverse_front_p_b1 0 2.2e+07
nreverse_front_p_b1_sh1p reverse_front_p_b1_n reverse_front_p_b1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b1_sh1n reverse_front_p_b1_n reverse_front_p_b1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b1_sh2p reverse_front_p_b1_q reverse_front_p_b1_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b1_sh2n reverse_front_p_b1_q reverse_front_p_b1_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e2_cm reverse_front_p_e2_vm 0 5e-09
rreverse_front_p_e2_rm reverse_front_p_e2_vm reverse_vrest 1e+06
nreverse_front_p_e2_bias0 reverse_front_p_e2_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e2_bias1 reverse_front_p_e2_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e2_kb reverse_vdd reverse_front_p_e2_knb 1e+06
nreverse_front_p_e2_kmb reverse_front_p_e2_knb reverse_front_p_e2_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e2_kmt reverse_front_p_e2_ktail reverse_front_p_e2_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e2_km1 reverse_front_p_e2_kd1 reverse_front_p_e2_vm reverse_front_p_e2_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e2_km2 reverse_front_p_e2_ko1 reverse_front_p_e2_h reverse_front_p_e2_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e2_km3 reverse_front_p_e2_kd1 reverse_front_p_e2_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e2_km4 reverse_front_p_e2_ko1 reverse_front_p_e2_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e2_kporclamp reverse_front_p_e2_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e2_ki1p reverse_front_p_e2_qb reverse_front_p_e2_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e2_ki1n reverse_front_p_e2_qb reverse_front_p_e2_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e2_ki2p reverse_front_p_e2_q reverse_front_p_e2_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e2_ki2n reverse_front_p_e2_q reverse_front_p_e2_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e2_hra reverse_front_p_e2_h reverse_vthe 1e+06
rreverse_front_p_e2_hrf reverse_front_p_e2_h reverse_front_p_e2_qb 1.9e+07
creverse_front_p_e2_hc reverse_front_p_e2_h 0 1.05e-10
nreverse_front_p_e2_dis reverse_front_p_e2_vm reverse_front_p_e2_q reverse_front_p_e2_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e2_rdis reverse_front_p_e2_vmd reverse_vrest 220000
nreverse_front_p_e2_rp reverse_front_p_e2_rt reverse_front_p_e2_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e2_rrc reverse_front_p_e2_rt reverse_front_p_e2_rec 10000
creverse_front_p_e2_rc reverse_front_p_e2_rec 0 5e-09
rreverse_front_p_e2_rr reverse_front_p_e2_rec 0 8.2e+06
nreverse_front_p_e2_sh1 reverse_front_p_e2_vm reverse_front_p_e2_rec reverse_front_p_e2_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e2_sh2 reverse_front_p_e2_vms reverse_front_p_e2_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e2_porh reverse_front_p_e2_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e2_porm reverse_front_p_e2_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e2_ip reverse_front_p_e2_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e2_in reverse_front_p_e2_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b2_sw reverse_front_p_b2_t reverse_front_p_e2_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b2_rc reverse_front_p_b2_t reverse_front_p_b2 10000
creverse_front_p_b2_c reverse_front_p_b2 0 5e-09
rreverse_front_p_b2_rl reverse_front_p_b2 0 2.2e+07
nreverse_front_p_b2_sh1p reverse_front_p_b2_n reverse_front_p_b2 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b2_sh1n reverse_front_p_b2_n reverse_front_p_b2 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b2_sh2p reverse_front_p_b2_q reverse_front_p_b2_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b2_sh2n reverse_front_p_b2_q reverse_front_p_b2_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e3_cm reverse_front_p_e3_vm 0 5e-09
rreverse_front_p_e3_rm reverse_front_p_e3_vm reverse_vrest 1e+06
nreverse_front_p_e3_bias0 reverse_front_p_e3_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e3_bias1 reverse_front_p_e3_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e3_bias2 reverse_front_p_e3_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e3_kb reverse_vdd reverse_front_p_e3_knb 1e+06
nreverse_front_p_e3_kmb reverse_front_p_e3_knb reverse_front_p_e3_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e3_kmt reverse_front_p_e3_ktail reverse_front_p_e3_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e3_km1 reverse_front_p_e3_kd1 reverse_front_p_e3_vm reverse_front_p_e3_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e3_km2 reverse_front_p_e3_ko1 reverse_front_p_e3_h reverse_front_p_e3_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e3_km3 reverse_front_p_e3_kd1 reverse_front_p_e3_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e3_km4 reverse_front_p_e3_ko1 reverse_front_p_e3_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e3_kporclamp reverse_front_p_e3_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e3_ki1p reverse_front_p_e3_qb reverse_front_p_e3_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e3_ki1n reverse_front_p_e3_qb reverse_front_p_e3_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e3_ki2p reverse_front_p_e3_q reverse_front_p_e3_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e3_ki2n reverse_front_p_e3_q reverse_front_p_e3_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e3_hra reverse_front_p_e3_h reverse_vthe 1e+06
rreverse_front_p_e3_hrf reverse_front_p_e3_h reverse_front_p_e3_qb 1.9e+07
creverse_front_p_e3_hc reverse_front_p_e3_h 0 1.05e-10
nreverse_front_p_e3_dis reverse_front_p_e3_vm reverse_front_p_e3_q reverse_front_p_e3_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e3_rdis reverse_front_p_e3_vmd reverse_vrest 220000
nreverse_front_p_e3_rp reverse_front_p_e3_rt reverse_front_p_e3_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e3_rrc reverse_front_p_e3_rt reverse_front_p_e3_rec 10000
creverse_front_p_e3_rc reverse_front_p_e3_rec 0 5e-09
rreverse_front_p_e3_rr reverse_front_p_e3_rec 0 8.2e+06
nreverse_front_p_e3_sh1 reverse_front_p_e3_vm reverse_front_p_e3_rec reverse_front_p_e3_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e3_sh2 reverse_front_p_e3_vms reverse_front_p_e3_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e3_porh reverse_front_p_e3_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e3_porm reverse_front_p_e3_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e3_ip reverse_front_p_e3_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e3_in reverse_front_p_e3_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b3_sw reverse_front_p_b3_t reverse_front_p_e3_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b3_rc reverse_front_p_b3_t reverse_front_p_b3 10000
creverse_front_p_b3_c reverse_front_p_b3 0 5e-09
rreverse_front_p_b3_rl reverse_front_p_b3 0 2.2e+07
nreverse_front_p_b3_sh1p reverse_front_p_b3_n reverse_front_p_b3 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b3_sh1n reverse_front_p_b3_n reverse_front_p_b3 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b3_sh2p reverse_front_p_b3_q reverse_front_p_b3_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b3_sh2n reverse_front_p_b3_q reverse_front_p_b3_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e4_cm reverse_front_p_e4_vm 0 5e-09
rreverse_front_p_e4_rm reverse_front_p_e4_vm reverse_vrest 1e+06
nreverse_front_p_e4_bias0 reverse_front_p_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e4_bias1 reverse_front_p_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e4_bias2 reverse_front_p_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e4_bias3 reverse_front_p_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e4_kb reverse_vdd reverse_front_p_e4_knb 1e+06
nreverse_front_p_e4_kmb reverse_front_p_e4_knb reverse_front_p_e4_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e4_kmt reverse_front_p_e4_ktail reverse_front_p_e4_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e4_km1 reverse_front_p_e4_kd1 reverse_front_p_e4_vm reverse_front_p_e4_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e4_km2 reverse_front_p_e4_ko1 reverse_front_p_e4_h reverse_front_p_e4_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e4_km3 reverse_front_p_e4_kd1 reverse_front_p_e4_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e4_km4 reverse_front_p_e4_ko1 reverse_front_p_e4_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e4_kporclamp reverse_front_p_e4_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e4_ki1p reverse_front_p_e4_qb reverse_front_p_e4_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e4_ki1n reverse_front_p_e4_qb reverse_front_p_e4_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e4_ki2p reverse_front_p_e4_q reverse_front_p_e4_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e4_ki2n reverse_front_p_e4_q reverse_front_p_e4_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e4_hra reverse_front_p_e4_h reverse_vthe 1e+06
rreverse_front_p_e4_hrf reverse_front_p_e4_h reverse_front_p_e4_qb 1.9e+07
creverse_front_p_e4_hc reverse_front_p_e4_h 0 1.05e-10
nreverse_front_p_e4_dis reverse_front_p_e4_vm reverse_front_p_e4_q reverse_front_p_e4_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e4_rdis reverse_front_p_e4_vmd reverse_vrest 220000
nreverse_front_p_e4_rp reverse_front_p_e4_rt reverse_front_p_e4_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e4_rrc reverse_front_p_e4_rt reverse_front_p_e4_rec 10000
creverse_front_p_e4_rc reverse_front_p_e4_rec 0 5e-09
rreverse_front_p_e4_rr reverse_front_p_e4_rec 0 8.2e+06
nreverse_front_p_e4_sh1 reverse_front_p_e4_vm reverse_front_p_e4_rec reverse_front_p_e4_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e4_sh2 reverse_front_p_e4_vms reverse_front_p_e4_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e4_porh reverse_front_p_e4_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e4_porm reverse_front_p_e4_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e4_ip reverse_front_p_e4_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e4_in reverse_front_p_e4_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b4_sw reverse_front_p_b4_t reverse_front_p_e4_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b4_rc reverse_front_p_b4_t reverse_front_p_b4 10000
creverse_front_p_b4_c reverse_front_p_b4 0 5e-09
rreverse_front_p_b4_rl reverse_front_p_b4 0 2.2e+07
nreverse_front_p_b4_sh1p reverse_front_p_b4_n reverse_front_p_b4 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b4_sh1n reverse_front_p_b4_n reverse_front_p_b4 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b4_sh2p reverse_front_p_b4_q reverse_front_p_b4_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b4_sh2n reverse_front_p_b4_q reverse_front_p_b4_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e5_cm reverse_front_p_e5_vm 0 5e-09
rreverse_front_p_e5_rm reverse_front_p_e5_vm reverse_vrest 1e+06
nreverse_front_p_e5_bias0 reverse_front_p_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_bias1 reverse_front_p_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_bias2 reverse_front_p_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_bias3 reverse_front_p_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_bias4 reverse_front_p_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e5_kb reverse_vdd reverse_front_p_e5_knb 1e+06
nreverse_front_p_e5_kmb reverse_front_p_e5_knb reverse_front_p_e5_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_kmt reverse_front_p_e5_ktail reverse_front_p_e5_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_km1 reverse_front_p_e5_kd1 reverse_front_p_e5_vm reverse_front_p_e5_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_km2 reverse_front_p_e5_ko1 reverse_front_p_e5_h reverse_front_p_e5_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e5_km3 reverse_front_p_e5_kd1 reverse_front_p_e5_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e5_km4 reverse_front_p_e5_ko1 reverse_front_p_e5_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e5_kporclamp reverse_front_p_e5_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e5_ki1p reverse_front_p_e5_qb reverse_front_p_e5_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e5_ki1n reverse_front_p_e5_qb reverse_front_p_e5_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e5_ki2p reverse_front_p_e5_q reverse_front_p_e5_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e5_ki2n reverse_front_p_e5_q reverse_front_p_e5_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e5_hra reverse_front_p_e5_h reverse_vthe 1e+06
rreverse_front_p_e5_hrf reverse_front_p_e5_h reverse_front_p_e5_qb 1.9e+07
creverse_front_p_e5_hc reverse_front_p_e5_h 0 1.05e-10
nreverse_front_p_e5_dis reverse_front_p_e5_vm reverse_front_p_e5_q reverse_front_p_e5_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e5_rdis reverse_front_p_e5_vmd reverse_vrest 220000
nreverse_front_p_e5_rp reverse_front_p_e5_rt reverse_front_p_e5_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e5_rrc reverse_front_p_e5_rt reverse_front_p_e5_rec 10000
creverse_front_p_e5_rc reverse_front_p_e5_rec 0 5e-09
rreverse_front_p_e5_rr reverse_front_p_e5_rec 0 8.2e+06
nreverse_front_p_e5_sh1 reverse_front_p_e5_vm reverse_front_p_e5_rec reverse_front_p_e5_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e5_sh2 reverse_front_p_e5_vms reverse_front_p_e5_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e5_porh reverse_front_p_e5_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e5_porm reverse_front_p_e5_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e5_ip reverse_front_p_e5_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e5_in reverse_front_p_e5_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b5_sw reverse_front_p_b5_t reverse_front_p_e5_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b5_rc reverse_front_p_b5_t reverse_front_p_b5 10000
creverse_front_p_b5_c reverse_front_p_b5 0 5e-09
rreverse_front_p_b5_rl reverse_front_p_b5 0 2.2e+07
nreverse_front_p_b5_sh1p reverse_front_p_b5_n reverse_front_p_b5 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b5_sh1n reverse_front_p_b5_n reverse_front_p_b5 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b5_sh2p reverse_front_p_b5_q reverse_front_p_b5_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b5_sh2n reverse_front_p_b5_q reverse_front_p_b5_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e6_cm reverse_front_p_e6_vm 0 5e-09
rreverse_front_p_e6_rm reverse_front_p_e6_vm reverse_vrest 1e+06
nreverse_front_p_e6_bias0 reverse_front_p_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_bias1 reverse_front_p_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_bias2 reverse_front_p_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_bias3 reverse_front_p_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_bias4 reverse_front_p_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_bias5 reverse_front_p_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e6_kb reverse_vdd reverse_front_p_e6_knb 1e+06
nreverse_front_p_e6_kmb reverse_front_p_e6_knb reverse_front_p_e6_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_kmt reverse_front_p_e6_ktail reverse_front_p_e6_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_km1 reverse_front_p_e6_kd1 reverse_front_p_e6_vm reverse_front_p_e6_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_km2 reverse_front_p_e6_ko1 reverse_front_p_e6_h reverse_front_p_e6_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e6_km3 reverse_front_p_e6_kd1 reverse_front_p_e6_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e6_km4 reverse_front_p_e6_ko1 reverse_front_p_e6_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e6_kporclamp reverse_front_p_e6_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e6_ki1p reverse_front_p_e6_qb reverse_front_p_e6_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e6_ki1n reverse_front_p_e6_qb reverse_front_p_e6_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e6_ki2p reverse_front_p_e6_q reverse_front_p_e6_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e6_ki2n reverse_front_p_e6_q reverse_front_p_e6_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e6_hra reverse_front_p_e6_h reverse_vthe 1e+06
rreverse_front_p_e6_hrf reverse_front_p_e6_h reverse_front_p_e6_qb 1.9e+07
creverse_front_p_e6_hc reverse_front_p_e6_h 0 1.05e-10
nreverse_front_p_e6_dis reverse_front_p_e6_vm reverse_front_p_e6_q reverse_front_p_e6_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e6_rdis reverse_front_p_e6_vmd reverse_vrest 220000
nreverse_front_p_e6_rp reverse_front_p_e6_rt reverse_front_p_e6_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e6_rrc reverse_front_p_e6_rt reverse_front_p_e6_rec 10000
creverse_front_p_e6_rc reverse_front_p_e6_rec 0 5e-09
rreverse_front_p_e6_rr reverse_front_p_e6_rec 0 8.2e+06
nreverse_front_p_e6_sh1 reverse_front_p_e6_vm reverse_front_p_e6_rec reverse_front_p_e6_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e6_sh2 reverse_front_p_e6_vms reverse_front_p_e6_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e6_porh reverse_front_p_e6_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e6_porm reverse_front_p_e6_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e6_ip reverse_front_p_e6_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e6_in reverse_front_p_e6_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b6_sw reverse_front_p_b6_t reverse_front_p_e6_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b6_rc reverse_front_p_b6_t reverse_front_p_b6 10000
creverse_front_p_b6_c reverse_front_p_b6 0 5e-09
rreverse_front_p_b6_rl reverse_front_p_b6 0 2.2e+07
nreverse_front_p_b6_sh1p reverse_front_p_b6_n reverse_front_p_b6 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b6_sh1n reverse_front_p_b6_n reverse_front_p_b6 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b6_sh2p reverse_front_p_b6_q reverse_front_p_b6_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b6_sh2n reverse_front_p_b6_q reverse_front_p_b6_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e7_cm reverse_front_p_e7_vm 0 5e-09
rreverse_front_p_e7_rm reverse_front_p_e7_vm reverse_vrest 1e+06
nreverse_front_p_e7_bias0 reverse_front_p_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_bias1 reverse_front_p_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_bias2 reverse_front_p_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_bias3 reverse_front_p_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_bias4 reverse_front_p_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_bias5 reverse_front_p_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_bias6 reverse_front_p_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e7_kb reverse_vdd reverse_front_p_e7_knb 1e+06
nreverse_front_p_e7_kmb reverse_front_p_e7_knb reverse_front_p_e7_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_kmt reverse_front_p_e7_ktail reverse_front_p_e7_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_km1 reverse_front_p_e7_kd1 reverse_front_p_e7_vm reverse_front_p_e7_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_km2 reverse_front_p_e7_ko1 reverse_front_p_e7_h reverse_front_p_e7_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e7_km3 reverse_front_p_e7_kd1 reverse_front_p_e7_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e7_km4 reverse_front_p_e7_ko1 reverse_front_p_e7_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e7_kporclamp reverse_front_p_e7_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e7_ki1p reverse_front_p_e7_qb reverse_front_p_e7_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e7_ki1n reverse_front_p_e7_qb reverse_front_p_e7_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e7_ki2p reverse_front_p_e7_q reverse_front_p_e7_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e7_ki2n reverse_front_p_e7_q reverse_front_p_e7_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e7_hra reverse_front_p_e7_h reverse_vthe 1e+06
rreverse_front_p_e7_hrf reverse_front_p_e7_h reverse_front_p_e7_qb 1.9e+07
creverse_front_p_e7_hc reverse_front_p_e7_h 0 1.05e-10
nreverse_front_p_e7_dis reverse_front_p_e7_vm reverse_front_p_e7_q reverse_front_p_e7_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e7_rdis reverse_front_p_e7_vmd reverse_vrest 220000
nreverse_front_p_e7_rp reverse_front_p_e7_rt reverse_front_p_e7_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e7_rrc reverse_front_p_e7_rt reverse_front_p_e7_rec 10000
creverse_front_p_e7_rc reverse_front_p_e7_rec 0 5e-09
rreverse_front_p_e7_rr reverse_front_p_e7_rec 0 8.2e+06
nreverse_front_p_e7_sh1 reverse_front_p_e7_vm reverse_front_p_e7_rec reverse_front_p_e7_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e7_sh2 reverse_front_p_e7_vms reverse_front_p_e7_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e7_porh reverse_front_p_e7_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e7_porm reverse_front_p_e7_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e7_ip reverse_front_p_e7_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e7_in reverse_front_p_e7_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b7_sw reverse_front_p_b7_t reverse_front_p_e7_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b7_rc reverse_front_p_b7_t reverse_front_p_b7 10000
creverse_front_p_b7_c reverse_front_p_b7 0 5e-09
rreverse_front_p_b7_rl reverse_front_p_b7 0 2.2e+07
nreverse_front_p_b7_sh1p reverse_front_p_b7_n reverse_front_p_b7 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b7_sh1n reverse_front_p_b7_n reverse_front_p_b7 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b7_sh2p reverse_front_p_b7_q reverse_front_p_b7_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b7_sh2n reverse_front_p_b7_q reverse_front_p_b7_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e8_cm reverse_front_p_e8_vm 0 5e-09
rreverse_front_p_e8_rm reverse_front_p_e8_vm reverse_vrest 1e+06
nreverse_front_p_e8_bias0 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_bias1 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_bias2 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_bias3 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_bias4 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_bias5 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_bias6 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_bias7 reverse_front_p_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e8_kb reverse_vdd reverse_front_p_e8_knb 1e+06
nreverse_front_p_e8_kmb reverse_front_p_e8_knb reverse_front_p_e8_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_kmt reverse_front_p_e8_ktail reverse_front_p_e8_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_km1 reverse_front_p_e8_kd1 reverse_front_p_e8_vm reverse_front_p_e8_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_km2 reverse_front_p_e8_ko1 reverse_front_p_e8_h reverse_front_p_e8_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e8_km3 reverse_front_p_e8_kd1 reverse_front_p_e8_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e8_km4 reverse_front_p_e8_ko1 reverse_front_p_e8_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e8_kporclamp reverse_front_p_e8_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e8_ki1p reverse_front_p_e8_qb reverse_front_p_e8_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e8_ki1n reverse_front_p_e8_qb reverse_front_p_e8_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e8_ki2p reverse_front_p_e8_q reverse_front_p_e8_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e8_ki2n reverse_front_p_e8_q reverse_front_p_e8_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e8_hra reverse_front_p_e8_h reverse_vthe 1e+06
rreverse_front_p_e8_hrf reverse_front_p_e8_h reverse_front_p_e8_qb 1.9e+07
creverse_front_p_e8_hc reverse_front_p_e8_h 0 1.05e-10
nreverse_front_p_e8_dis reverse_front_p_e8_vm reverse_front_p_e8_q reverse_front_p_e8_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e8_rdis reverse_front_p_e8_vmd reverse_vrest 220000
nreverse_front_p_e8_rp reverse_front_p_e8_rt reverse_front_p_e8_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e8_rrc reverse_front_p_e8_rt reverse_front_p_e8_rec 10000
creverse_front_p_e8_rc reverse_front_p_e8_rec 0 5e-09
rreverse_front_p_e8_rr reverse_front_p_e8_rec 0 8.2e+06
nreverse_front_p_e8_sh1 reverse_front_p_e8_vm reverse_front_p_e8_rec reverse_front_p_e8_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e8_sh2 reverse_front_p_e8_vms reverse_front_p_e8_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e8_porh reverse_front_p_e8_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e8_porm reverse_front_p_e8_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e8_ip reverse_front_p_e8_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e8_in reverse_front_p_e8_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b8_sw reverse_front_p_b8_t reverse_front_p_e8_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b8_rc reverse_front_p_b8_t reverse_front_p_b8 10000
creverse_front_p_b8_c reverse_front_p_b8 0 5e-09
rreverse_front_p_b8_rl reverse_front_p_b8 0 2.2e+07
nreverse_front_p_b8_sh1p reverse_front_p_b8_n reverse_front_p_b8 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b8_sh1n reverse_front_p_b8_n reverse_front_p_b8 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b8_sh2p reverse_front_p_b8_q reverse_front_p_b8_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b8_sh2n reverse_front_p_b8_q reverse_front_p_b8_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e9_cm reverse_front_p_e9_vm 0 5e-09
rreverse_front_p_e9_rm reverse_front_p_e9_vm reverse_vrest 1e+06
nreverse_front_p_e9_bias0 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias1 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias2 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias3 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias4 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias5 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias6 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias7 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_bias8 reverse_front_p_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e9_kb reverse_vdd reverse_front_p_e9_knb 1e+06
nreverse_front_p_e9_kmb reverse_front_p_e9_knb reverse_front_p_e9_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_kmt reverse_front_p_e9_ktail reverse_front_p_e9_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_km1 reverse_front_p_e9_kd1 reverse_front_p_e9_vm reverse_front_p_e9_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_km2 reverse_front_p_e9_ko1 reverse_front_p_e9_h reverse_front_p_e9_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e9_km3 reverse_front_p_e9_kd1 reverse_front_p_e9_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e9_km4 reverse_front_p_e9_ko1 reverse_front_p_e9_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e9_kporclamp reverse_front_p_e9_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e9_ki1p reverse_front_p_e9_qb reverse_front_p_e9_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e9_ki1n reverse_front_p_e9_qb reverse_front_p_e9_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e9_ki2p reverse_front_p_e9_q reverse_front_p_e9_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e9_ki2n reverse_front_p_e9_q reverse_front_p_e9_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e9_hra reverse_front_p_e9_h reverse_vthe 1e+06
rreverse_front_p_e9_hrf reverse_front_p_e9_h reverse_front_p_e9_qb 1.9e+07
creverse_front_p_e9_hc reverse_front_p_e9_h 0 1.05e-10
nreverse_front_p_e9_dis reverse_front_p_e9_vm reverse_front_p_e9_q reverse_front_p_e9_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e9_rdis reverse_front_p_e9_vmd reverse_vrest 220000
nreverse_front_p_e9_rp reverse_front_p_e9_rt reverse_front_p_e9_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e9_rrc reverse_front_p_e9_rt reverse_front_p_e9_rec 10000
creverse_front_p_e9_rc reverse_front_p_e9_rec 0 5e-09
rreverse_front_p_e9_rr reverse_front_p_e9_rec 0 8.2e+06
nreverse_front_p_e9_sh1 reverse_front_p_e9_vm reverse_front_p_e9_rec reverse_front_p_e9_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e9_sh2 reverse_front_p_e9_vms reverse_front_p_e9_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e9_porh reverse_front_p_e9_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e9_porm reverse_front_p_e9_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e9_ip reverse_front_p_e9_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e9_in reverse_front_p_e9_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b9_sw reverse_front_p_b9_t reverse_front_p_e9_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b9_rc reverse_front_p_b9_t reverse_front_p_b9 10000
creverse_front_p_b9_c reverse_front_p_b9 0 5e-09
rreverse_front_p_b9_rl reverse_front_p_b9 0 2.2e+07
nreverse_front_p_b9_sh1p reverse_front_p_b9_n reverse_front_p_b9 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b9_sh1n reverse_front_p_b9_n reverse_front_p_b9 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b9_sh2p reverse_front_p_b9_q reverse_front_p_b9_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b9_sh2n reverse_front_p_b9_q reverse_front_p_b9_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_e10_cm reverse_front_p_e10_vm 0 5e-09
rreverse_front_p_e10_rm reverse_front_p_e10_vm reverse_vrest 1e+06
nreverse_front_p_e10_bias0 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias1 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias2 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias3 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias4 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias5 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias6 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias7 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias8 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_bias9 reverse_front_p_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_p_e10_kb reverse_vdd reverse_front_p_e10_knb 1e+06
nreverse_front_p_e10_kmb reverse_front_p_e10_knb reverse_front_p_e10_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_kmt reverse_front_p_e10_ktail reverse_front_p_e10_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_km1 reverse_front_p_e10_kd1 reverse_front_p_e10_vm reverse_front_p_e10_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_km2 reverse_front_p_e10_ko1 reverse_front_p_e10_h reverse_front_p_e10_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_e10_km3 reverse_front_p_e10_kd1 reverse_front_p_e10_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e10_km4 reverse_front_p_e10_ko1 reverse_front_p_e10_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e10_kporclamp reverse_front_p_e10_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_e10_ki1p reverse_front_p_e10_qb reverse_front_p_e10_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e10_ki1n reverse_front_p_e10_qb reverse_front_p_e10_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_e10_ki2p reverse_front_p_e10_q reverse_front_p_e10_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_e10_ki2n reverse_front_p_e10_q reverse_front_p_e10_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_e10_hra reverse_front_p_e10_h reverse_vthe 1e+06
rreverse_front_p_e10_hrf reverse_front_p_e10_h reverse_front_p_e10_qb 1.9e+07
creverse_front_p_e10_hc reverse_front_p_e10_h 0 1.05e-10
nreverse_front_p_e10_dis reverse_front_p_e10_vm reverse_front_p_e10_q reverse_front_p_e10_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_e10_rdis reverse_front_p_e10_vmd reverse_vrest 220000
nreverse_front_p_e10_rp reverse_front_p_e10_rt reverse_front_p_e10_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_e10_rrc reverse_front_p_e10_rt reverse_front_p_e10_rec 10000
creverse_front_p_e10_rc reverse_front_p_e10_rec 0 5e-09
rreverse_front_p_e10_rr reverse_front_p_e10_rec 0 8.2e+06
nreverse_front_p_e10_sh1 reverse_front_p_e10_vm reverse_front_p_e10_rec reverse_front_p_e10_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_e10_sh2 reverse_front_p_e10_vms reverse_front_p_e10_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e10_porh reverse_front_p_e10_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_e10_porm reverse_front_p_e10_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_e10_ip reverse_front_p_e10_vm reverse_front_x_ya reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_e10_in reverse_front_p_e10_vm reverse_front_x_zb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_b10_sw reverse_front_p_b10_t reverse_front_p_e10_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_b10_rc reverse_front_p_b10_t reverse_front_p_b10 10000
creverse_front_p_b10_c reverse_front_p_b10 0 5e-09
rreverse_front_p_b10_rl reverse_front_p_b10 0 2.2e+07
nreverse_front_p_b10_sh1p reverse_front_p_b10_n reverse_front_p_b10 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b10_sh1n reverse_front_p_b10_n reverse_front_p_b10 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_b10_sh2p reverse_front_p_b10_q reverse_front_p_b10_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_b10_sh2n reverse_front_p_b10_q reverse_front_p_b10_n 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a0_npa reverse_front_p_and_a0_nb reverse_front_p_b1_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a0_npb reverse_front_p_and_a0_nb reverse_front_p_b2_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a0_nrpd reverse_front_p_and_a0_nb 0 1e+06
nreverse_front_p_and_a0_ip reverse_front_p_and_g0 reverse_front_p_and_a0_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a0_in reverse_front_p_and_g0 reverse_front_p_and_a0_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a1_npa reverse_front_p_and_a1_nb reverse_front_p_b3_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a1_npb reverse_front_p_and_a1_nb reverse_front_p_b4_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a1_nrpd reverse_front_p_and_a1_nb 0 1e+06
nreverse_front_p_and_a1_ip reverse_front_p_and_g1 reverse_front_p_and_a1_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a1_in reverse_front_p_and_g1 reverse_front_p_and_a1_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a2_npa reverse_front_p_and_a2_nb reverse_front_p_b5_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a2_npb reverse_front_p_and_a2_nb reverse_front_p_b6_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a2_nrpd reverse_front_p_and_a2_nb 0 1e+06
nreverse_front_p_and_a2_ip reverse_front_p_and_g2 reverse_front_p_and_a2_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a2_in reverse_front_p_and_g2 reverse_front_p_and_a2_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a3_npa reverse_front_p_and_a3_nb reverse_front_p_b7_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a3_npb reverse_front_p_and_a3_nb reverse_front_p_b8_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a3_nrpd reverse_front_p_and_a3_nb 0 1e+06
nreverse_front_p_and_a3_ip reverse_front_p_and_g3 reverse_front_p_and_a3_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a3_in reverse_front_p_and_g3 reverse_front_p_and_a3_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a4_npa reverse_front_p_and_a4_nb reverse_front_p_b9_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a4_npb reverse_front_p_and_a4_nb reverse_front_p_b10_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a4_nrpd reverse_front_p_and_a4_nb 0 1e+06
nreverse_front_p_and_a4_ip reverse_front_p_and_g4 reverse_front_p_and_a4_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a4_in reverse_front_p_and_g4 reverse_front_p_and_a4_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a5_npa reverse_front_p_and_a5_nb reverse_front_p_and_g0 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a5_npb reverse_front_p_and_a5_nb reverse_front_p_and_g1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a5_nrpd reverse_front_p_and_a5_nb 0 1e+06
nreverse_front_p_and_a5_ip reverse_front_p_and_g5 reverse_front_p_and_a5_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a5_in reverse_front_p_and_g5 reverse_front_p_and_a5_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a6_npa reverse_front_p_and_a6_nb reverse_front_p_and_g2 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a6_npb reverse_front_p_and_a6_nb reverse_front_p_and_g3 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a6_nrpd reverse_front_p_and_a6_nb 0 1e+06
nreverse_front_p_and_a6_ip reverse_front_p_and_g6 reverse_front_p_and_a6_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a6_in reverse_front_p_and_g6 reverse_front_p_and_a6_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a7_npa reverse_front_p_and_a7_nb reverse_front_p_and_g5 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a7_npb reverse_front_p_and_a7_nb reverse_front_p_and_g6 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a7_nrpd reverse_front_p_and_a7_nb 0 1e+06
nreverse_front_p_and_a7_ip reverse_front_p_and_g7 reverse_front_p_and_a7_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a7_in reverse_front_p_and_g7 reverse_front_p_and_a7_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_and_a8_npa reverse_front_p_and_a8_nb reverse_front_p_and_g7 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a8_npb reverse_front_p_and_a8_nb reverse_front_p_and_g4 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_and_a8_nrpd reverse_front_p_and_a8_nb 0 1e+06
nreverse_front_p_and_a8_ip reverse_front_p_and_g8 reverse_front_p_and_a8_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_and_a8_in reverse_front_p_and_g8 reverse_front_p_and_a8_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_gip reverse_front_p_gb reverse_front_p_and_g8 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_gin reverse_front_p_gb reverse_front_p_and_g8 0 0 nch W=1.2e-06 L=5e-07
creverse_front_p_col_cm reverse_front_p_col_vm 0 5e-09
rreverse_front_p_col_rm reverse_front_p_col_vm reverse_vrest 1e+06
rreverse_front_p_col_kb reverse_vdd reverse_front_p_col_knb 1e+06
nreverse_front_p_col_kmb reverse_front_p_col_knb reverse_front_p_col_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_col_kmt reverse_front_p_col_ktail reverse_front_p_col_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_col_km1 reverse_front_p_col_kd1 reverse_front_p_col_vm reverse_front_p_col_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_col_km2 reverse_front_p_col_ko1 reverse_front_p_col_h reverse_front_p_col_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_p_col_km3 reverse_front_p_col_kd1 reverse_front_p_col_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_col_km4 reverse_front_p_col_ko1 reverse_front_p_col_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_col_kporclamp reverse_front_p_col_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_p_col_ki1p reverse_front_p_col_qb reverse_front_p_col_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_col_ki1n reverse_front_p_col_qb reverse_front_p_col_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_col_ki2p reverse_front_p_col_q reverse_front_p_col_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_col_ki2n reverse_front_p_col_q reverse_front_p_col_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_col_hra reverse_front_p_col_h reverse_vthe 1e+06
rreverse_front_p_col_hrf reverse_front_p_col_h reverse_front_p_col_qb 1.9e+07
creverse_front_p_col_hc reverse_front_p_col_h 0 1.05e-10
nreverse_front_p_col_dis reverse_front_p_col_vm reverse_front_p_col_q reverse_front_p_col_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_p_col_rdis reverse_front_p_col_vmd reverse_vrest 220000
nreverse_front_p_col_rp reverse_front_p_col_rt reverse_front_p_col_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_col_rrc reverse_front_p_col_rt reverse_front_p_col_rec 10000
creverse_front_p_col_rc reverse_front_p_col_rec 0 5e-09
rreverse_front_p_col_rr reverse_front_p_col_rec 0 8.2e+06
nreverse_front_p_col_sh1 reverse_front_p_col_vm reverse_front_p_col_rec reverse_front_p_col_vms 0 nch W=2e-06 L=1e-06
nreverse_front_p_col_sh2 reverse_front_p_col_vms reverse_front_p_col_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_col_porh reverse_front_p_col_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_p_col_porm reverse_front_p_col_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_p_cin_refn reverse_front_p_cin_local_p reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_p_cin_refp reverse_front_p_cin_local_p reverse_front_p_cin_local_p reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_cin_eni_p reverse_front_p_cin_ena reverse_front_p_gb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_cin_eni_n reverse_front_p_cin_ena reverse_front_p_gb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_cin_cp reverse_front_p_col_vm reverse_front_p_cin_cg reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_p_cin_bias reverse_front_p_cin_local_p reverse_front_p_gb reverse_front_p_cin_cg reverse_vsrc pch W=1.2e-06 L=1e-06
nreverse_front_p_cin_off reverse_front_p_cin_cg reverse_front_p_cin_ena reverse_vdd reverse_vsrc pch W=2.4e-06 L=1e-06
nreverse_front_p_op_tsw reverse_front_p_op_tt reverse_front_p_col_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_p_op_trc reverse_front_p_op_tt reverse_front_p_op_at 10000
creverse_front_p_op_tc reverse_front_p_op_at 0 5e-09
rreverse_front_p_op_trl reverse_front_p_op_at 0 2.2e+07
nreverse_front_p_op_sh1p reverse_front_p_op_an reverse_front_p_op_at reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_op_sh1n reverse_front_p_op_an reverse_front_p_op_at 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_op_sh2p reverse_front_p_op_aq reverse_front_p_op_an reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_op_sh2n reverse_front_p_op_aq reverse_front_p_op_an 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_op_abp reverse_front_p_op_aqb reverse_front_p_op_aq reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_op_abn reverse_front_p_op_aqb reverse_front_p_op_aq 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_p_op_dr reverse_front_p_op_aq reverse_front_p_op_ad 1e+06
creverse_front_p_op_dc reverse_front_p_op_ad 0 1.65e-08
nreverse_front_p_op_d2p reverse_front_p_op_adn reverse_front_p_op_ad reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_op_d2n reverse_front_p_op_adn reverse_front_p_op_ad 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_p_op_gpa reverse_front_p_op_pb reverse_front_p_op_aq reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_op_gpb reverse_front_p_op_pb reverse_front_p_op_adn reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_p_op_grpd reverse_front_p_op_pb 0 1e+06
nreverse_front_p_op_op reverse_front_p_op_p reverse_front_p_op_pb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_p_op_on reverse_front_p_op_p reverse_front_p_op_pb 0 0 nch W=1.2e-06 L=5e-07
cpar_reverse_front_p_and_a0_nb reverse_front_p_and_a0_nb 0 5e-14
cpar_reverse_front_p_and_a1_nb reverse_front_p_and_a1_nb 0 5e-14
cpar_reverse_front_p_and_a2_nb reverse_front_p_and_a2_nb 0 5e-14
cpar_reverse_front_p_and_a3_nb reverse_front_p_and_a3_nb 0 5e-14
cpar_reverse_front_p_and_a4_nb reverse_front_p_and_a4_nb 0 5e-14
cpar_reverse_front_p_and_a5_nb reverse_front_p_and_a5_nb 0 5e-14
cpar_reverse_front_p_and_a6_nb reverse_front_p_and_a6_nb 0 5e-14
cpar_reverse_front_p_and_a7_nb reverse_front_p_and_a7_nb 0 5e-14
cpar_reverse_front_p_and_a8_nb reverse_front_p_and_a8_nb 0 5e-14
cpar_reverse_front_p_and_g0 reverse_front_p_and_g0 0 5e-14
cpar_reverse_front_p_and_g1 reverse_front_p_and_g1 0 5e-14
cpar_reverse_front_p_and_g2 reverse_front_p_and_g2 0 5e-14
cpar_reverse_front_p_and_g3 reverse_front_p_and_g3 0 5e-14
cpar_reverse_front_p_and_g4 reverse_front_p_and_g4 0 5e-14
cpar_reverse_front_p_and_g5 reverse_front_p_and_g5 0 5e-14
cpar_reverse_front_p_and_g6 reverse_front_p_and_g6 0 5e-14
cpar_reverse_front_p_and_g7 reverse_front_p_and_g7 0 5e-14
cpar_reverse_front_p_and_g8 reverse_front_p_and_g8 0 5e-14
cpar_reverse_front_p_b1 reverse_front_p_b1 0 5e-14
cpar_reverse_front_p_b10 reverse_front_p_b10 0 5e-14
cpar_reverse_front_p_b10_n reverse_front_p_b10_n 0 5e-14
cpar_reverse_front_p_b10_q reverse_front_p_b10_q 0 5e-14
cpar_reverse_front_p_b10_t reverse_front_p_b10_t 0 5e-14
cpar_reverse_front_p_b1_n reverse_front_p_b1_n 0 5e-14
cpar_reverse_front_p_b1_q reverse_front_p_b1_q 0 5e-14
cpar_reverse_front_p_b1_t reverse_front_p_b1_t 0 5e-14
cpar_reverse_front_p_b2 reverse_front_p_b2 0 5e-14
cpar_reverse_front_p_b2_n reverse_front_p_b2_n 0 5e-14
cpar_reverse_front_p_b2_q reverse_front_p_b2_q 0 5e-14
cpar_reverse_front_p_b2_t reverse_front_p_b2_t 0 5e-14
cpar_reverse_front_p_b3 reverse_front_p_b3 0 5e-14
cpar_reverse_front_p_b3_n reverse_front_p_b3_n 0 5e-14
cpar_reverse_front_p_b3_q reverse_front_p_b3_q 0 5e-14
cpar_reverse_front_p_b3_t reverse_front_p_b3_t 0 5e-14
cpar_reverse_front_p_b4 reverse_front_p_b4 0 5e-14
cpar_reverse_front_p_b4_n reverse_front_p_b4_n 0 5e-14
cpar_reverse_front_p_b4_q reverse_front_p_b4_q 0 5e-14
cpar_reverse_front_p_b4_t reverse_front_p_b4_t 0 5e-14
cpar_reverse_front_p_b5 reverse_front_p_b5 0 5e-14
cpar_reverse_front_p_b5_n reverse_front_p_b5_n 0 5e-14
cpar_reverse_front_p_b5_q reverse_front_p_b5_q 0 5e-14
cpar_reverse_front_p_b5_t reverse_front_p_b5_t 0 5e-14
cpar_reverse_front_p_b6 reverse_front_p_b6 0 5e-14
cpar_reverse_front_p_b6_n reverse_front_p_b6_n 0 5e-14
cpar_reverse_front_p_b6_q reverse_front_p_b6_q 0 5e-14
cpar_reverse_front_p_b6_t reverse_front_p_b6_t 0 5e-14
cpar_reverse_front_p_b7 reverse_front_p_b7 0 5e-14
cpar_reverse_front_p_b7_n reverse_front_p_b7_n 0 5e-14
cpar_reverse_front_p_b7_q reverse_front_p_b7_q 0 5e-14
cpar_reverse_front_p_b7_t reverse_front_p_b7_t 0 5e-14
cpar_reverse_front_p_b8 reverse_front_p_b8 0 5e-14
cpar_reverse_front_p_b8_n reverse_front_p_b8_n 0 5e-14
cpar_reverse_front_p_b8_q reverse_front_p_b8_q 0 5e-14
cpar_reverse_front_p_b8_t reverse_front_p_b8_t 0 5e-14
cpar_reverse_front_p_b9 reverse_front_p_b9 0 5e-14
cpar_reverse_front_p_b9_n reverse_front_p_b9_n 0 5e-14
cpar_reverse_front_p_b9_q reverse_front_p_b9_q 0 5e-14
cpar_reverse_front_p_b9_t reverse_front_p_b9_t 0 5e-14
cpar_reverse_front_p_cin_cg reverse_front_p_cin_cg 0 5e-14
cpar_reverse_front_p_cin_ena reverse_front_p_cin_ena 0 5e-14
cpar_reverse_front_p_cin_local_p reverse_front_p_cin_local_p 0 5e-14
cpar_reverse_front_p_col_h reverse_front_p_col_h 0 5e-14
cpar_reverse_front_p_col_kd1 reverse_front_p_col_kd1 0 5e-14
cpar_reverse_front_p_col_knb reverse_front_p_col_knb 0 5e-14
cpar_reverse_front_p_col_ko1 reverse_front_p_col_ko1 0 5e-14
cpar_reverse_front_p_col_ktail reverse_front_p_col_ktail 0 5e-14
cpar_reverse_front_p_col_q reverse_front_p_col_q 0 5e-14
cpar_reverse_front_p_col_qb reverse_front_p_col_qb 0 5e-14
cpar_reverse_front_p_col_rec reverse_front_p_col_rec 0 5e-14
cpar_reverse_front_p_col_rt reverse_front_p_col_rt 0 5e-14
cpar_reverse_front_p_col_vm reverse_front_p_col_vm 0 5e-14
cpar_reverse_front_p_col_vmd reverse_front_p_col_vmd 0 5e-14
cpar_reverse_front_p_col_vms reverse_front_p_col_vms 0 5e-14
cpar_reverse_front_p_e10_h reverse_front_p_e10_h 0 5e-14
cpar_reverse_front_p_e10_kd1 reverse_front_p_e10_kd1 0 5e-14
cpar_reverse_front_p_e10_knb reverse_front_p_e10_knb 0 5e-14
cpar_reverse_front_p_e10_ko1 reverse_front_p_e10_ko1 0 5e-14
cpar_reverse_front_p_e10_ktail reverse_front_p_e10_ktail 0 5e-14
cpar_reverse_front_p_e10_q reverse_front_p_e10_q 0 5e-14
cpar_reverse_front_p_e10_qb reverse_front_p_e10_qb 0 5e-14
cpar_reverse_front_p_e10_rec reverse_front_p_e10_rec 0 5e-14
cpar_reverse_front_p_e10_rt reverse_front_p_e10_rt 0 5e-14
cpar_reverse_front_p_e10_vm reverse_front_p_e10_vm 0 5e-14
cpar_reverse_front_p_e10_vmd reverse_front_p_e10_vmd 0 5e-14
cpar_reverse_front_p_e10_vms reverse_front_p_e10_vms 0 5e-14
cpar_reverse_front_p_e1_h reverse_front_p_e1_h 0 5e-14
cpar_reverse_front_p_e1_kd1 reverse_front_p_e1_kd1 0 5e-14
cpar_reverse_front_p_e1_knb reverse_front_p_e1_knb 0 5e-14
cpar_reverse_front_p_e1_ko1 reverse_front_p_e1_ko1 0 5e-14
cpar_reverse_front_p_e1_ktail reverse_front_p_e1_ktail 0 5e-14
cpar_reverse_front_p_e1_q reverse_front_p_e1_q 0 5e-14
cpar_reverse_front_p_e1_qb reverse_front_p_e1_qb 0 5e-14
cpar_reverse_front_p_e1_rec reverse_front_p_e1_rec 0 5e-14
cpar_reverse_front_p_e1_rt reverse_front_p_e1_rt 0 5e-14
cpar_reverse_front_p_e1_vm reverse_front_p_e1_vm 0 5e-14
cpar_reverse_front_p_e1_vmd reverse_front_p_e1_vmd 0 5e-14
cpar_reverse_front_p_e1_vms reverse_front_p_e1_vms 0 5e-14
cpar_reverse_front_p_e2_h reverse_front_p_e2_h 0 5e-14
cpar_reverse_front_p_e2_kd1 reverse_front_p_e2_kd1 0 5e-14
cpar_reverse_front_p_e2_knb reverse_front_p_e2_knb 0 5e-14
cpar_reverse_front_p_e2_ko1 reverse_front_p_e2_ko1 0 5e-14
cpar_reverse_front_p_e2_ktail reverse_front_p_e2_ktail 0 5e-14
cpar_reverse_front_p_e2_q reverse_front_p_e2_q 0 5e-14
cpar_reverse_front_p_e2_qb reverse_front_p_e2_qb 0 5e-14
cpar_reverse_front_p_e2_rec reverse_front_p_e2_rec 0 5e-14
cpar_reverse_front_p_e2_rt reverse_front_p_e2_rt 0 5e-14
cpar_reverse_front_p_e2_vm reverse_front_p_e2_vm 0 5e-14
cpar_reverse_front_p_e2_vmd reverse_front_p_e2_vmd 0 5e-14
cpar_reverse_front_p_e2_vms reverse_front_p_e2_vms 0 5e-14
cpar_reverse_front_p_e3_h reverse_front_p_e3_h 0 5e-14
cpar_reverse_front_p_e3_kd1 reverse_front_p_e3_kd1 0 5e-14
cpar_reverse_front_p_e3_knb reverse_front_p_e3_knb 0 5e-14
cpar_reverse_front_p_e3_ko1 reverse_front_p_e3_ko1 0 5e-14
cpar_reverse_front_p_e3_ktail reverse_front_p_e3_ktail 0 5e-14
cpar_reverse_front_p_e3_q reverse_front_p_e3_q 0 5e-14
cpar_reverse_front_p_e3_qb reverse_front_p_e3_qb 0 5e-14
cpar_reverse_front_p_e3_rec reverse_front_p_e3_rec 0 5e-14
cpar_reverse_front_p_e3_rt reverse_front_p_e3_rt 0 5e-14
cpar_reverse_front_p_e3_vm reverse_front_p_e3_vm 0 5e-14
cpar_reverse_front_p_e3_vmd reverse_front_p_e3_vmd 0 5e-14
cpar_reverse_front_p_e3_vms reverse_front_p_e3_vms 0 5e-14
cpar_reverse_front_p_e4_h reverse_front_p_e4_h 0 5e-14
cpar_reverse_front_p_e4_kd1 reverse_front_p_e4_kd1 0 5e-14
cpar_reverse_front_p_e4_knb reverse_front_p_e4_knb 0 5e-14
cpar_reverse_front_p_e4_ko1 reverse_front_p_e4_ko1 0 5e-14
cpar_reverse_front_p_e4_ktail reverse_front_p_e4_ktail 0 5e-14
cpar_reverse_front_p_e4_q reverse_front_p_e4_q 0 5e-14
cpar_reverse_front_p_e4_qb reverse_front_p_e4_qb 0 5e-14
cpar_reverse_front_p_e4_rec reverse_front_p_e4_rec 0 5e-14
cpar_reverse_front_p_e4_rt reverse_front_p_e4_rt 0 5e-14
cpar_reverse_front_p_e4_vm reverse_front_p_e4_vm 0 5e-14
cpar_reverse_front_p_e4_vmd reverse_front_p_e4_vmd 0 5e-14
cpar_reverse_front_p_e4_vms reverse_front_p_e4_vms 0 5e-14
cpar_reverse_front_p_e5_h reverse_front_p_e5_h 0 5e-14
cpar_reverse_front_p_e5_kd1 reverse_front_p_e5_kd1 0 5e-14
cpar_reverse_front_p_e5_knb reverse_front_p_e5_knb 0 5e-14
cpar_reverse_front_p_e5_ko1 reverse_front_p_e5_ko1 0 5e-14
cpar_reverse_front_p_e5_ktail reverse_front_p_e5_ktail 0 5e-14
cpar_reverse_front_p_e5_q reverse_front_p_e5_q 0 5e-14
cpar_reverse_front_p_e5_qb reverse_front_p_e5_qb 0 5e-14
cpar_reverse_front_p_e5_rec reverse_front_p_e5_rec 0 5e-14
cpar_reverse_front_p_e5_rt reverse_front_p_e5_rt 0 5e-14
cpar_reverse_front_p_e5_vm reverse_front_p_e5_vm 0 5e-14
cpar_reverse_front_p_e5_vmd reverse_front_p_e5_vmd 0 5e-14
cpar_reverse_front_p_e5_vms reverse_front_p_e5_vms 0 5e-14
cpar_reverse_front_p_e6_h reverse_front_p_e6_h 0 5e-14
cpar_reverse_front_p_e6_kd1 reverse_front_p_e6_kd1 0 5e-14
cpar_reverse_front_p_e6_knb reverse_front_p_e6_knb 0 5e-14
cpar_reverse_front_p_e6_ko1 reverse_front_p_e6_ko1 0 5e-14
cpar_reverse_front_p_e6_ktail reverse_front_p_e6_ktail 0 5e-14
cpar_reverse_front_p_e6_q reverse_front_p_e6_q 0 5e-14
cpar_reverse_front_p_e6_qb reverse_front_p_e6_qb 0 5e-14
cpar_reverse_front_p_e6_rec reverse_front_p_e6_rec 0 5e-14
cpar_reverse_front_p_e6_rt reverse_front_p_e6_rt 0 5e-14
cpar_reverse_front_p_e6_vm reverse_front_p_e6_vm 0 5e-14
cpar_reverse_front_p_e6_vmd reverse_front_p_e6_vmd 0 5e-14
cpar_reverse_front_p_e6_vms reverse_front_p_e6_vms 0 5e-14
cpar_reverse_front_p_e7_h reverse_front_p_e7_h 0 5e-14
cpar_reverse_front_p_e7_kd1 reverse_front_p_e7_kd1 0 5e-14
cpar_reverse_front_p_e7_knb reverse_front_p_e7_knb 0 5e-14
cpar_reverse_front_p_e7_ko1 reverse_front_p_e7_ko1 0 5e-14
cpar_reverse_front_p_e7_ktail reverse_front_p_e7_ktail 0 5e-14
cpar_reverse_front_p_e7_q reverse_front_p_e7_q 0 5e-14
cpar_reverse_front_p_e7_qb reverse_front_p_e7_qb 0 5e-14
cpar_reverse_front_p_e7_rec reverse_front_p_e7_rec 0 5e-14
cpar_reverse_front_p_e7_rt reverse_front_p_e7_rt 0 5e-14
cpar_reverse_front_p_e7_vm reverse_front_p_e7_vm 0 5e-14
cpar_reverse_front_p_e7_vmd reverse_front_p_e7_vmd 0 5e-14
cpar_reverse_front_p_e7_vms reverse_front_p_e7_vms 0 5e-14
cpar_reverse_front_p_e8_h reverse_front_p_e8_h 0 5e-14
cpar_reverse_front_p_e8_kd1 reverse_front_p_e8_kd1 0 5e-14
cpar_reverse_front_p_e8_knb reverse_front_p_e8_knb 0 5e-14
cpar_reverse_front_p_e8_ko1 reverse_front_p_e8_ko1 0 5e-14
cpar_reverse_front_p_e8_ktail reverse_front_p_e8_ktail 0 5e-14
cpar_reverse_front_p_e8_q reverse_front_p_e8_q 0 5e-14
cpar_reverse_front_p_e8_qb reverse_front_p_e8_qb 0 5e-14
cpar_reverse_front_p_e8_rec reverse_front_p_e8_rec 0 5e-14
cpar_reverse_front_p_e8_rt reverse_front_p_e8_rt 0 5e-14
cpar_reverse_front_p_e8_vm reverse_front_p_e8_vm 0 5e-14
cpar_reverse_front_p_e8_vmd reverse_front_p_e8_vmd 0 5e-14
cpar_reverse_front_p_e8_vms reverse_front_p_e8_vms 0 5e-14
cpar_reverse_front_p_e9_h reverse_front_p_e9_h 0 5e-14
cpar_reverse_front_p_e9_kd1 reverse_front_p_e9_kd1 0 5e-14
cpar_reverse_front_p_e9_knb reverse_front_p_e9_knb 0 5e-14
cpar_reverse_front_p_e9_ko1 reverse_front_p_e9_ko1 0 5e-14
cpar_reverse_front_p_e9_ktail reverse_front_p_e9_ktail 0 5e-14
cpar_reverse_front_p_e9_q reverse_front_p_e9_q 0 5e-14
cpar_reverse_front_p_e9_qb reverse_front_p_e9_qb 0 5e-14
cpar_reverse_front_p_e9_rec reverse_front_p_e9_rec 0 5e-14
cpar_reverse_front_p_e9_rt reverse_front_p_e9_rt 0 5e-14
cpar_reverse_front_p_e9_vm reverse_front_p_e9_vm 0 5e-14
cpar_reverse_front_p_e9_vmd reverse_front_p_e9_vmd 0 5e-14
cpar_reverse_front_p_e9_vms reverse_front_p_e9_vms 0 5e-14
cpar_reverse_front_p_gb reverse_front_p_gb 0 5e-14
cpar_reverse_front_p_op_ad reverse_front_p_op_ad 0 5e-14
cpar_reverse_front_p_op_adn reverse_front_p_op_adn 0 5e-14
cpar_reverse_front_p_op_an reverse_front_p_op_an 0 5e-14
cpar_reverse_front_p_op_aq reverse_front_p_op_aq 0 5e-14
cpar_reverse_front_p_op_aqb reverse_front_p_op_aqb 0 5e-14
cpar_reverse_front_p_op_at reverse_front_p_op_at 0 5e-14
cpar_reverse_front_p_op_p reverse_front_p_op_p 0 5e-14
cpar_reverse_front_p_op_pb reverse_front_p_op_pb 0 5e-14
cpar_reverse_front_p_op_tt reverse_front_p_op_tt 0 5e-14
cpar_reverse_front_x_anb reverse_front_x_anb 0 5e-14
cpar_reverse_front_x_atl reverse_front_x_atl 0 5e-14
cpar_reverse_front_x_da reverse_front_x_da 0 5e-14
cpar_reverse_front_x_db reverse_front_x_db 0 5e-14
cpar_reverse_front_x_m reverse_front_x_m 0 5e-14
cpar_reverse_front_x_s reverse_front_x_s 0 5e-14
cpar_reverse_front_x_tl reverse_front_x_tl 0 5e-14
cpar_reverse_front_x_ya reverse_front_x_ya 0 5e-14
cpar_reverse_front_x_yb reverse_front_x_yb 0 5e-14
cpar_reverse_front_x_za reverse_front_x_za 0 5e-14
cpar_reverse_front_x_zb reverse_front_x_zb 0 5e-14
breverse_sensor_zero reverse_sensor_zero 0 V={v(reverse_vsrc)*1.9/3}
creverse_front_n_e1_cm reverse_front_n_e1_vm 0 5e-09
rreverse_front_n_e1_rm reverse_front_n_e1_vm reverse_vrest 1e+06
nreverse_front_n_e1_bias0 reverse_front_n_e1_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e1_kb reverse_vdd reverse_front_n_e1_knb 1e+06
nreverse_front_n_e1_kmb reverse_front_n_e1_knb reverse_front_n_e1_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e1_kmt reverse_front_n_e1_ktail reverse_front_n_e1_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e1_km1 reverse_front_n_e1_kd1 reverse_front_n_e1_vm reverse_front_n_e1_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e1_km2 reverse_front_n_e1_ko1 reverse_front_n_e1_h reverse_front_n_e1_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e1_km3 reverse_front_n_e1_kd1 reverse_front_n_e1_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e1_km4 reverse_front_n_e1_ko1 reverse_front_n_e1_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e1_kporclamp reverse_front_n_e1_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e1_ki1p reverse_front_n_e1_qb reverse_front_n_e1_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e1_ki1n reverse_front_n_e1_qb reverse_front_n_e1_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e1_ki2p reverse_front_n_e1_q reverse_front_n_e1_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e1_ki2n reverse_front_n_e1_q reverse_front_n_e1_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e1_hra reverse_front_n_e1_h reverse_vthe 1e+06
rreverse_front_n_e1_hrf reverse_front_n_e1_h reverse_front_n_e1_qb 1.9e+07
creverse_front_n_e1_hc reverse_front_n_e1_h 0 1.05e-10
nreverse_front_n_e1_dis reverse_front_n_e1_vm reverse_front_n_e1_q reverse_front_n_e1_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e1_rdis reverse_front_n_e1_vmd reverse_vrest 220000
nreverse_front_n_e1_rp reverse_front_n_e1_rt reverse_front_n_e1_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e1_rrc reverse_front_n_e1_rt reverse_front_n_e1_rec 10000
creverse_front_n_e1_rc reverse_front_n_e1_rec 0 5e-09
rreverse_front_n_e1_rr reverse_front_n_e1_rec 0 8.2e+06
nreverse_front_n_e1_sh1 reverse_front_n_e1_vm reverse_front_n_e1_rec reverse_front_n_e1_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e1_sh2 reverse_front_n_e1_vms reverse_front_n_e1_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e1_porh reverse_front_n_e1_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e1_porm reverse_front_n_e1_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e1_ip reverse_front_n_e1_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e1_in reverse_front_n_e1_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b1_sw reverse_front_n_b1_t reverse_front_n_e1_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b1_rc reverse_front_n_b1_t reverse_front_n_b1 10000
creverse_front_n_b1_c reverse_front_n_b1 0 5e-09
rreverse_front_n_b1_rl reverse_front_n_b1 0 2.2e+07
nreverse_front_n_b1_sh1p reverse_front_n_b1_n reverse_front_n_b1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b1_sh1n reverse_front_n_b1_n reverse_front_n_b1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b1_sh2p reverse_front_n_b1_q reverse_front_n_b1_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b1_sh2n reverse_front_n_b1_q reverse_front_n_b1_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e2_cm reverse_front_n_e2_vm 0 5e-09
rreverse_front_n_e2_rm reverse_front_n_e2_vm reverse_vrest 1e+06
nreverse_front_n_e2_bias0 reverse_front_n_e2_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e2_bias1 reverse_front_n_e2_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e2_kb reverse_vdd reverse_front_n_e2_knb 1e+06
nreverse_front_n_e2_kmb reverse_front_n_e2_knb reverse_front_n_e2_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e2_kmt reverse_front_n_e2_ktail reverse_front_n_e2_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e2_km1 reverse_front_n_e2_kd1 reverse_front_n_e2_vm reverse_front_n_e2_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e2_km2 reverse_front_n_e2_ko1 reverse_front_n_e2_h reverse_front_n_e2_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e2_km3 reverse_front_n_e2_kd1 reverse_front_n_e2_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e2_km4 reverse_front_n_e2_ko1 reverse_front_n_e2_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e2_kporclamp reverse_front_n_e2_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e2_ki1p reverse_front_n_e2_qb reverse_front_n_e2_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e2_ki1n reverse_front_n_e2_qb reverse_front_n_e2_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e2_ki2p reverse_front_n_e2_q reverse_front_n_e2_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e2_ki2n reverse_front_n_e2_q reverse_front_n_e2_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e2_hra reverse_front_n_e2_h reverse_vthe 1e+06
rreverse_front_n_e2_hrf reverse_front_n_e2_h reverse_front_n_e2_qb 1.9e+07
creverse_front_n_e2_hc reverse_front_n_e2_h 0 1.05e-10
nreverse_front_n_e2_dis reverse_front_n_e2_vm reverse_front_n_e2_q reverse_front_n_e2_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e2_rdis reverse_front_n_e2_vmd reverse_vrest 220000
nreverse_front_n_e2_rp reverse_front_n_e2_rt reverse_front_n_e2_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e2_rrc reverse_front_n_e2_rt reverse_front_n_e2_rec 10000
creverse_front_n_e2_rc reverse_front_n_e2_rec 0 5e-09
rreverse_front_n_e2_rr reverse_front_n_e2_rec 0 8.2e+06
nreverse_front_n_e2_sh1 reverse_front_n_e2_vm reverse_front_n_e2_rec reverse_front_n_e2_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e2_sh2 reverse_front_n_e2_vms reverse_front_n_e2_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e2_porh reverse_front_n_e2_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e2_porm reverse_front_n_e2_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e2_ip reverse_front_n_e2_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e2_in reverse_front_n_e2_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b2_sw reverse_front_n_b2_t reverse_front_n_e2_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b2_rc reverse_front_n_b2_t reverse_front_n_b2 10000
creverse_front_n_b2_c reverse_front_n_b2 0 5e-09
rreverse_front_n_b2_rl reverse_front_n_b2 0 2.2e+07
nreverse_front_n_b2_sh1p reverse_front_n_b2_n reverse_front_n_b2 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b2_sh1n reverse_front_n_b2_n reverse_front_n_b2 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b2_sh2p reverse_front_n_b2_q reverse_front_n_b2_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b2_sh2n reverse_front_n_b2_q reverse_front_n_b2_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e3_cm reverse_front_n_e3_vm 0 5e-09
rreverse_front_n_e3_rm reverse_front_n_e3_vm reverse_vrest 1e+06
nreverse_front_n_e3_bias0 reverse_front_n_e3_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e3_bias1 reverse_front_n_e3_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e3_bias2 reverse_front_n_e3_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e3_kb reverse_vdd reverse_front_n_e3_knb 1e+06
nreverse_front_n_e3_kmb reverse_front_n_e3_knb reverse_front_n_e3_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e3_kmt reverse_front_n_e3_ktail reverse_front_n_e3_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e3_km1 reverse_front_n_e3_kd1 reverse_front_n_e3_vm reverse_front_n_e3_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e3_km2 reverse_front_n_e3_ko1 reverse_front_n_e3_h reverse_front_n_e3_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e3_km3 reverse_front_n_e3_kd1 reverse_front_n_e3_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e3_km4 reverse_front_n_e3_ko1 reverse_front_n_e3_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e3_kporclamp reverse_front_n_e3_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e3_ki1p reverse_front_n_e3_qb reverse_front_n_e3_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e3_ki1n reverse_front_n_e3_qb reverse_front_n_e3_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e3_ki2p reverse_front_n_e3_q reverse_front_n_e3_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e3_ki2n reverse_front_n_e3_q reverse_front_n_e3_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e3_hra reverse_front_n_e3_h reverse_vthe 1e+06
rreverse_front_n_e3_hrf reverse_front_n_e3_h reverse_front_n_e3_qb 1.9e+07
creverse_front_n_e3_hc reverse_front_n_e3_h 0 1.05e-10
nreverse_front_n_e3_dis reverse_front_n_e3_vm reverse_front_n_e3_q reverse_front_n_e3_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e3_rdis reverse_front_n_e3_vmd reverse_vrest 220000
nreverse_front_n_e3_rp reverse_front_n_e3_rt reverse_front_n_e3_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e3_rrc reverse_front_n_e3_rt reverse_front_n_e3_rec 10000
creverse_front_n_e3_rc reverse_front_n_e3_rec 0 5e-09
rreverse_front_n_e3_rr reverse_front_n_e3_rec 0 8.2e+06
nreverse_front_n_e3_sh1 reverse_front_n_e3_vm reverse_front_n_e3_rec reverse_front_n_e3_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e3_sh2 reverse_front_n_e3_vms reverse_front_n_e3_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e3_porh reverse_front_n_e3_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e3_porm reverse_front_n_e3_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e3_ip reverse_front_n_e3_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e3_in reverse_front_n_e3_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b3_sw reverse_front_n_b3_t reverse_front_n_e3_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b3_rc reverse_front_n_b3_t reverse_front_n_b3 10000
creverse_front_n_b3_c reverse_front_n_b3 0 5e-09
rreverse_front_n_b3_rl reverse_front_n_b3 0 2.2e+07
nreverse_front_n_b3_sh1p reverse_front_n_b3_n reverse_front_n_b3 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b3_sh1n reverse_front_n_b3_n reverse_front_n_b3 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b3_sh2p reverse_front_n_b3_q reverse_front_n_b3_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b3_sh2n reverse_front_n_b3_q reverse_front_n_b3_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e4_cm reverse_front_n_e4_vm 0 5e-09
rreverse_front_n_e4_rm reverse_front_n_e4_vm reverse_vrest 1e+06
nreverse_front_n_e4_bias0 reverse_front_n_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e4_bias1 reverse_front_n_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e4_bias2 reverse_front_n_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e4_bias3 reverse_front_n_e4_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e4_kb reverse_vdd reverse_front_n_e4_knb 1e+06
nreverse_front_n_e4_kmb reverse_front_n_e4_knb reverse_front_n_e4_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e4_kmt reverse_front_n_e4_ktail reverse_front_n_e4_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e4_km1 reverse_front_n_e4_kd1 reverse_front_n_e4_vm reverse_front_n_e4_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e4_km2 reverse_front_n_e4_ko1 reverse_front_n_e4_h reverse_front_n_e4_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e4_km3 reverse_front_n_e4_kd1 reverse_front_n_e4_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e4_km4 reverse_front_n_e4_ko1 reverse_front_n_e4_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e4_kporclamp reverse_front_n_e4_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e4_ki1p reverse_front_n_e4_qb reverse_front_n_e4_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e4_ki1n reverse_front_n_e4_qb reverse_front_n_e4_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e4_ki2p reverse_front_n_e4_q reverse_front_n_e4_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e4_ki2n reverse_front_n_e4_q reverse_front_n_e4_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e4_hra reverse_front_n_e4_h reverse_vthe 1e+06
rreverse_front_n_e4_hrf reverse_front_n_e4_h reverse_front_n_e4_qb 1.9e+07
creverse_front_n_e4_hc reverse_front_n_e4_h 0 1.05e-10
nreverse_front_n_e4_dis reverse_front_n_e4_vm reverse_front_n_e4_q reverse_front_n_e4_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e4_rdis reverse_front_n_e4_vmd reverse_vrest 220000
nreverse_front_n_e4_rp reverse_front_n_e4_rt reverse_front_n_e4_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e4_rrc reverse_front_n_e4_rt reverse_front_n_e4_rec 10000
creverse_front_n_e4_rc reverse_front_n_e4_rec 0 5e-09
rreverse_front_n_e4_rr reverse_front_n_e4_rec 0 8.2e+06
nreverse_front_n_e4_sh1 reverse_front_n_e4_vm reverse_front_n_e4_rec reverse_front_n_e4_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e4_sh2 reverse_front_n_e4_vms reverse_front_n_e4_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e4_porh reverse_front_n_e4_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e4_porm reverse_front_n_e4_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e4_ip reverse_front_n_e4_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e4_in reverse_front_n_e4_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b4_sw reverse_front_n_b4_t reverse_front_n_e4_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b4_rc reverse_front_n_b4_t reverse_front_n_b4 10000
creverse_front_n_b4_c reverse_front_n_b4 0 5e-09
rreverse_front_n_b4_rl reverse_front_n_b4 0 2.2e+07
nreverse_front_n_b4_sh1p reverse_front_n_b4_n reverse_front_n_b4 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b4_sh1n reverse_front_n_b4_n reverse_front_n_b4 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b4_sh2p reverse_front_n_b4_q reverse_front_n_b4_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b4_sh2n reverse_front_n_b4_q reverse_front_n_b4_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e5_cm reverse_front_n_e5_vm 0 5e-09
rreverse_front_n_e5_rm reverse_front_n_e5_vm reverse_vrest 1e+06
nreverse_front_n_e5_bias0 reverse_front_n_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_bias1 reverse_front_n_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_bias2 reverse_front_n_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_bias3 reverse_front_n_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_bias4 reverse_front_n_e5_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e5_kb reverse_vdd reverse_front_n_e5_knb 1e+06
nreverse_front_n_e5_kmb reverse_front_n_e5_knb reverse_front_n_e5_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_kmt reverse_front_n_e5_ktail reverse_front_n_e5_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_km1 reverse_front_n_e5_kd1 reverse_front_n_e5_vm reverse_front_n_e5_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_km2 reverse_front_n_e5_ko1 reverse_front_n_e5_h reverse_front_n_e5_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e5_km3 reverse_front_n_e5_kd1 reverse_front_n_e5_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e5_km4 reverse_front_n_e5_ko1 reverse_front_n_e5_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e5_kporclamp reverse_front_n_e5_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e5_ki1p reverse_front_n_e5_qb reverse_front_n_e5_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e5_ki1n reverse_front_n_e5_qb reverse_front_n_e5_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e5_ki2p reverse_front_n_e5_q reverse_front_n_e5_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e5_ki2n reverse_front_n_e5_q reverse_front_n_e5_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e5_hra reverse_front_n_e5_h reverse_vthe 1e+06
rreverse_front_n_e5_hrf reverse_front_n_e5_h reverse_front_n_e5_qb 1.9e+07
creverse_front_n_e5_hc reverse_front_n_e5_h 0 1.05e-10
nreverse_front_n_e5_dis reverse_front_n_e5_vm reverse_front_n_e5_q reverse_front_n_e5_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e5_rdis reverse_front_n_e5_vmd reverse_vrest 220000
nreverse_front_n_e5_rp reverse_front_n_e5_rt reverse_front_n_e5_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e5_rrc reverse_front_n_e5_rt reverse_front_n_e5_rec 10000
creverse_front_n_e5_rc reverse_front_n_e5_rec 0 5e-09
rreverse_front_n_e5_rr reverse_front_n_e5_rec 0 8.2e+06
nreverse_front_n_e5_sh1 reverse_front_n_e5_vm reverse_front_n_e5_rec reverse_front_n_e5_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e5_sh2 reverse_front_n_e5_vms reverse_front_n_e5_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e5_porh reverse_front_n_e5_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e5_porm reverse_front_n_e5_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e5_ip reverse_front_n_e5_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e5_in reverse_front_n_e5_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b5_sw reverse_front_n_b5_t reverse_front_n_e5_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b5_rc reverse_front_n_b5_t reverse_front_n_b5 10000
creverse_front_n_b5_c reverse_front_n_b5 0 5e-09
rreverse_front_n_b5_rl reverse_front_n_b5 0 2.2e+07
nreverse_front_n_b5_sh1p reverse_front_n_b5_n reverse_front_n_b5 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b5_sh1n reverse_front_n_b5_n reverse_front_n_b5 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b5_sh2p reverse_front_n_b5_q reverse_front_n_b5_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b5_sh2n reverse_front_n_b5_q reverse_front_n_b5_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e6_cm reverse_front_n_e6_vm 0 5e-09
rreverse_front_n_e6_rm reverse_front_n_e6_vm reverse_vrest 1e+06
nreverse_front_n_e6_bias0 reverse_front_n_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_bias1 reverse_front_n_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_bias2 reverse_front_n_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_bias3 reverse_front_n_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_bias4 reverse_front_n_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_bias5 reverse_front_n_e6_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e6_kb reverse_vdd reverse_front_n_e6_knb 1e+06
nreverse_front_n_e6_kmb reverse_front_n_e6_knb reverse_front_n_e6_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_kmt reverse_front_n_e6_ktail reverse_front_n_e6_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_km1 reverse_front_n_e6_kd1 reverse_front_n_e6_vm reverse_front_n_e6_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_km2 reverse_front_n_e6_ko1 reverse_front_n_e6_h reverse_front_n_e6_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e6_km3 reverse_front_n_e6_kd1 reverse_front_n_e6_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e6_km4 reverse_front_n_e6_ko1 reverse_front_n_e6_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e6_kporclamp reverse_front_n_e6_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e6_ki1p reverse_front_n_e6_qb reverse_front_n_e6_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e6_ki1n reverse_front_n_e6_qb reverse_front_n_e6_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e6_ki2p reverse_front_n_e6_q reverse_front_n_e6_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e6_ki2n reverse_front_n_e6_q reverse_front_n_e6_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e6_hra reverse_front_n_e6_h reverse_vthe 1e+06
rreverse_front_n_e6_hrf reverse_front_n_e6_h reverse_front_n_e6_qb 1.9e+07
creverse_front_n_e6_hc reverse_front_n_e6_h 0 1.05e-10
nreverse_front_n_e6_dis reverse_front_n_e6_vm reverse_front_n_e6_q reverse_front_n_e6_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e6_rdis reverse_front_n_e6_vmd reverse_vrest 220000
nreverse_front_n_e6_rp reverse_front_n_e6_rt reverse_front_n_e6_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e6_rrc reverse_front_n_e6_rt reverse_front_n_e6_rec 10000
creverse_front_n_e6_rc reverse_front_n_e6_rec 0 5e-09
rreverse_front_n_e6_rr reverse_front_n_e6_rec 0 8.2e+06
nreverse_front_n_e6_sh1 reverse_front_n_e6_vm reverse_front_n_e6_rec reverse_front_n_e6_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e6_sh2 reverse_front_n_e6_vms reverse_front_n_e6_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e6_porh reverse_front_n_e6_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e6_porm reverse_front_n_e6_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e6_ip reverse_front_n_e6_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e6_in reverse_front_n_e6_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b6_sw reverse_front_n_b6_t reverse_front_n_e6_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b6_rc reverse_front_n_b6_t reverse_front_n_b6 10000
creverse_front_n_b6_c reverse_front_n_b6 0 5e-09
rreverse_front_n_b6_rl reverse_front_n_b6 0 2.2e+07
nreverse_front_n_b6_sh1p reverse_front_n_b6_n reverse_front_n_b6 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b6_sh1n reverse_front_n_b6_n reverse_front_n_b6 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b6_sh2p reverse_front_n_b6_q reverse_front_n_b6_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b6_sh2n reverse_front_n_b6_q reverse_front_n_b6_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e7_cm reverse_front_n_e7_vm 0 5e-09
rreverse_front_n_e7_rm reverse_front_n_e7_vm reverse_vrest 1e+06
nreverse_front_n_e7_bias0 reverse_front_n_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_bias1 reverse_front_n_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_bias2 reverse_front_n_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_bias3 reverse_front_n_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_bias4 reverse_front_n_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_bias5 reverse_front_n_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_bias6 reverse_front_n_e7_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e7_kb reverse_vdd reverse_front_n_e7_knb 1e+06
nreverse_front_n_e7_kmb reverse_front_n_e7_knb reverse_front_n_e7_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_kmt reverse_front_n_e7_ktail reverse_front_n_e7_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_km1 reverse_front_n_e7_kd1 reverse_front_n_e7_vm reverse_front_n_e7_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_km2 reverse_front_n_e7_ko1 reverse_front_n_e7_h reverse_front_n_e7_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e7_km3 reverse_front_n_e7_kd1 reverse_front_n_e7_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e7_km4 reverse_front_n_e7_ko1 reverse_front_n_e7_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e7_kporclamp reverse_front_n_e7_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e7_ki1p reverse_front_n_e7_qb reverse_front_n_e7_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e7_ki1n reverse_front_n_e7_qb reverse_front_n_e7_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e7_ki2p reverse_front_n_e7_q reverse_front_n_e7_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e7_ki2n reverse_front_n_e7_q reverse_front_n_e7_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e7_hra reverse_front_n_e7_h reverse_vthe 1e+06
rreverse_front_n_e7_hrf reverse_front_n_e7_h reverse_front_n_e7_qb 1.9e+07
creverse_front_n_e7_hc reverse_front_n_e7_h 0 1.05e-10
nreverse_front_n_e7_dis reverse_front_n_e7_vm reverse_front_n_e7_q reverse_front_n_e7_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e7_rdis reverse_front_n_e7_vmd reverse_vrest 220000
nreverse_front_n_e7_rp reverse_front_n_e7_rt reverse_front_n_e7_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e7_rrc reverse_front_n_e7_rt reverse_front_n_e7_rec 10000
creverse_front_n_e7_rc reverse_front_n_e7_rec 0 5e-09
rreverse_front_n_e7_rr reverse_front_n_e7_rec 0 8.2e+06
nreverse_front_n_e7_sh1 reverse_front_n_e7_vm reverse_front_n_e7_rec reverse_front_n_e7_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e7_sh2 reverse_front_n_e7_vms reverse_front_n_e7_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e7_porh reverse_front_n_e7_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e7_porm reverse_front_n_e7_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e7_ip reverse_front_n_e7_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e7_in reverse_front_n_e7_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b7_sw reverse_front_n_b7_t reverse_front_n_e7_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b7_rc reverse_front_n_b7_t reverse_front_n_b7 10000
creverse_front_n_b7_c reverse_front_n_b7 0 5e-09
rreverse_front_n_b7_rl reverse_front_n_b7 0 2.2e+07
nreverse_front_n_b7_sh1p reverse_front_n_b7_n reverse_front_n_b7 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b7_sh1n reverse_front_n_b7_n reverse_front_n_b7 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b7_sh2p reverse_front_n_b7_q reverse_front_n_b7_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b7_sh2n reverse_front_n_b7_q reverse_front_n_b7_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e8_cm reverse_front_n_e8_vm 0 5e-09
rreverse_front_n_e8_rm reverse_front_n_e8_vm reverse_vrest 1e+06
nreverse_front_n_e8_bias0 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_bias1 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_bias2 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_bias3 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_bias4 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_bias5 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_bias6 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_bias7 reverse_front_n_e8_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e8_kb reverse_vdd reverse_front_n_e8_knb 1e+06
nreverse_front_n_e8_kmb reverse_front_n_e8_knb reverse_front_n_e8_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_kmt reverse_front_n_e8_ktail reverse_front_n_e8_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_km1 reverse_front_n_e8_kd1 reverse_front_n_e8_vm reverse_front_n_e8_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_km2 reverse_front_n_e8_ko1 reverse_front_n_e8_h reverse_front_n_e8_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e8_km3 reverse_front_n_e8_kd1 reverse_front_n_e8_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e8_km4 reverse_front_n_e8_ko1 reverse_front_n_e8_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e8_kporclamp reverse_front_n_e8_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e8_ki1p reverse_front_n_e8_qb reverse_front_n_e8_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e8_ki1n reverse_front_n_e8_qb reverse_front_n_e8_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e8_ki2p reverse_front_n_e8_q reverse_front_n_e8_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e8_ki2n reverse_front_n_e8_q reverse_front_n_e8_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e8_hra reverse_front_n_e8_h reverse_vthe 1e+06
rreverse_front_n_e8_hrf reverse_front_n_e8_h reverse_front_n_e8_qb 1.9e+07
creverse_front_n_e8_hc reverse_front_n_e8_h 0 1.05e-10
nreverse_front_n_e8_dis reverse_front_n_e8_vm reverse_front_n_e8_q reverse_front_n_e8_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e8_rdis reverse_front_n_e8_vmd reverse_vrest 220000
nreverse_front_n_e8_rp reverse_front_n_e8_rt reverse_front_n_e8_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e8_rrc reverse_front_n_e8_rt reverse_front_n_e8_rec 10000
creverse_front_n_e8_rc reverse_front_n_e8_rec 0 5e-09
rreverse_front_n_e8_rr reverse_front_n_e8_rec 0 8.2e+06
nreverse_front_n_e8_sh1 reverse_front_n_e8_vm reverse_front_n_e8_rec reverse_front_n_e8_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e8_sh2 reverse_front_n_e8_vms reverse_front_n_e8_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e8_porh reverse_front_n_e8_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e8_porm reverse_front_n_e8_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e8_ip reverse_front_n_e8_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e8_in reverse_front_n_e8_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b8_sw reverse_front_n_b8_t reverse_front_n_e8_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b8_rc reverse_front_n_b8_t reverse_front_n_b8 10000
creverse_front_n_b8_c reverse_front_n_b8 0 5e-09
rreverse_front_n_b8_rl reverse_front_n_b8 0 2.2e+07
nreverse_front_n_b8_sh1p reverse_front_n_b8_n reverse_front_n_b8 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b8_sh1n reverse_front_n_b8_n reverse_front_n_b8 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b8_sh2p reverse_front_n_b8_q reverse_front_n_b8_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b8_sh2n reverse_front_n_b8_q reverse_front_n_b8_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e9_cm reverse_front_n_e9_vm 0 5e-09
rreverse_front_n_e9_rm reverse_front_n_e9_vm reverse_vrest 1e+06
nreverse_front_n_e9_bias0 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias1 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias2 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias3 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias4 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias5 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias6 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias7 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_bias8 reverse_front_n_e9_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e9_kb reverse_vdd reverse_front_n_e9_knb 1e+06
nreverse_front_n_e9_kmb reverse_front_n_e9_knb reverse_front_n_e9_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_kmt reverse_front_n_e9_ktail reverse_front_n_e9_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_km1 reverse_front_n_e9_kd1 reverse_front_n_e9_vm reverse_front_n_e9_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_km2 reverse_front_n_e9_ko1 reverse_front_n_e9_h reverse_front_n_e9_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e9_km3 reverse_front_n_e9_kd1 reverse_front_n_e9_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e9_km4 reverse_front_n_e9_ko1 reverse_front_n_e9_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e9_kporclamp reverse_front_n_e9_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e9_ki1p reverse_front_n_e9_qb reverse_front_n_e9_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e9_ki1n reverse_front_n_e9_qb reverse_front_n_e9_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e9_ki2p reverse_front_n_e9_q reverse_front_n_e9_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e9_ki2n reverse_front_n_e9_q reverse_front_n_e9_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e9_hra reverse_front_n_e9_h reverse_vthe 1e+06
rreverse_front_n_e9_hrf reverse_front_n_e9_h reverse_front_n_e9_qb 1.9e+07
creverse_front_n_e9_hc reverse_front_n_e9_h 0 1.05e-10
nreverse_front_n_e9_dis reverse_front_n_e9_vm reverse_front_n_e9_q reverse_front_n_e9_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e9_rdis reverse_front_n_e9_vmd reverse_vrest 220000
nreverse_front_n_e9_rp reverse_front_n_e9_rt reverse_front_n_e9_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e9_rrc reverse_front_n_e9_rt reverse_front_n_e9_rec 10000
creverse_front_n_e9_rc reverse_front_n_e9_rec 0 5e-09
rreverse_front_n_e9_rr reverse_front_n_e9_rec 0 8.2e+06
nreverse_front_n_e9_sh1 reverse_front_n_e9_vm reverse_front_n_e9_rec reverse_front_n_e9_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e9_sh2 reverse_front_n_e9_vms reverse_front_n_e9_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e9_porh reverse_front_n_e9_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e9_porm reverse_front_n_e9_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e9_ip reverse_front_n_e9_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e9_in reverse_front_n_e9_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b9_sw reverse_front_n_b9_t reverse_front_n_e9_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b9_rc reverse_front_n_b9_t reverse_front_n_b9 10000
creverse_front_n_b9_c reverse_front_n_b9 0 5e-09
rreverse_front_n_b9_rl reverse_front_n_b9 0 2.2e+07
nreverse_front_n_b9_sh1p reverse_front_n_b9_n reverse_front_n_b9 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b9_sh1n reverse_front_n_b9_n reverse_front_n_b9 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b9_sh2p reverse_front_n_b9_q reverse_front_n_b9_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b9_sh2n reverse_front_n_b9_q reverse_front_n_b9_n 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_e10_cm reverse_front_n_e10_vm 0 5e-09
rreverse_front_n_e10_rm reverse_front_n_e10_vm reverse_vrest 1e+06
nreverse_front_n_e10_bias0 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias1 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias2 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias3 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias4 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias5 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias6 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias7 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias8 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_bias9 reverse_front_n_e10_vm reverse_istep_n 0 0 nch W=4e-06 L=4e-06
rreverse_front_n_e10_kb reverse_vdd reverse_front_n_e10_knb 1e+06
nreverse_front_n_e10_kmb reverse_front_n_e10_knb reverse_front_n_e10_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_kmt reverse_front_n_e10_ktail reverse_front_n_e10_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_km1 reverse_front_n_e10_kd1 reverse_front_n_e10_vm reverse_front_n_e10_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_km2 reverse_front_n_e10_ko1 reverse_front_n_e10_h reverse_front_n_e10_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_e10_km3 reverse_front_n_e10_kd1 reverse_front_n_e10_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e10_km4 reverse_front_n_e10_ko1 reverse_front_n_e10_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e10_kporclamp reverse_front_n_e10_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_e10_ki1p reverse_front_n_e10_qb reverse_front_n_e10_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e10_ki1n reverse_front_n_e10_qb reverse_front_n_e10_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_e10_ki2p reverse_front_n_e10_q reverse_front_n_e10_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_e10_ki2n reverse_front_n_e10_q reverse_front_n_e10_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_e10_hra reverse_front_n_e10_h reverse_vthe 1e+06
rreverse_front_n_e10_hrf reverse_front_n_e10_h reverse_front_n_e10_qb 1.9e+07
creverse_front_n_e10_hc reverse_front_n_e10_h 0 1.05e-10
nreverse_front_n_e10_dis reverse_front_n_e10_vm reverse_front_n_e10_q reverse_front_n_e10_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_e10_rdis reverse_front_n_e10_vmd reverse_vrest 220000
nreverse_front_n_e10_rp reverse_front_n_e10_rt reverse_front_n_e10_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_e10_rrc reverse_front_n_e10_rt reverse_front_n_e10_rec 10000
creverse_front_n_e10_rc reverse_front_n_e10_rec 0 5e-09
rreverse_front_n_e10_rr reverse_front_n_e10_rec 0 8.2e+06
nreverse_front_n_e10_sh1 reverse_front_n_e10_vm reverse_front_n_e10_rec reverse_front_n_e10_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_e10_sh2 reverse_front_n_e10_vms reverse_front_n_e10_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e10_porh reverse_front_n_e10_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_e10_porm reverse_front_n_e10_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_e10_ip reverse_front_n_e10_vm reverse_front_x_yb reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_e10_in reverse_front_n_e10_vm reverse_front_x_za 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_b10_sw reverse_front_n_b10_t reverse_front_n_e10_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_b10_rc reverse_front_n_b10_t reverse_front_n_b10 10000
creverse_front_n_b10_c reverse_front_n_b10 0 5e-09
rreverse_front_n_b10_rl reverse_front_n_b10 0 2.2e+07
nreverse_front_n_b10_sh1p reverse_front_n_b10_n reverse_front_n_b10 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b10_sh1n reverse_front_n_b10_n reverse_front_n_b10 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_b10_sh2p reverse_front_n_b10_q reverse_front_n_b10_n reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_b10_sh2n reverse_front_n_b10_q reverse_front_n_b10_n 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a0_npa reverse_front_n_and_a0_nb reverse_front_n_b1_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a0_npb reverse_front_n_and_a0_nb reverse_front_n_b2_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a0_nrpd reverse_front_n_and_a0_nb 0 1e+06
nreverse_front_n_and_a0_ip reverse_front_n_and_g0 reverse_front_n_and_a0_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a0_in reverse_front_n_and_g0 reverse_front_n_and_a0_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a1_npa reverse_front_n_and_a1_nb reverse_front_n_b3_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a1_npb reverse_front_n_and_a1_nb reverse_front_n_b4_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a1_nrpd reverse_front_n_and_a1_nb 0 1e+06
nreverse_front_n_and_a1_ip reverse_front_n_and_g1 reverse_front_n_and_a1_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a1_in reverse_front_n_and_g1 reverse_front_n_and_a1_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a2_npa reverse_front_n_and_a2_nb reverse_front_n_b5_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a2_npb reverse_front_n_and_a2_nb reverse_front_n_b6_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a2_nrpd reverse_front_n_and_a2_nb 0 1e+06
nreverse_front_n_and_a2_ip reverse_front_n_and_g2 reverse_front_n_and_a2_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a2_in reverse_front_n_and_g2 reverse_front_n_and_a2_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a3_npa reverse_front_n_and_a3_nb reverse_front_n_b7_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a3_npb reverse_front_n_and_a3_nb reverse_front_n_b8_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a3_nrpd reverse_front_n_and_a3_nb 0 1e+06
nreverse_front_n_and_a3_ip reverse_front_n_and_g3 reverse_front_n_and_a3_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a3_in reverse_front_n_and_g3 reverse_front_n_and_a3_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a4_npa reverse_front_n_and_a4_nb reverse_front_n_b9_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a4_npb reverse_front_n_and_a4_nb reverse_front_n_b10_q reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a4_nrpd reverse_front_n_and_a4_nb 0 1e+06
nreverse_front_n_and_a4_ip reverse_front_n_and_g4 reverse_front_n_and_a4_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a4_in reverse_front_n_and_g4 reverse_front_n_and_a4_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a5_npa reverse_front_n_and_a5_nb reverse_front_n_and_g0 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a5_npb reverse_front_n_and_a5_nb reverse_front_n_and_g1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a5_nrpd reverse_front_n_and_a5_nb 0 1e+06
nreverse_front_n_and_a5_ip reverse_front_n_and_g5 reverse_front_n_and_a5_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a5_in reverse_front_n_and_g5 reverse_front_n_and_a5_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a6_npa reverse_front_n_and_a6_nb reverse_front_n_and_g2 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a6_npb reverse_front_n_and_a6_nb reverse_front_n_and_g3 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a6_nrpd reverse_front_n_and_a6_nb 0 1e+06
nreverse_front_n_and_a6_ip reverse_front_n_and_g6 reverse_front_n_and_a6_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a6_in reverse_front_n_and_g6 reverse_front_n_and_a6_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a7_npa reverse_front_n_and_a7_nb reverse_front_n_and_g5 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a7_npb reverse_front_n_and_a7_nb reverse_front_n_and_g6 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a7_nrpd reverse_front_n_and_a7_nb 0 1e+06
nreverse_front_n_and_a7_ip reverse_front_n_and_g7 reverse_front_n_and_a7_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a7_in reverse_front_n_and_g7 reverse_front_n_and_a7_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_and_a8_npa reverse_front_n_and_a8_nb reverse_front_n_and_g7 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a8_npb reverse_front_n_and_a8_nb reverse_front_n_and_g4 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_and_a8_nrpd reverse_front_n_and_a8_nb 0 1e+06
nreverse_front_n_and_a8_ip reverse_front_n_and_g8 reverse_front_n_and_a8_nb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_and_a8_in reverse_front_n_and_g8 reverse_front_n_and_a8_nb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_gip reverse_front_n_gb reverse_front_n_and_g8 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_gin reverse_front_n_gb reverse_front_n_and_g8 0 0 nch W=1.2e-06 L=5e-07
creverse_front_n_col_cm reverse_front_n_col_vm 0 5e-09
rreverse_front_n_col_rm reverse_front_n_col_vm reverse_vrest 1e+06
rreverse_front_n_col_kb reverse_vdd reverse_front_n_col_knb 1e+06
nreverse_front_n_col_kmb reverse_front_n_col_knb reverse_front_n_col_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_col_kmt reverse_front_n_col_ktail reverse_front_n_col_knb 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_col_km1 reverse_front_n_col_kd1 reverse_front_n_col_vm reverse_front_n_col_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_col_km2 reverse_front_n_col_ko1 reverse_front_n_col_h reverse_front_n_col_ktail 0 nch W=4e-06 L=4e-06
nreverse_front_n_col_km3 reverse_front_n_col_kd1 reverse_front_n_col_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_col_km4 reverse_front_n_col_ko1 reverse_front_n_col_kd1 reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_col_kporclamp reverse_front_n_col_ko1 reverse_por_hold 0 0 nch W=4e-06 L=1e-06
nreverse_front_n_col_ki1p reverse_front_n_col_qb reverse_front_n_col_ko1 reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_col_ki1n reverse_front_n_col_qb reverse_front_n_col_ko1 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_col_ki2p reverse_front_n_col_q reverse_front_n_col_qb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_col_ki2n reverse_front_n_col_q reverse_front_n_col_qb 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_col_hra reverse_front_n_col_h reverse_vthe 1e+06
rreverse_front_n_col_hrf reverse_front_n_col_h reverse_front_n_col_qb 1.9e+07
creverse_front_n_col_hc reverse_front_n_col_h 0 1.05e-10
nreverse_front_n_col_dis reverse_front_n_col_vm reverse_front_n_col_q reverse_front_n_col_vmd 0 nch W=4e-06 L=1e-06
rreverse_front_n_col_rdis reverse_front_n_col_vmd reverse_vrest 220000
nreverse_front_n_col_rp reverse_front_n_col_rt reverse_front_n_col_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_col_rrc reverse_front_n_col_rt reverse_front_n_col_rec 10000
creverse_front_n_col_rc reverse_front_n_col_rec 0 5e-09
rreverse_front_n_col_rr reverse_front_n_col_rec 0 8.2e+06
nreverse_front_n_col_sh1 reverse_front_n_col_vm reverse_front_n_col_rec reverse_front_n_col_vms 0 nch W=2e-06 L=1e-06
nreverse_front_n_col_sh2 reverse_front_n_col_vms reverse_front_n_col_qb reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_col_porh reverse_front_n_col_h reverse_por_hold reverse_vthe 0 nch W=2e-06 L=1e-06
nreverse_front_n_col_porm reverse_front_n_col_vm reverse_por_hold reverse_vrest 0 nch W=2e-06 L=1e-06
nreverse_front_n_cin_refn reverse_front_n_cin_local_p reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_front_n_cin_refp reverse_front_n_cin_local_p reverse_front_n_cin_local_p reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_cin_eni_p reverse_front_n_cin_ena reverse_front_n_gb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_cin_eni_n reverse_front_n_cin_ena reverse_front_n_gb 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_cin_cp reverse_front_n_col_vm reverse_front_n_cin_cg reverse_vdd reverse_vsrc pch W=4e-06 L=4e-06
nreverse_front_n_cin_bias reverse_front_n_cin_local_p reverse_front_n_gb reverse_front_n_cin_cg reverse_vsrc pch W=1.2e-06 L=1e-06
nreverse_front_n_cin_off reverse_front_n_cin_cg reverse_front_n_cin_ena reverse_vdd reverse_vsrc pch W=2.4e-06 L=1e-06
nreverse_front_n_op_tsw reverse_front_n_op_tt reverse_front_n_col_qb reverse_vdd reverse_vsrc pch W=2e-06 L=1e-06
rreverse_front_n_op_trc reverse_front_n_op_tt reverse_front_n_op_at 10000
creverse_front_n_op_tc reverse_front_n_op_at 0 5e-09
rreverse_front_n_op_trl reverse_front_n_op_at 0 2.2e+07
nreverse_front_n_op_sh1p reverse_front_n_op_an reverse_front_n_op_at reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_op_sh1n reverse_front_n_op_an reverse_front_n_op_at 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_op_sh2p reverse_front_n_op_aq reverse_front_n_op_an reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_op_sh2n reverse_front_n_op_aq reverse_front_n_op_an 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_op_abp reverse_front_n_op_aqb reverse_front_n_op_aq reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_op_abn reverse_front_n_op_aqb reverse_front_n_op_aq 0 0 nch W=1.2e-06 L=5e-07
rreverse_front_n_op_dr reverse_front_n_op_aq reverse_front_n_op_ad 1e+06
creverse_front_n_op_dc reverse_front_n_op_ad 0 1.65e-08
nreverse_front_n_op_d2p reverse_front_n_op_adn reverse_front_n_op_ad reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_op_d2n reverse_front_n_op_adn reverse_front_n_op_ad 0 0 nch W=1.2e-06 L=5e-07
nreverse_front_n_op_gpa reverse_front_n_op_pb reverse_front_n_op_aq reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_op_gpb reverse_front_n_op_pb reverse_front_n_op_adn reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
rreverse_front_n_op_grpd reverse_front_n_op_pb 0 1e+06
nreverse_front_n_op_op reverse_front_n_op_p reverse_front_n_op_pb reverse_vdd reverse_vsrc pch W=2.4e-06 L=5e-07
nreverse_front_n_op_on reverse_front_n_op_p reverse_front_n_op_pb 0 0 nch W=1.2e-06 L=5e-07
cpar_reverse_front_n_and_a0_nb reverse_front_n_and_a0_nb 0 5e-14
cpar_reverse_front_n_and_a1_nb reverse_front_n_and_a1_nb 0 5e-14
cpar_reverse_front_n_and_a2_nb reverse_front_n_and_a2_nb 0 5e-14
cpar_reverse_front_n_and_a3_nb reverse_front_n_and_a3_nb 0 5e-14
cpar_reverse_front_n_and_a4_nb reverse_front_n_and_a4_nb 0 5e-14
cpar_reverse_front_n_and_a5_nb reverse_front_n_and_a5_nb 0 5e-14
cpar_reverse_front_n_and_a6_nb reverse_front_n_and_a6_nb 0 5e-14
cpar_reverse_front_n_and_a7_nb reverse_front_n_and_a7_nb 0 5e-14
cpar_reverse_front_n_and_a8_nb reverse_front_n_and_a8_nb 0 5e-14
cpar_reverse_front_n_and_g0 reverse_front_n_and_g0 0 5e-14
cpar_reverse_front_n_and_g1 reverse_front_n_and_g1 0 5e-14
cpar_reverse_front_n_and_g2 reverse_front_n_and_g2 0 5e-14
cpar_reverse_front_n_and_g3 reverse_front_n_and_g3 0 5e-14
cpar_reverse_front_n_and_g4 reverse_front_n_and_g4 0 5e-14
cpar_reverse_front_n_and_g5 reverse_front_n_and_g5 0 5e-14
cpar_reverse_front_n_and_g6 reverse_front_n_and_g6 0 5e-14
cpar_reverse_front_n_and_g7 reverse_front_n_and_g7 0 5e-14
cpar_reverse_front_n_and_g8 reverse_front_n_and_g8 0 5e-14
cpar_reverse_front_n_b1 reverse_front_n_b1 0 5e-14
cpar_reverse_front_n_b10 reverse_front_n_b10 0 5e-14
cpar_reverse_front_n_b10_n reverse_front_n_b10_n 0 5e-14
cpar_reverse_front_n_b10_q reverse_front_n_b10_q 0 5e-14
cpar_reverse_front_n_b10_t reverse_front_n_b10_t 0 5e-14
cpar_reverse_front_n_b1_n reverse_front_n_b1_n 0 5e-14
cpar_reverse_front_n_b1_q reverse_front_n_b1_q 0 5e-14
cpar_reverse_front_n_b1_t reverse_front_n_b1_t 0 5e-14
cpar_reverse_front_n_b2 reverse_front_n_b2 0 5e-14
cpar_reverse_front_n_b2_n reverse_front_n_b2_n 0 5e-14
cpar_reverse_front_n_b2_q reverse_front_n_b2_q 0 5e-14
cpar_reverse_front_n_b2_t reverse_front_n_b2_t 0 5e-14
cpar_reverse_front_n_b3 reverse_front_n_b3 0 5e-14
cpar_reverse_front_n_b3_n reverse_front_n_b3_n 0 5e-14
cpar_reverse_front_n_b3_q reverse_front_n_b3_q 0 5e-14
cpar_reverse_front_n_b3_t reverse_front_n_b3_t 0 5e-14
cpar_reverse_front_n_b4 reverse_front_n_b4 0 5e-14
cpar_reverse_front_n_b4_n reverse_front_n_b4_n 0 5e-14
cpar_reverse_front_n_b4_q reverse_front_n_b4_q 0 5e-14
cpar_reverse_front_n_b4_t reverse_front_n_b4_t 0 5e-14
cpar_reverse_front_n_b5 reverse_front_n_b5 0 5e-14
cpar_reverse_front_n_b5_n reverse_front_n_b5_n 0 5e-14
cpar_reverse_front_n_b5_q reverse_front_n_b5_q 0 5e-14
cpar_reverse_front_n_b5_t reverse_front_n_b5_t 0 5e-14
cpar_reverse_front_n_b6 reverse_front_n_b6 0 5e-14
cpar_reverse_front_n_b6_n reverse_front_n_b6_n 0 5e-14
cpar_reverse_front_n_b6_q reverse_front_n_b6_q 0 5e-14
cpar_reverse_front_n_b6_t reverse_front_n_b6_t 0 5e-14
cpar_reverse_front_n_b7 reverse_front_n_b7 0 5e-14
cpar_reverse_front_n_b7_n reverse_front_n_b7_n 0 5e-14
cpar_reverse_front_n_b7_q reverse_front_n_b7_q 0 5e-14
cpar_reverse_front_n_b7_t reverse_front_n_b7_t 0 5e-14
cpar_reverse_front_n_b8 reverse_front_n_b8 0 5e-14
cpar_reverse_front_n_b8_n reverse_front_n_b8_n 0 5e-14
cpar_reverse_front_n_b8_q reverse_front_n_b8_q 0 5e-14
cpar_reverse_front_n_b8_t reverse_front_n_b8_t 0 5e-14
cpar_reverse_front_n_b9 reverse_front_n_b9 0 5e-14
cpar_reverse_front_n_b9_n reverse_front_n_b9_n 0 5e-14
cpar_reverse_front_n_b9_q reverse_front_n_b9_q 0 5e-14
cpar_reverse_front_n_b9_t reverse_front_n_b9_t 0 5e-14
cpar_reverse_front_n_cin_cg reverse_front_n_cin_cg 0 5e-14
cpar_reverse_front_n_cin_ena reverse_front_n_cin_ena 0 5e-14
cpar_reverse_front_n_cin_local_p reverse_front_n_cin_local_p 0 5e-14
cpar_reverse_front_n_col_h reverse_front_n_col_h 0 5e-14
cpar_reverse_front_n_col_kd1 reverse_front_n_col_kd1 0 5e-14
cpar_reverse_front_n_col_knb reverse_front_n_col_knb 0 5e-14
cpar_reverse_front_n_col_ko1 reverse_front_n_col_ko1 0 5e-14
cpar_reverse_front_n_col_ktail reverse_front_n_col_ktail 0 5e-14
cpar_reverse_front_n_col_q reverse_front_n_col_q 0 5e-14
cpar_reverse_front_n_col_qb reverse_front_n_col_qb 0 5e-14
cpar_reverse_front_n_col_rec reverse_front_n_col_rec 0 5e-14
cpar_reverse_front_n_col_rt reverse_front_n_col_rt 0 5e-14
cpar_reverse_front_n_col_vm reverse_front_n_col_vm 0 5e-14
cpar_reverse_front_n_col_vmd reverse_front_n_col_vmd 0 5e-14
cpar_reverse_front_n_col_vms reverse_front_n_col_vms 0 5e-14
cpar_reverse_front_n_e10_h reverse_front_n_e10_h 0 5e-14
cpar_reverse_front_n_e10_kd1 reverse_front_n_e10_kd1 0 5e-14
cpar_reverse_front_n_e10_knb reverse_front_n_e10_knb 0 5e-14
cpar_reverse_front_n_e10_ko1 reverse_front_n_e10_ko1 0 5e-14
cpar_reverse_front_n_e10_ktail reverse_front_n_e10_ktail 0 5e-14
cpar_reverse_front_n_e10_q reverse_front_n_e10_q 0 5e-14
cpar_reverse_front_n_e10_qb reverse_front_n_e10_qb 0 5e-14
cpar_reverse_front_n_e10_rec reverse_front_n_e10_rec 0 5e-14
cpar_reverse_front_n_e10_rt reverse_front_n_e10_rt 0 5e-14
cpar_reverse_front_n_e10_vm reverse_front_n_e10_vm 0 5e-14
cpar_reverse_front_n_e10_vmd reverse_front_n_e10_vmd 0 5e-14
cpar_reverse_front_n_e10_vms reverse_front_n_e10_vms 0 5e-14
cpar_reverse_front_n_e1_h reverse_front_n_e1_h 0 5e-14
cpar_reverse_front_n_e1_kd1 reverse_front_n_e1_kd1 0 5e-14
cpar_reverse_front_n_e1_knb reverse_front_n_e1_knb 0 5e-14
cpar_reverse_front_n_e1_ko1 reverse_front_n_e1_ko1 0 5e-14
cpar_reverse_front_n_e1_ktail reverse_front_n_e1_ktail 0 5e-14
cpar_reverse_front_n_e1_q reverse_front_n_e1_q 0 5e-14
cpar_reverse_front_n_e1_qb reverse_front_n_e1_qb 0 5e-14
cpar_reverse_front_n_e1_rec reverse_front_n_e1_rec 0 5e-14
cpar_reverse_front_n_e1_rt reverse_front_n_e1_rt 0 5e-14
cpar_reverse_front_n_e1_vm reverse_front_n_e1_vm 0 5e-14
cpar_reverse_front_n_e1_vmd reverse_front_n_e1_vmd 0 5e-14
cpar_reverse_front_n_e1_vms reverse_front_n_e1_vms 0 5e-14
cpar_reverse_front_n_e2_h reverse_front_n_e2_h 0 5e-14
cpar_reverse_front_n_e2_kd1 reverse_front_n_e2_kd1 0 5e-14
cpar_reverse_front_n_e2_knb reverse_front_n_e2_knb 0 5e-14
cpar_reverse_front_n_e2_ko1 reverse_front_n_e2_ko1 0 5e-14
cpar_reverse_front_n_e2_ktail reverse_front_n_e2_ktail 0 5e-14
cpar_reverse_front_n_e2_q reverse_front_n_e2_q 0 5e-14
cpar_reverse_front_n_e2_qb reverse_front_n_e2_qb 0 5e-14
cpar_reverse_front_n_e2_rec reverse_front_n_e2_rec 0 5e-14
cpar_reverse_front_n_e2_rt reverse_front_n_e2_rt 0 5e-14
cpar_reverse_front_n_e2_vm reverse_front_n_e2_vm 0 5e-14
cpar_reverse_front_n_e2_vmd reverse_front_n_e2_vmd 0 5e-14
cpar_reverse_front_n_e2_vms reverse_front_n_e2_vms 0 5e-14
cpar_reverse_front_n_e3_h reverse_front_n_e3_h 0 5e-14
cpar_reverse_front_n_e3_kd1 reverse_front_n_e3_kd1 0 5e-14
cpar_reverse_front_n_e3_knb reverse_front_n_e3_knb 0 5e-14
cpar_reverse_front_n_e3_ko1 reverse_front_n_e3_ko1 0 5e-14
cpar_reverse_front_n_e3_ktail reverse_front_n_e3_ktail 0 5e-14
cpar_reverse_front_n_e3_q reverse_front_n_e3_q 0 5e-14
cpar_reverse_front_n_e3_qb reverse_front_n_e3_qb 0 5e-14
cpar_reverse_front_n_e3_rec reverse_front_n_e3_rec 0 5e-14
cpar_reverse_front_n_e3_rt reverse_front_n_e3_rt 0 5e-14
cpar_reverse_front_n_e3_vm reverse_front_n_e3_vm 0 5e-14
cpar_reverse_front_n_e3_vmd reverse_front_n_e3_vmd 0 5e-14
cpar_reverse_front_n_e3_vms reverse_front_n_e3_vms 0 5e-14
cpar_reverse_front_n_e4_h reverse_front_n_e4_h 0 5e-14
cpar_reverse_front_n_e4_kd1 reverse_front_n_e4_kd1 0 5e-14
cpar_reverse_front_n_e4_knb reverse_front_n_e4_knb 0 5e-14
cpar_reverse_front_n_e4_ko1 reverse_front_n_e4_ko1 0 5e-14
cpar_reverse_front_n_e4_ktail reverse_front_n_e4_ktail 0 5e-14
cpar_reverse_front_n_e4_q reverse_front_n_e4_q 0 5e-14
cpar_reverse_front_n_e4_qb reverse_front_n_e4_qb 0 5e-14
cpar_reverse_front_n_e4_rec reverse_front_n_e4_rec 0 5e-14
cpar_reverse_front_n_e4_rt reverse_front_n_e4_rt 0 5e-14
cpar_reverse_front_n_e4_vm reverse_front_n_e4_vm 0 5e-14
cpar_reverse_front_n_e4_vmd reverse_front_n_e4_vmd 0 5e-14
cpar_reverse_front_n_e4_vms reverse_front_n_e4_vms 0 5e-14
cpar_reverse_front_n_e5_h reverse_front_n_e5_h 0 5e-14
cpar_reverse_front_n_e5_kd1 reverse_front_n_e5_kd1 0 5e-14
cpar_reverse_front_n_e5_knb reverse_front_n_e5_knb 0 5e-14
cpar_reverse_front_n_e5_ko1 reverse_front_n_e5_ko1 0 5e-14
cpar_reverse_front_n_e5_ktail reverse_front_n_e5_ktail 0 5e-14
cpar_reverse_front_n_e5_q reverse_front_n_e5_q 0 5e-14
cpar_reverse_front_n_e5_qb reverse_front_n_e5_qb 0 5e-14
cpar_reverse_front_n_e5_rec reverse_front_n_e5_rec 0 5e-14
cpar_reverse_front_n_e5_rt reverse_front_n_e5_rt 0 5e-14
cpar_reverse_front_n_e5_vm reverse_front_n_e5_vm 0 5e-14
cpar_reverse_front_n_e5_vmd reverse_front_n_e5_vmd 0 5e-14
cpar_reverse_front_n_e5_vms reverse_front_n_e5_vms 0 5e-14
cpar_reverse_front_n_e6_h reverse_front_n_e6_h 0 5e-14
cpar_reverse_front_n_e6_kd1 reverse_front_n_e6_kd1 0 5e-14
cpar_reverse_front_n_e6_knb reverse_front_n_e6_knb 0 5e-14
cpar_reverse_front_n_e6_ko1 reverse_front_n_e6_ko1 0 5e-14
cpar_reverse_front_n_e6_ktail reverse_front_n_e6_ktail 0 5e-14
cpar_reverse_front_n_e6_q reverse_front_n_e6_q 0 5e-14
cpar_reverse_front_n_e6_qb reverse_front_n_e6_qb 0 5e-14
cpar_reverse_front_n_e6_rec reverse_front_n_e6_rec 0 5e-14
cpar_reverse_front_n_e6_rt reverse_front_n_e6_rt 0 5e-14
cpar_reverse_front_n_e6_vm reverse_front_n_e6_vm 0 5e-14
cpar_reverse_front_n_e6_vmd reverse_front_n_e6_vmd 0 5e-14
cpar_reverse_front_n_e6_vms reverse_front_n_e6_vms 0 5e-14
cpar_reverse_front_n_e7_h reverse_front_n_e7_h 0 5e-14
cpar_reverse_front_n_e7_kd1 reverse_front_n_e7_kd1 0 5e-14
cpar_reverse_front_n_e7_knb reverse_front_n_e7_knb 0 5e-14
cpar_reverse_front_n_e7_ko1 reverse_front_n_e7_ko1 0 5e-14
cpar_reverse_front_n_e7_ktail reverse_front_n_e7_ktail 0 5e-14
cpar_reverse_front_n_e7_q reverse_front_n_e7_q 0 5e-14
cpar_reverse_front_n_e7_qb reverse_front_n_e7_qb 0 5e-14
cpar_reverse_front_n_e7_rec reverse_front_n_e7_rec 0 5e-14
cpar_reverse_front_n_e7_rt reverse_front_n_e7_rt 0 5e-14
cpar_reverse_front_n_e7_vm reverse_front_n_e7_vm 0 5e-14
cpar_reverse_front_n_e7_vmd reverse_front_n_e7_vmd 0 5e-14
cpar_reverse_front_n_e7_vms reverse_front_n_e7_vms 0 5e-14
cpar_reverse_front_n_e8_h reverse_front_n_e8_h 0 5e-14
cpar_reverse_front_n_e8_kd1 reverse_front_n_e8_kd1 0 5e-14
cpar_reverse_front_n_e8_knb reverse_front_n_e8_knb 0 5e-14
cpar_reverse_front_n_e8_ko1 reverse_front_n_e8_ko1 0 5e-14
cpar_reverse_front_n_e8_ktail reverse_front_n_e8_ktail 0 5e-14
cpar_reverse_front_n_e8_q reverse_front_n_e8_q 0 5e-14
cpar_reverse_front_n_e8_qb reverse_front_n_e8_qb 0 5e-14
cpar_reverse_front_n_e8_rec reverse_front_n_e8_rec 0 5e-14
cpar_reverse_front_n_e8_rt reverse_front_n_e8_rt 0 5e-14
cpar_reverse_front_n_e8_vm reverse_front_n_e8_vm 0 5e-14
cpar_reverse_front_n_e8_vmd reverse_front_n_e8_vmd 0 5e-14
cpar_reverse_front_n_e8_vms reverse_front_n_e8_vms 0 5e-14
cpar_reverse_front_n_e9_h reverse_front_n_e9_h 0 5e-14
cpar_reverse_front_n_e9_kd1 reverse_front_n_e9_kd1 0 5e-14
cpar_reverse_front_n_e9_knb reverse_front_n_e9_knb 0 5e-14
cpar_reverse_front_n_e9_ko1 reverse_front_n_e9_ko1 0 5e-14
cpar_reverse_front_n_e9_ktail reverse_front_n_e9_ktail 0 5e-14
cpar_reverse_front_n_e9_q reverse_front_n_e9_q 0 5e-14
cpar_reverse_front_n_e9_qb reverse_front_n_e9_qb 0 5e-14
cpar_reverse_front_n_e9_rec reverse_front_n_e9_rec 0 5e-14
cpar_reverse_front_n_e9_rt reverse_front_n_e9_rt 0 5e-14
cpar_reverse_front_n_e9_vm reverse_front_n_e9_vm 0 5e-14
cpar_reverse_front_n_e9_vmd reverse_front_n_e9_vmd 0 5e-14
cpar_reverse_front_n_e9_vms reverse_front_n_e9_vms 0 5e-14
cpar_reverse_front_n_gb reverse_front_n_gb 0 5e-14
cpar_reverse_front_n_op_ad reverse_front_n_op_ad 0 5e-14
cpar_reverse_front_n_op_adn reverse_front_n_op_adn 0 5e-14
cpar_reverse_front_n_op_an reverse_front_n_op_an 0 5e-14
cpar_reverse_front_n_op_aq reverse_front_n_op_aq 0 5e-14
cpar_reverse_front_n_op_aqb reverse_front_n_op_aqb 0 5e-14
cpar_reverse_front_n_op_at reverse_front_n_op_at 0 5e-14
cpar_reverse_front_n_op_p reverse_front_n_op_p 0 5e-14
cpar_reverse_front_n_op_pb reverse_front_n_op_pb 0 5e-14
cpar_reverse_front_n_op_tt reverse_front_n_op_tt 0 5e-14
.ends g0_sensor
Xg_xy_xplus xy_xplus_hist xy_xplus_p xy_xplus_vsrc xy_xplus_rail xy_xplus_rest xy_xplus_thr xy_xplus_por xy_xplus_aqb xy_xplus_mid xy_xplus_zero xy_xplus_p_at xy_xplus_n_at g0_sensor
Cr_center r_stone_z_center 0 5e-14
cr_r_stone_z_0_displacement r_stone_z_0_displacement 0 1.0000000000000001e-09
br_r_stone_z_0_displacement 0 r_stone_z_0_displacement I={6.2831853071795858e-06*v(r_stone_z_0_velocity)}
cr_r_stone_z_0_velocity r_stone_z_0_velocity 0 1.0000000000000001e-09
br_r_stone_z_0_velocity 0 r_stone_z_0_velocity I={-6.2831853071795858e-06*(v(r_stone_z_0_displacement)+2*v(r_stone_z_0_velocity))-3.9788735772973844e-08*v(r_stone_z_0_input)}
br_r_stone_z_0_cap_plus r_stone_z_0_cap_plus 0 V={1/(1-v(r_stone_z_0_displacement))}
br_r_stone_z_0_cap_minus r_stone_z_0_cap_minus 0 V={1/(1+v(r_stone_z_0_displacement))}
br_r_stone_z_0_sensed r_stone_z_0_sensed 0 V={-(157.9136704174297)*(v(r_stone_z_0_cap_plus)-v(r_stone_z_0_cap_minus))/(v(r_stone_z_0_cap_plus)+v(r_stone_z_0_cap_minus))}
rr_r_stone_z_0_baseline r_stone_z_0_sensed r_stone_z_0_base 479999999.99999994
cr_r_stone_z_0_baseline r_stone_z_0_base 0 1.0000000000000001e-09
br_r_stone_z_0_sensor r_stone_z_0_hist_drive xy_xplus_zero V={v(xy_xplus_vsrc)*0.90000000000000002/3*tanh(0.94444444444444442*(v(r_stone_z_0_sensed)-v(r_stone_z_0_base)))}
rr_r_stone_z_0_output r_stone_z_0_hist_drive r_stone_z_0_hist 200
rr_r_stone_z_0_load r_stone_z_0_hist xy_xplus_zero 2000000
Br_r_stone_z_0_pickup r_stone_z_0_emf xy_xplus_mid V={v(r_stone_z_0_sensed)*0.1*v(xy_xplus_vsrc)/3}
Rr_r_stone_z_0_feed r_stone_z_0_emf r_stone_z_0_tap 200.0
Cr_r_stone_z_0_tap r_stone_z_0_tap 0 5e-14
Rr_r_stone_z_0_bridge r_stone_z_0_tap r_stone_z_center 100000.0
Br_r_stone_z_0_read r_stone_z_0_port_drive xy_xplus_zero V={v(xy_xplus_vsrc)*0.9/3*tanh(9.4444444444444429*v(r_stone_z_0_tap,r_stone_z_center))}
Rr_r_stone_z_0_rdout r_stone_z_0_port_drive r_stone_z_0_port 200.0
Rr_r_stone_z_0_rdload r_stone_z_0_port xy_xplus_zero 2000000.0
Rr_sum0 r_stone_z_0_hist xy_xplus_hist 10000
cr_r_stone_z_1_displacement r_stone_z_1_displacement 0 1.0000000000000001e-09
br_r_stone_z_1_displacement 0 r_stone_z_1_displacement I={6.2831853071795858e-06*v(r_stone_z_1_velocity)}
cr_r_stone_z_1_velocity r_stone_z_1_velocity 0 1.0000000000000001e-09
br_r_stone_z_1_velocity 0 r_stone_z_1_velocity I={-6.2831853071795858e-06*(v(r_stone_z_1_displacement)+2*v(r_stone_z_1_velocity))-3.9788735772973844e-08*v(r_stone_z_1_input)}
br_r_stone_z_1_cap_plus r_stone_z_1_cap_plus 0 V={1/(1-v(r_stone_z_1_displacement))}
br_r_stone_z_1_cap_minus r_stone_z_1_cap_minus 0 V={1/(1+v(r_stone_z_1_displacement))}
br_r_stone_z_1_sensed r_stone_z_1_sensed 0 V={-(157.9136704174297)*(v(r_stone_z_1_cap_plus)-v(r_stone_z_1_cap_minus))/(v(r_stone_z_1_cap_plus)+v(r_stone_z_1_cap_minus))}
rr_r_stone_z_1_baseline r_stone_z_1_sensed r_stone_z_1_base 479999999.99999994
cr_r_stone_z_1_baseline r_stone_z_1_base 0 1.0000000000000001e-09
br_r_stone_z_1_sensor r_stone_z_1_hist_drive xy_xplus_zero V={v(xy_xplus_vsrc)*0.90000000000000002/3*tanh(0.94444444444444442*(v(r_stone_z_1_sensed)-v(r_stone_z_1_base)))}
rr_r_stone_z_1_output r_stone_z_1_hist_drive r_stone_z_1_hist 200
rr_r_stone_z_1_load r_stone_z_1_hist xy_xplus_zero 2000000
Br_r_stone_z_1_pickup r_stone_z_1_emf xy_xplus_mid V={v(r_stone_z_1_sensed)*0.1*v(xy_xplus_vsrc)/3}
Rr_r_stone_z_1_feed r_stone_z_1_emf r_stone_z_1_tap 200.0
Cr_r_stone_z_1_tap r_stone_z_1_tap 0 5e-14
Rr_r_stone_z_1_bridge r_stone_z_1_tap r_stone_z_center 100000.0
Br_r_stone_z_1_read r_stone_z_1_port_drive xy_xplus_zero V={v(xy_xplus_vsrc)*0.9/3*tanh(9.4444444444444429*v(r_stone_z_1_tap,r_stone_z_center))}
Rr_r_stone_z_1_rdout r_stone_z_1_port_drive r_stone_z_1_port 200.0
Rr_r_stone_z_1_rdload r_stone_z_1_port xy_xplus_zero 2000000.0
Rr_sum1 r_stone_z_1_hist xy_xplus_hist 10000
cr_r_stone_z_2_displacement r_stone_z_2_displacement 0 1.0000000000000001e-09
br_r_stone_z_2_displacement 0 r_stone_z_2_displacement I={6.2831853071795858e-06*v(r_stone_z_2_velocity)}
cr_r_stone_z_2_velocity r_stone_z_2_velocity 0 1.0000000000000001e-09
br_r_stone_z_2_velocity 0 r_stone_z_2_velocity I={-6.2831853071795858e-06*(v(r_stone_z_2_displacement)+2*v(r_stone_z_2_velocity))-3.9788735772973844e-08*v(r_stone_z_2_input)}
br_r_stone_z_2_cap_plus r_stone_z_2_cap_plus 0 V={1/(1-v(r_stone_z_2_displacement))}
br_r_stone_z_2_cap_minus r_stone_z_2_cap_minus 0 V={1/(1+v(r_stone_z_2_displacement))}
br_r_stone_z_2_sensed r_stone_z_2_sensed 0 V={-(157.9136704174297)*(v(r_stone_z_2_cap_plus)-v(r_stone_z_2_cap_minus))/(v(r_stone_z_2_cap_plus)+v(r_stone_z_2_cap_minus))}
rr_r_stone_z_2_baseline r_stone_z_2_sensed r_stone_z_2_base 479999999.99999994
cr_r_stone_z_2_baseline r_stone_z_2_base 0 1.0000000000000001e-09
br_r_stone_z_2_sensor r_stone_z_2_hist_drive xy_xplus_zero V={v(xy_xplus_vsrc)*0.90000000000000002/3*tanh(0.94444444444444442*(v(r_stone_z_2_sensed)-v(r_stone_z_2_base)))}
rr_r_stone_z_2_output r_stone_z_2_hist_drive r_stone_z_2_hist 200
rr_r_stone_z_2_load r_stone_z_2_hist xy_xplus_zero 2000000
Br_r_stone_z_2_pickup r_stone_z_2_emf xy_xplus_mid V={v(r_stone_z_2_sensed)*0.1*v(xy_xplus_vsrc)/3}
Rr_r_stone_z_2_feed r_stone_z_2_emf r_stone_z_2_tap 200.0
Cr_r_stone_z_2_tap r_stone_z_2_tap 0 5e-14
Rr_r_stone_z_2_bridge r_stone_z_2_tap r_stone_z_center 100000.0
Br_r_stone_z_2_read r_stone_z_2_port_drive xy_xplus_zero V={v(xy_xplus_vsrc)*0.9/3*tanh(9.4444444444444429*v(r_stone_z_2_tap,r_stone_z_center))}
Rr_r_stone_z_2_rdout r_stone_z_2_port_drive r_stone_z_2_port 200.0
Rr_r_stone_z_2_rdload r_stone_z_2_port xy_xplus_zero 2000000.0
Rr_sum2 r_stone_z_2_hist xy_xplus_hist 10000
Rr_mon_p xy_xplus_p 0 2e6
Cr_mon_p xy_xplus_p 0 5e-14
Rr_mon_aqb xy_xplus_aqb xy_xplus_rail 2e6
Cr_mon_aqb xy_xplus_aqb 0 5e-14
Xg_xy_xminus xy_xminus_hist xy_xminus_p xy_xminus_vsrc xy_xminus_rail xy_xminus_rest xy_xminus_thr xy_xminus_por xy_xminus_aqb xy_xminus_mid xy_xminus_zero xy_xminus_p_at xy_xminus_n_at g0_sensor
Cl_center l_stone_z_center 0 5e-14
cl_l_stone_z_0_displacement l_stone_z_0_displacement 0 1.0000000000000001e-09
bl_l_stone_z_0_displacement 0 l_stone_z_0_displacement I={6.2831853071795858e-06*v(l_stone_z_0_velocity)}
cl_l_stone_z_0_velocity l_stone_z_0_velocity 0 1.0000000000000001e-09
bl_l_stone_z_0_velocity 0 l_stone_z_0_velocity I={-6.2831853071795858e-06*(v(l_stone_z_0_displacement)+2*v(l_stone_z_0_velocity))-3.9788735772973844e-08*v(l_stone_z_0_input)}
bl_l_stone_z_0_cap_plus l_stone_z_0_cap_plus 0 V={1/(1-v(l_stone_z_0_displacement))}
bl_l_stone_z_0_cap_minus l_stone_z_0_cap_minus 0 V={1/(1+v(l_stone_z_0_displacement))}
bl_l_stone_z_0_sensed l_stone_z_0_sensed 0 V={-(157.9136704174297)*(v(l_stone_z_0_cap_plus)-v(l_stone_z_0_cap_minus))/(v(l_stone_z_0_cap_plus)+v(l_stone_z_0_cap_minus))}
rl_l_stone_z_0_baseline l_stone_z_0_sensed l_stone_z_0_base 479999999.99999994
cl_l_stone_z_0_baseline l_stone_z_0_base 0 1.0000000000000001e-09
bl_l_stone_z_0_sensor l_stone_z_0_hist_drive xy_xminus_zero V={v(xy_xminus_vsrc)*0.90000000000000002/3*tanh(0.94444444444444442*(v(l_stone_z_0_sensed)-v(l_stone_z_0_base)))}
rl_l_stone_z_0_output l_stone_z_0_hist_drive l_stone_z_0_hist 200
rl_l_stone_z_0_load l_stone_z_0_hist xy_xminus_zero 2000000
Bl_l_stone_z_0_pickup l_stone_z_0_emf xy_xminus_mid V={v(l_stone_z_0_sensed)*0.1*v(xy_xminus_vsrc)/3}
Rl_l_stone_z_0_feed l_stone_z_0_emf l_stone_z_0_tap 200.0
Cl_l_stone_z_0_tap l_stone_z_0_tap 0 5e-14
Rl_l_stone_z_0_bridge l_stone_z_0_tap l_stone_z_center 100000.0
Bl_l_stone_z_0_read l_stone_z_0_port_drive xy_xminus_zero V={v(xy_xminus_vsrc)*0.9/3*tanh(9.4444444444444429*v(l_stone_z_0_tap,l_stone_z_center))}
Rl_l_stone_z_0_rdout l_stone_z_0_port_drive l_stone_z_0_port 200.0
Rl_l_stone_z_0_rdload l_stone_z_0_port xy_xminus_zero 2000000.0
Rl_sum0 l_stone_z_0_hist xy_xminus_hist 10000
cl_l_stone_z_1_displacement l_stone_z_1_displacement 0 1.0000000000000001e-09
bl_l_stone_z_1_displacement 0 l_stone_z_1_displacement I={6.2831853071795858e-06*v(l_stone_z_1_velocity)}
cl_l_stone_z_1_velocity l_stone_z_1_velocity 0 1.0000000000000001e-09
bl_l_stone_z_1_velocity 0 l_stone_z_1_velocity I={-6.2831853071795858e-06*(v(l_stone_z_1_displacement)+2*v(l_stone_z_1_velocity))-3.9788735772973844e-08*v(l_stone_z_1_input)}
bl_l_stone_z_1_cap_plus l_stone_z_1_cap_plus 0 V={1/(1-v(l_stone_z_1_displacement))}
bl_l_stone_z_1_cap_minus l_stone_z_1_cap_minus 0 V={1/(1+v(l_stone_z_1_displacement))}
bl_l_stone_z_1_sensed l_stone_z_1_sensed 0 V={-(157.9136704174297)*(v(l_stone_z_1_cap_plus)-v(l_stone_z_1_cap_minus))/(v(l_stone_z_1_cap_plus)+v(l_stone_z_1_cap_minus))}
rl_l_stone_z_1_baseline l_stone_z_1_sensed l_stone_z_1_base 479999999.99999994
cl_l_stone_z_1_baseline l_stone_z_1_base 0 1.0000000000000001e-09
bl_l_stone_z_1_sensor l_stone_z_1_hist_drive xy_xminus_zero V={v(xy_xminus_vsrc)*0.90000000000000002/3*tanh(0.94444444444444442*(v(l_stone_z_1_sensed)-v(l_stone_z_1_base)))}
rl_l_stone_z_1_output l_stone_z_1_hist_drive l_stone_z_1_hist 200
rl_l_stone_z_1_load l_stone_z_1_hist xy_xminus_zero 2000000
Bl_l_stone_z_1_pickup l_stone_z_1_emf xy_xminus_mid V={v(l_stone_z_1_sensed)*0.1*v(xy_xminus_vsrc)/3}
Rl_l_stone_z_1_feed l_stone_z_1_emf l_stone_z_1_tap 200.0
Cl_l_stone_z_1_tap l_stone_z_1_tap 0 5e-14
Rl_l_stone_z_1_bridge l_stone_z_1_tap l_stone_z_center 100000.0
Bl_l_stone_z_1_read l_stone_z_1_port_drive xy_xminus_zero V={v(xy_xminus_vsrc)*0.9/3*tanh(9.4444444444444429*v(l_stone_z_1_tap,l_stone_z_center))}
Rl_l_stone_z_1_rdout l_stone_z_1_port_drive l_stone_z_1_port 200.0
Rl_l_stone_z_1_rdload l_stone_z_1_port xy_xminus_zero 2000000.0
Rl_sum1 l_stone_z_1_hist xy_xminus_hist 10000
cl_l_stone_z_2_displacement l_stone_z_2_displacement 0 1.0000000000000001e-09
bl_l_stone_z_2_displacement 0 l_stone_z_2_displacement I={6.2831853071795858e-06*v(l_stone_z_2_velocity)}
cl_l_stone_z_2_velocity l_stone_z_2_velocity 0 1.0000000000000001e-09
bl_l_stone_z_2_velocity 0 l_stone_z_2_velocity I={-6.2831853071795858e-06*(v(l_stone_z_2_displacement)+2*v(l_stone_z_2_velocity))-3.9788735772973844e-08*v(l_stone_z_2_input)}
bl_l_stone_z_2_cap_plus l_stone_z_2_cap_plus 0 V={1/(1-v(l_stone_z_2_displacement))}
bl_l_stone_z_2_cap_minus l_stone_z_2_cap_minus 0 V={1/(1+v(l_stone_z_2_displacement))}
bl_l_stone_z_2_sensed l_stone_z_2_sensed 0 V={-(157.9136704174297)*(v(l_stone_z_2_cap_plus)-v(l_stone_z_2_cap_minus))/(v(l_stone_z_2_cap_plus)+v(l_stone_z_2_cap_minus))}
rl_l_stone_z_2_baseline l_stone_z_2_sensed l_stone_z_2_base 479999999.99999994
cl_l_stone_z_2_baseline l_stone_z_2_base 0 1.0000000000000001e-09
bl_l_stone_z_2_sensor l_stone_z_2_hist_drive xy_xminus_zero V={v(xy_xminus_vsrc)*0.90000000000000002/3*tanh(0.94444444444444442*(v(l_stone_z_2_sensed)-v(l_stone_z_2_base)))}
rl_l_stone_z_2_output l_stone_z_2_hist_drive l_stone_z_2_hist 200
rl_l_stone_z_2_load l_stone_z_2_hist xy_xminus_zero 2000000
Bl_l_stone_z_2_pickup l_stone_z_2_emf xy_xminus_mid V={v(l_stone_z_2_sensed)*0.1*v(xy_xminus_vsrc)/3}
Rl_l_stone_z_2_feed l_stone_z_2_emf l_stone_z_2_tap 200.0
Cl_l_stone_z_2_tap l_stone_z_2_tap 0 5e-14
Rl_l_stone_z_2_bridge l_stone_z_2_tap l_stone_z_center 100000.0
Bl_l_stone_z_2_read l_stone_z_2_port_drive xy_xminus_zero V={v(xy_xminus_vsrc)*0.9/3*tanh(9.4444444444444429*v(l_stone_z_2_tap,l_stone_z_center))}
Rl_l_stone_z_2_rdout l_stone_z_2_port_drive l_stone_z_2_port 200.0
Rl_l_stone_z_2_rdload l_stone_z_2_port xy_xminus_zero 2000000.0
Rl_sum2 l_stone_z_2_hist xy_xminus_hist 10000
Rl_mon_p xy_xminus_p 0 2e6
Cl_mon_p xy_xminus_p 0 5e-14
Rl_mon_aqb xy_xminus_aqb xy_xminus_rail 2e6
Cl_mon_aqb xy_xminus_aqb 0 5e-14
.subckt sigma_bias vsrc rail rest vthr mid por reverse_iref_n
vreverse_src vsrc 0 DC 3.0
rreverse_int vsrc rail 1
creverse_dec rail 0 1e-05
rreverse_vrestt rail rest 1000
rreverse_vrestb rest 0 500
creverse_vrestc rest 0 1e-05
rreverse_vrest_rf_top vsrc reverse_vrest_rf 1000
rreverse_vrest_rf_bottom reverse_vrest_rf 0 500
creverse_vrest_rf reverse_vrest_rf 0 1e-05
cpar_reverse_vrest_rf reverse_vrest_rf 0 5e-14
rreverse_vthet rail reverse_vthe 2000
rreverse_vtheb reverse_vthe 0 1800
creverse_vthec reverse_vthe 0 1e-05
rreverse_vthrt rail vthr 2400
rreverse_vthrb vthr 0 1500
creverse_vthrc vthr 0 1e-05
rreverse_vmidt rail mid 2000
rreverse_vmidb mid 0 2000
creverse_vmidc mid 0 1e-05
rreverse_porr rail reverse_porc 2.2e+06
creverse_porc reverse_porc 0 1e-06
rreverse_porra reverse_porc reverse_porx 1e+06
rreverse_porrf reverse_por_ok reverse_porx 4e+06
nreverse_pori1p por reverse_porx rail vsrc pch W=2.4e-06 L=5e-07
nreverse_pori1n por reverse_porx 0 0 nch W=1.2e-06 L=5e-07
nreverse_pori2p reverse_por_ok por rail vsrc pch W=2.4e-06 L=5e-07
nreverse_pori2n reverse_por_ok por 0 0 nch W=1.2e-06 L=5e-07
rreverse_iref rail reverse_iref_n 2.2e+06
nreverse_irefd reverse_iref_n reverse_iref_n 0 0 nch W=4e-06 L=4e-06
rreverse_istep rail reverse_istep_n 5.6e+07
nreverse_istepd reverse_istep_n reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_irefm reverse_irefp_n reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_irefpd reverse_irefp_n reverse_irefp_n rail vsrc pch W=4e-06 L=4e-06
rreverse_ilim rail reverse_ilim_n 1.85e+06
nreverse_ilimd reverse_ilim_n reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_ilimm reverse_ilimp_n reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_ilimpd reverse_ilimp_n reverse_ilimp_n rail vsrc pch W=4e-06 L=4e-06
vreverse_yaw_vzero reverse_yaw_vzero 0 DC 1.9
cpar_reverse_ilim_n reverse_ilim_n 0 5e-14
cpar_reverse_ilimp_n reverse_ilimp_n 0 5e-14
cpar_reverse_iref_n reverse_iref_n 0 5e-14
cpar_reverse_irefp_n reverse_irefp_n 0 5e-14
cpar_reverse_istep_n reverse_istep_n 0 5e-14
cpar_reverse_por_hold por 0 5e-14
cpar_reverse_por_ok reverse_por_ok 0 5e-14
cpar_reverse_porc reverse_porc 0 5e-14
cpar_reverse_porx reverse_porx 0 5e-14
cpar_reverse_vdd rail 0 5e-14
cpar_reverse_vmid mid 0 5e-14
cpar_reverse_vrest rest 0 5e-14
cpar_reverse_vthe reverse_vthe 0 5e-14
cpar_reverse_vthr vthr 0 5e-14
.ends sigma_bias
.subckt sigma_dual rail vsrc rest vthr mid por reverse_iref_n xplus_aqb xminus_aqb space_plus space_minus space_div sigma_q sigma_p sigma_vm sigma_r_q sigma_r_p sigma_r_vm
creverse_full_spwc1 space_plus 0 5e-9
rreverse_full_spwl1 space_plus mid 1e+06
nreverse_full_spwi1_refn reverse_full_spwi1_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_spwi1_refp reverse_full_spwi1_local_p reverse_full_spwi1_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_spwi1_eni_p reverse_full_spwi1_ena xplus_aqb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_spwi1_eni_n reverse_full_spwi1_ena xplus_aqb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_spwi1_cp space_plus reverse_full_spwi1_cg rail vsrc pch W=2e-06 L=4e-06
nreverse_full_spwi1_bias reverse_full_spwi1_local_p xplus_aqb reverse_full_spwi1_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_spwi1_off reverse_full_spwi1_cg reverse_full_spwi1_ena rail vsrc pch W=2.4e-06 L=1e-06
creverse_full_spwc2 space_minus 0 5e-9
rreverse_full_spwl2 space_minus mid 1e+06
nreverse_full_spwi2_refn reverse_full_spwi2_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_spwi2_refp reverse_full_spwi2_local_p reverse_full_spwi2_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_spwi2_eni_p reverse_full_spwi2_ena xminus_aqb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_spwi2_eni_n reverse_full_spwi2_ena xminus_aqb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_spwi2_cp space_minus reverse_full_spwi2_cg rail vsrc pch W=2e-06 L=4e-06
nreverse_full_spwi2_bias reverse_full_spwi2_local_p xminus_aqb reverse_full_spwi2_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_spwi2_off reverse_full_spwi2_cg reverse_full_spwi2_ena rail vsrc pch W=2.4e-06 L=1e-06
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
nreverse_full_sgw12f_op_abp reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_abn reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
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
nreverse_full_sgw12f_ota_m1 reverse_full_sgw12f_ota_d1 space_plus reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12f_ota_m2 sigma_vm space_div reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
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
cpar_reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aqb 0 5e-14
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
cpar_reverse_full_spwi1_cg reverse_full_spwi1_cg 0 5e-14
cpar_reverse_full_spwi1_ena reverse_full_spwi1_ena 0 5e-14
cpar_reverse_full_spwi1_local_p reverse_full_spwi1_local_p 0 5e-14
cpar_reverse_full_spwi2_cg reverse_full_spwi2_cg 0 5e-14
cpar_reverse_full_spwi2_ena reverse_full_spwi2_ena 0 5e-14
cpar_reverse_full_spwi2_local_p reverse_full_spwi2_local_p 0 5e-14
cpar_reverse_full_spws12 space_div 0 5e-14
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
nreverse_full_sgw12r_op_abp reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_abn reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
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
nreverse_full_sgw12r_ota_m1 reverse_full_sgw12r_ota_d1 space_div reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12r_ota_m2 sigma_r_vm space_plus reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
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
cpar_reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aqb 0 5e-14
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
rreverse_full_spwrt12 space_div space_minus 800000
.ends sigma_dual
.subckt sigma_dual_e rail vsrc rest vthr mid por reverse_iref_n xplus_aqb xminus_aqb space_plus space_minus space_div sigma_q sigma_p sigma_vm sigma_r_q sigma_r_p sigma_r_vm reverse_full_sgw12f_op_aqb reverse_full_sgw12r_op_aqb
creverse_full_spwc1 space_plus 0 5e-9
rreverse_full_spwl1 space_plus mid 1e+06
nreverse_full_spwi1_refn reverse_full_spwi1_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_spwi1_refp reverse_full_spwi1_local_p reverse_full_spwi1_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_spwi1_eni_p reverse_full_spwi1_ena xplus_aqb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_spwi1_eni_n reverse_full_spwi1_ena xplus_aqb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_spwi1_cp space_plus reverse_full_spwi1_cg rail vsrc pch W=2e-06 L=4e-06
nreverse_full_spwi1_bias reverse_full_spwi1_local_p xplus_aqb reverse_full_spwi1_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_spwi1_off reverse_full_spwi1_cg reverse_full_spwi1_ena rail vsrc pch W=2.4e-06 L=1e-06
creverse_full_spwc2 space_minus 0 5e-9
rreverse_full_spwl2 space_minus mid 1e+06
nreverse_full_spwi2_refn reverse_full_spwi2_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_spwi2_refp reverse_full_spwi2_local_p reverse_full_spwi2_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_spwi2_eni_p reverse_full_spwi2_ena xminus_aqb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_spwi2_eni_n reverse_full_spwi2_ena xminus_aqb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_spwi2_cp space_minus reverse_full_spwi2_cg rail vsrc pch W=2e-06 L=4e-06
nreverse_full_spwi2_bias reverse_full_spwi2_local_p xminus_aqb reverse_full_spwi2_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_spwi2_off reverse_full_spwi2_cg reverse_full_spwi2_ena rail vsrc pch W=2.4e-06 L=1e-06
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
nreverse_full_sgw12f_op_abp reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_abn reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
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
nreverse_full_sgw12f_ota_m1 reverse_full_sgw12f_ota_d1 space_plus reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12f_ota_m2 sigma_vm space_div reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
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
cpar_reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aqb 0 5e-14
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
cpar_reverse_full_spwi1_cg reverse_full_spwi1_cg 0 5e-14
cpar_reverse_full_spwi1_ena reverse_full_spwi1_ena 0 5e-14
cpar_reverse_full_spwi1_local_p reverse_full_spwi1_local_p 0 5e-14
cpar_reverse_full_spwi2_cg reverse_full_spwi2_cg 0 5e-14
cpar_reverse_full_spwi2_ena reverse_full_spwi2_ena 0 5e-14
cpar_reverse_full_spwi2_local_p reverse_full_spwi2_local_p 0 5e-14
cpar_reverse_full_spws12 space_div 0 5e-14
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
nreverse_full_sgw12r_op_abp reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_abn reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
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
nreverse_full_sgw12r_ota_m1 reverse_full_sgw12r_ota_d1 space_div reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12r_ota_m2 sigma_r_vm space_plus reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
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
cpar_reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aqb 0 5e-14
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
rreverse_full_spwrt12 space_div space_minus 800000
.ends sigma_dual_e
.subckt sigma_dual_open rail vsrc rest vthr mid por reverse_iref_n xplus_aqb xminus_aqb space_plus space_minus space_div sigma_q sigma_p sigma_vm sigma_r_q sigma_r_p sigma_r_vm
creverse_full_spwc1 space_plus 0 5e-9
rreverse_full_spwl1 space_plus mid 1e+06
nreverse_full_spwi1_refn reverse_full_spwi1_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_spwi1_refp reverse_full_spwi1_local_p reverse_full_spwi1_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_spwi1_eni_p reverse_full_spwi1_ena xplus_aqb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_spwi1_eni_n reverse_full_spwi1_ena xplus_aqb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_spwi1_cp space_plus reverse_full_spwi1_cg rail vsrc pch W=2e-06 L=4e-06
nreverse_full_spwi1_bias reverse_full_spwi1_local_p xplus_aqb reverse_full_spwi1_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_spwi1_off reverse_full_spwi1_cg reverse_full_spwi1_ena rail vsrc pch W=2.4e-06 L=1e-06
creverse_full_spwc2 space_minus 0 5e-9
rreverse_full_spwl2 space_minus mid 1e+06
nreverse_full_spwi2_refn reverse_full_spwi2_local_p reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_full_spwi2_refp reverse_full_spwi2_local_p reverse_full_spwi2_local_p rail vsrc pch W=4e-06 L=4e-06
nreverse_full_spwi2_eni_p reverse_full_spwi2_ena xminus_aqb rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_spwi2_eni_n reverse_full_spwi2_ena xminus_aqb 0 0 nch W=1.2e-06 L=5e-07
nreverse_full_spwi2_cp space_minus reverse_full_spwi2_cg rail vsrc pch W=2e-06 L=4e-06
nreverse_full_spwi2_bias reverse_full_spwi2_local_p xminus_aqb reverse_full_spwi2_cg vsrc pch W=1.2e-06 L=1e-06
nreverse_full_spwi2_off reverse_full_spwi2_cg reverse_full_spwi2_ena rail vsrc pch W=2.4e-06 L=1e-06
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
nreverse_full_sgw12f_op_abp reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12f_op_abn reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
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
nreverse_full_sgw12f_ota_m1 reverse_full_sgw12f_ota_d1 space_plus reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12f_ota_m2 sigma_vm space_div reverse_full_sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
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
cpar_reverse_full_sgw12f_op_aqb reverse_full_sgw12f_op_aqb 0 5e-14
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
cpar_reverse_full_spwi1_cg reverse_full_spwi1_cg 0 5e-14
cpar_reverse_full_spwi1_ena reverse_full_spwi1_ena 0 5e-14
cpar_reverse_full_spwi1_local_p reverse_full_spwi1_local_p 0 5e-14
cpar_reverse_full_spwi2_cg reverse_full_spwi2_cg 0 5e-14
cpar_reverse_full_spwi2_ena reverse_full_spwi2_ena 0 5e-14
cpar_reverse_full_spwi2_local_p reverse_full_spwi2_local_p 0 5e-14
cpar_reverse_full_spws12 space_div 0 5e-14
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
nreverse_full_sgw12r_op_abp reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aq rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_sgw12r_op_abn reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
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
nreverse_full_sgw12r_ota_m1 reverse_full_sgw12r_ota_d1 space_div reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
nreverse_full_sgw12r_ota_m2 sigma_r_vm space_plus reverse_full_sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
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
cpar_reverse_full_sgw12r_op_aqb reverse_full_sgw12r_op_aqb 0 5e-14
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
.ends sigma_dual_open
.subckt pulse_inv pin pout rail vsrc
nreverse_full_pn_drive_eni_p pout pin rail vsrc pch W=2.4e-06 L=5e-07
nreverse_full_pn_drive_eni_n pout pin 0 0 nch W=1.2e-06 L=5e-07
cpar_pout pout 0 5e-14
.ends pulse_inv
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
Xbias_full src_full rail_full rest_full thr_full mid_full por_full iref_full sigma_bias
Xs_full rail_full src_full rest_full thr_full mid_full por_full iref_full xy_xplus_aqb xy_xminus_aqb plus_full minus_full div_full q_f_full p_f_full vm_f_full q_r_full p_r_full vm_r_full sf_aqb sr_aqb sigma_dual_e
Xinv_f_full p_f_full pb_f_full rail_full src_full pulse_inv
Xload_f_full pb_f_full rail_full src_full mid_full iref_full load_f_full load_driver
Xinv_r_full p_r_full pb_r_full rail_full src_full pulse_inv
Xload_r_full pb_r_full rail_full src_full mid_full iref_full load_r_full load_driver
Xbias_open src_open rail_open rest_open thr_open mid_open por_open iref_open sigma_bias
Xs_open rail_open src_open rest_open thr_open mid_open por_open iref_open xy_xplus_aqb xy_xminus_aqb plus_open minus_open div_open q_f_open p_f_open vm_f_open q_r_open p_r_open vm_r_open sigma_dual_open
Xinv_f_open p_f_open pb_f_open rail_open src_open pulse_inv
Xload_f_open pb_f_open rail_open src_open mid_open iref_open load_f_open load_driver
Xinv_r_open p_r_open pb_r_open rail_open src_open pulse_inv
Xload_r_open pb_r_open rail_open src_open mid_open iref_open load_r_open load_driver
Xbias_restored src_restored rail_restored rest_restored thr_restored mid_restored por_restored iref_restored sigma_bias
Xs_restored rail_restored src_restored rest_restored thr_restored mid_restored por_restored iref_restored xy_xplus_aqb xy_xminus_aqb plus_restored minus_restored div_restored q_f_restored p_f_restored vm_f_restored q_r_restored p_r_restored vm_r_restored sigma_dual
Xinv_f_restored p_f_restored pb_f_restored rail_restored src_restored pulse_inv
Xload_f_restored pb_f_restored rail_restored src_restored mid_restored iref_restored load_f_restored load_driver
Xinv_r_restored p_r_restored pb_r_restored rail_restored src_restored pulse_inv
Xload_r_restored pb_r_restored rail_restored src_restored mid_restored iref_restored load_r_restored load_driver
.subckt theta_bias vsrc rail rest vthr mid por reverse_iref_n reverse_irefp_n
vreverse_src vsrc 0 DC 3.0
rreverse_int vsrc rail 1
creverse_dec rail 0 1e-05
rreverse_vrestt rail rest 1000
rreverse_vrestb rest 0 500
creverse_vrestc rest 0 1e-05
rreverse_vrest_rf_top vsrc reverse_vrest_rf 1000
rreverse_vrest_rf_bottom reverse_vrest_rf 0 500
creverse_vrest_rf reverse_vrest_rf 0 1e-05
cpar_reverse_vrest_rf reverse_vrest_rf 0 5e-14
rreverse_vthet rail reverse_vthe 2000
rreverse_vtheb reverse_vthe 0 1800
creverse_vthec reverse_vthe 0 1e-05
rreverse_vthrt rail vthr 2400
rreverse_vthrb vthr 0 1500
creverse_vthrc vthr 0 1e-05
rreverse_vmidt rail mid 2000
rreverse_vmidb mid 0 2000
creverse_vmidc mid 0 1e-05
rreverse_porr rail reverse_porc 2.2e+06
creverse_porc reverse_porc 0 1e-06
rreverse_porra reverse_porc reverse_porx 1e+06
rreverse_porrf reverse_por_ok reverse_porx 4e+06
nreverse_pori1p por reverse_porx rail vsrc pch W=2.4e-06 L=5e-07
nreverse_pori1n por reverse_porx 0 0 nch W=1.2e-06 L=5e-07
nreverse_pori2p reverse_por_ok por rail vsrc pch W=2.4e-06 L=5e-07
nreverse_pori2n reverse_por_ok por 0 0 nch W=1.2e-06 L=5e-07
rreverse_iref rail reverse_iref_n 2.2e+06
nreverse_irefd reverse_iref_n reverse_iref_n 0 0 nch W=4e-06 L=4e-06
rreverse_istep rail reverse_istep_n 5.6e+07
nreverse_istepd reverse_istep_n reverse_istep_n 0 0 nch W=4e-06 L=4e-06
nreverse_irefm reverse_irefp_n reverse_iref_n 0 0 nch W=4e-06 L=4e-06
nreverse_irefpd reverse_irefp_n reverse_irefp_n rail vsrc pch W=4e-06 L=4e-06
rreverse_ilim rail reverse_ilim_n 1.85e+06
nreverse_ilimd reverse_ilim_n reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_ilimm reverse_ilimp_n reverse_ilim_n 0 0 nch W=4e-06 L=4e-06
nreverse_ilimpd reverse_ilimp_n reverse_ilimp_n rail vsrc pch W=4e-06 L=4e-06
vreverse_yaw_vzero reverse_yaw_vzero 0 DC 1.9
cpar_reverse_ilim_n reverse_ilim_n 0 5e-14
cpar_reverse_ilimp_n reverse_ilimp_n 0 5e-14
cpar_reverse_iref_n reverse_iref_n 0 5e-14
cpar_reverse_irefp_n reverse_irefp_n 0 5e-14
cpar_reverse_istep_n reverse_istep_n 0 5e-14
cpar_reverse_por_hold por 0 5e-14
cpar_reverse_por_ok reverse_por_ok 0 5e-14
cpar_reverse_porc reverse_porc 0 5e-14
cpar_reverse_porx reverse_porx 0 5e-14
cpar_reverse_vdd rail 0 5e-14
cpar_reverse_vmid mid 0 5e-14
cpar_reverse_vrest rest 0 5e-14
cpar_reverse_vthe reverse_vthe 0 5e-14
cpar_reverse_vthr vthr 0 5e-14
.ends theta_bias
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
.subckt theta_core_e a b rail h1 h2 tm trip tq load mid rest vsrc vthr por reverse_iref_n reverse_full_pn_op_aq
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
.ends theta_core_e
.subckt theta_isolated a b rail h1 h2 tm trip tq load mid rest vsrc vthr por reverse_iref_n
nreverse_full_hp_sw reverse_full_hp_sd a rail vsrc pch W=4e-06 L=5e-07
rreverse_full_hp_rr reverse_full_hp_sd h1 100000
creverse_full_hp_c1 h1 0 8e-8
rreverse_full_hp_r2 h1 h2 1e+06
creverse_full_hp_c2 h2 0 3.76e-8
rreverse_full_hp_rl h2 0 4.7e+06
nreverse_full_pn_st_mh reverse_full_pn_mi 0 reverse_full_pn_st_x 0 nch W=2e-06 L=4e-06
nread_dummy 0 h2 0 0 nch W=2e-06 L=4e-06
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
.ends theta_isolated
Xbias_f_ab src_f_ab rail_f_ab rest_f_ab thr_f_ab mid_f_ab por_f_ab iref_f_ab irefp_f_ab theta_bias
Xtheta_f_ab xy_xplus_aqb xy_xminus_p rail_f_ab h1_f_ab h2_f_ab tm_f_ab trip_f_ab tq_f_ab load_f_ab mid_f_ab rest_f_ab src_f_ab thr_f_ab por_f_ab iref_f_ab tf_aq theta_core_e
Xbias_f_aonly src_f_aonly rail_f_aonly rest_f_aonly thr_f_aonly mid_f_aonly por_f_aonly iref_f_aonly irefp_f_aonly theta_bias
ndummy_b_f_aonly 0 xy_xminus_p 0 0 nch W=4e-06 L=1e-06
Xtheta_f_aonly xy_xplus_aqb 0 rail_f_aonly h1_f_aonly h2_f_aonly tm_f_aonly trip_f_aonly tq_f_aonly load_f_aonly mid_f_aonly rest_f_aonly src_f_aonly thr_f_aonly por_f_aonly iref_f_aonly theta_core
Xbias_f_bonly src_f_bonly rail_f_bonly rest_f_bonly thr_f_bonly mid_f_bonly por_f_bonly iref_f_bonly irefp_f_bonly theta_bias
ndummy_a_f_bonly rail_f_bonly xy_xplus_aqb rail_f_bonly src_f_bonly pch W=4e-06 L=5e-07
Xtheta_f_bonly rail_f_bonly xy_xminus_p rail_f_bonly h1_f_bonly h2_f_bonly tm_f_bonly trip_f_bonly tq_f_bonly load_f_bonly mid_f_bonly rest_f_bonly src_f_bonly thr_f_bonly por_f_bonly iref_f_bonly theta_core
Xbias_f_neither src_f_neither rail_f_neither rest_f_neither thr_f_neither mid_f_neither por_f_neither iref_f_neither irefp_f_neither theta_bias
ndummy_a_f_neither rail_f_neither xy_xplus_aqb rail_f_neither src_f_neither pch W=4e-06 L=5e-07
ndummy_b_f_neither 0 xy_xminus_p 0 0 nch W=4e-06 L=1e-06
Xtheta_f_neither rail_f_neither 0 rail_f_neither h1_f_neither h2_f_neither tm_f_neither trip_f_neither tq_f_neither load_f_neither mid_f_neither rest_f_neither src_f_neither thr_f_neither por_f_neither iref_f_neither theta_core
Xbias_f_cut src_f_cut rail_f_cut rest_f_cut thr_f_cut mid_f_cut por_f_cut iref_f_cut irefp_f_cut theta_bias
Xtheta_f_cut xy_xplus_aqb xy_xminus_p rail_f_cut h1_f_cut h2_f_cut tm_f_cut trip_f_cut tq_f_cut load_f_cut mid_f_cut rest_f_cut src_f_cut thr_f_cut por_f_cut iref_f_cut theta_isolated
Xbias_f_restored src_f_restored rail_f_restored rest_f_restored thr_f_restored mid_f_restored por_f_restored iref_f_restored irefp_f_restored theta_bias
Xtheta_f_restored xy_xplus_aqb xy_xminus_p rail_f_restored h1_f_restored h2_f_restored tm_f_restored trip_f_restored tq_f_restored theta_load_f_restored mid_f_restored rest_f_restored src_f_restored thr_f_restored por_f_restored iref_f_restored theta_core
Xbias_r_ab src_r_ab rail_r_ab rest_r_ab thr_r_ab mid_r_ab por_r_ab iref_r_ab irefp_r_ab theta_bias
Xtheta_r_ab xy_xminus_aqb xy_xplus_p rail_r_ab h1_r_ab h2_r_ab tm_r_ab trip_r_ab tq_r_ab load_r_ab mid_r_ab rest_r_ab src_r_ab thr_r_ab por_r_ab iref_r_ab tr_aq theta_core_e
Xbias_r_aonly src_r_aonly rail_r_aonly rest_r_aonly thr_r_aonly mid_r_aonly por_r_aonly iref_r_aonly irefp_r_aonly theta_bias
ndummy_b_r_aonly 0 xy_xplus_p 0 0 nch W=4e-06 L=1e-06
Xtheta_r_aonly xy_xminus_aqb 0 rail_r_aonly h1_r_aonly h2_r_aonly tm_r_aonly trip_r_aonly tq_r_aonly load_r_aonly mid_r_aonly rest_r_aonly src_r_aonly thr_r_aonly por_r_aonly iref_r_aonly theta_core
Xbias_r_bonly src_r_bonly rail_r_bonly rest_r_bonly thr_r_bonly mid_r_bonly por_r_bonly iref_r_bonly irefp_r_bonly theta_bias
ndummy_a_r_bonly rail_r_bonly xy_xminus_aqb rail_r_bonly src_r_bonly pch W=4e-06 L=5e-07
Xtheta_r_bonly rail_r_bonly xy_xplus_p rail_r_bonly h1_r_bonly h2_r_bonly tm_r_bonly trip_r_bonly tq_r_bonly load_r_bonly mid_r_bonly rest_r_bonly src_r_bonly thr_r_bonly por_r_bonly iref_r_bonly theta_core
Xbias_r_neither src_r_neither rail_r_neither rest_r_neither thr_r_neither mid_r_neither por_r_neither iref_r_neither irefp_r_neither theta_bias
ndummy_a_r_neither rail_r_neither xy_xminus_aqb rail_r_neither src_r_neither pch W=4e-06 L=5e-07
ndummy_b_r_neither 0 xy_xplus_p 0 0 nch W=4e-06 L=1e-06
Xtheta_r_neither rail_r_neither 0 rail_r_neither h1_r_neither h2_r_neither tm_r_neither trip_r_neither tq_r_neither load_r_neither mid_r_neither rest_r_neither src_r_neither thr_r_neither por_r_neither iref_r_neither theta_core
Xbias_r_cut src_r_cut rail_r_cut rest_r_cut thr_r_cut mid_r_cut por_r_cut iref_r_cut irefp_r_cut theta_bias
Xtheta_r_cut xy_xminus_aqb xy_xplus_p rail_r_cut h1_r_cut h2_r_cut tm_r_cut trip_r_cut tq_r_cut load_r_cut mid_r_cut rest_r_cut src_r_cut thr_r_cut por_r_cut iref_r_cut theta_isolated
Xbias_r_restored src_r_restored rail_r_restored rest_r_restored thr_r_restored mid_r_restored por_r_restored iref_r_restored irefp_r_restored theta_bias
Xtheta_r_restored xy_xminus_aqb xy_xplus_p rail_r_restored h1_r_restored h2_r_restored tm_r_restored trip_r_restored tq_r_restored theta_load_r_restored mid_r_restored rest_r_restored src_r_restored thr_r_restored por_r_restored iref_r_restored theta_core
.subckt cdir185 fr_vsrc fr_vdd fr_vrest fr_vthr fr_vmid fr_por_hold fr_iref_n fr_full_sgw12f_op_aqb fr_full_sgw12r_op_aqb fr_full_pn_op_aq fr_full_np_op_aq
nfr_full_cdw12f_hsf_sw fr_full_cdw12f_hsf_sd fr_full_sgw12f_op_aqb fr_vdd fr_vsrc pch W=4e-06 L=5e-07
rfr_full_cdw12f_hsf_rr fr_full_cdw12f_hsf_sd fr_full_cdw12f_hsf_h1 100000
cfr_full_cdw12f_hsf_c1 fr_full_cdw12f_hsf_h1 0 8e-8
rfr_full_cdw12f_hsf_r2 fr_full_cdw12f_hsf_h1 fr_full_cdw12f_hs 1e+06
cfr_full_cdw12f_hsf_c2 fr_full_cdw12f_hs 0 3.76e-8
rfr_full_cdw12f_hsf_rl fr_full_cdw12f_hs 0 4.7e+06
nfr_full_cdw12f_hcf_sw fr_full_cdw12f_hcf_sd fr_full_sgw12r_op_aqb fr_vdd fr_vsrc pch W=4e-06 L=5e-07
rfr_full_cdw12f_hcf_rr fr_full_cdw12f_hcf_sd fr_full_cdw12f_hcf_h1 100000
cfr_full_cdw12f_hcf_c1 fr_full_cdw12f_hcf_h1 0 8e-8
rfr_full_cdw12f_hcf_r2 fr_full_cdw12f_hcf_h1 fr_full_cdw12f_hc 1e+06
cfr_full_cdw12f_hcf_c2 fr_full_cdw12f_hc 0 3.76e-8
rfr_full_cdw12f_hcf_rl fr_full_cdw12f_hc 0 4.7e+06
cfr_full_cdw12f_cm fr_full_cdw12f_vm 0 7.5e-8
rfr_full_cdw12f_rm fr_full_cdw12f_vm fr_vrest 1e+06
rfr_full_cdw12f_kb fr_vdd fr_full_cdw12f_knb 1e+06
nfr_full_cdw12f_kmb fr_full_cdw12f_knb fr_full_cdw12f_knb 0 0 nch W=4e-06 L=4e-06
nfr_full_cdw12f_kmt fr_full_cdw12f_ktail fr_full_cdw12f_knb 0 0 nch W=4e-06 L=4e-06
nfr_full_cdw12f_km1 fr_full_cdw12f_kd1 fr_full_cdw12f_vm fr_full_cdw12f_ktail 0 nch W=4e-06 L=4e-06
nfr_full_cdw12f_km2 fr_full_cdw12f_ko1 fr_full_cdw12f_h fr_full_cdw12f_ktail 0 nch W=4e-06 L=4e-06
nfr_full_cdw12f_km3 fr_full_cdw12f_kd1 fr_full_cdw12f_kd1 fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_cdw12f_km4 fr_full_cdw12f_ko1 fr_full_cdw12f_kd1 fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_cdw12f_kporclamp fr_full_cdw12f_ko1 fr_por_hold 0 0 nch W=4e-06 L=1e-06
nfr_full_cdw12f_ki1p fr_full_cdw12f_qb fr_full_cdw12f_ko1 fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_ki1n fr_full_cdw12f_qb fr_full_cdw12f_ko1 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12f_ki2p fr_full_cdw12f_q fr_full_cdw12f_qb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_ki2n fr_full_cdw12f_q fr_full_cdw12f_qb 0 0 nch W=1.2e-06 L=5e-07
rfr_full_cdw12f_hra fr_full_cdw12f_h fr_vthr 1e+06
rfr_full_cdw12f_hrf fr_full_cdw12f_h fr_full_cdw12f_qb 1.9e+07
cfr_full_cdw12f_hc fr_full_cdw12f_h 0 1.05e-10
nfr_full_cdw12f_dis fr_full_cdw12f_vm fr_full_cdw12f_q fr_full_cdw12f_vmd 0 nch W=4e-06 L=1e-06
rfr_full_cdw12f_rdis fr_full_cdw12f_vmd fr_vrest 12000
nfr_full_cdw12f_rp fr_full_cdw12f_rt fr_full_cdw12f_qb fr_vdd fr_vsrc pch W=2e-06 L=1e-06
rfr_full_cdw12f_rrc fr_full_cdw12f_rt fr_full_cdw12f_rec 10000
cfr_full_cdw12f_rc fr_full_cdw12f_rec 0 5e-9
rfr_full_cdw12f_rr fr_full_cdw12f_rec 0 8.2e+06
nfr_full_cdw12f_sh1 fr_full_cdw12f_vm fr_full_cdw12f_rec fr_full_cdw12f_vms 0 nch W=2e-06 L=1e-06
nfr_full_cdw12f_sh2 fr_full_cdw12f_vms fr_full_cdw12f_qb fr_vrest 0 nch W=2e-06 L=1e-06
nfr_full_cdw12f_porh fr_full_cdw12f_h fr_por_hold fr_vthr 0 nch W=2e-06 L=1e-06
nfr_full_cdw12f_porm fr_full_cdw12f_vm fr_por_hold fr_vrest 0 nch W=2e-06 L=1e-06
nfr_full_cdw12f_op_tsw fr_full_cdw12f_op_tt fr_full_cdw12f_qb fr_vdd fr_vsrc pch W=2e-06 L=1e-06
rfr_full_cdw12f_op_trc fr_full_cdw12f_op_tt fr_full_cdw12f_op_at 10000
cfr_full_cdw12f_op_tc fr_full_cdw12f_op_at 0 5e-9
rfr_full_cdw12f_op_trl fr_full_cdw12f_op_at 0 2.2e+07
nfr_full_cdw12f_op_sh1p fr_full_cdw12f_op_an fr_full_cdw12f_op_at fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_op_sh1n fr_full_cdw12f_op_an fr_full_cdw12f_op_at 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12f_op_sh2p fr_full_cdw12f_op_aq fr_full_cdw12f_op_an fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_op_sh2n fr_full_cdw12f_op_aq fr_full_cdw12f_op_an 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12f_op_abp fr_full_cdw12f_op_aqb fr_full_cdw12f_op_aq fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_op_abn fr_full_cdw12f_op_aqb fr_full_cdw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rfr_full_cdw12f_op_dr fr_full_cdw12f_op_aq fr_full_cdw12f_op_ad 1e+06
cfr_full_cdw12f_op_dc fr_full_cdw12f_op_ad 0 1.65e-8
nfr_full_cdw12f_op_d2p fr_full_cdw12f_op_adn fr_full_cdw12f_op_ad fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_op_d2n fr_full_cdw12f_op_adn fr_full_cdw12f_op_ad 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12f_op_gpa fr_full_cdw12f_op_pb fr_full_cdw12f_op_aq fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_op_gpb fr_full_cdw12f_op_pb fr_full_cdw12f_op_adn fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
rfr_full_cdw12f_op_grpd fr_full_cdw12f_op_pb 0 1e+06
nfr_full_cdw12f_op_op fr_full_cdw12f_op_p fr_full_cdw12f_op_pb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_op_on fr_full_cdw12f_op_p fr_full_cdw12f_op_pb 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12f_st_mh fr_full_cdw12f_mi fr_full_cdw12f_hs fr_full_cdw12f_st_x 0 nch W=2e-06 L=4e-06
nfr_full_cdw12f_st_mp fr_full_cdw12f_st_x fr_full_pn_op_aq 0 0 nch W=4e-06 L=1e-06
nfr_full_cdw12f_rm_md fr_full_cdw12f_mi fr_full_cdw12f_mi fr_vdd fr_vsrc pch W=4e-06 L=2e-06
nfr_full_cdw12f_rm_mo fr_full_cdw12f_vm fr_full_cdw12f_mi fr_vdd fr_vsrc pch W=1e-06 L=8e-06
nfr_full_cdw12f_cbuf1_p fr_full_cdw12f_hcb fr_full_cdw12f_hc fr_vdd fr_vsrc pch W=8e-07 L=1.2e-05
nfr_full_cdw12f_cbuf1_n fr_full_cdw12f_hcb fr_full_cdw12f_hc 0 0 nch W=2.4e-06 L=1.2e-05
nfr_full_cdw12f_cbuf2_p fr_full_cdw12f_hcg fr_full_cdw12f_hcb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12f_cbuf2_n fr_full_cdw12f_hcg fr_full_cdw12f_hcb 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12f_kh fr_full_cdw12f_vm fr_full_cdw12f_hcg fr_full_cdw12f_kx 0 nch W=2e-06 L=4e-06
nfr_full_cdw12f_kp fr_full_cdw12f_kx fr_full_pn_op_aq fr_vrest 0 nch W=4e-06 L=1e-06
nfr_full_cdw12r_hsf_sw fr_full_cdw12r_hsf_sd fr_full_sgw12r_op_aqb fr_vdd fr_vsrc pch W=4e-06 L=5e-07
rfr_full_cdw12r_hsf_rr fr_full_cdw12r_hsf_sd fr_full_cdw12r_hsf_h1 100000
cfr_full_cdw12r_hsf_c1 fr_full_cdw12r_hsf_h1 0 8e-8
rfr_full_cdw12r_hsf_r2 fr_full_cdw12r_hsf_h1 fr_full_cdw12r_hs 1e+06
cfr_full_cdw12r_hsf_c2 fr_full_cdw12r_hs 0 3.76e-8
rfr_full_cdw12r_hsf_rl fr_full_cdw12r_hs 0 4.7e+06
nfr_full_cdw12r_hcf_sw fr_full_cdw12r_hcf_sd fr_full_sgw12f_op_aqb fr_vdd fr_vsrc pch W=4e-06 L=5e-07
rfr_full_cdw12r_hcf_rr fr_full_cdw12r_hcf_sd fr_full_cdw12r_hcf_h1 100000
cfr_full_cdw12r_hcf_c1 fr_full_cdw12r_hcf_h1 0 8e-8
rfr_full_cdw12r_hcf_r2 fr_full_cdw12r_hcf_h1 fr_full_cdw12r_hc 1e+06
cfr_full_cdw12r_hcf_c2 fr_full_cdw12r_hc 0 3.76e-8
rfr_full_cdw12r_hcf_rl fr_full_cdw12r_hc 0 4.7e+06
cfr_full_cdw12r_cm fr_full_cdw12r_vm 0 7.5e-8
rfr_full_cdw12r_rm fr_full_cdw12r_vm fr_vrest 1e+06
rfr_full_cdw12r_kb fr_vdd fr_full_cdw12r_knb 1e+06
nfr_full_cdw12r_kmb fr_full_cdw12r_knb fr_full_cdw12r_knb 0 0 nch W=4e-06 L=4e-06
nfr_full_cdw12r_kmt fr_full_cdw12r_ktail fr_full_cdw12r_knb 0 0 nch W=4e-06 L=4e-06
nfr_full_cdw12r_km1 fr_full_cdw12r_kd1 fr_full_cdw12r_vm fr_full_cdw12r_ktail 0 nch W=4e-06 L=4e-06
nfr_full_cdw12r_km2 fr_full_cdw12r_ko1 fr_full_cdw12r_h fr_full_cdw12r_ktail 0 nch W=4e-06 L=4e-06
nfr_full_cdw12r_km3 fr_full_cdw12r_kd1 fr_full_cdw12r_kd1 fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_cdw12r_km4 fr_full_cdw12r_ko1 fr_full_cdw12r_kd1 fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_cdw12r_kporclamp fr_full_cdw12r_ko1 fr_por_hold 0 0 nch W=4e-06 L=1e-06
nfr_full_cdw12r_ki1p fr_full_cdw12r_qb fr_full_cdw12r_ko1 fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_ki1n fr_full_cdw12r_qb fr_full_cdw12r_ko1 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12r_ki2p fr_full_cdw12r_q fr_full_cdw12r_qb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_ki2n fr_full_cdw12r_q fr_full_cdw12r_qb 0 0 nch W=1.2e-06 L=5e-07
rfr_full_cdw12r_hra fr_full_cdw12r_h fr_vthr 1e+06
rfr_full_cdw12r_hrf fr_full_cdw12r_h fr_full_cdw12r_qb 1.9e+07
cfr_full_cdw12r_hc fr_full_cdw12r_h 0 1.05e-10
nfr_full_cdw12r_dis fr_full_cdw12r_vm fr_full_cdw12r_q fr_full_cdw12r_vmd 0 nch W=4e-06 L=1e-06
rfr_full_cdw12r_rdis fr_full_cdw12r_vmd fr_vrest 12000
nfr_full_cdw12r_rp fr_full_cdw12r_rt fr_full_cdw12r_qb fr_vdd fr_vsrc pch W=2e-06 L=1e-06
rfr_full_cdw12r_rrc fr_full_cdw12r_rt fr_full_cdw12r_rec 10000
cfr_full_cdw12r_rc fr_full_cdw12r_rec 0 5e-9
rfr_full_cdw12r_rr fr_full_cdw12r_rec 0 8.2e+06
nfr_full_cdw12r_sh1 fr_full_cdw12r_vm fr_full_cdw12r_rec fr_full_cdw12r_vms 0 nch W=2e-06 L=1e-06
nfr_full_cdw12r_sh2 fr_full_cdw12r_vms fr_full_cdw12r_qb fr_vrest 0 nch W=2e-06 L=1e-06
nfr_full_cdw12r_porh fr_full_cdw12r_h fr_por_hold fr_vthr 0 nch W=2e-06 L=1e-06
nfr_full_cdw12r_porm fr_full_cdw12r_vm fr_por_hold fr_vrest 0 nch W=2e-06 L=1e-06
nfr_full_cdw12r_op_tsw fr_full_cdw12r_op_tt fr_full_cdw12r_qb fr_vdd fr_vsrc pch W=2e-06 L=1e-06
rfr_full_cdw12r_op_trc fr_full_cdw12r_op_tt fr_full_cdw12r_op_at 10000
cfr_full_cdw12r_op_tc fr_full_cdw12r_op_at 0 5e-9
rfr_full_cdw12r_op_trl fr_full_cdw12r_op_at 0 2.2e+07
nfr_full_cdw12r_op_sh1p fr_full_cdw12r_op_an fr_full_cdw12r_op_at fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_op_sh1n fr_full_cdw12r_op_an fr_full_cdw12r_op_at 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12r_op_sh2p fr_full_cdw12r_op_aq fr_full_cdw12r_op_an fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_op_sh2n fr_full_cdw12r_op_aq fr_full_cdw12r_op_an 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12r_op_abp fr_full_cdw12r_op_aqb fr_full_cdw12r_op_aq fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_op_abn fr_full_cdw12r_op_aqb fr_full_cdw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rfr_full_cdw12r_op_dr fr_full_cdw12r_op_aq fr_full_cdw12r_op_ad 1e+06
cfr_full_cdw12r_op_dc fr_full_cdw12r_op_ad 0 1.65e-8
nfr_full_cdw12r_op_d2p fr_full_cdw12r_op_adn fr_full_cdw12r_op_ad fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_op_d2n fr_full_cdw12r_op_adn fr_full_cdw12r_op_ad 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12r_op_gpa fr_full_cdw12r_op_pb fr_full_cdw12r_op_aq fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_op_gpb fr_full_cdw12r_op_pb fr_full_cdw12r_op_adn fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
rfr_full_cdw12r_op_grpd fr_full_cdw12r_op_pb 0 1e+06
nfr_full_cdw12r_op_op fr_full_cdw12r_op_p fr_full_cdw12r_op_pb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_op_on fr_full_cdw12r_op_p fr_full_cdw12r_op_pb 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12r_st_mh fr_full_cdw12r_mi fr_full_cdw12r_hs fr_full_cdw12r_st_x 0 nch W=2e-06 L=4e-06
nfr_full_cdw12r_st_mp fr_full_cdw12r_st_x fr_full_np_op_aq 0 0 nch W=4e-06 L=1e-06
nfr_full_cdw12r_rm_md fr_full_cdw12r_mi fr_full_cdw12r_mi fr_vdd fr_vsrc pch W=4e-06 L=2e-06
nfr_full_cdw12r_rm_mo fr_full_cdw12r_vm fr_full_cdw12r_mi fr_vdd fr_vsrc pch W=1e-06 L=8e-06
nfr_full_cdw12r_cbuf1_p fr_full_cdw12r_hcb fr_full_cdw12r_hc fr_vdd fr_vsrc pch W=8e-07 L=1.2e-05
nfr_full_cdw12r_cbuf1_n fr_full_cdw12r_hcb fr_full_cdw12r_hc 0 0 nch W=2.4e-06 L=1.2e-05
nfr_full_cdw12r_cbuf2_p fr_full_cdw12r_hcg fr_full_cdw12r_hcb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_cdw12r_cbuf2_n fr_full_cdw12r_hcg fr_full_cdw12r_hcb 0 0 nch W=1.2e-06 L=5e-07
nfr_full_cdw12r_kh fr_full_cdw12r_vm fr_full_cdw12r_hcg fr_full_cdw12r_kx 0 nch W=2e-06 L=4e-06
nfr_full_cdw12r_kp fr_full_cdw12r_kx fr_full_np_op_aq fr_vrest 0 nch W=4e-06 L=1e-06
cfr_full_ldpos fr_full_load_pos fr_vmid 1e-7
rfr_full_ldpos fr_full_load_pos fr_vmid 100000
nfr_full_agw12f_refn fr_full_agw12f_local_p fr_iref_n 0 0 nch W=4e-06 L=4e-06
nfr_full_agw12f_refp fr_full_agw12f_local_p fr_full_agw12f_local_p fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_agw12f_eni_p fr_full_agw12f_ena fr_full_cdw12f_op_aqb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_agw12f_eni_n fr_full_agw12f_ena fr_full_cdw12f_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nfr_full_agw12f_cp fr_full_load_pos fr_full_agw12f_cg fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_agw12f_bias fr_full_agw12f_local_p fr_full_cdw12f_op_aqb fr_full_agw12f_cg fr_vsrc pch W=1.2e-06 L=1e-06
nfr_full_agw12f_off fr_full_agw12f_cg fr_full_agw12f_ena fr_vdd fr_vsrc pch W=2.4e-06 L=1e-06
cfr_full_ldneg fr_full_load_neg fr_vmid 1e-7
rfr_full_ldneg fr_full_load_neg fr_vmid 100000
nfr_full_agw12r_refn fr_full_agw12r_local_p fr_iref_n 0 0 nch W=4e-06 L=4e-06
nfr_full_agw12r_refp fr_full_agw12r_local_p fr_full_agw12r_local_p fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_agw12r_eni_p fr_full_agw12r_ena fr_full_cdw12r_op_aqb fr_vdd fr_vsrc pch W=2.4e-06 L=5e-07
nfr_full_agw12r_eni_n fr_full_agw12r_ena fr_full_cdw12r_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nfr_full_agw12r_cp fr_full_load_neg fr_full_agw12r_cg fr_vdd fr_vsrc pch W=4e-06 L=4e-06
nfr_full_agw12r_bias fr_full_agw12r_local_p fr_full_cdw12r_op_aqb fr_full_agw12r_cg fr_vsrc pch W=1.2e-06 L=1e-06
nfr_full_agw12r_off fr_full_agw12r_cg fr_full_agw12r_ena fr_vdd fr_vsrc pch W=2.4e-06 L=1e-06
.ends cdir185
Xbias_cd src_cd rail_cd rest_cd thr_cd mid_cd por_cd iref_cd irefp_cd theta_bias
Xcd src_cd rail_cd rest_cd thr_cd mid_cd por_cd iref_cd sf_aqb sr_aqb tf_aq tr_aq cdir185
