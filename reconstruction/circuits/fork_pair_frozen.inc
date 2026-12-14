* Three independently driven forks per side
.include "c05_ekv26_typ.lib"
.subckt fork_g0 reverse_front_x_s reverse_front_p_op_p reverse_vsrc reverse_vdd reverse_vrest reverse_vthr reverse_por_hold reverse_front_p_op_aqb reverse_vmid reverse_sensor_zero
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
.ends fork_g0
Xg_l_fork_x_gyro l_fork_x_gyro_port l_fork_x_gyro_p l_fork_x_gyro_vsrc l_fork_x_gyro_rail l_fork_x_gyro_rest l_fork_x_gyro_thr l_fork_x_gyro_por l_fork_x_gyro_aqb l_fork_x_gyro_mid l_fork_x_gyro_zero fork_g0
bl_fork_x_0_gyro l_fork_x_0_gyro_port_drive l_fork_x_gyro_zero V={0.16666666666666666*v(l_fork_x_gyro_vsrc)*v(l_fork_x_0_gyro_demod)}
rl_fork_x_0_gyro_output l_fork_x_0_gyro_port_drive l_fork_x_0_gyro_port 200
rl_fork_x_0_gyro_load l_fork_x_0_gyro_port l_fork_x_gyro_zero 2000000
Rsum_l_fork_x_0 l_fork_x_0_gyro_port l_fork_x_gyro_port 10000
bl_fork_x_1_gyro l_fork_x_1_gyro_port_drive l_fork_x_gyro_zero V={0.16666666666666666*v(l_fork_x_gyro_vsrc)*v(l_fork_x_1_gyro_demod)}
rl_fork_x_1_gyro_output l_fork_x_1_gyro_port_drive l_fork_x_1_gyro_port 200
rl_fork_x_1_gyro_load l_fork_x_1_gyro_port l_fork_x_gyro_zero 2000000
Rsum_l_fork_x_1 l_fork_x_1_gyro_port l_fork_x_gyro_port 10000
bl_fork_x_2_gyro l_fork_x_2_gyro_port_drive l_fork_x_gyro_zero V={0.16666666666666666*v(l_fork_x_gyro_vsrc)*v(l_fork_x_2_gyro_demod)}
rl_fork_x_2_gyro_output l_fork_x_2_gyro_port_drive l_fork_x_2_gyro_port 200
rl_fork_x_2_gyro_load l_fork_x_2_gyro_port l_fork_x_gyro_zero 2000000
Rsum_l_fork_x_2 l_fork_x_2_gyro_port l_fork_x_gyro_port 10000
Rmon_l_fork_x l_fork_x_gyro_aqb l_fork_x_gyro_rail 2meg
Cmon_l_fork_x l_fork_x_gyro_aqb 0 50f
Xg_r_fork_x_gyro r_fork_x_gyro_port r_fork_x_gyro_p r_fork_x_gyro_vsrc r_fork_x_gyro_rail r_fork_x_gyro_rest r_fork_x_gyro_thr r_fork_x_gyro_por r_fork_x_gyro_aqb r_fork_x_gyro_mid r_fork_x_gyro_zero fork_g0
br_fork_x_0_gyro r_fork_x_0_gyro_port_drive r_fork_x_gyro_zero V={0.16666666666666666*v(r_fork_x_gyro_vsrc)*v(r_fork_x_0_gyro_demod)}
rr_fork_x_0_gyro_output r_fork_x_0_gyro_port_drive r_fork_x_0_gyro_port 200
rr_fork_x_0_gyro_load r_fork_x_0_gyro_port r_fork_x_gyro_zero 2000000
Rsum_r_fork_x_0 r_fork_x_0_gyro_port r_fork_x_gyro_port 10000
br_fork_x_1_gyro r_fork_x_1_gyro_port_drive r_fork_x_gyro_zero V={0.16666666666666666*v(r_fork_x_gyro_vsrc)*v(r_fork_x_1_gyro_demod)}
rr_fork_x_1_gyro_output r_fork_x_1_gyro_port_drive r_fork_x_1_gyro_port 200
rr_fork_x_1_gyro_load r_fork_x_1_gyro_port r_fork_x_gyro_zero 2000000
Rsum_r_fork_x_1 r_fork_x_1_gyro_port r_fork_x_gyro_port 10000
br_fork_x_2_gyro r_fork_x_2_gyro_port_drive r_fork_x_gyro_zero V={0.16666666666666666*v(r_fork_x_gyro_vsrc)*v(r_fork_x_2_gyro_demod)}
rr_fork_x_2_gyro_output r_fork_x_2_gyro_port_drive r_fork_x_2_gyro_port 200
rr_fork_x_2_gyro_load r_fork_x_2_gyro_port r_fork_x_gyro_zero 2000000
Rsum_r_fork_x_2 r_fork_x_2_gyro_port r_fork_x_gyro_port 10000
Rmon_r_fork_x r_fork_x_gyro_aqb r_fork_x_gyro_rail 2meg
Cmon_r_fork_x r_fork_x_gyro_aqb 0 50f
