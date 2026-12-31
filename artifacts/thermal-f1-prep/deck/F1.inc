vsrc vsrc 0 PWL(0 0 0.02 3.0)
rint vsrc vdd 1
cdec vdd 0 1e-05
rvrestt vdd vrest 1000
rvrestb vrest 0 500
cvrestc vrest 0 1e-05
rvthet vdd vthe 2000
rvtheb vthe 0 1800
cvthec vthe 0 1e-05
rvthrt vdd vthr 2400
rvthrb vthr 0 1500
cvthrc vthr 0 1e-05
rvmidt vdd vmid 2000
rvmidb vmid 0 2000
cvmidc vmid 0 1e-05
rporr vdd porc 2.2e+06
cporc porc 0 1e-06
rporra porc porx 1e+06
rporrf por_ok porx 4e+06
npori1p por_hold porx vdd vsrc pch W=2.4e-06 L=5e-07
npori1n por_hold porx 0 0 nch W=1.2e-06 L=5e-07
npori2p por_ok por_hold vdd vsrc pch W=2.4e-06 L=5e-07
npori2n por_ok por_hold 0 0 nch W=1.2e-06 L=5e-07
riref vdd iref_n 2.2e+06
nirefd iref_n iref_n 0 0 nch W=4e-06 L=4e-06
ristep vdd istep_n 5.6e+07
nistepd istep_n istep_n 0 0 nch W=4e-06 L=4e-06
nirefm irefp_n iref_n 0 0 nch W=4e-06 L=4e-06
nirefpd irefp_n irefp_n vdd vsrc pch W=4e-06 L=4e-06
rilim vdd ilim_n 1.85e+06
nilimd ilim_n ilim_n 0 0 nch W=4e-06 L=4e-06
nilimm ilimp_n ilim_n 0 0 nch W=4e-06 L=4e-06
nilimpd ilimp_n ilimp_n vdd vsrc pch W=4e-06 L=4e-06
vqes1 s1_te s1_tea DC 0
rs1_ge s1_tea s1_tp 500
cs1_cp s1_tp 0 0.01
rs1_gm s1_tp s1_tn 1000
cs1_cn s1_tn 0 0.0001
bs1_ntc vdd s1_s I=V(vdd,s1_s)/(100000*exp(4250*(1/(298.15+V(s1_tn))-1/298.15)))
bs1_heat 0 s1_th I=V(vdd,s1_s)*V(vdd,s1_s)/(100000*exp(4250*(1/(298.15+V(s1_tn))-1/298.15)))
vqhs1 s1_th s1_tn DC 0
rs1_rs s1_s 0 100000
rs1_ravg s1_s s1_m 2e+06
cs1_cavg s1_m 0 1e-06
ns1_mpor s1_m por_ok s1_s vsrc pch W=4e-06 L=1e-06
rs1_ab vdd s1_anb 750000
ns1_amb s1_anb s1_anb 0 0 nch W=4e-06 L=4e-06
ns1_amt s1_atl s1_anb 0 0 nch W=4e-06 L=4e-06
ns1_am1 s1_da s1_s s1_atl 0 nch W=1e-06 L=4e-06
ns1_am2 s1_db s1_m s1_atl 0 nch W=1e-06 L=4e-06
rs1_ara vdd s1_da 680000
rs1_arb vdd s1_db 680000
ns1_tt s1_tl ilim_n 0 0 nch W=4e-06 L=4e-06
ns1_ta s1_ya s1_db s1_tl 0 nch W=1e-05 L=2e-06
ns1_tb s1_yb s1_da s1_tl 0 nch W=1e-05 L=2e-06
ns1_la s1_ya s1_ya vdd vsrc pch W=4e-06 L=4e-06
ns1_lb s1_yb s1_yb vdd vsrc pch W=4e-06 L=4e-06
ns1_ca s1_za s1_ya vdd vsrc pch W=4e-06 L=4e-06
ns1_na s1_za s1_za 0 0 nch W=4e-06 L=4e-06
ns1_cb s1_zb s1_yb vdd vsrc pch W=4e-06 L=4e-06
ns1_nb s1_zb s1_zb 0 0 nch W=4e-06 L=4e-06
cgw1_e1_cm gw1_e1_vm 0 1e-07
rgw1_e1_rm gw1_e1_vm vrest 1e+06
ngw1_e1_bias0 gw1_e1_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e1_kb vdd gw1_e1_knb 1e+06
ngw1_e1_kmb gw1_e1_knb gw1_e1_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e1_kmt gw1_e1_ktail gw1_e1_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e1_km1 gw1_e1_kd1 gw1_e1_vm gw1_e1_ktail 0 nch W=4e-06 L=4e-06
ngw1_e1_km2 gw1_e1_ko1 gw1_e1_h gw1_e1_ktail 0 nch W=4e-06 L=4e-06
ngw1_e1_km3 gw1_e1_kd1 gw1_e1_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e1_km4 gw1_e1_ko1 gw1_e1_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e1_kporclamp gw1_e1_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e1_ki1p gw1_e1_qb gw1_e1_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e1_ki1n gw1_e1_qb gw1_e1_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e1_ki2p gw1_e1_q gw1_e1_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e1_ki2n gw1_e1_q gw1_e1_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e1_hra gw1_e1_h vthe 1e+06
rgw1_e1_hrf gw1_e1_h gw1_e1_qb 1.9e+07
cgw1_e1_hc gw1_e1_h 0 2.1e-09
ngw1_e1_dis gw1_e1_vm gw1_e1_q gw1_e1_vmd 0 nch W=4e-06 L=1e-06
rgw1_e1_rdis gw1_e1_vmd vrest 220000
ngw1_e1_rp gw1_e1_rt gw1_e1_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e1_rrc gw1_e1_rt gw1_e1_rec 10000
cgw1_e1_rc gw1_e1_rec 0 1e-07
rgw1_e1_rr gw1_e1_rec 0 8.2e+06
ngw1_e1_sh1 gw1_e1_vm gw1_e1_rec gw1_e1_vms 0 nch W=2e-06 L=1e-06
ngw1_e1_sh2 gw1_e1_vms gw1_e1_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e1_porh gw1_e1_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e1_porm gw1_e1_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e1_ip gw1_e1_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e1_in gw1_e1_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b1_sw gw1_b1_t gw1_e1_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b1_rc gw1_b1_t gw1_b1 10000
cgw1_b1_c gw1_b1 0 1e-07
rgw1_b1_rl gw1_b1 0 2.2e+07
ngw1_b1_sh1p gw1_b1_n gw1_b1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b1_sh1n gw1_b1_n gw1_b1 0 0 nch W=1.2e-06 L=5e-07
ngw1_b1_sh2p gw1_b1_q gw1_b1_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b1_sh2n gw1_b1_q gw1_b1_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e2_cm gw1_e2_vm 0 1e-07
rgw1_e2_rm gw1_e2_vm vrest 1e+06
ngw1_e2_bias0 gw1_e2_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e2_bias1 gw1_e2_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e2_kb vdd gw1_e2_knb 1e+06
ngw1_e2_kmb gw1_e2_knb gw1_e2_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e2_kmt gw1_e2_ktail gw1_e2_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e2_km1 gw1_e2_kd1 gw1_e2_vm gw1_e2_ktail 0 nch W=4e-06 L=4e-06
ngw1_e2_km2 gw1_e2_ko1 gw1_e2_h gw1_e2_ktail 0 nch W=4e-06 L=4e-06
ngw1_e2_km3 gw1_e2_kd1 gw1_e2_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e2_km4 gw1_e2_ko1 gw1_e2_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e2_kporclamp gw1_e2_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e2_ki1p gw1_e2_qb gw1_e2_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e2_ki1n gw1_e2_qb gw1_e2_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e2_ki2p gw1_e2_q gw1_e2_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e2_ki2n gw1_e2_q gw1_e2_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e2_hra gw1_e2_h vthe 1e+06
rgw1_e2_hrf gw1_e2_h gw1_e2_qb 1.9e+07
cgw1_e2_hc gw1_e2_h 0 2.1e-09
ngw1_e2_dis gw1_e2_vm gw1_e2_q gw1_e2_vmd 0 nch W=4e-06 L=1e-06
rgw1_e2_rdis gw1_e2_vmd vrest 220000
ngw1_e2_rp gw1_e2_rt gw1_e2_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e2_rrc gw1_e2_rt gw1_e2_rec 10000
cgw1_e2_rc gw1_e2_rec 0 1e-07
rgw1_e2_rr gw1_e2_rec 0 8.2e+06
ngw1_e2_sh1 gw1_e2_vm gw1_e2_rec gw1_e2_vms 0 nch W=2e-06 L=1e-06
ngw1_e2_sh2 gw1_e2_vms gw1_e2_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e2_porh gw1_e2_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e2_porm gw1_e2_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e2_ip gw1_e2_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e2_in gw1_e2_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b2_sw gw1_b2_t gw1_e2_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b2_rc gw1_b2_t gw1_b2 10000
cgw1_b2_c gw1_b2 0 1e-07
rgw1_b2_rl gw1_b2 0 2.2e+07
ngw1_b2_sh1p gw1_b2_n gw1_b2 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b2_sh1n gw1_b2_n gw1_b2 0 0 nch W=1.2e-06 L=5e-07
ngw1_b2_sh2p gw1_b2_q gw1_b2_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b2_sh2n gw1_b2_q gw1_b2_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e3_cm gw1_e3_vm 0 1e-07
rgw1_e3_rm gw1_e3_vm vrest 1e+06
ngw1_e3_bias0 gw1_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e3_bias1 gw1_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e3_bias2 gw1_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e3_kb vdd gw1_e3_knb 1e+06
ngw1_e3_kmb gw1_e3_knb gw1_e3_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e3_kmt gw1_e3_ktail gw1_e3_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e3_km1 gw1_e3_kd1 gw1_e3_vm gw1_e3_ktail 0 nch W=4e-06 L=4e-06
ngw1_e3_km2 gw1_e3_ko1 gw1_e3_h gw1_e3_ktail 0 nch W=4e-06 L=4e-06
ngw1_e3_km3 gw1_e3_kd1 gw1_e3_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e3_km4 gw1_e3_ko1 gw1_e3_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e3_kporclamp gw1_e3_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e3_ki1p gw1_e3_qb gw1_e3_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e3_ki1n gw1_e3_qb gw1_e3_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e3_ki2p gw1_e3_q gw1_e3_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e3_ki2n gw1_e3_q gw1_e3_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e3_hra gw1_e3_h vthe 1e+06
rgw1_e3_hrf gw1_e3_h gw1_e3_qb 1.9e+07
cgw1_e3_hc gw1_e3_h 0 2.1e-09
ngw1_e3_dis gw1_e3_vm gw1_e3_q gw1_e3_vmd 0 nch W=4e-06 L=1e-06
rgw1_e3_rdis gw1_e3_vmd vrest 220000
ngw1_e3_rp gw1_e3_rt gw1_e3_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e3_rrc gw1_e3_rt gw1_e3_rec 10000
cgw1_e3_rc gw1_e3_rec 0 1e-07
rgw1_e3_rr gw1_e3_rec 0 8.2e+06
ngw1_e3_sh1 gw1_e3_vm gw1_e3_rec gw1_e3_vms 0 nch W=2e-06 L=1e-06
ngw1_e3_sh2 gw1_e3_vms gw1_e3_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e3_porh gw1_e3_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e3_porm gw1_e3_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e3_ip gw1_e3_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e3_in gw1_e3_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b3_sw gw1_b3_t gw1_e3_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b3_rc gw1_b3_t gw1_b3 10000
cgw1_b3_c gw1_b3 0 1e-07
rgw1_b3_rl gw1_b3 0 2.2e+07
ngw1_b3_sh1p gw1_b3_n gw1_b3 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b3_sh1n gw1_b3_n gw1_b3 0 0 nch W=1.2e-06 L=5e-07
ngw1_b3_sh2p gw1_b3_q gw1_b3_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b3_sh2n gw1_b3_q gw1_b3_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e4_cm gw1_e4_vm 0 1e-07
rgw1_e4_rm gw1_e4_vm vrest 1e+06
ngw1_e4_bias0 gw1_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e4_bias1 gw1_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e4_bias2 gw1_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e4_bias3 gw1_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e4_kb vdd gw1_e4_knb 1e+06
ngw1_e4_kmb gw1_e4_knb gw1_e4_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e4_kmt gw1_e4_ktail gw1_e4_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e4_km1 gw1_e4_kd1 gw1_e4_vm gw1_e4_ktail 0 nch W=4e-06 L=4e-06
ngw1_e4_km2 gw1_e4_ko1 gw1_e4_h gw1_e4_ktail 0 nch W=4e-06 L=4e-06
ngw1_e4_km3 gw1_e4_kd1 gw1_e4_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e4_km4 gw1_e4_ko1 gw1_e4_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e4_kporclamp gw1_e4_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e4_ki1p gw1_e4_qb gw1_e4_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e4_ki1n gw1_e4_qb gw1_e4_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e4_ki2p gw1_e4_q gw1_e4_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e4_ki2n gw1_e4_q gw1_e4_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e4_hra gw1_e4_h vthe 1e+06
rgw1_e4_hrf gw1_e4_h gw1_e4_qb 1.9e+07
cgw1_e4_hc gw1_e4_h 0 2.1e-09
ngw1_e4_dis gw1_e4_vm gw1_e4_q gw1_e4_vmd 0 nch W=4e-06 L=1e-06
rgw1_e4_rdis gw1_e4_vmd vrest 220000
ngw1_e4_rp gw1_e4_rt gw1_e4_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e4_rrc gw1_e4_rt gw1_e4_rec 10000
cgw1_e4_rc gw1_e4_rec 0 1e-07
rgw1_e4_rr gw1_e4_rec 0 8.2e+06
ngw1_e4_sh1 gw1_e4_vm gw1_e4_rec gw1_e4_vms 0 nch W=2e-06 L=1e-06
ngw1_e4_sh2 gw1_e4_vms gw1_e4_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e4_porh gw1_e4_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e4_porm gw1_e4_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e4_ip gw1_e4_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e4_in gw1_e4_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b4_sw gw1_b4_t gw1_e4_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b4_rc gw1_b4_t gw1_b4 10000
cgw1_b4_c gw1_b4 0 1e-07
rgw1_b4_rl gw1_b4 0 2.2e+07
ngw1_b4_sh1p gw1_b4_n gw1_b4 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b4_sh1n gw1_b4_n gw1_b4 0 0 nch W=1.2e-06 L=5e-07
ngw1_b4_sh2p gw1_b4_q gw1_b4_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b4_sh2n gw1_b4_q gw1_b4_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e5_cm gw1_e5_vm 0 1e-07
rgw1_e5_rm gw1_e5_vm vrest 1e+06
ngw1_e5_bias0 gw1_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e5_bias1 gw1_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e5_bias2 gw1_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e5_bias3 gw1_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e5_bias4 gw1_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e5_kb vdd gw1_e5_knb 1e+06
ngw1_e5_kmb gw1_e5_knb gw1_e5_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e5_kmt gw1_e5_ktail gw1_e5_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e5_km1 gw1_e5_kd1 gw1_e5_vm gw1_e5_ktail 0 nch W=4e-06 L=4e-06
ngw1_e5_km2 gw1_e5_ko1 gw1_e5_h gw1_e5_ktail 0 nch W=4e-06 L=4e-06
ngw1_e5_km3 gw1_e5_kd1 gw1_e5_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e5_km4 gw1_e5_ko1 gw1_e5_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e5_kporclamp gw1_e5_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e5_ki1p gw1_e5_qb gw1_e5_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e5_ki1n gw1_e5_qb gw1_e5_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e5_ki2p gw1_e5_q gw1_e5_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e5_ki2n gw1_e5_q gw1_e5_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e5_hra gw1_e5_h vthe 1e+06
rgw1_e5_hrf gw1_e5_h gw1_e5_qb 1.9e+07
cgw1_e5_hc gw1_e5_h 0 2.1e-09
ngw1_e5_dis gw1_e5_vm gw1_e5_q gw1_e5_vmd 0 nch W=4e-06 L=1e-06
rgw1_e5_rdis gw1_e5_vmd vrest 220000
ngw1_e5_rp gw1_e5_rt gw1_e5_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e5_rrc gw1_e5_rt gw1_e5_rec 10000
cgw1_e5_rc gw1_e5_rec 0 1e-07
rgw1_e5_rr gw1_e5_rec 0 8.2e+06
ngw1_e5_sh1 gw1_e5_vm gw1_e5_rec gw1_e5_vms 0 nch W=2e-06 L=1e-06
ngw1_e5_sh2 gw1_e5_vms gw1_e5_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e5_porh gw1_e5_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e5_porm gw1_e5_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e5_ip gw1_e5_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e5_in gw1_e5_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b5_sw gw1_b5_t gw1_e5_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b5_rc gw1_b5_t gw1_b5 10000
cgw1_b5_c gw1_b5 0 1e-07
rgw1_b5_rl gw1_b5 0 2.2e+07
ngw1_b5_sh1p gw1_b5_n gw1_b5 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b5_sh1n gw1_b5_n gw1_b5 0 0 nch W=1.2e-06 L=5e-07
ngw1_b5_sh2p gw1_b5_q gw1_b5_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b5_sh2n gw1_b5_q gw1_b5_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e6_cm gw1_e6_vm 0 1e-07
rgw1_e6_rm gw1_e6_vm vrest 1e+06
ngw1_e6_bias0 gw1_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e6_bias1 gw1_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e6_bias2 gw1_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e6_bias3 gw1_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e6_bias4 gw1_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e6_bias5 gw1_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e6_kb vdd gw1_e6_knb 1e+06
ngw1_e6_kmb gw1_e6_knb gw1_e6_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e6_kmt gw1_e6_ktail gw1_e6_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e6_km1 gw1_e6_kd1 gw1_e6_vm gw1_e6_ktail 0 nch W=4e-06 L=4e-06
ngw1_e6_km2 gw1_e6_ko1 gw1_e6_h gw1_e6_ktail 0 nch W=4e-06 L=4e-06
ngw1_e6_km3 gw1_e6_kd1 gw1_e6_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e6_km4 gw1_e6_ko1 gw1_e6_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e6_kporclamp gw1_e6_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e6_ki1p gw1_e6_qb gw1_e6_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e6_ki1n gw1_e6_qb gw1_e6_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e6_ki2p gw1_e6_q gw1_e6_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e6_ki2n gw1_e6_q gw1_e6_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e6_hra gw1_e6_h vthe 1e+06
rgw1_e6_hrf gw1_e6_h gw1_e6_qb 1.9e+07
cgw1_e6_hc gw1_e6_h 0 2.1e-09
ngw1_e6_dis gw1_e6_vm gw1_e6_q gw1_e6_vmd 0 nch W=4e-06 L=1e-06
rgw1_e6_rdis gw1_e6_vmd vrest 220000
ngw1_e6_rp gw1_e6_rt gw1_e6_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e6_rrc gw1_e6_rt gw1_e6_rec 10000
cgw1_e6_rc gw1_e6_rec 0 1e-07
rgw1_e6_rr gw1_e6_rec 0 8.2e+06
ngw1_e6_sh1 gw1_e6_vm gw1_e6_rec gw1_e6_vms 0 nch W=2e-06 L=1e-06
ngw1_e6_sh2 gw1_e6_vms gw1_e6_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e6_porh gw1_e6_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e6_porm gw1_e6_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e6_ip gw1_e6_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e6_in gw1_e6_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b6_sw gw1_b6_t gw1_e6_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b6_rc gw1_b6_t gw1_b6 10000
cgw1_b6_c gw1_b6 0 1e-07
rgw1_b6_rl gw1_b6 0 2.2e+07
ngw1_b6_sh1p gw1_b6_n gw1_b6 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b6_sh1n gw1_b6_n gw1_b6 0 0 nch W=1.2e-06 L=5e-07
ngw1_b6_sh2p gw1_b6_q gw1_b6_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b6_sh2n gw1_b6_q gw1_b6_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e7_cm gw1_e7_vm 0 1e-07
rgw1_e7_rm gw1_e7_vm vrest 1e+06
ngw1_e7_bias0 gw1_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e7_bias1 gw1_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e7_bias2 gw1_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e7_bias3 gw1_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e7_bias4 gw1_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e7_bias5 gw1_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e7_bias6 gw1_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e7_kb vdd gw1_e7_knb 1e+06
ngw1_e7_kmb gw1_e7_knb gw1_e7_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e7_kmt gw1_e7_ktail gw1_e7_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e7_km1 gw1_e7_kd1 gw1_e7_vm gw1_e7_ktail 0 nch W=4e-06 L=4e-06
ngw1_e7_km2 gw1_e7_ko1 gw1_e7_h gw1_e7_ktail 0 nch W=4e-06 L=4e-06
ngw1_e7_km3 gw1_e7_kd1 gw1_e7_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e7_km4 gw1_e7_ko1 gw1_e7_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e7_kporclamp gw1_e7_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e7_ki1p gw1_e7_qb gw1_e7_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e7_ki1n gw1_e7_qb gw1_e7_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e7_ki2p gw1_e7_q gw1_e7_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e7_ki2n gw1_e7_q gw1_e7_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e7_hra gw1_e7_h vthe 1e+06
rgw1_e7_hrf gw1_e7_h gw1_e7_qb 1.9e+07
cgw1_e7_hc gw1_e7_h 0 2.1e-09
ngw1_e7_dis gw1_e7_vm gw1_e7_q gw1_e7_vmd 0 nch W=4e-06 L=1e-06
rgw1_e7_rdis gw1_e7_vmd vrest 220000
ngw1_e7_rp gw1_e7_rt gw1_e7_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e7_rrc gw1_e7_rt gw1_e7_rec 10000
cgw1_e7_rc gw1_e7_rec 0 1e-07
rgw1_e7_rr gw1_e7_rec 0 8.2e+06
ngw1_e7_sh1 gw1_e7_vm gw1_e7_rec gw1_e7_vms 0 nch W=2e-06 L=1e-06
ngw1_e7_sh2 gw1_e7_vms gw1_e7_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e7_porh gw1_e7_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e7_porm gw1_e7_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e7_ip gw1_e7_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e7_in gw1_e7_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b7_sw gw1_b7_t gw1_e7_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b7_rc gw1_b7_t gw1_b7 10000
cgw1_b7_c gw1_b7 0 1e-07
rgw1_b7_rl gw1_b7 0 2.2e+07
ngw1_b7_sh1p gw1_b7_n gw1_b7 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b7_sh1n gw1_b7_n gw1_b7 0 0 nch W=1.2e-06 L=5e-07
ngw1_b7_sh2p gw1_b7_q gw1_b7_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b7_sh2n gw1_b7_q gw1_b7_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e8_cm gw1_e8_vm 0 1e-07
rgw1_e8_rm gw1_e8_vm vrest 1e+06
ngw1_e8_bias0 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e8_bias1 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e8_bias2 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e8_bias3 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e8_bias4 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e8_bias5 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e8_bias6 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e8_bias7 gw1_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e8_kb vdd gw1_e8_knb 1e+06
ngw1_e8_kmb gw1_e8_knb gw1_e8_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e8_kmt gw1_e8_ktail gw1_e8_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e8_km1 gw1_e8_kd1 gw1_e8_vm gw1_e8_ktail 0 nch W=4e-06 L=4e-06
ngw1_e8_km2 gw1_e8_ko1 gw1_e8_h gw1_e8_ktail 0 nch W=4e-06 L=4e-06
ngw1_e8_km3 gw1_e8_kd1 gw1_e8_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e8_km4 gw1_e8_ko1 gw1_e8_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e8_kporclamp gw1_e8_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e8_ki1p gw1_e8_qb gw1_e8_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e8_ki1n gw1_e8_qb gw1_e8_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e8_ki2p gw1_e8_q gw1_e8_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e8_ki2n gw1_e8_q gw1_e8_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e8_hra gw1_e8_h vthe 1e+06
rgw1_e8_hrf gw1_e8_h gw1_e8_qb 1.9e+07
cgw1_e8_hc gw1_e8_h 0 2.1e-09
ngw1_e8_dis gw1_e8_vm gw1_e8_q gw1_e8_vmd 0 nch W=4e-06 L=1e-06
rgw1_e8_rdis gw1_e8_vmd vrest 220000
ngw1_e8_rp gw1_e8_rt gw1_e8_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e8_rrc gw1_e8_rt gw1_e8_rec 10000
cgw1_e8_rc gw1_e8_rec 0 1e-07
rgw1_e8_rr gw1_e8_rec 0 8.2e+06
ngw1_e8_sh1 gw1_e8_vm gw1_e8_rec gw1_e8_vms 0 nch W=2e-06 L=1e-06
ngw1_e8_sh2 gw1_e8_vms gw1_e8_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e8_porh gw1_e8_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e8_porm gw1_e8_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e8_ip gw1_e8_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e8_in gw1_e8_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b8_sw gw1_b8_t gw1_e8_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b8_rc gw1_b8_t gw1_b8 10000
cgw1_b8_c gw1_b8 0 1e-07
rgw1_b8_rl gw1_b8 0 2.2e+07
ngw1_b8_sh1p gw1_b8_n gw1_b8 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b8_sh1n gw1_b8_n gw1_b8 0 0 nch W=1.2e-06 L=5e-07
ngw1_b8_sh2p gw1_b8_q gw1_b8_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b8_sh2n gw1_b8_q gw1_b8_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e9_cm gw1_e9_vm 0 1e-07
rgw1_e9_rm gw1_e9_vm vrest 1e+06
ngw1_e9_bias0 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias1 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias2 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias3 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias4 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias5 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias6 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias7 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e9_bias8 gw1_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e9_kb vdd gw1_e9_knb 1e+06
ngw1_e9_kmb gw1_e9_knb gw1_e9_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e9_kmt gw1_e9_ktail gw1_e9_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e9_km1 gw1_e9_kd1 gw1_e9_vm gw1_e9_ktail 0 nch W=4e-06 L=4e-06
ngw1_e9_km2 gw1_e9_ko1 gw1_e9_h gw1_e9_ktail 0 nch W=4e-06 L=4e-06
ngw1_e9_km3 gw1_e9_kd1 gw1_e9_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e9_km4 gw1_e9_ko1 gw1_e9_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e9_kporclamp gw1_e9_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e9_ki1p gw1_e9_qb gw1_e9_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e9_ki1n gw1_e9_qb gw1_e9_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e9_ki2p gw1_e9_q gw1_e9_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e9_ki2n gw1_e9_q gw1_e9_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e9_hra gw1_e9_h vthe 1e+06
rgw1_e9_hrf gw1_e9_h gw1_e9_qb 1.9e+07
cgw1_e9_hc gw1_e9_h 0 2.1e-09
ngw1_e9_dis gw1_e9_vm gw1_e9_q gw1_e9_vmd 0 nch W=4e-06 L=1e-06
rgw1_e9_rdis gw1_e9_vmd vrest 220000
ngw1_e9_rp gw1_e9_rt gw1_e9_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e9_rrc gw1_e9_rt gw1_e9_rec 10000
cgw1_e9_rc gw1_e9_rec 0 1e-07
rgw1_e9_rr gw1_e9_rec 0 8.2e+06
ngw1_e9_sh1 gw1_e9_vm gw1_e9_rec gw1_e9_vms 0 nch W=2e-06 L=1e-06
ngw1_e9_sh2 gw1_e9_vms gw1_e9_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e9_porh gw1_e9_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e9_porm gw1_e9_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e9_ip gw1_e9_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e9_in gw1_e9_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b9_sw gw1_b9_t gw1_e9_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b9_rc gw1_b9_t gw1_b9 10000
cgw1_b9_c gw1_b9 0 1e-07
rgw1_b9_rl gw1_b9 0 2.2e+07
ngw1_b9_sh1p gw1_b9_n gw1_b9 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b9_sh1n gw1_b9_n gw1_b9 0 0 nch W=1.2e-06 L=5e-07
ngw1_b9_sh2p gw1_b9_q gw1_b9_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b9_sh2n gw1_b9_q gw1_b9_n 0 0 nch W=1.2e-06 L=5e-07
cgw1_e10_cm gw1_e10_vm 0 1e-07
rgw1_e10_rm gw1_e10_vm vrest 1e+06
ngw1_e10_bias0 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias1 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias2 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias3 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias4 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias5 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias6 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias7 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias8 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw1_e10_bias9 gw1_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw1_e10_kb vdd gw1_e10_knb 1e+06
ngw1_e10_kmb gw1_e10_knb gw1_e10_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e10_kmt gw1_e10_ktail gw1_e10_knb 0 0 nch W=4e-06 L=4e-06
ngw1_e10_km1 gw1_e10_kd1 gw1_e10_vm gw1_e10_ktail 0 nch W=4e-06 L=4e-06
ngw1_e10_km2 gw1_e10_ko1 gw1_e10_h gw1_e10_ktail 0 nch W=4e-06 L=4e-06
ngw1_e10_km3 gw1_e10_kd1 gw1_e10_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e10_km4 gw1_e10_ko1 gw1_e10_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_e10_kporclamp gw1_e10_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_e10_ki1p gw1_e10_qb gw1_e10_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e10_ki1n gw1_e10_qb gw1_e10_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_e10_ki2p gw1_e10_q gw1_e10_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_e10_ki2n gw1_e10_q gw1_e10_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_e10_hra gw1_e10_h vthe 1e+06
rgw1_e10_hrf gw1_e10_h gw1_e10_qb 1.9e+07
cgw1_e10_hc gw1_e10_h 0 2.1e-09
ngw1_e10_dis gw1_e10_vm gw1_e10_q gw1_e10_vmd 0 nch W=4e-06 L=1e-06
rgw1_e10_rdis gw1_e10_vmd vrest 220000
ngw1_e10_rp gw1_e10_rt gw1_e10_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_e10_rrc gw1_e10_rt gw1_e10_rec 10000
cgw1_e10_rc gw1_e10_rec 0 1e-07
rgw1_e10_rr gw1_e10_rec 0 8.2e+06
ngw1_e10_sh1 gw1_e10_vm gw1_e10_rec gw1_e10_vms 0 nch W=2e-06 L=1e-06
ngw1_e10_sh2 gw1_e10_vms gw1_e10_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_e10_porh gw1_e10_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_e10_porm gw1_e10_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_e10_ip gw1_e10_vm s1_ya vdd vsrc pch W=4e-06 L=4e-06
ngw1_e10_in gw1_e10_vm s1_zb 0 0 nch W=4e-06 L=4e-06
ngw1_b10_sw gw1_b10_t gw1_e10_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_b10_rc gw1_b10_t gw1_b10 10000
cgw1_b10_c gw1_b10 0 1e-07
rgw1_b10_rl gw1_b10 0 2.2e+07
ngw1_b10_sh1p gw1_b10_n gw1_b10 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b10_sh1n gw1_b10_n gw1_b10 0 0 nch W=1.2e-06 L=5e-07
ngw1_b10_sh2p gw1_b10_q gw1_b10_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_b10_sh2n gw1_b10_q gw1_b10_n 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a0_npa gw1_and_a0_nb gw1_b1_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a0_npb gw1_and_a0_nb gw1_b2_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a0_nrpd gw1_and_a0_nb 0 1e+06
ngw1_and_a0_ip gw1_and_g0 gw1_and_a0_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a0_in gw1_and_g0 gw1_and_a0_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a1_npa gw1_and_a1_nb gw1_b3_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a1_npb gw1_and_a1_nb gw1_b4_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a1_nrpd gw1_and_a1_nb 0 1e+06
ngw1_and_a1_ip gw1_and_g1 gw1_and_a1_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a1_in gw1_and_g1 gw1_and_a1_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a2_npa gw1_and_a2_nb gw1_b5_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a2_npb gw1_and_a2_nb gw1_b6_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a2_nrpd gw1_and_a2_nb 0 1e+06
ngw1_and_a2_ip gw1_and_g2 gw1_and_a2_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a2_in gw1_and_g2 gw1_and_a2_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a3_npa gw1_and_a3_nb gw1_b7_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a3_npb gw1_and_a3_nb gw1_b8_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a3_nrpd gw1_and_a3_nb 0 1e+06
ngw1_and_a3_ip gw1_and_g3 gw1_and_a3_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a3_in gw1_and_g3 gw1_and_a3_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a4_npa gw1_and_a4_nb gw1_b9_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a4_npb gw1_and_a4_nb gw1_b10_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a4_nrpd gw1_and_a4_nb 0 1e+06
ngw1_and_a4_ip gw1_and_g4 gw1_and_a4_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a4_in gw1_and_g4 gw1_and_a4_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a5_npa gw1_and_a5_nb gw1_and_g0 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a5_npb gw1_and_a5_nb gw1_and_g1 vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a5_nrpd gw1_and_a5_nb 0 1e+06
ngw1_and_a5_ip gw1_and_g5 gw1_and_a5_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a5_in gw1_and_g5 gw1_and_a5_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a6_npa gw1_and_a6_nb gw1_and_g2 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a6_npb gw1_and_a6_nb gw1_and_g3 vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a6_nrpd gw1_and_a6_nb 0 1e+06
ngw1_and_a6_ip gw1_and_g6 gw1_and_a6_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a6_in gw1_and_g6 gw1_and_a6_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a7_npa gw1_and_a7_nb gw1_and_g5 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a7_npb gw1_and_a7_nb gw1_and_g6 vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a7_nrpd gw1_and_a7_nb 0 1e+06
ngw1_and_a7_ip gw1_and_g7 gw1_and_a7_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a7_in gw1_and_g7 gw1_and_a7_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_and_a8_npa gw1_and_a8_nb gw1_and_g7 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a8_npb gw1_and_a8_nb gw1_and_g4 vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_and_a8_nrpd gw1_and_a8_nb 0 1e+06
ngw1_and_a8_ip gw1_and_g8 gw1_and_a8_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_and_a8_in gw1_and_g8 gw1_and_a8_nb 0 0 nch W=1.2e-06 L=5e-07
ngw1_gip gw1_gb gw1_and_g8 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_gin gw1_gb gw1_and_g8 0 0 nch W=1.2e-06 L=5e-07
cgw1_col_cm gw1_col_vm 0 1e-07
rgw1_col_rm gw1_col_vm vrest 1e+06
rgw1_col_kb vdd gw1_col_knb 1e+06
ngw1_col_kmb gw1_col_knb gw1_col_knb 0 0 nch W=4e-06 L=4e-06
ngw1_col_kmt gw1_col_ktail gw1_col_knb 0 0 nch W=4e-06 L=4e-06
ngw1_col_km1 gw1_col_kd1 gw1_col_vm gw1_col_ktail 0 nch W=4e-06 L=4e-06
ngw1_col_km2 gw1_col_ko1 gw1_col_h gw1_col_ktail 0 nch W=4e-06 L=4e-06
ngw1_col_km3 gw1_col_kd1 gw1_col_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_col_km4 gw1_col_ko1 gw1_col_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw1_col_kporclamp gw1_col_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw1_col_ki1p gw1_col_qb gw1_col_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_col_ki1n gw1_col_qb gw1_col_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw1_col_ki2p gw1_col_q gw1_col_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_col_ki2n gw1_col_q gw1_col_qb 0 0 nch W=1.2e-06 L=5e-07
rgw1_col_hra gw1_col_h vthe 1e+06
rgw1_col_hrf gw1_col_h gw1_col_qb 1.9e+07
cgw1_col_hc gw1_col_h 0 2.1e-09
ngw1_col_dis gw1_col_vm gw1_col_q gw1_col_vmd 0 nch W=4e-06 L=1e-06
rgw1_col_rdis gw1_col_vmd vrest 220000
ngw1_col_rp gw1_col_rt gw1_col_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_col_rrc gw1_col_rt gw1_col_rec 10000
cgw1_col_rc gw1_col_rec 0 1e-07
rgw1_col_rr gw1_col_rec 0 8.2e+06
ngw1_col_sh1 gw1_col_vm gw1_col_rec gw1_col_vms 0 nch W=2e-06 L=1e-06
ngw1_col_sh2 gw1_col_vms gw1_col_qb vrest 0 nch W=2e-06 L=1e-06
ngw1_col_porh gw1_col_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw1_col_porm gw1_col_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw1_cin_refn gw1_cin_local_p ilim_n 0 0 nch W=4e-06 L=4e-06
ngw1_cin_refp gw1_cin_local_p gw1_cin_local_p vdd vsrc pch W=4e-06 L=4e-06
ngw1_cin_eni_p gw1_cin_ena gw1_gb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_cin_eni_n gw1_cin_ena gw1_gb 0 0 nch W=1.2e-06 L=5e-07
ngw1_cin_cp gw1_col_vm gw1_cin_cg vdd vsrc pch W=4e-06 L=4e-06
ngw1_cin_bias gw1_cin_local_p gw1_gb gw1_cin_cg vsrc pch W=1.2e-06 L=1e-06
ngw1_cin_off gw1_cin_cg gw1_cin_ena vdd vsrc pch W=2.4e-06 L=1e-06
ngw1_op_tsw gw1_op_tt gw1_col_qb vdd vsrc pch W=2e-06 L=1e-06
rgw1_op_trc gw1_op_tt gw1_op_at 10000
cgw1_op_tc gw1_op_at 0 1e-07
rgw1_op_trl gw1_op_at 0 2.2e+07
ngw1_op_sh1p gw1_op_an gw1_op_at vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_op_sh1n gw1_op_an gw1_op_at 0 0 nch W=1.2e-06 L=5e-07
ngw1_op_sh2p gw1_op_aq gw1_op_an vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_op_sh2n gw1_op_aq gw1_op_an 0 0 nch W=1.2e-06 L=5e-07
ngw1_op_abp gw1_op_aqb gw1_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_op_abn gw1_op_aqb gw1_op_aq 0 0 nch W=1.2e-06 L=5e-07
rgw1_op_dr gw1_op_aq gw1_op_ad 1e+06
cgw1_op_dc gw1_op_ad 0 3.3e-07
ngw1_op_d2p gw1_op_adn gw1_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_op_d2n gw1_op_adn gw1_op_ad 0 0 nch W=1.2e-06 L=5e-07
ngw1_op_gpa gw1_op_pb gw1_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_op_gpb gw1_op_pb gw1_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rgw1_op_grpd gw1_op_pb 0 1e+06
ngw1_op_op gw1_op_p gw1_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
ngw1_op_on gw1_op_p gw1_op_pb 0 0 nch W=1.2e-06 L=5e-07
nhsw1_sw hsw1_sd gw1_col_qb vdd vsrc pch W=4e-06 L=5e-07
rhsw1_rr hsw1_sd hsw1_h1 100000
chsw1_c1 hsw1_h1 0 1e-06
rhsw1_r2 hsw1_h1 hw1 1e+06
chsw1_c2 hw1 0 4.7e-07
rhsw1_rl hw1 0 4.7e+06
cspwc1 spw1 0 1e-07
rspwl1 spw1 vmid 1e+06
nspwi1_refn spwi1_local_p iref_n 0 0 nch W=4e-06 L=4e-06
nspwi1_refp spwi1_local_p spwi1_local_p vdd vsrc pch W=4e-06 L=4e-06
nspwi1_eni_p spwi1_ena gw1_op_aqb vdd vsrc pch W=2.4e-06 L=5e-07
nspwi1_eni_n spwi1_ena gw1_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nspwi1_cp spw1 spwi1_cg vdd vsrc pch W=2e-06 L=4e-06
nspwi1_bias spwi1_local_p gw1_op_aqb spwi1_cg vsrc pch W=1.2e-06 L=1e-06
nspwi1_off spwi1_cg spwi1_ena vdd vsrc pch W=2.4e-06 L=1e-06
vqes2 s2_te s2_tea DC 0
rs2_ge s2_tea s2_tp 500
cs2_cp s2_tp 0 0.01
rs2_gm s2_tp s2_tn 1000
cs2_cn s2_tn 0 0.0001
bs2_ntc vdd s2_s I=V(vdd,s2_s)/(100000*exp(4250*(1/(298.15+V(s2_tn))-1/298.15)))
bs2_heat 0 s2_th I=V(vdd,s2_s)*V(vdd,s2_s)/(100000*exp(4250*(1/(298.15+V(s2_tn))-1/298.15)))
vqhs2 s2_th s2_tn DC 0
rs2_rs s2_s 0 100000
rs2_ravg s2_s s2_m 2e+06
cs2_cavg s2_m 0 1e-06
ns2_mpor s2_m por_ok s2_s vsrc pch W=4e-06 L=1e-06
rs2_ab vdd s2_anb 750000
ns2_amb s2_anb s2_anb 0 0 nch W=4e-06 L=4e-06
ns2_amt s2_atl s2_anb 0 0 nch W=4e-06 L=4e-06
ns2_am1 s2_da s2_s s2_atl 0 nch W=1e-06 L=4e-06
ns2_am2 s2_db s2_m s2_atl 0 nch W=1e-06 L=4e-06
rs2_ara vdd s2_da 680000
rs2_arb vdd s2_db 680000
ns2_tt s2_tl ilim_n 0 0 nch W=4e-06 L=4e-06
ns2_ta s2_ya s2_db s2_tl 0 nch W=1e-05 L=2e-06
ns2_tb s2_yb s2_da s2_tl 0 nch W=1e-05 L=2e-06
ns2_la s2_ya s2_ya vdd vsrc pch W=4e-06 L=4e-06
ns2_lb s2_yb s2_yb vdd vsrc pch W=4e-06 L=4e-06
ns2_ca s2_za s2_ya vdd vsrc pch W=4e-06 L=4e-06
ns2_na s2_za s2_za 0 0 nch W=4e-06 L=4e-06
ns2_cb s2_zb s2_yb vdd vsrc pch W=4e-06 L=4e-06
ns2_nb s2_zb s2_zb 0 0 nch W=4e-06 L=4e-06
cgw2_e1_cm gw2_e1_vm 0 1e-07
rgw2_e1_rm gw2_e1_vm vrest 1e+06
ngw2_e1_bias0 gw2_e1_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e1_kb vdd gw2_e1_knb 1e+06
ngw2_e1_kmb gw2_e1_knb gw2_e1_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e1_kmt gw2_e1_ktail gw2_e1_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e1_km1 gw2_e1_kd1 gw2_e1_vm gw2_e1_ktail 0 nch W=4e-06 L=4e-06
ngw2_e1_km2 gw2_e1_ko1 gw2_e1_h gw2_e1_ktail 0 nch W=4e-06 L=4e-06
ngw2_e1_km3 gw2_e1_kd1 gw2_e1_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e1_km4 gw2_e1_ko1 gw2_e1_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e1_kporclamp gw2_e1_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e1_ki1p gw2_e1_qb gw2_e1_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e1_ki1n gw2_e1_qb gw2_e1_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e1_ki2p gw2_e1_q gw2_e1_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e1_ki2n gw2_e1_q gw2_e1_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e1_hra gw2_e1_h vthe 1e+06
rgw2_e1_hrf gw2_e1_h gw2_e1_qb 1.9e+07
cgw2_e1_hc gw2_e1_h 0 2.1e-09
ngw2_e1_dis gw2_e1_vm gw2_e1_q gw2_e1_vmd 0 nch W=4e-06 L=1e-06
rgw2_e1_rdis gw2_e1_vmd vrest 220000
ngw2_e1_rp gw2_e1_rt gw2_e1_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e1_rrc gw2_e1_rt gw2_e1_rec 10000
cgw2_e1_rc gw2_e1_rec 0 1e-07
rgw2_e1_rr gw2_e1_rec 0 8.2e+06
ngw2_e1_sh1 gw2_e1_vm gw2_e1_rec gw2_e1_vms 0 nch W=2e-06 L=1e-06
ngw2_e1_sh2 gw2_e1_vms gw2_e1_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e1_porh gw2_e1_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e1_porm gw2_e1_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e1_ip gw2_e1_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e1_in gw2_e1_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b1_sw gw2_b1_t gw2_e1_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b1_rc gw2_b1_t gw2_b1 10000
cgw2_b1_c gw2_b1 0 1e-07
rgw2_b1_rl gw2_b1 0 2.2e+07
ngw2_b1_sh1p gw2_b1_n gw2_b1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b1_sh1n gw2_b1_n gw2_b1 0 0 nch W=1.2e-06 L=5e-07
ngw2_b1_sh2p gw2_b1_q gw2_b1_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b1_sh2n gw2_b1_q gw2_b1_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e2_cm gw2_e2_vm 0 1e-07
rgw2_e2_rm gw2_e2_vm vrest 1e+06
ngw2_e2_bias0 gw2_e2_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e2_bias1 gw2_e2_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e2_kb vdd gw2_e2_knb 1e+06
ngw2_e2_kmb gw2_e2_knb gw2_e2_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e2_kmt gw2_e2_ktail gw2_e2_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e2_km1 gw2_e2_kd1 gw2_e2_vm gw2_e2_ktail 0 nch W=4e-06 L=4e-06
ngw2_e2_km2 gw2_e2_ko1 gw2_e2_h gw2_e2_ktail 0 nch W=4e-06 L=4e-06
ngw2_e2_km3 gw2_e2_kd1 gw2_e2_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e2_km4 gw2_e2_ko1 gw2_e2_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e2_kporclamp gw2_e2_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e2_ki1p gw2_e2_qb gw2_e2_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e2_ki1n gw2_e2_qb gw2_e2_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e2_ki2p gw2_e2_q gw2_e2_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e2_ki2n gw2_e2_q gw2_e2_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e2_hra gw2_e2_h vthe 1e+06
rgw2_e2_hrf gw2_e2_h gw2_e2_qb 1.9e+07
cgw2_e2_hc gw2_e2_h 0 2.1e-09
ngw2_e2_dis gw2_e2_vm gw2_e2_q gw2_e2_vmd 0 nch W=4e-06 L=1e-06
rgw2_e2_rdis gw2_e2_vmd vrest 220000
ngw2_e2_rp gw2_e2_rt gw2_e2_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e2_rrc gw2_e2_rt gw2_e2_rec 10000
cgw2_e2_rc gw2_e2_rec 0 1e-07
rgw2_e2_rr gw2_e2_rec 0 8.2e+06
ngw2_e2_sh1 gw2_e2_vm gw2_e2_rec gw2_e2_vms 0 nch W=2e-06 L=1e-06
ngw2_e2_sh2 gw2_e2_vms gw2_e2_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e2_porh gw2_e2_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e2_porm gw2_e2_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e2_ip gw2_e2_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e2_in gw2_e2_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b2_sw gw2_b2_t gw2_e2_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b2_rc gw2_b2_t gw2_b2 10000
cgw2_b2_c gw2_b2 0 1e-07
rgw2_b2_rl gw2_b2 0 2.2e+07
ngw2_b2_sh1p gw2_b2_n gw2_b2 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b2_sh1n gw2_b2_n gw2_b2 0 0 nch W=1.2e-06 L=5e-07
ngw2_b2_sh2p gw2_b2_q gw2_b2_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b2_sh2n gw2_b2_q gw2_b2_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e3_cm gw2_e3_vm 0 1e-07
rgw2_e3_rm gw2_e3_vm vrest 1e+06
ngw2_e3_bias0 gw2_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e3_bias1 gw2_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e3_bias2 gw2_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e3_kb vdd gw2_e3_knb 1e+06
ngw2_e3_kmb gw2_e3_knb gw2_e3_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e3_kmt gw2_e3_ktail gw2_e3_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e3_km1 gw2_e3_kd1 gw2_e3_vm gw2_e3_ktail 0 nch W=4e-06 L=4e-06
ngw2_e3_km2 gw2_e3_ko1 gw2_e3_h gw2_e3_ktail 0 nch W=4e-06 L=4e-06
ngw2_e3_km3 gw2_e3_kd1 gw2_e3_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e3_km4 gw2_e3_ko1 gw2_e3_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e3_kporclamp gw2_e3_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e3_ki1p gw2_e3_qb gw2_e3_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e3_ki1n gw2_e3_qb gw2_e3_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e3_ki2p gw2_e3_q gw2_e3_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e3_ki2n gw2_e3_q gw2_e3_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e3_hra gw2_e3_h vthe 1e+06
rgw2_e3_hrf gw2_e3_h gw2_e3_qb 1.9e+07
cgw2_e3_hc gw2_e3_h 0 2.1e-09
ngw2_e3_dis gw2_e3_vm gw2_e3_q gw2_e3_vmd 0 nch W=4e-06 L=1e-06
rgw2_e3_rdis gw2_e3_vmd vrest 220000
ngw2_e3_rp gw2_e3_rt gw2_e3_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e3_rrc gw2_e3_rt gw2_e3_rec 10000
cgw2_e3_rc gw2_e3_rec 0 1e-07
rgw2_e3_rr gw2_e3_rec 0 8.2e+06
ngw2_e3_sh1 gw2_e3_vm gw2_e3_rec gw2_e3_vms 0 nch W=2e-06 L=1e-06
ngw2_e3_sh2 gw2_e3_vms gw2_e3_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e3_porh gw2_e3_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e3_porm gw2_e3_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e3_ip gw2_e3_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e3_in gw2_e3_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b3_sw gw2_b3_t gw2_e3_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b3_rc gw2_b3_t gw2_b3 10000
cgw2_b3_c gw2_b3 0 1e-07
rgw2_b3_rl gw2_b3 0 2.2e+07
ngw2_b3_sh1p gw2_b3_n gw2_b3 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b3_sh1n gw2_b3_n gw2_b3 0 0 nch W=1.2e-06 L=5e-07
ngw2_b3_sh2p gw2_b3_q gw2_b3_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b3_sh2n gw2_b3_q gw2_b3_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e4_cm gw2_e4_vm 0 1e-07
rgw2_e4_rm gw2_e4_vm vrest 1e+06
ngw2_e4_bias0 gw2_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e4_bias1 gw2_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e4_bias2 gw2_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e4_bias3 gw2_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e4_kb vdd gw2_e4_knb 1e+06
ngw2_e4_kmb gw2_e4_knb gw2_e4_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e4_kmt gw2_e4_ktail gw2_e4_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e4_km1 gw2_e4_kd1 gw2_e4_vm gw2_e4_ktail 0 nch W=4e-06 L=4e-06
ngw2_e4_km2 gw2_e4_ko1 gw2_e4_h gw2_e4_ktail 0 nch W=4e-06 L=4e-06
ngw2_e4_km3 gw2_e4_kd1 gw2_e4_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e4_km4 gw2_e4_ko1 gw2_e4_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e4_kporclamp gw2_e4_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e4_ki1p gw2_e4_qb gw2_e4_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e4_ki1n gw2_e4_qb gw2_e4_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e4_ki2p gw2_e4_q gw2_e4_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e4_ki2n gw2_e4_q gw2_e4_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e4_hra gw2_e4_h vthe 1e+06
rgw2_e4_hrf gw2_e4_h gw2_e4_qb 1.9e+07
cgw2_e4_hc gw2_e4_h 0 2.1e-09
ngw2_e4_dis gw2_e4_vm gw2_e4_q gw2_e4_vmd 0 nch W=4e-06 L=1e-06
rgw2_e4_rdis gw2_e4_vmd vrest 220000
ngw2_e4_rp gw2_e4_rt gw2_e4_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e4_rrc gw2_e4_rt gw2_e4_rec 10000
cgw2_e4_rc gw2_e4_rec 0 1e-07
rgw2_e4_rr gw2_e4_rec 0 8.2e+06
ngw2_e4_sh1 gw2_e4_vm gw2_e4_rec gw2_e4_vms 0 nch W=2e-06 L=1e-06
ngw2_e4_sh2 gw2_e4_vms gw2_e4_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e4_porh gw2_e4_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e4_porm gw2_e4_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e4_ip gw2_e4_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e4_in gw2_e4_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b4_sw gw2_b4_t gw2_e4_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b4_rc gw2_b4_t gw2_b4 10000
cgw2_b4_c gw2_b4 0 1e-07
rgw2_b4_rl gw2_b4 0 2.2e+07
ngw2_b4_sh1p gw2_b4_n gw2_b4 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b4_sh1n gw2_b4_n gw2_b4 0 0 nch W=1.2e-06 L=5e-07
ngw2_b4_sh2p gw2_b4_q gw2_b4_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b4_sh2n gw2_b4_q gw2_b4_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e5_cm gw2_e5_vm 0 1e-07
rgw2_e5_rm gw2_e5_vm vrest 1e+06
ngw2_e5_bias0 gw2_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e5_bias1 gw2_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e5_bias2 gw2_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e5_bias3 gw2_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e5_bias4 gw2_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e5_kb vdd gw2_e5_knb 1e+06
ngw2_e5_kmb gw2_e5_knb gw2_e5_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e5_kmt gw2_e5_ktail gw2_e5_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e5_km1 gw2_e5_kd1 gw2_e5_vm gw2_e5_ktail 0 nch W=4e-06 L=4e-06
ngw2_e5_km2 gw2_e5_ko1 gw2_e5_h gw2_e5_ktail 0 nch W=4e-06 L=4e-06
ngw2_e5_km3 gw2_e5_kd1 gw2_e5_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e5_km4 gw2_e5_ko1 gw2_e5_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e5_kporclamp gw2_e5_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e5_ki1p gw2_e5_qb gw2_e5_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e5_ki1n gw2_e5_qb gw2_e5_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e5_ki2p gw2_e5_q gw2_e5_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e5_ki2n gw2_e5_q gw2_e5_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e5_hra gw2_e5_h vthe 1e+06
rgw2_e5_hrf gw2_e5_h gw2_e5_qb 1.9e+07
cgw2_e5_hc gw2_e5_h 0 2.1e-09
ngw2_e5_dis gw2_e5_vm gw2_e5_q gw2_e5_vmd 0 nch W=4e-06 L=1e-06
rgw2_e5_rdis gw2_e5_vmd vrest 220000
ngw2_e5_rp gw2_e5_rt gw2_e5_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e5_rrc gw2_e5_rt gw2_e5_rec 10000
cgw2_e5_rc gw2_e5_rec 0 1e-07
rgw2_e5_rr gw2_e5_rec 0 8.2e+06
ngw2_e5_sh1 gw2_e5_vm gw2_e5_rec gw2_e5_vms 0 nch W=2e-06 L=1e-06
ngw2_e5_sh2 gw2_e5_vms gw2_e5_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e5_porh gw2_e5_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e5_porm gw2_e5_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e5_ip gw2_e5_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e5_in gw2_e5_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b5_sw gw2_b5_t gw2_e5_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b5_rc gw2_b5_t gw2_b5 10000
cgw2_b5_c gw2_b5 0 1e-07
rgw2_b5_rl gw2_b5 0 2.2e+07
ngw2_b5_sh1p gw2_b5_n gw2_b5 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b5_sh1n gw2_b5_n gw2_b5 0 0 nch W=1.2e-06 L=5e-07
ngw2_b5_sh2p gw2_b5_q gw2_b5_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b5_sh2n gw2_b5_q gw2_b5_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e6_cm gw2_e6_vm 0 1e-07
rgw2_e6_rm gw2_e6_vm vrest 1e+06
ngw2_e6_bias0 gw2_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e6_bias1 gw2_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e6_bias2 gw2_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e6_bias3 gw2_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e6_bias4 gw2_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e6_bias5 gw2_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e6_kb vdd gw2_e6_knb 1e+06
ngw2_e6_kmb gw2_e6_knb gw2_e6_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e6_kmt gw2_e6_ktail gw2_e6_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e6_km1 gw2_e6_kd1 gw2_e6_vm gw2_e6_ktail 0 nch W=4e-06 L=4e-06
ngw2_e6_km2 gw2_e6_ko1 gw2_e6_h gw2_e6_ktail 0 nch W=4e-06 L=4e-06
ngw2_e6_km3 gw2_e6_kd1 gw2_e6_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e6_km4 gw2_e6_ko1 gw2_e6_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e6_kporclamp gw2_e6_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e6_ki1p gw2_e6_qb gw2_e6_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e6_ki1n gw2_e6_qb gw2_e6_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e6_ki2p gw2_e6_q gw2_e6_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e6_ki2n gw2_e6_q gw2_e6_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e6_hra gw2_e6_h vthe 1e+06
rgw2_e6_hrf gw2_e6_h gw2_e6_qb 1.9e+07
cgw2_e6_hc gw2_e6_h 0 2.1e-09
ngw2_e6_dis gw2_e6_vm gw2_e6_q gw2_e6_vmd 0 nch W=4e-06 L=1e-06
rgw2_e6_rdis gw2_e6_vmd vrest 220000
ngw2_e6_rp gw2_e6_rt gw2_e6_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e6_rrc gw2_e6_rt gw2_e6_rec 10000
cgw2_e6_rc gw2_e6_rec 0 1e-07
rgw2_e6_rr gw2_e6_rec 0 8.2e+06
ngw2_e6_sh1 gw2_e6_vm gw2_e6_rec gw2_e6_vms 0 nch W=2e-06 L=1e-06
ngw2_e6_sh2 gw2_e6_vms gw2_e6_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e6_porh gw2_e6_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e6_porm gw2_e6_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e6_ip gw2_e6_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e6_in gw2_e6_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b6_sw gw2_b6_t gw2_e6_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b6_rc gw2_b6_t gw2_b6 10000
cgw2_b6_c gw2_b6 0 1e-07
rgw2_b6_rl gw2_b6 0 2.2e+07
ngw2_b6_sh1p gw2_b6_n gw2_b6 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b6_sh1n gw2_b6_n gw2_b6 0 0 nch W=1.2e-06 L=5e-07
ngw2_b6_sh2p gw2_b6_q gw2_b6_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b6_sh2n gw2_b6_q gw2_b6_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e7_cm gw2_e7_vm 0 1e-07
rgw2_e7_rm gw2_e7_vm vrest 1e+06
ngw2_e7_bias0 gw2_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e7_bias1 gw2_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e7_bias2 gw2_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e7_bias3 gw2_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e7_bias4 gw2_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e7_bias5 gw2_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e7_bias6 gw2_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e7_kb vdd gw2_e7_knb 1e+06
ngw2_e7_kmb gw2_e7_knb gw2_e7_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e7_kmt gw2_e7_ktail gw2_e7_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e7_km1 gw2_e7_kd1 gw2_e7_vm gw2_e7_ktail 0 nch W=4e-06 L=4e-06
ngw2_e7_km2 gw2_e7_ko1 gw2_e7_h gw2_e7_ktail 0 nch W=4e-06 L=4e-06
ngw2_e7_km3 gw2_e7_kd1 gw2_e7_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e7_km4 gw2_e7_ko1 gw2_e7_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e7_kporclamp gw2_e7_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e7_ki1p gw2_e7_qb gw2_e7_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e7_ki1n gw2_e7_qb gw2_e7_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e7_ki2p gw2_e7_q gw2_e7_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e7_ki2n gw2_e7_q gw2_e7_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e7_hra gw2_e7_h vthe 1e+06
rgw2_e7_hrf gw2_e7_h gw2_e7_qb 1.9e+07
cgw2_e7_hc gw2_e7_h 0 2.1e-09
ngw2_e7_dis gw2_e7_vm gw2_e7_q gw2_e7_vmd 0 nch W=4e-06 L=1e-06
rgw2_e7_rdis gw2_e7_vmd vrest 220000
ngw2_e7_rp gw2_e7_rt gw2_e7_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e7_rrc gw2_e7_rt gw2_e7_rec 10000
cgw2_e7_rc gw2_e7_rec 0 1e-07
rgw2_e7_rr gw2_e7_rec 0 8.2e+06
ngw2_e7_sh1 gw2_e7_vm gw2_e7_rec gw2_e7_vms 0 nch W=2e-06 L=1e-06
ngw2_e7_sh2 gw2_e7_vms gw2_e7_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e7_porh gw2_e7_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e7_porm gw2_e7_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e7_ip gw2_e7_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e7_in gw2_e7_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b7_sw gw2_b7_t gw2_e7_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b7_rc gw2_b7_t gw2_b7 10000
cgw2_b7_c gw2_b7 0 1e-07
rgw2_b7_rl gw2_b7 0 2.2e+07
ngw2_b7_sh1p gw2_b7_n gw2_b7 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b7_sh1n gw2_b7_n gw2_b7 0 0 nch W=1.2e-06 L=5e-07
ngw2_b7_sh2p gw2_b7_q gw2_b7_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b7_sh2n gw2_b7_q gw2_b7_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e8_cm gw2_e8_vm 0 1e-07
rgw2_e8_rm gw2_e8_vm vrest 1e+06
ngw2_e8_bias0 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e8_bias1 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e8_bias2 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e8_bias3 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e8_bias4 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e8_bias5 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e8_bias6 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e8_bias7 gw2_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e8_kb vdd gw2_e8_knb 1e+06
ngw2_e8_kmb gw2_e8_knb gw2_e8_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e8_kmt gw2_e8_ktail gw2_e8_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e8_km1 gw2_e8_kd1 gw2_e8_vm gw2_e8_ktail 0 nch W=4e-06 L=4e-06
ngw2_e8_km2 gw2_e8_ko1 gw2_e8_h gw2_e8_ktail 0 nch W=4e-06 L=4e-06
ngw2_e8_km3 gw2_e8_kd1 gw2_e8_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e8_km4 gw2_e8_ko1 gw2_e8_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e8_kporclamp gw2_e8_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e8_ki1p gw2_e8_qb gw2_e8_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e8_ki1n gw2_e8_qb gw2_e8_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e8_ki2p gw2_e8_q gw2_e8_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e8_ki2n gw2_e8_q gw2_e8_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e8_hra gw2_e8_h vthe 1e+06
rgw2_e8_hrf gw2_e8_h gw2_e8_qb 1.9e+07
cgw2_e8_hc gw2_e8_h 0 2.1e-09
ngw2_e8_dis gw2_e8_vm gw2_e8_q gw2_e8_vmd 0 nch W=4e-06 L=1e-06
rgw2_e8_rdis gw2_e8_vmd vrest 220000
ngw2_e8_rp gw2_e8_rt gw2_e8_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e8_rrc gw2_e8_rt gw2_e8_rec 10000
cgw2_e8_rc gw2_e8_rec 0 1e-07
rgw2_e8_rr gw2_e8_rec 0 8.2e+06
ngw2_e8_sh1 gw2_e8_vm gw2_e8_rec gw2_e8_vms 0 nch W=2e-06 L=1e-06
ngw2_e8_sh2 gw2_e8_vms gw2_e8_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e8_porh gw2_e8_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e8_porm gw2_e8_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e8_ip gw2_e8_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e8_in gw2_e8_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b8_sw gw2_b8_t gw2_e8_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b8_rc gw2_b8_t gw2_b8 10000
cgw2_b8_c gw2_b8 0 1e-07
rgw2_b8_rl gw2_b8 0 2.2e+07
ngw2_b8_sh1p gw2_b8_n gw2_b8 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b8_sh1n gw2_b8_n gw2_b8 0 0 nch W=1.2e-06 L=5e-07
ngw2_b8_sh2p gw2_b8_q gw2_b8_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b8_sh2n gw2_b8_q gw2_b8_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e9_cm gw2_e9_vm 0 1e-07
rgw2_e9_rm gw2_e9_vm vrest 1e+06
ngw2_e9_bias0 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias1 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias2 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias3 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias4 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias5 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias6 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias7 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e9_bias8 gw2_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e9_kb vdd gw2_e9_knb 1e+06
ngw2_e9_kmb gw2_e9_knb gw2_e9_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e9_kmt gw2_e9_ktail gw2_e9_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e9_km1 gw2_e9_kd1 gw2_e9_vm gw2_e9_ktail 0 nch W=4e-06 L=4e-06
ngw2_e9_km2 gw2_e9_ko1 gw2_e9_h gw2_e9_ktail 0 nch W=4e-06 L=4e-06
ngw2_e9_km3 gw2_e9_kd1 gw2_e9_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e9_km4 gw2_e9_ko1 gw2_e9_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e9_kporclamp gw2_e9_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e9_ki1p gw2_e9_qb gw2_e9_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e9_ki1n gw2_e9_qb gw2_e9_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e9_ki2p gw2_e9_q gw2_e9_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e9_ki2n gw2_e9_q gw2_e9_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e9_hra gw2_e9_h vthe 1e+06
rgw2_e9_hrf gw2_e9_h gw2_e9_qb 1.9e+07
cgw2_e9_hc gw2_e9_h 0 2.1e-09
ngw2_e9_dis gw2_e9_vm gw2_e9_q gw2_e9_vmd 0 nch W=4e-06 L=1e-06
rgw2_e9_rdis gw2_e9_vmd vrest 220000
ngw2_e9_rp gw2_e9_rt gw2_e9_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e9_rrc gw2_e9_rt gw2_e9_rec 10000
cgw2_e9_rc gw2_e9_rec 0 1e-07
rgw2_e9_rr gw2_e9_rec 0 8.2e+06
ngw2_e9_sh1 gw2_e9_vm gw2_e9_rec gw2_e9_vms 0 nch W=2e-06 L=1e-06
ngw2_e9_sh2 gw2_e9_vms gw2_e9_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e9_porh gw2_e9_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e9_porm gw2_e9_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e9_ip gw2_e9_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e9_in gw2_e9_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b9_sw gw2_b9_t gw2_e9_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b9_rc gw2_b9_t gw2_b9 10000
cgw2_b9_c gw2_b9 0 1e-07
rgw2_b9_rl gw2_b9 0 2.2e+07
ngw2_b9_sh1p gw2_b9_n gw2_b9 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b9_sh1n gw2_b9_n gw2_b9 0 0 nch W=1.2e-06 L=5e-07
ngw2_b9_sh2p gw2_b9_q gw2_b9_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b9_sh2n gw2_b9_q gw2_b9_n 0 0 nch W=1.2e-06 L=5e-07
cgw2_e10_cm gw2_e10_vm 0 1e-07
rgw2_e10_rm gw2_e10_vm vrest 1e+06
ngw2_e10_bias0 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias1 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias2 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias3 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias4 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias5 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias6 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias7 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias8 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw2_e10_bias9 gw2_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw2_e10_kb vdd gw2_e10_knb 1e+06
ngw2_e10_kmb gw2_e10_knb gw2_e10_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e10_kmt gw2_e10_ktail gw2_e10_knb 0 0 nch W=4e-06 L=4e-06
ngw2_e10_km1 gw2_e10_kd1 gw2_e10_vm gw2_e10_ktail 0 nch W=4e-06 L=4e-06
ngw2_e10_km2 gw2_e10_ko1 gw2_e10_h gw2_e10_ktail 0 nch W=4e-06 L=4e-06
ngw2_e10_km3 gw2_e10_kd1 gw2_e10_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e10_km4 gw2_e10_ko1 gw2_e10_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_e10_kporclamp gw2_e10_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_e10_ki1p gw2_e10_qb gw2_e10_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e10_ki1n gw2_e10_qb gw2_e10_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_e10_ki2p gw2_e10_q gw2_e10_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_e10_ki2n gw2_e10_q gw2_e10_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_e10_hra gw2_e10_h vthe 1e+06
rgw2_e10_hrf gw2_e10_h gw2_e10_qb 1.9e+07
cgw2_e10_hc gw2_e10_h 0 2.1e-09
ngw2_e10_dis gw2_e10_vm gw2_e10_q gw2_e10_vmd 0 nch W=4e-06 L=1e-06
rgw2_e10_rdis gw2_e10_vmd vrest 220000
ngw2_e10_rp gw2_e10_rt gw2_e10_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_e10_rrc gw2_e10_rt gw2_e10_rec 10000
cgw2_e10_rc gw2_e10_rec 0 1e-07
rgw2_e10_rr gw2_e10_rec 0 8.2e+06
ngw2_e10_sh1 gw2_e10_vm gw2_e10_rec gw2_e10_vms 0 nch W=2e-06 L=1e-06
ngw2_e10_sh2 gw2_e10_vms gw2_e10_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_e10_porh gw2_e10_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_e10_porm gw2_e10_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_e10_ip gw2_e10_vm s2_ya vdd vsrc pch W=4e-06 L=4e-06
ngw2_e10_in gw2_e10_vm s2_zb 0 0 nch W=4e-06 L=4e-06
ngw2_b10_sw gw2_b10_t gw2_e10_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_b10_rc gw2_b10_t gw2_b10 10000
cgw2_b10_c gw2_b10 0 1e-07
rgw2_b10_rl gw2_b10 0 2.2e+07
ngw2_b10_sh1p gw2_b10_n gw2_b10 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b10_sh1n gw2_b10_n gw2_b10 0 0 nch W=1.2e-06 L=5e-07
ngw2_b10_sh2p gw2_b10_q gw2_b10_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_b10_sh2n gw2_b10_q gw2_b10_n 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a0_npa gw2_and_a0_nb gw2_b1_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a0_npb gw2_and_a0_nb gw2_b2_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a0_nrpd gw2_and_a0_nb 0 1e+06
ngw2_and_a0_ip gw2_and_g0 gw2_and_a0_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a0_in gw2_and_g0 gw2_and_a0_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a1_npa gw2_and_a1_nb gw2_b3_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a1_npb gw2_and_a1_nb gw2_b4_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a1_nrpd gw2_and_a1_nb 0 1e+06
ngw2_and_a1_ip gw2_and_g1 gw2_and_a1_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a1_in gw2_and_g1 gw2_and_a1_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a2_npa gw2_and_a2_nb gw2_b5_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a2_npb gw2_and_a2_nb gw2_b6_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a2_nrpd gw2_and_a2_nb 0 1e+06
ngw2_and_a2_ip gw2_and_g2 gw2_and_a2_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a2_in gw2_and_g2 gw2_and_a2_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a3_npa gw2_and_a3_nb gw2_b7_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a3_npb gw2_and_a3_nb gw2_b8_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a3_nrpd gw2_and_a3_nb 0 1e+06
ngw2_and_a3_ip gw2_and_g3 gw2_and_a3_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a3_in gw2_and_g3 gw2_and_a3_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a4_npa gw2_and_a4_nb gw2_b9_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a4_npb gw2_and_a4_nb gw2_b10_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a4_nrpd gw2_and_a4_nb 0 1e+06
ngw2_and_a4_ip gw2_and_g4 gw2_and_a4_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a4_in gw2_and_g4 gw2_and_a4_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a5_npa gw2_and_a5_nb gw2_and_g0 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a5_npb gw2_and_a5_nb gw2_and_g1 vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a5_nrpd gw2_and_a5_nb 0 1e+06
ngw2_and_a5_ip gw2_and_g5 gw2_and_a5_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a5_in gw2_and_g5 gw2_and_a5_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a6_npa gw2_and_a6_nb gw2_and_g2 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a6_npb gw2_and_a6_nb gw2_and_g3 vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a6_nrpd gw2_and_a6_nb 0 1e+06
ngw2_and_a6_ip gw2_and_g6 gw2_and_a6_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a6_in gw2_and_g6 gw2_and_a6_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a7_npa gw2_and_a7_nb gw2_and_g5 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a7_npb gw2_and_a7_nb gw2_and_g6 vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a7_nrpd gw2_and_a7_nb 0 1e+06
ngw2_and_a7_ip gw2_and_g7 gw2_and_a7_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a7_in gw2_and_g7 gw2_and_a7_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_and_a8_npa gw2_and_a8_nb gw2_and_g7 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a8_npb gw2_and_a8_nb gw2_and_g4 vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_and_a8_nrpd gw2_and_a8_nb 0 1e+06
ngw2_and_a8_ip gw2_and_g8 gw2_and_a8_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_and_a8_in gw2_and_g8 gw2_and_a8_nb 0 0 nch W=1.2e-06 L=5e-07
ngw2_gip gw2_gb gw2_and_g8 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_gin gw2_gb gw2_and_g8 0 0 nch W=1.2e-06 L=5e-07
cgw2_col_cm gw2_col_vm 0 1e-07
rgw2_col_rm gw2_col_vm vrest 1e+06
rgw2_col_kb vdd gw2_col_knb 1e+06
ngw2_col_kmb gw2_col_knb gw2_col_knb 0 0 nch W=4e-06 L=4e-06
ngw2_col_kmt gw2_col_ktail gw2_col_knb 0 0 nch W=4e-06 L=4e-06
ngw2_col_km1 gw2_col_kd1 gw2_col_vm gw2_col_ktail 0 nch W=4e-06 L=4e-06
ngw2_col_km2 gw2_col_ko1 gw2_col_h gw2_col_ktail 0 nch W=4e-06 L=4e-06
ngw2_col_km3 gw2_col_kd1 gw2_col_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_col_km4 gw2_col_ko1 gw2_col_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw2_col_kporclamp gw2_col_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw2_col_ki1p gw2_col_qb gw2_col_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_col_ki1n gw2_col_qb gw2_col_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw2_col_ki2p gw2_col_q gw2_col_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_col_ki2n gw2_col_q gw2_col_qb 0 0 nch W=1.2e-06 L=5e-07
rgw2_col_hra gw2_col_h vthe 1e+06
rgw2_col_hrf gw2_col_h gw2_col_qb 1.9e+07
cgw2_col_hc gw2_col_h 0 2.1e-09
ngw2_col_dis gw2_col_vm gw2_col_q gw2_col_vmd 0 nch W=4e-06 L=1e-06
rgw2_col_rdis gw2_col_vmd vrest 220000
ngw2_col_rp gw2_col_rt gw2_col_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_col_rrc gw2_col_rt gw2_col_rec 10000
cgw2_col_rc gw2_col_rec 0 1e-07
rgw2_col_rr gw2_col_rec 0 8.2e+06
ngw2_col_sh1 gw2_col_vm gw2_col_rec gw2_col_vms 0 nch W=2e-06 L=1e-06
ngw2_col_sh2 gw2_col_vms gw2_col_qb vrest 0 nch W=2e-06 L=1e-06
ngw2_col_porh gw2_col_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw2_col_porm gw2_col_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw2_cin_refn gw2_cin_local_p ilim_n 0 0 nch W=4e-06 L=4e-06
ngw2_cin_refp gw2_cin_local_p gw2_cin_local_p vdd vsrc pch W=4e-06 L=4e-06
ngw2_cin_eni_p gw2_cin_ena gw2_gb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_cin_eni_n gw2_cin_ena gw2_gb 0 0 nch W=1.2e-06 L=5e-07
ngw2_cin_cp gw2_col_vm gw2_cin_cg vdd vsrc pch W=4e-06 L=4e-06
ngw2_cin_bias gw2_cin_local_p gw2_gb gw2_cin_cg vsrc pch W=1.2e-06 L=1e-06
ngw2_cin_off gw2_cin_cg gw2_cin_ena vdd vsrc pch W=2.4e-06 L=1e-06
ngw2_op_tsw gw2_op_tt gw2_col_qb vdd vsrc pch W=2e-06 L=1e-06
rgw2_op_trc gw2_op_tt gw2_op_at 10000
cgw2_op_tc gw2_op_at 0 1e-07
rgw2_op_trl gw2_op_at 0 2.2e+07
ngw2_op_sh1p gw2_op_an gw2_op_at vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_op_sh1n gw2_op_an gw2_op_at 0 0 nch W=1.2e-06 L=5e-07
ngw2_op_sh2p gw2_op_aq gw2_op_an vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_op_sh2n gw2_op_aq gw2_op_an 0 0 nch W=1.2e-06 L=5e-07
ngw2_op_abp gw2_op_aqb gw2_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_op_abn gw2_op_aqb gw2_op_aq 0 0 nch W=1.2e-06 L=5e-07
rgw2_op_dr gw2_op_aq gw2_op_ad 1e+06
cgw2_op_dc gw2_op_ad 0 3.3e-07
ngw2_op_d2p gw2_op_adn gw2_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_op_d2n gw2_op_adn gw2_op_ad 0 0 nch W=1.2e-06 L=5e-07
ngw2_op_gpa gw2_op_pb gw2_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_op_gpb gw2_op_pb gw2_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rgw2_op_grpd gw2_op_pb 0 1e+06
ngw2_op_op gw2_op_p gw2_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
ngw2_op_on gw2_op_p gw2_op_pb 0 0 nch W=1.2e-06 L=5e-07
nhsw2_sw hsw2_sd gw2_col_qb vdd vsrc pch W=4e-06 L=5e-07
rhsw2_rr hsw2_sd hsw2_h1 100000
chsw2_c1 hsw2_h1 0 1e-06
rhsw2_r2 hsw2_h1 hw2 1e+06
chsw2_c2 hw2 0 4.7e-07
rhsw2_rl hw2 0 4.7e+06
cspwc2 spw2 0 1e-07
rspwl2 spw2 vmid 1e+06
nspwi2_refn spwi2_local_p iref_n 0 0 nch W=4e-06 L=4e-06
nspwi2_refp spwi2_local_p spwi2_local_p vdd vsrc pch W=4e-06 L=4e-06
nspwi2_eni_p spwi2_ena gw2_op_aqb vdd vsrc pch W=2.4e-06 L=5e-07
nspwi2_eni_n spwi2_ena gw2_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nspwi2_cp spw2 spwi2_cg vdd vsrc pch W=2e-06 L=4e-06
nspwi2_bias spwi2_local_p gw2_op_aqb spwi2_cg vsrc pch W=1.2e-06 L=1e-06
nspwi2_off spwi2_cg spwi2_ena vdd vsrc pch W=2.4e-06 L=1e-06
vqes3 s3_te s3_tea DC 0
rs3_ge s3_tea s3_tp 500
cs3_cp s3_tp 0 0.01
rs3_gm s3_tp s3_tn 1000
cs3_cn s3_tn 0 0.0001
bs3_ntc vdd s3_s I=V(vdd,s3_s)/(100000*exp(4250*(1/(298.15+V(s3_tn))-1/298.15)))
bs3_heat 0 s3_th I=V(vdd,s3_s)*V(vdd,s3_s)/(100000*exp(4250*(1/(298.15+V(s3_tn))-1/298.15)))
vqhs3 s3_th s3_tn DC 0
rs3_rs s3_s 0 100000
rs3_ravg s3_s s3_m 2e+06
cs3_cavg s3_m 0 1e-06
ns3_mpor s3_m por_ok s3_s vsrc pch W=4e-06 L=1e-06
rs3_ab vdd s3_anb 750000
ns3_amb s3_anb s3_anb 0 0 nch W=4e-06 L=4e-06
ns3_amt s3_atl s3_anb 0 0 nch W=4e-06 L=4e-06
ns3_am1 s3_da s3_s s3_atl 0 nch W=1e-06 L=4e-06
ns3_am2 s3_db s3_m s3_atl 0 nch W=1e-06 L=4e-06
rs3_ara vdd s3_da 680000
rs3_arb vdd s3_db 680000
ns3_tt s3_tl ilim_n 0 0 nch W=4e-06 L=4e-06
ns3_ta s3_ya s3_db s3_tl 0 nch W=1e-05 L=2e-06
ns3_tb s3_yb s3_da s3_tl 0 nch W=1e-05 L=2e-06
ns3_la s3_ya s3_ya vdd vsrc pch W=4e-06 L=4e-06
ns3_lb s3_yb s3_yb vdd vsrc pch W=4e-06 L=4e-06
ns3_ca s3_za s3_ya vdd vsrc pch W=4e-06 L=4e-06
ns3_na s3_za s3_za 0 0 nch W=4e-06 L=4e-06
ns3_cb s3_zb s3_yb vdd vsrc pch W=4e-06 L=4e-06
ns3_nb s3_zb s3_zb 0 0 nch W=4e-06 L=4e-06
cgw3_e1_cm gw3_e1_vm 0 1e-07
rgw3_e1_rm gw3_e1_vm vrest 1e+06
ngw3_e1_bias0 gw3_e1_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e1_kb vdd gw3_e1_knb 1e+06
ngw3_e1_kmb gw3_e1_knb gw3_e1_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e1_kmt gw3_e1_ktail gw3_e1_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e1_km1 gw3_e1_kd1 gw3_e1_vm gw3_e1_ktail 0 nch W=4e-06 L=4e-06
ngw3_e1_km2 gw3_e1_ko1 gw3_e1_h gw3_e1_ktail 0 nch W=4e-06 L=4e-06
ngw3_e1_km3 gw3_e1_kd1 gw3_e1_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e1_km4 gw3_e1_ko1 gw3_e1_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e1_kporclamp gw3_e1_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e1_ki1p gw3_e1_qb gw3_e1_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e1_ki1n gw3_e1_qb gw3_e1_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e1_ki2p gw3_e1_q gw3_e1_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e1_ki2n gw3_e1_q gw3_e1_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e1_hra gw3_e1_h vthe 1e+06
rgw3_e1_hrf gw3_e1_h gw3_e1_qb 1.9e+07
cgw3_e1_hc gw3_e1_h 0 2.1e-09
ngw3_e1_dis gw3_e1_vm gw3_e1_q gw3_e1_vmd 0 nch W=4e-06 L=1e-06
rgw3_e1_rdis gw3_e1_vmd vrest 220000
ngw3_e1_rp gw3_e1_rt gw3_e1_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e1_rrc gw3_e1_rt gw3_e1_rec 10000
cgw3_e1_rc gw3_e1_rec 0 1e-07
rgw3_e1_rr gw3_e1_rec 0 8.2e+06
ngw3_e1_sh1 gw3_e1_vm gw3_e1_rec gw3_e1_vms 0 nch W=2e-06 L=1e-06
ngw3_e1_sh2 gw3_e1_vms gw3_e1_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e1_porh gw3_e1_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e1_porm gw3_e1_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e1_ip gw3_e1_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e1_in gw3_e1_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b1_sw gw3_b1_t gw3_e1_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b1_rc gw3_b1_t gw3_b1 10000
cgw3_b1_c gw3_b1 0 1e-07
rgw3_b1_rl gw3_b1 0 2.2e+07
ngw3_b1_sh1p gw3_b1_n gw3_b1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b1_sh1n gw3_b1_n gw3_b1 0 0 nch W=1.2e-06 L=5e-07
ngw3_b1_sh2p gw3_b1_q gw3_b1_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b1_sh2n gw3_b1_q gw3_b1_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e2_cm gw3_e2_vm 0 1e-07
rgw3_e2_rm gw3_e2_vm vrest 1e+06
ngw3_e2_bias0 gw3_e2_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e2_bias1 gw3_e2_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e2_kb vdd gw3_e2_knb 1e+06
ngw3_e2_kmb gw3_e2_knb gw3_e2_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e2_kmt gw3_e2_ktail gw3_e2_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e2_km1 gw3_e2_kd1 gw3_e2_vm gw3_e2_ktail 0 nch W=4e-06 L=4e-06
ngw3_e2_km2 gw3_e2_ko1 gw3_e2_h gw3_e2_ktail 0 nch W=4e-06 L=4e-06
ngw3_e2_km3 gw3_e2_kd1 gw3_e2_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e2_km4 gw3_e2_ko1 gw3_e2_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e2_kporclamp gw3_e2_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e2_ki1p gw3_e2_qb gw3_e2_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e2_ki1n gw3_e2_qb gw3_e2_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e2_ki2p gw3_e2_q gw3_e2_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e2_ki2n gw3_e2_q gw3_e2_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e2_hra gw3_e2_h vthe 1e+06
rgw3_e2_hrf gw3_e2_h gw3_e2_qb 1.9e+07
cgw3_e2_hc gw3_e2_h 0 2.1e-09
ngw3_e2_dis gw3_e2_vm gw3_e2_q gw3_e2_vmd 0 nch W=4e-06 L=1e-06
rgw3_e2_rdis gw3_e2_vmd vrest 220000
ngw3_e2_rp gw3_e2_rt gw3_e2_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e2_rrc gw3_e2_rt gw3_e2_rec 10000
cgw3_e2_rc gw3_e2_rec 0 1e-07
rgw3_e2_rr gw3_e2_rec 0 8.2e+06
ngw3_e2_sh1 gw3_e2_vm gw3_e2_rec gw3_e2_vms 0 nch W=2e-06 L=1e-06
ngw3_e2_sh2 gw3_e2_vms gw3_e2_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e2_porh gw3_e2_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e2_porm gw3_e2_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e2_ip gw3_e2_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e2_in gw3_e2_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b2_sw gw3_b2_t gw3_e2_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b2_rc gw3_b2_t gw3_b2 10000
cgw3_b2_c gw3_b2 0 1e-07
rgw3_b2_rl gw3_b2 0 2.2e+07
ngw3_b2_sh1p gw3_b2_n gw3_b2 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b2_sh1n gw3_b2_n gw3_b2 0 0 nch W=1.2e-06 L=5e-07
ngw3_b2_sh2p gw3_b2_q gw3_b2_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b2_sh2n gw3_b2_q gw3_b2_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e3_cm gw3_e3_vm 0 1e-07
rgw3_e3_rm gw3_e3_vm vrest 1e+06
ngw3_e3_bias0 gw3_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e3_bias1 gw3_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e3_bias2 gw3_e3_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e3_kb vdd gw3_e3_knb 1e+06
ngw3_e3_kmb gw3_e3_knb gw3_e3_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e3_kmt gw3_e3_ktail gw3_e3_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e3_km1 gw3_e3_kd1 gw3_e3_vm gw3_e3_ktail 0 nch W=4e-06 L=4e-06
ngw3_e3_km2 gw3_e3_ko1 gw3_e3_h gw3_e3_ktail 0 nch W=4e-06 L=4e-06
ngw3_e3_km3 gw3_e3_kd1 gw3_e3_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e3_km4 gw3_e3_ko1 gw3_e3_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e3_kporclamp gw3_e3_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e3_ki1p gw3_e3_qb gw3_e3_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e3_ki1n gw3_e3_qb gw3_e3_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e3_ki2p gw3_e3_q gw3_e3_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e3_ki2n gw3_e3_q gw3_e3_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e3_hra gw3_e3_h vthe 1e+06
rgw3_e3_hrf gw3_e3_h gw3_e3_qb 1.9e+07
cgw3_e3_hc gw3_e3_h 0 2.1e-09
ngw3_e3_dis gw3_e3_vm gw3_e3_q gw3_e3_vmd 0 nch W=4e-06 L=1e-06
rgw3_e3_rdis gw3_e3_vmd vrest 220000
ngw3_e3_rp gw3_e3_rt gw3_e3_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e3_rrc gw3_e3_rt gw3_e3_rec 10000
cgw3_e3_rc gw3_e3_rec 0 1e-07
rgw3_e3_rr gw3_e3_rec 0 8.2e+06
ngw3_e3_sh1 gw3_e3_vm gw3_e3_rec gw3_e3_vms 0 nch W=2e-06 L=1e-06
ngw3_e3_sh2 gw3_e3_vms gw3_e3_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e3_porh gw3_e3_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e3_porm gw3_e3_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e3_ip gw3_e3_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e3_in gw3_e3_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b3_sw gw3_b3_t gw3_e3_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b3_rc gw3_b3_t gw3_b3 10000
cgw3_b3_c gw3_b3 0 1e-07
rgw3_b3_rl gw3_b3 0 2.2e+07
ngw3_b3_sh1p gw3_b3_n gw3_b3 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b3_sh1n gw3_b3_n gw3_b3 0 0 nch W=1.2e-06 L=5e-07
ngw3_b3_sh2p gw3_b3_q gw3_b3_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b3_sh2n gw3_b3_q gw3_b3_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e4_cm gw3_e4_vm 0 1e-07
rgw3_e4_rm gw3_e4_vm vrest 1e+06
ngw3_e4_bias0 gw3_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e4_bias1 gw3_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e4_bias2 gw3_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e4_bias3 gw3_e4_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e4_kb vdd gw3_e4_knb 1e+06
ngw3_e4_kmb gw3_e4_knb gw3_e4_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e4_kmt gw3_e4_ktail gw3_e4_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e4_km1 gw3_e4_kd1 gw3_e4_vm gw3_e4_ktail 0 nch W=4e-06 L=4e-06
ngw3_e4_km2 gw3_e4_ko1 gw3_e4_h gw3_e4_ktail 0 nch W=4e-06 L=4e-06
ngw3_e4_km3 gw3_e4_kd1 gw3_e4_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e4_km4 gw3_e4_ko1 gw3_e4_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e4_kporclamp gw3_e4_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e4_ki1p gw3_e4_qb gw3_e4_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e4_ki1n gw3_e4_qb gw3_e4_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e4_ki2p gw3_e4_q gw3_e4_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e4_ki2n gw3_e4_q gw3_e4_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e4_hra gw3_e4_h vthe 1e+06
rgw3_e4_hrf gw3_e4_h gw3_e4_qb 1.9e+07
cgw3_e4_hc gw3_e4_h 0 2.1e-09
ngw3_e4_dis gw3_e4_vm gw3_e4_q gw3_e4_vmd 0 nch W=4e-06 L=1e-06
rgw3_e4_rdis gw3_e4_vmd vrest 220000
ngw3_e4_rp gw3_e4_rt gw3_e4_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e4_rrc gw3_e4_rt gw3_e4_rec 10000
cgw3_e4_rc gw3_e4_rec 0 1e-07
rgw3_e4_rr gw3_e4_rec 0 8.2e+06
ngw3_e4_sh1 gw3_e4_vm gw3_e4_rec gw3_e4_vms 0 nch W=2e-06 L=1e-06
ngw3_e4_sh2 gw3_e4_vms gw3_e4_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e4_porh gw3_e4_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e4_porm gw3_e4_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e4_ip gw3_e4_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e4_in gw3_e4_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b4_sw gw3_b4_t gw3_e4_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b4_rc gw3_b4_t gw3_b4 10000
cgw3_b4_c gw3_b4 0 1e-07
rgw3_b4_rl gw3_b4 0 2.2e+07
ngw3_b4_sh1p gw3_b4_n gw3_b4 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b4_sh1n gw3_b4_n gw3_b4 0 0 nch W=1.2e-06 L=5e-07
ngw3_b4_sh2p gw3_b4_q gw3_b4_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b4_sh2n gw3_b4_q gw3_b4_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e5_cm gw3_e5_vm 0 1e-07
rgw3_e5_rm gw3_e5_vm vrest 1e+06
ngw3_e5_bias0 gw3_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e5_bias1 gw3_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e5_bias2 gw3_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e5_bias3 gw3_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e5_bias4 gw3_e5_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e5_kb vdd gw3_e5_knb 1e+06
ngw3_e5_kmb gw3_e5_knb gw3_e5_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e5_kmt gw3_e5_ktail gw3_e5_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e5_km1 gw3_e5_kd1 gw3_e5_vm gw3_e5_ktail 0 nch W=4e-06 L=4e-06
ngw3_e5_km2 gw3_e5_ko1 gw3_e5_h gw3_e5_ktail 0 nch W=4e-06 L=4e-06
ngw3_e5_km3 gw3_e5_kd1 gw3_e5_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e5_km4 gw3_e5_ko1 gw3_e5_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e5_kporclamp gw3_e5_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e5_ki1p gw3_e5_qb gw3_e5_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e5_ki1n gw3_e5_qb gw3_e5_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e5_ki2p gw3_e5_q gw3_e5_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e5_ki2n gw3_e5_q gw3_e5_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e5_hra gw3_e5_h vthe 1e+06
rgw3_e5_hrf gw3_e5_h gw3_e5_qb 1.9e+07
cgw3_e5_hc gw3_e5_h 0 2.1e-09
ngw3_e5_dis gw3_e5_vm gw3_e5_q gw3_e5_vmd 0 nch W=4e-06 L=1e-06
rgw3_e5_rdis gw3_e5_vmd vrest 220000
ngw3_e5_rp gw3_e5_rt gw3_e5_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e5_rrc gw3_e5_rt gw3_e5_rec 10000
cgw3_e5_rc gw3_e5_rec 0 1e-07
rgw3_e5_rr gw3_e5_rec 0 8.2e+06
ngw3_e5_sh1 gw3_e5_vm gw3_e5_rec gw3_e5_vms 0 nch W=2e-06 L=1e-06
ngw3_e5_sh2 gw3_e5_vms gw3_e5_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e5_porh gw3_e5_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e5_porm gw3_e5_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e5_ip gw3_e5_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e5_in gw3_e5_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b5_sw gw3_b5_t gw3_e5_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b5_rc gw3_b5_t gw3_b5 10000
cgw3_b5_c gw3_b5 0 1e-07
rgw3_b5_rl gw3_b5 0 2.2e+07
ngw3_b5_sh1p gw3_b5_n gw3_b5 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b5_sh1n gw3_b5_n gw3_b5 0 0 nch W=1.2e-06 L=5e-07
ngw3_b5_sh2p gw3_b5_q gw3_b5_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b5_sh2n gw3_b5_q gw3_b5_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e6_cm gw3_e6_vm 0 1e-07
rgw3_e6_rm gw3_e6_vm vrest 1e+06
ngw3_e6_bias0 gw3_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e6_bias1 gw3_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e6_bias2 gw3_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e6_bias3 gw3_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e6_bias4 gw3_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e6_bias5 gw3_e6_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e6_kb vdd gw3_e6_knb 1e+06
ngw3_e6_kmb gw3_e6_knb gw3_e6_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e6_kmt gw3_e6_ktail gw3_e6_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e6_km1 gw3_e6_kd1 gw3_e6_vm gw3_e6_ktail 0 nch W=4e-06 L=4e-06
ngw3_e6_km2 gw3_e6_ko1 gw3_e6_h gw3_e6_ktail 0 nch W=4e-06 L=4e-06
ngw3_e6_km3 gw3_e6_kd1 gw3_e6_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e6_km4 gw3_e6_ko1 gw3_e6_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e6_kporclamp gw3_e6_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e6_ki1p gw3_e6_qb gw3_e6_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e6_ki1n gw3_e6_qb gw3_e6_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e6_ki2p gw3_e6_q gw3_e6_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e6_ki2n gw3_e6_q gw3_e6_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e6_hra gw3_e6_h vthe 1e+06
rgw3_e6_hrf gw3_e6_h gw3_e6_qb 1.9e+07
cgw3_e6_hc gw3_e6_h 0 2.1e-09
ngw3_e6_dis gw3_e6_vm gw3_e6_q gw3_e6_vmd 0 nch W=4e-06 L=1e-06
rgw3_e6_rdis gw3_e6_vmd vrest 220000
ngw3_e6_rp gw3_e6_rt gw3_e6_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e6_rrc gw3_e6_rt gw3_e6_rec 10000
cgw3_e6_rc gw3_e6_rec 0 1e-07
rgw3_e6_rr gw3_e6_rec 0 8.2e+06
ngw3_e6_sh1 gw3_e6_vm gw3_e6_rec gw3_e6_vms 0 nch W=2e-06 L=1e-06
ngw3_e6_sh2 gw3_e6_vms gw3_e6_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e6_porh gw3_e6_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e6_porm gw3_e6_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e6_ip gw3_e6_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e6_in gw3_e6_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b6_sw gw3_b6_t gw3_e6_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b6_rc gw3_b6_t gw3_b6 10000
cgw3_b6_c gw3_b6 0 1e-07
rgw3_b6_rl gw3_b6 0 2.2e+07
ngw3_b6_sh1p gw3_b6_n gw3_b6 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b6_sh1n gw3_b6_n gw3_b6 0 0 nch W=1.2e-06 L=5e-07
ngw3_b6_sh2p gw3_b6_q gw3_b6_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b6_sh2n gw3_b6_q gw3_b6_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e7_cm gw3_e7_vm 0 1e-07
rgw3_e7_rm gw3_e7_vm vrest 1e+06
ngw3_e7_bias0 gw3_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e7_bias1 gw3_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e7_bias2 gw3_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e7_bias3 gw3_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e7_bias4 gw3_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e7_bias5 gw3_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e7_bias6 gw3_e7_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e7_kb vdd gw3_e7_knb 1e+06
ngw3_e7_kmb gw3_e7_knb gw3_e7_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e7_kmt gw3_e7_ktail gw3_e7_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e7_km1 gw3_e7_kd1 gw3_e7_vm gw3_e7_ktail 0 nch W=4e-06 L=4e-06
ngw3_e7_km2 gw3_e7_ko1 gw3_e7_h gw3_e7_ktail 0 nch W=4e-06 L=4e-06
ngw3_e7_km3 gw3_e7_kd1 gw3_e7_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e7_km4 gw3_e7_ko1 gw3_e7_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e7_kporclamp gw3_e7_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e7_ki1p gw3_e7_qb gw3_e7_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e7_ki1n gw3_e7_qb gw3_e7_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e7_ki2p gw3_e7_q gw3_e7_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e7_ki2n gw3_e7_q gw3_e7_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e7_hra gw3_e7_h vthe 1e+06
rgw3_e7_hrf gw3_e7_h gw3_e7_qb 1.9e+07
cgw3_e7_hc gw3_e7_h 0 2.1e-09
ngw3_e7_dis gw3_e7_vm gw3_e7_q gw3_e7_vmd 0 nch W=4e-06 L=1e-06
rgw3_e7_rdis gw3_e7_vmd vrest 220000
ngw3_e7_rp gw3_e7_rt gw3_e7_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e7_rrc gw3_e7_rt gw3_e7_rec 10000
cgw3_e7_rc gw3_e7_rec 0 1e-07
rgw3_e7_rr gw3_e7_rec 0 8.2e+06
ngw3_e7_sh1 gw3_e7_vm gw3_e7_rec gw3_e7_vms 0 nch W=2e-06 L=1e-06
ngw3_e7_sh2 gw3_e7_vms gw3_e7_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e7_porh gw3_e7_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e7_porm gw3_e7_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e7_ip gw3_e7_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e7_in gw3_e7_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b7_sw gw3_b7_t gw3_e7_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b7_rc gw3_b7_t gw3_b7 10000
cgw3_b7_c gw3_b7 0 1e-07
rgw3_b7_rl gw3_b7 0 2.2e+07
ngw3_b7_sh1p gw3_b7_n gw3_b7 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b7_sh1n gw3_b7_n gw3_b7 0 0 nch W=1.2e-06 L=5e-07
ngw3_b7_sh2p gw3_b7_q gw3_b7_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b7_sh2n gw3_b7_q gw3_b7_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e8_cm gw3_e8_vm 0 1e-07
rgw3_e8_rm gw3_e8_vm vrest 1e+06
ngw3_e8_bias0 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e8_bias1 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e8_bias2 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e8_bias3 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e8_bias4 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e8_bias5 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e8_bias6 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e8_bias7 gw3_e8_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e8_kb vdd gw3_e8_knb 1e+06
ngw3_e8_kmb gw3_e8_knb gw3_e8_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e8_kmt gw3_e8_ktail gw3_e8_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e8_km1 gw3_e8_kd1 gw3_e8_vm gw3_e8_ktail 0 nch W=4e-06 L=4e-06
ngw3_e8_km2 gw3_e8_ko1 gw3_e8_h gw3_e8_ktail 0 nch W=4e-06 L=4e-06
ngw3_e8_km3 gw3_e8_kd1 gw3_e8_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e8_km4 gw3_e8_ko1 gw3_e8_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e8_kporclamp gw3_e8_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e8_ki1p gw3_e8_qb gw3_e8_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e8_ki1n gw3_e8_qb gw3_e8_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e8_ki2p gw3_e8_q gw3_e8_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e8_ki2n gw3_e8_q gw3_e8_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e8_hra gw3_e8_h vthe 1e+06
rgw3_e8_hrf gw3_e8_h gw3_e8_qb 1.9e+07
cgw3_e8_hc gw3_e8_h 0 2.1e-09
ngw3_e8_dis gw3_e8_vm gw3_e8_q gw3_e8_vmd 0 nch W=4e-06 L=1e-06
rgw3_e8_rdis gw3_e8_vmd vrest 220000
ngw3_e8_rp gw3_e8_rt gw3_e8_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e8_rrc gw3_e8_rt gw3_e8_rec 10000
cgw3_e8_rc gw3_e8_rec 0 1e-07
rgw3_e8_rr gw3_e8_rec 0 8.2e+06
ngw3_e8_sh1 gw3_e8_vm gw3_e8_rec gw3_e8_vms 0 nch W=2e-06 L=1e-06
ngw3_e8_sh2 gw3_e8_vms gw3_e8_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e8_porh gw3_e8_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e8_porm gw3_e8_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e8_ip gw3_e8_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e8_in gw3_e8_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b8_sw gw3_b8_t gw3_e8_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b8_rc gw3_b8_t gw3_b8 10000
cgw3_b8_c gw3_b8 0 1e-07
rgw3_b8_rl gw3_b8 0 2.2e+07
ngw3_b8_sh1p gw3_b8_n gw3_b8 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b8_sh1n gw3_b8_n gw3_b8 0 0 nch W=1.2e-06 L=5e-07
ngw3_b8_sh2p gw3_b8_q gw3_b8_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b8_sh2n gw3_b8_q gw3_b8_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e9_cm gw3_e9_vm 0 1e-07
rgw3_e9_rm gw3_e9_vm vrest 1e+06
ngw3_e9_bias0 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias1 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias2 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias3 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias4 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias5 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias6 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias7 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e9_bias8 gw3_e9_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e9_kb vdd gw3_e9_knb 1e+06
ngw3_e9_kmb gw3_e9_knb gw3_e9_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e9_kmt gw3_e9_ktail gw3_e9_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e9_km1 gw3_e9_kd1 gw3_e9_vm gw3_e9_ktail 0 nch W=4e-06 L=4e-06
ngw3_e9_km2 gw3_e9_ko1 gw3_e9_h gw3_e9_ktail 0 nch W=4e-06 L=4e-06
ngw3_e9_km3 gw3_e9_kd1 gw3_e9_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e9_km4 gw3_e9_ko1 gw3_e9_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e9_kporclamp gw3_e9_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e9_ki1p gw3_e9_qb gw3_e9_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e9_ki1n gw3_e9_qb gw3_e9_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e9_ki2p gw3_e9_q gw3_e9_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e9_ki2n gw3_e9_q gw3_e9_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e9_hra gw3_e9_h vthe 1e+06
rgw3_e9_hrf gw3_e9_h gw3_e9_qb 1.9e+07
cgw3_e9_hc gw3_e9_h 0 2.1e-09
ngw3_e9_dis gw3_e9_vm gw3_e9_q gw3_e9_vmd 0 nch W=4e-06 L=1e-06
rgw3_e9_rdis gw3_e9_vmd vrest 220000
ngw3_e9_rp gw3_e9_rt gw3_e9_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e9_rrc gw3_e9_rt gw3_e9_rec 10000
cgw3_e9_rc gw3_e9_rec 0 1e-07
rgw3_e9_rr gw3_e9_rec 0 8.2e+06
ngw3_e9_sh1 gw3_e9_vm gw3_e9_rec gw3_e9_vms 0 nch W=2e-06 L=1e-06
ngw3_e9_sh2 gw3_e9_vms gw3_e9_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e9_porh gw3_e9_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e9_porm gw3_e9_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e9_ip gw3_e9_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e9_in gw3_e9_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b9_sw gw3_b9_t gw3_e9_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b9_rc gw3_b9_t gw3_b9 10000
cgw3_b9_c gw3_b9 0 1e-07
rgw3_b9_rl gw3_b9 0 2.2e+07
ngw3_b9_sh1p gw3_b9_n gw3_b9 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b9_sh1n gw3_b9_n gw3_b9 0 0 nch W=1.2e-06 L=5e-07
ngw3_b9_sh2p gw3_b9_q gw3_b9_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b9_sh2n gw3_b9_q gw3_b9_n 0 0 nch W=1.2e-06 L=5e-07
cgw3_e10_cm gw3_e10_vm 0 1e-07
rgw3_e10_rm gw3_e10_vm vrest 1e+06
ngw3_e10_bias0 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias1 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias2 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias3 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias4 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias5 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias6 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias7 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias8 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
ngw3_e10_bias9 gw3_e10_vm istep_n 0 0 nch W=4e-06 L=4e-06
rgw3_e10_kb vdd gw3_e10_knb 1e+06
ngw3_e10_kmb gw3_e10_knb gw3_e10_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e10_kmt gw3_e10_ktail gw3_e10_knb 0 0 nch W=4e-06 L=4e-06
ngw3_e10_km1 gw3_e10_kd1 gw3_e10_vm gw3_e10_ktail 0 nch W=4e-06 L=4e-06
ngw3_e10_km2 gw3_e10_ko1 gw3_e10_h gw3_e10_ktail 0 nch W=4e-06 L=4e-06
ngw3_e10_km3 gw3_e10_kd1 gw3_e10_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e10_km4 gw3_e10_ko1 gw3_e10_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_e10_kporclamp gw3_e10_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_e10_ki1p gw3_e10_qb gw3_e10_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e10_ki1n gw3_e10_qb gw3_e10_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_e10_ki2p gw3_e10_q gw3_e10_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_e10_ki2n gw3_e10_q gw3_e10_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_e10_hra gw3_e10_h vthe 1e+06
rgw3_e10_hrf gw3_e10_h gw3_e10_qb 1.9e+07
cgw3_e10_hc gw3_e10_h 0 2.1e-09
ngw3_e10_dis gw3_e10_vm gw3_e10_q gw3_e10_vmd 0 nch W=4e-06 L=1e-06
rgw3_e10_rdis gw3_e10_vmd vrest 220000
ngw3_e10_rp gw3_e10_rt gw3_e10_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_e10_rrc gw3_e10_rt gw3_e10_rec 10000
cgw3_e10_rc gw3_e10_rec 0 1e-07
rgw3_e10_rr gw3_e10_rec 0 8.2e+06
ngw3_e10_sh1 gw3_e10_vm gw3_e10_rec gw3_e10_vms 0 nch W=2e-06 L=1e-06
ngw3_e10_sh2 gw3_e10_vms gw3_e10_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_e10_porh gw3_e10_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_e10_porm gw3_e10_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_e10_ip gw3_e10_vm s3_ya vdd vsrc pch W=4e-06 L=4e-06
ngw3_e10_in gw3_e10_vm s3_zb 0 0 nch W=4e-06 L=4e-06
ngw3_b10_sw gw3_b10_t gw3_e10_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_b10_rc gw3_b10_t gw3_b10 10000
cgw3_b10_c gw3_b10 0 1e-07
rgw3_b10_rl gw3_b10 0 2.2e+07
ngw3_b10_sh1p gw3_b10_n gw3_b10 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b10_sh1n gw3_b10_n gw3_b10 0 0 nch W=1.2e-06 L=5e-07
ngw3_b10_sh2p gw3_b10_q gw3_b10_n vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_b10_sh2n gw3_b10_q gw3_b10_n 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a0_npa gw3_and_a0_nb gw3_b1_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a0_npb gw3_and_a0_nb gw3_b2_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a0_nrpd gw3_and_a0_nb 0 1e+06
ngw3_and_a0_ip gw3_and_g0 gw3_and_a0_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a0_in gw3_and_g0 gw3_and_a0_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a1_npa gw3_and_a1_nb gw3_b3_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a1_npb gw3_and_a1_nb gw3_b4_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a1_nrpd gw3_and_a1_nb 0 1e+06
ngw3_and_a1_ip gw3_and_g1 gw3_and_a1_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a1_in gw3_and_g1 gw3_and_a1_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a2_npa gw3_and_a2_nb gw3_b5_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a2_npb gw3_and_a2_nb gw3_b6_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a2_nrpd gw3_and_a2_nb 0 1e+06
ngw3_and_a2_ip gw3_and_g2 gw3_and_a2_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a2_in gw3_and_g2 gw3_and_a2_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a3_npa gw3_and_a3_nb gw3_b7_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a3_npb gw3_and_a3_nb gw3_b8_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a3_nrpd gw3_and_a3_nb 0 1e+06
ngw3_and_a3_ip gw3_and_g3 gw3_and_a3_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a3_in gw3_and_g3 gw3_and_a3_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a4_npa gw3_and_a4_nb gw3_b9_q vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a4_npb gw3_and_a4_nb gw3_b10_q vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a4_nrpd gw3_and_a4_nb 0 1e+06
ngw3_and_a4_ip gw3_and_g4 gw3_and_a4_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a4_in gw3_and_g4 gw3_and_a4_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a5_npa gw3_and_a5_nb gw3_and_g0 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a5_npb gw3_and_a5_nb gw3_and_g1 vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a5_nrpd gw3_and_a5_nb 0 1e+06
ngw3_and_a5_ip gw3_and_g5 gw3_and_a5_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a5_in gw3_and_g5 gw3_and_a5_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a6_npa gw3_and_a6_nb gw3_and_g2 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a6_npb gw3_and_a6_nb gw3_and_g3 vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a6_nrpd gw3_and_a6_nb 0 1e+06
ngw3_and_a6_ip gw3_and_g6 gw3_and_a6_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a6_in gw3_and_g6 gw3_and_a6_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a7_npa gw3_and_a7_nb gw3_and_g5 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a7_npb gw3_and_a7_nb gw3_and_g6 vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a7_nrpd gw3_and_a7_nb 0 1e+06
ngw3_and_a7_ip gw3_and_g7 gw3_and_a7_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a7_in gw3_and_g7 gw3_and_a7_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_and_a8_npa gw3_and_a8_nb gw3_and_g7 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a8_npb gw3_and_a8_nb gw3_and_g4 vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_and_a8_nrpd gw3_and_a8_nb 0 1e+06
ngw3_and_a8_ip gw3_and_g8 gw3_and_a8_nb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_and_a8_in gw3_and_g8 gw3_and_a8_nb 0 0 nch W=1.2e-06 L=5e-07
ngw3_gip gw3_gb gw3_and_g8 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_gin gw3_gb gw3_and_g8 0 0 nch W=1.2e-06 L=5e-07
cgw3_col_cm gw3_col_vm 0 1e-07
rgw3_col_rm gw3_col_vm vrest 1e+06
rgw3_col_kb vdd gw3_col_knb 1e+06
ngw3_col_kmb gw3_col_knb gw3_col_knb 0 0 nch W=4e-06 L=4e-06
ngw3_col_kmt gw3_col_ktail gw3_col_knb 0 0 nch W=4e-06 L=4e-06
ngw3_col_km1 gw3_col_kd1 gw3_col_vm gw3_col_ktail 0 nch W=4e-06 L=4e-06
ngw3_col_km2 gw3_col_ko1 gw3_col_h gw3_col_ktail 0 nch W=4e-06 L=4e-06
ngw3_col_km3 gw3_col_kd1 gw3_col_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_col_km4 gw3_col_ko1 gw3_col_kd1 vdd vsrc pch W=4e-06 L=4e-06
ngw3_col_kporclamp gw3_col_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ngw3_col_ki1p gw3_col_qb gw3_col_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_col_ki1n gw3_col_qb gw3_col_ko1 0 0 nch W=1.2e-06 L=5e-07
ngw3_col_ki2p gw3_col_q gw3_col_qb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_col_ki2n gw3_col_q gw3_col_qb 0 0 nch W=1.2e-06 L=5e-07
rgw3_col_hra gw3_col_h vthe 1e+06
rgw3_col_hrf gw3_col_h gw3_col_qb 1.9e+07
cgw3_col_hc gw3_col_h 0 2.1e-09
ngw3_col_dis gw3_col_vm gw3_col_q gw3_col_vmd 0 nch W=4e-06 L=1e-06
rgw3_col_rdis gw3_col_vmd vrest 220000
ngw3_col_rp gw3_col_rt gw3_col_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_col_rrc gw3_col_rt gw3_col_rec 10000
cgw3_col_rc gw3_col_rec 0 1e-07
rgw3_col_rr gw3_col_rec 0 8.2e+06
ngw3_col_sh1 gw3_col_vm gw3_col_rec gw3_col_vms 0 nch W=2e-06 L=1e-06
ngw3_col_sh2 gw3_col_vms gw3_col_qb vrest 0 nch W=2e-06 L=1e-06
ngw3_col_porh gw3_col_h por_hold vthe 0 nch W=2e-06 L=1e-06
ngw3_col_porm gw3_col_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ngw3_cin_refn gw3_cin_local_p ilim_n 0 0 nch W=4e-06 L=4e-06
ngw3_cin_refp gw3_cin_local_p gw3_cin_local_p vdd vsrc pch W=4e-06 L=4e-06
ngw3_cin_eni_p gw3_cin_ena gw3_gb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_cin_eni_n gw3_cin_ena gw3_gb 0 0 nch W=1.2e-06 L=5e-07
ngw3_cin_cp gw3_col_vm gw3_cin_cg vdd vsrc pch W=4e-06 L=4e-06
ngw3_cin_bias gw3_cin_local_p gw3_gb gw3_cin_cg vsrc pch W=1.2e-06 L=1e-06
ngw3_cin_off gw3_cin_cg gw3_cin_ena vdd vsrc pch W=2.4e-06 L=1e-06
ngw3_op_tsw gw3_op_tt gw3_col_qb vdd vsrc pch W=2e-06 L=1e-06
rgw3_op_trc gw3_op_tt gw3_op_at 10000
cgw3_op_tc gw3_op_at 0 1e-07
rgw3_op_trl gw3_op_at 0 2.2e+07
ngw3_op_sh1p gw3_op_an gw3_op_at vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_op_sh1n gw3_op_an gw3_op_at 0 0 nch W=1.2e-06 L=5e-07
ngw3_op_sh2p gw3_op_aq gw3_op_an vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_op_sh2n gw3_op_aq gw3_op_an 0 0 nch W=1.2e-06 L=5e-07
ngw3_op_abp gw3_op_aqb gw3_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_op_abn gw3_op_aqb gw3_op_aq 0 0 nch W=1.2e-06 L=5e-07
rgw3_op_dr gw3_op_aq gw3_op_ad 1e+06
cgw3_op_dc gw3_op_ad 0 3.3e-07
ngw3_op_d2p gw3_op_adn gw3_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_op_d2n gw3_op_adn gw3_op_ad 0 0 nch W=1.2e-06 L=5e-07
ngw3_op_gpa gw3_op_pb gw3_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_op_gpb gw3_op_pb gw3_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rgw3_op_grpd gw3_op_pb 0 1e+06
ngw3_op_op gw3_op_p gw3_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
ngw3_op_on gw3_op_p gw3_op_pb 0 0 nch W=1.2e-06 L=5e-07
nhsw3_sw hsw3_sd gw3_col_qb vdd vsrc pch W=4e-06 L=5e-07
rhsw3_rr hsw3_sd hsw3_h1 100000
chsw3_c1 hsw3_h1 0 1e-06
rhsw3_r2 hsw3_h1 hw3 1e+06
chsw3_c2 hw3 0 4.7e-07
rhsw3_rl hw3 0 4.7e+06
cspwc3 spw3 0 1e-07
rspwl3 spw3 vmid 1e+06
nspwi3_refn spwi3_local_p iref_n 0 0 nch W=4e-06 L=4e-06
nspwi3_refp spwi3_local_p spwi3_local_p vdd vsrc pch W=4e-06 L=4e-06
nspwi3_eni_p spwi3_ena gw3_op_aqb vdd vsrc pch W=2.4e-06 L=5e-07
nspwi3_eni_n spwi3_ena gw3_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nspwi3_cp spw3 spwi3_cg vdd vsrc pch W=2e-06 L=4e-06
nspwi3_bias spwi3_local_p gw3_op_aqb spwi3_cg vsrc pch W=1.2e-06 L=1e-06
nspwi3_off spwi3_cg spwi3_ena vdd vsrc pch W=2.4e-06 L=1e-06
cpar_gw1_and_a0_nb gw1_and_a0_nb 0 5e-14
cpar_gw3_and_a0_nb gw3_and_a0_nb 0 5e-14
cpar_gw1_and_a1_nb gw1_and_a1_nb 0 5e-14
cpar_gw3_and_a1_nb gw3_and_a1_nb 0 5e-14
cpar_gw1_and_a2_nb gw1_and_a2_nb 0 5e-14
cpar_gw3_and_a2_nb gw3_and_a2_nb 0 5e-14
cpar_gw1_and_a3_nb gw1_and_a3_nb 0 5e-14
cpar_gw3_and_a3_nb gw3_and_a3_nb 0 5e-14
cpar_gw1_and_a4_nb gw1_and_a4_nb 0 5e-14
cpar_gw3_and_a4_nb gw3_and_a4_nb 0 5e-14
cpar_gw1_and_a5_nb gw1_and_a5_nb 0 5e-14
cpar_gw3_and_a5_nb gw3_and_a5_nb 0 5e-14
cpar_gw1_and_a6_nb gw1_and_a6_nb 0 5e-14
cpar_gw3_and_a6_nb gw3_and_a6_nb 0 5e-14
cpar_gw1_and_a7_nb gw1_and_a7_nb 0 5e-14
cpar_gw3_and_a7_nb gw3_and_a7_nb 0 5e-14
cpar_gw1_and_a8_nb gw1_and_a8_nb 0 5e-14
cpar_gw3_and_a8_nb gw3_and_a8_nb 0 5e-14
cpar_gw1_and_g0 gw1_and_g0 0 5e-14
cpar_gw3_and_g0 gw3_and_g0 0 5e-14
cpar_gw1_and_g1 gw1_and_g1 0 5e-14
cpar_gw3_and_g1 gw3_and_g1 0 5e-14
cpar_gw1_and_g2 gw1_and_g2 0 5e-14
cpar_gw3_and_g2 gw3_and_g2 0 5e-14
cpar_gw1_and_g3 gw1_and_g3 0 5e-14
cpar_gw3_and_g3 gw3_and_g3 0 5e-14
cpar_gw1_and_g4 gw1_and_g4 0 5e-14
cpar_gw3_and_g4 gw3_and_g4 0 5e-14
cpar_gw1_and_g5 gw1_and_g5 0 5e-14
cpar_gw3_and_g5 gw3_and_g5 0 5e-14
cpar_gw1_and_g6 gw1_and_g6 0 5e-14
cpar_gw3_and_g6 gw3_and_g6 0 5e-14
cpar_gw1_and_g7 gw1_and_g7 0 5e-14
cpar_gw3_and_g7 gw3_and_g7 0 5e-14
cpar_gw1_and_g8 gw1_and_g8 0 5e-14
cpar_gw3_and_g8 gw3_and_g8 0 5e-14
cpar_gw1_b1 gw1_b1 0 5e-14
cpar_gw3_b1 gw3_b1 0 5e-14
cpar_gw1_b10 gw1_b10 0 5e-14
cpar_gw3_b10 gw3_b10 0 5e-14
cpar_gw1_b10_n gw1_b10_n 0 5e-14
cpar_gw3_b10_n gw3_b10_n 0 5e-14
cpar_gw1_b10_q gw1_b10_q 0 5e-14
cpar_gw3_b10_q gw3_b10_q 0 5e-14
cpar_gw1_b10_t gw1_b10_t 0 5e-14
cpar_gw3_b10_t gw3_b10_t 0 5e-14
cpar_gw1_b1_n gw1_b1_n 0 5e-14
cpar_gw3_b1_n gw3_b1_n 0 5e-14
cpar_gw1_b1_q gw1_b1_q 0 5e-14
cpar_gw3_b1_q gw3_b1_q 0 5e-14
cpar_gw1_b1_t gw1_b1_t 0 5e-14
cpar_gw3_b1_t gw3_b1_t 0 5e-14
cpar_gw1_b2 gw1_b2 0 5e-14
cpar_gw3_b2 gw3_b2 0 5e-14
cpar_gw1_b2_n gw1_b2_n 0 5e-14
cpar_gw3_b2_n gw3_b2_n 0 5e-14
cpar_gw1_b2_q gw1_b2_q 0 5e-14
cpar_gw3_b2_q gw3_b2_q 0 5e-14
cpar_gw1_b2_t gw1_b2_t 0 5e-14
cpar_gw3_b2_t gw3_b2_t 0 5e-14
cpar_gw1_b3 gw1_b3 0 5e-14
cpar_gw3_b3 gw3_b3 0 5e-14
cpar_gw1_b3_n gw1_b3_n 0 5e-14
cpar_gw3_b3_n gw3_b3_n 0 5e-14
cpar_gw1_b3_q gw1_b3_q 0 5e-14
cpar_gw3_b3_q gw3_b3_q 0 5e-14
cpar_gw1_b3_t gw1_b3_t 0 5e-14
cpar_gw3_b3_t gw3_b3_t 0 5e-14
cpar_gw1_b4 gw1_b4 0 5e-14
cpar_gw3_b4 gw3_b4 0 5e-14
cpar_gw1_b4_n gw1_b4_n 0 5e-14
cpar_gw3_b4_n gw3_b4_n 0 5e-14
cpar_gw1_b4_q gw1_b4_q 0 5e-14
cpar_gw3_b4_q gw3_b4_q 0 5e-14
cpar_gw1_b4_t gw1_b4_t 0 5e-14
cpar_gw3_b4_t gw3_b4_t 0 5e-14
cpar_gw1_b5 gw1_b5 0 5e-14
cpar_gw3_b5 gw3_b5 0 5e-14
cpar_gw1_b5_n gw1_b5_n 0 5e-14
cpar_gw3_b5_n gw3_b5_n 0 5e-14
cpar_gw1_b5_q gw1_b5_q 0 5e-14
cpar_gw3_b5_q gw3_b5_q 0 5e-14
cpar_gw1_b5_t gw1_b5_t 0 5e-14
cpar_gw3_b5_t gw3_b5_t 0 5e-14
cpar_gw1_b6 gw1_b6 0 5e-14
cpar_gw3_b6 gw3_b6 0 5e-14
cpar_gw1_b6_n gw1_b6_n 0 5e-14
cpar_gw3_b6_n gw3_b6_n 0 5e-14
cpar_gw1_b6_q gw1_b6_q 0 5e-14
cpar_gw3_b6_q gw3_b6_q 0 5e-14
cpar_gw1_b6_t gw1_b6_t 0 5e-14
cpar_gw3_b6_t gw3_b6_t 0 5e-14
cpar_gw1_b7 gw1_b7 0 5e-14
cpar_gw3_b7 gw3_b7 0 5e-14
cpar_gw1_b7_n gw1_b7_n 0 5e-14
cpar_gw3_b7_n gw3_b7_n 0 5e-14
cpar_gw1_b7_q gw1_b7_q 0 5e-14
cpar_gw3_b7_q gw3_b7_q 0 5e-14
cpar_gw1_b7_t gw1_b7_t 0 5e-14
cpar_gw3_b7_t gw3_b7_t 0 5e-14
cpar_gw1_b8 gw1_b8 0 5e-14
cpar_gw3_b8 gw3_b8 0 5e-14
cpar_gw1_b8_n gw1_b8_n 0 5e-14
cpar_gw3_b8_n gw3_b8_n 0 5e-14
cpar_gw1_b8_q gw1_b8_q 0 5e-14
cpar_gw3_b8_q gw3_b8_q 0 5e-14
cpar_gw1_b8_t gw1_b8_t 0 5e-14
cpar_gw3_b8_t gw3_b8_t 0 5e-14
cpar_gw1_b9 gw1_b9 0 5e-14
cpar_gw3_b9 gw3_b9 0 5e-14
cpar_gw1_b9_n gw1_b9_n 0 5e-14
cpar_gw3_b9_n gw3_b9_n 0 5e-14
cpar_gw1_b9_q gw1_b9_q 0 5e-14
cpar_gw3_b9_q gw3_b9_q 0 5e-14
cpar_gw1_b9_t gw1_b9_t 0 5e-14
cpar_gw3_b9_t gw3_b9_t 0 5e-14
cpar_gw1_cin_cg gw1_cin_cg 0 5e-14
cpar_gw3_cin_cg gw3_cin_cg 0 5e-14
cpar_gw1_cin_ena gw1_cin_ena 0 5e-14
cpar_gw3_cin_ena gw3_cin_ena 0 5e-14
cpar_gw1_cin_local_p gw1_cin_local_p 0 5e-14
cpar_gw3_cin_local_p gw3_cin_local_p 0 5e-14
cpar_gw1_col_h gw1_col_h 0 5e-14
cpar_gw3_col_h gw3_col_h 0 5e-14
cpar_gw1_col_kd1 gw1_col_kd1 0 5e-14
cpar_gw3_col_kd1 gw3_col_kd1 0 5e-14
cpar_gw1_col_knb gw1_col_knb 0 5e-14
cpar_gw3_col_knb gw3_col_knb 0 5e-14
cpar_gw1_col_ko1 gw1_col_ko1 0 5e-14
cpar_gw3_col_ko1 gw3_col_ko1 0 5e-14
cpar_gw1_col_ktail gw1_col_ktail 0 5e-14
cpar_gw3_col_ktail gw3_col_ktail 0 5e-14
cpar_gw1_col_q gw1_col_q 0 5e-14
cpar_gw3_col_q gw3_col_q 0 5e-14
cpar_gw1_col_qb gw1_col_qb 0 5e-14
cpar_gw3_col_qb gw3_col_qb 0 5e-14
cpar_gw1_col_rec gw1_col_rec 0 5e-14
cpar_gw3_col_rec gw3_col_rec 0 5e-14
cpar_gw1_col_rt gw1_col_rt 0 5e-14
cpar_gw3_col_rt gw3_col_rt 0 5e-14
cpar_gw1_col_vm gw1_col_vm 0 5e-14
cpar_gw3_col_vm gw3_col_vm 0 5e-14
cpar_gw1_col_vmd gw1_col_vmd 0 5e-14
cpar_gw3_col_vmd gw3_col_vmd 0 5e-14
cpar_gw1_col_vms gw1_col_vms 0 5e-14
cpar_gw3_col_vms gw3_col_vms 0 5e-14
cpar_gw1_e10_h gw1_e10_h 0 5e-14
cpar_gw3_e10_h gw3_e10_h 0 5e-14
cpar_gw1_e10_kd1 gw1_e10_kd1 0 5e-14
cpar_gw3_e10_kd1 gw3_e10_kd1 0 5e-14
cpar_gw1_e10_knb gw1_e10_knb 0 5e-14
cpar_gw3_e10_knb gw3_e10_knb 0 5e-14
cpar_gw1_e10_ko1 gw1_e10_ko1 0 5e-14
cpar_gw3_e10_ko1 gw3_e10_ko1 0 5e-14
cpar_gw1_e10_ktail gw1_e10_ktail 0 5e-14
cpar_gw3_e10_ktail gw3_e10_ktail 0 5e-14
cpar_gw1_e10_q gw1_e10_q 0 5e-14
cpar_gw3_e10_q gw3_e10_q 0 5e-14
cpar_gw1_e10_qb gw1_e10_qb 0 5e-14
cpar_gw3_e10_qb gw3_e10_qb 0 5e-14
cpar_gw1_e10_rec gw1_e10_rec 0 5e-14
cpar_gw3_e10_rec gw3_e10_rec 0 5e-14
cpar_gw1_e10_rt gw1_e10_rt 0 5e-14
cpar_gw3_e10_rt gw3_e10_rt 0 5e-14
cpar_gw1_e10_vm gw1_e10_vm 0 5e-14
cpar_gw3_e10_vm gw3_e10_vm 0 5e-14
cpar_gw1_e10_vmd gw1_e10_vmd 0 5e-14
cpar_gw3_e10_vmd gw3_e10_vmd 0 5e-14
cpar_gw1_e10_vms gw1_e10_vms 0 5e-14
cpar_gw3_e10_vms gw3_e10_vms 0 5e-14
cpar_gw1_e1_h gw1_e1_h 0 5e-14
cpar_gw3_e1_h gw3_e1_h 0 5e-14
cpar_gw1_e1_kd1 gw1_e1_kd1 0 5e-14
cpar_gw3_e1_kd1 gw3_e1_kd1 0 5e-14
cpar_gw1_e1_knb gw1_e1_knb 0 5e-14
cpar_gw3_e1_knb gw3_e1_knb 0 5e-14
cpar_gw1_e1_ko1 gw1_e1_ko1 0 5e-14
cpar_gw3_e1_ko1 gw3_e1_ko1 0 5e-14
cpar_gw1_e1_ktail gw1_e1_ktail 0 5e-14
cpar_gw3_e1_ktail gw3_e1_ktail 0 5e-14
cpar_gw1_e1_q gw1_e1_q 0 5e-14
cpar_gw3_e1_q gw3_e1_q 0 5e-14
cpar_gw1_e1_qb gw1_e1_qb 0 5e-14
cpar_gw3_e1_qb gw3_e1_qb 0 5e-14
cpar_gw1_e1_rec gw1_e1_rec 0 5e-14
cpar_gw3_e1_rec gw3_e1_rec 0 5e-14
cpar_gw1_e1_rt gw1_e1_rt 0 5e-14
cpar_gw3_e1_rt gw3_e1_rt 0 5e-14
cpar_gw1_e1_vm gw1_e1_vm 0 5e-14
cpar_gw3_e1_vm gw3_e1_vm 0 5e-14
cpar_gw1_e1_vmd gw1_e1_vmd 0 5e-14
cpar_gw3_e1_vmd gw3_e1_vmd 0 5e-14
cpar_gw1_e1_vms gw1_e1_vms 0 5e-14
cpar_gw3_e1_vms gw3_e1_vms 0 5e-14
cpar_gw1_e2_h gw1_e2_h 0 5e-14
cpar_gw3_e2_h gw3_e2_h 0 5e-14
cpar_gw1_e2_kd1 gw1_e2_kd1 0 5e-14
cpar_gw3_e2_kd1 gw3_e2_kd1 0 5e-14
cpar_gw1_e2_knb gw1_e2_knb 0 5e-14
cpar_gw3_e2_knb gw3_e2_knb 0 5e-14
cpar_gw1_e2_ko1 gw1_e2_ko1 0 5e-14
cpar_gw3_e2_ko1 gw3_e2_ko1 0 5e-14
cpar_gw1_e2_ktail gw1_e2_ktail 0 5e-14
cpar_gw3_e2_ktail gw3_e2_ktail 0 5e-14
cpar_gw1_e2_q gw1_e2_q 0 5e-14
cpar_gw3_e2_q gw3_e2_q 0 5e-14
cpar_gw1_e2_qb gw1_e2_qb 0 5e-14
cpar_gw3_e2_qb gw3_e2_qb 0 5e-14
cpar_gw1_e2_rec gw1_e2_rec 0 5e-14
cpar_gw3_e2_rec gw3_e2_rec 0 5e-14
cpar_gw1_e2_rt gw1_e2_rt 0 5e-14
cpar_gw3_e2_rt gw3_e2_rt 0 5e-14
cpar_gw1_e2_vm gw1_e2_vm 0 5e-14
cpar_gw3_e2_vm gw3_e2_vm 0 5e-14
cpar_gw1_e2_vmd gw1_e2_vmd 0 5e-14
cpar_gw3_e2_vmd gw3_e2_vmd 0 5e-14
cpar_gw1_e2_vms gw1_e2_vms 0 5e-14
cpar_gw3_e2_vms gw3_e2_vms 0 5e-14
cpar_gw1_e3_h gw1_e3_h 0 5e-14
cpar_gw3_e3_h gw3_e3_h 0 5e-14
cpar_gw1_e3_kd1 gw1_e3_kd1 0 5e-14
cpar_gw3_e3_kd1 gw3_e3_kd1 0 5e-14
cpar_gw1_e3_knb gw1_e3_knb 0 5e-14
cpar_gw3_e3_knb gw3_e3_knb 0 5e-14
cpar_gw1_e3_ko1 gw1_e3_ko1 0 5e-14
cpar_gw3_e3_ko1 gw3_e3_ko1 0 5e-14
cpar_gw1_e3_ktail gw1_e3_ktail 0 5e-14
cpar_gw3_e3_ktail gw3_e3_ktail 0 5e-14
cpar_gw1_e3_q gw1_e3_q 0 5e-14
cpar_gw3_e3_q gw3_e3_q 0 5e-14
cpar_gw1_e3_qb gw1_e3_qb 0 5e-14
cpar_gw3_e3_qb gw3_e3_qb 0 5e-14
cpar_gw1_e3_rec gw1_e3_rec 0 5e-14
cpar_gw3_e3_rec gw3_e3_rec 0 5e-14
cpar_gw1_e3_rt gw1_e3_rt 0 5e-14
cpar_gw3_e3_rt gw3_e3_rt 0 5e-14
cpar_gw1_e3_vm gw1_e3_vm 0 5e-14
cpar_gw3_e3_vm gw3_e3_vm 0 5e-14
cpar_gw1_e3_vmd gw1_e3_vmd 0 5e-14
cpar_gw3_e3_vmd gw3_e3_vmd 0 5e-14
cpar_gw1_e3_vms gw1_e3_vms 0 5e-14
cpar_gw3_e3_vms gw3_e3_vms 0 5e-14
cpar_gw1_e4_h gw1_e4_h 0 5e-14
cpar_gw3_e4_h gw3_e4_h 0 5e-14
cpar_gw1_e4_kd1 gw1_e4_kd1 0 5e-14
cpar_gw3_e4_kd1 gw3_e4_kd1 0 5e-14
cpar_gw1_e4_knb gw1_e4_knb 0 5e-14
cpar_gw3_e4_knb gw3_e4_knb 0 5e-14
cpar_gw1_e4_ko1 gw1_e4_ko1 0 5e-14
cpar_gw3_e4_ko1 gw3_e4_ko1 0 5e-14
cpar_gw1_e4_ktail gw1_e4_ktail 0 5e-14
cpar_gw3_e4_ktail gw3_e4_ktail 0 5e-14
cpar_gw1_e4_q gw1_e4_q 0 5e-14
cpar_gw3_e4_q gw3_e4_q 0 5e-14
cpar_gw1_e4_qb gw1_e4_qb 0 5e-14
cpar_gw3_e4_qb gw3_e4_qb 0 5e-14
cpar_gw1_e4_rec gw1_e4_rec 0 5e-14
cpar_gw3_e4_rec gw3_e4_rec 0 5e-14
cpar_gw1_e4_rt gw1_e4_rt 0 5e-14
cpar_gw3_e4_rt gw3_e4_rt 0 5e-14
cpar_gw1_e4_vm gw1_e4_vm 0 5e-14
cpar_gw3_e4_vm gw3_e4_vm 0 5e-14
cpar_gw1_e4_vmd gw1_e4_vmd 0 5e-14
cpar_gw3_e4_vmd gw3_e4_vmd 0 5e-14
cpar_gw1_e4_vms gw1_e4_vms 0 5e-14
cpar_gw3_e4_vms gw3_e4_vms 0 5e-14
cpar_gw1_e5_h gw1_e5_h 0 5e-14
cpar_gw3_e5_h gw3_e5_h 0 5e-14
cpar_gw1_e5_kd1 gw1_e5_kd1 0 5e-14
cpar_gw3_e5_kd1 gw3_e5_kd1 0 5e-14
cpar_gw1_e5_knb gw1_e5_knb 0 5e-14
cpar_gw3_e5_knb gw3_e5_knb 0 5e-14
cpar_gw1_e5_ko1 gw1_e5_ko1 0 5e-14
cpar_gw3_e5_ko1 gw3_e5_ko1 0 5e-14
cpar_gw1_e5_ktail gw1_e5_ktail 0 5e-14
cpar_gw3_e5_ktail gw3_e5_ktail 0 5e-14
cpar_gw1_e5_q gw1_e5_q 0 5e-14
cpar_gw3_e5_q gw3_e5_q 0 5e-14
cpar_gw1_e5_qb gw1_e5_qb 0 5e-14
cpar_gw3_e5_qb gw3_e5_qb 0 5e-14
cpar_gw1_e5_rec gw1_e5_rec 0 5e-14
cpar_gw3_e5_rec gw3_e5_rec 0 5e-14
cpar_gw1_e5_rt gw1_e5_rt 0 5e-14
cpar_gw3_e5_rt gw3_e5_rt 0 5e-14
cpar_gw1_e5_vm gw1_e5_vm 0 5e-14
cpar_gw3_e5_vm gw3_e5_vm 0 5e-14
cpar_gw1_e5_vmd gw1_e5_vmd 0 5e-14
cpar_gw3_e5_vmd gw3_e5_vmd 0 5e-14
cpar_gw1_e5_vms gw1_e5_vms 0 5e-14
cpar_gw3_e5_vms gw3_e5_vms 0 5e-14
cpar_gw1_e6_h gw1_e6_h 0 5e-14
cpar_gw3_e6_h gw3_e6_h 0 5e-14
cpar_gw1_e6_kd1 gw1_e6_kd1 0 5e-14
cpar_gw3_e6_kd1 gw3_e6_kd1 0 5e-14
cpar_gw1_e6_knb gw1_e6_knb 0 5e-14
cpar_gw3_e6_knb gw3_e6_knb 0 5e-14
cpar_gw1_e6_ko1 gw1_e6_ko1 0 5e-14
cpar_gw3_e6_ko1 gw3_e6_ko1 0 5e-14
cpar_gw1_e6_ktail gw1_e6_ktail 0 5e-14
cpar_gw3_e6_ktail gw3_e6_ktail 0 5e-14
cpar_gw1_e6_q gw1_e6_q 0 5e-14
cpar_gw3_e6_q gw3_e6_q 0 5e-14
cpar_gw1_e6_qb gw1_e6_qb 0 5e-14
cpar_gw3_e6_qb gw3_e6_qb 0 5e-14
cpar_gw1_e6_rec gw1_e6_rec 0 5e-14
cpar_gw3_e6_rec gw3_e6_rec 0 5e-14
cpar_gw1_e6_rt gw1_e6_rt 0 5e-14
cpar_gw3_e6_rt gw3_e6_rt 0 5e-14
cpar_gw1_e6_vm gw1_e6_vm 0 5e-14
cpar_gw3_e6_vm gw3_e6_vm 0 5e-14
cpar_gw1_e6_vmd gw1_e6_vmd 0 5e-14
cpar_gw3_e6_vmd gw3_e6_vmd 0 5e-14
cpar_gw1_e6_vms gw1_e6_vms 0 5e-14
cpar_gw3_e6_vms gw3_e6_vms 0 5e-14
cpar_gw1_e7_h gw1_e7_h 0 5e-14
cpar_gw3_e7_h gw3_e7_h 0 5e-14
cpar_gw1_e7_kd1 gw1_e7_kd1 0 5e-14
cpar_gw3_e7_kd1 gw3_e7_kd1 0 5e-14
cpar_gw1_e7_knb gw1_e7_knb 0 5e-14
cpar_gw3_e7_knb gw3_e7_knb 0 5e-14
cpar_gw1_e7_ko1 gw1_e7_ko1 0 5e-14
cpar_gw3_e7_ko1 gw3_e7_ko1 0 5e-14
cpar_gw1_e7_ktail gw1_e7_ktail 0 5e-14
cpar_gw3_e7_ktail gw3_e7_ktail 0 5e-14
cpar_gw1_e7_q gw1_e7_q 0 5e-14
cpar_gw3_e7_q gw3_e7_q 0 5e-14
cpar_gw1_e7_qb gw1_e7_qb 0 5e-14
cpar_gw3_e7_qb gw3_e7_qb 0 5e-14
cpar_gw1_e7_rec gw1_e7_rec 0 5e-14
cpar_gw3_e7_rec gw3_e7_rec 0 5e-14
cpar_gw1_e7_rt gw1_e7_rt 0 5e-14
cpar_gw3_e7_rt gw3_e7_rt 0 5e-14
cpar_gw1_e7_vm gw1_e7_vm 0 5e-14
cpar_gw3_e7_vm gw3_e7_vm 0 5e-14
cpar_gw1_e7_vmd gw1_e7_vmd 0 5e-14
cpar_gw3_e7_vmd gw3_e7_vmd 0 5e-14
cpar_gw1_e7_vms gw1_e7_vms 0 5e-14
cpar_gw3_e7_vms gw3_e7_vms 0 5e-14
cpar_gw1_e8_h gw1_e8_h 0 5e-14
cpar_gw3_e8_h gw3_e8_h 0 5e-14
cpar_gw1_e8_kd1 gw1_e8_kd1 0 5e-14
cpar_gw3_e8_kd1 gw3_e8_kd1 0 5e-14
cpar_gw1_e8_knb gw1_e8_knb 0 5e-14
cpar_gw3_e8_knb gw3_e8_knb 0 5e-14
cpar_gw1_e8_ko1 gw1_e8_ko1 0 5e-14
cpar_gw3_e8_ko1 gw3_e8_ko1 0 5e-14
cpar_gw1_e8_ktail gw1_e8_ktail 0 5e-14
cpar_gw3_e8_ktail gw3_e8_ktail 0 5e-14
cpar_gw1_e8_q gw1_e8_q 0 5e-14
cpar_gw3_e8_q gw3_e8_q 0 5e-14
cpar_gw1_e8_qb gw1_e8_qb 0 5e-14
cpar_gw3_e8_qb gw3_e8_qb 0 5e-14
cpar_gw1_e8_rec gw1_e8_rec 0 5e-14
cpar_gw3_e8_rec gw3_e8_rec 0 5e-14
cpar_gw1_e8_rt gw1_e8_rt 0 5e-14
cpar_gw3_e8_rt gw3_e8_rt 0 5e-14
cpar_gw1_e8_vm gw1_e8_vm 0 5e-14
cpar_gw3_e8_vm gw3_e8_vm 0 5e-14
cpar_gw1_e8_vmd gw1_e8_vmd 0 5e-14
cpar_gw3_e8_vmd gw3_e8_vmd 0 5e-14
cpar_gw1_e8_vms gw1_e8_vms 0 5e-14
cpar_gw3_e8_vms gw3_e8_vms 0 5e-14
cpar_gw1_e9_h gw1_e9_h 0 5e-14
cpar_gw3_e9_h gw3_e9_h 0 5e-14
cpar_gw1_e9_kd1 gw1_e9_kd1 0 5e-14
cpar_gw3_e9_kd1 gw3_e9_kd1 0 5e-14
cpar_gw1_e9_knb gw1_e9_knb 0 5e-14
cpar_gw3_e9_knb gw3_e9_knb 0 5e-14
cpar_gw1_e9_ko1 gw1_e9_ko1 0 5e-14
cpar_gw3_e9_ko1 gw3_e9_ko1 0 5e-14
cpar_gw1_e9_ktail gw1_e9_ktail 0 5e-14
cpar_gw3_e9_ktail gw3_e9_ktail 0 5e-14
cpar_gw1_e9_q gw1_e9_q 0 5e-14
cpar_gw3_e9_q gw3_e9_q 0 5e-14
cpar_gw1_e9_qb gw1_e9_qb 0 5e-14
cpar_gw3_e9_qb gw3_e9_qb 0 5e-14
cpar_gw1_e9_rec gw1_e9_rec 0 5e-14
cpar_gw3_e9_rec gw3_e9_rec 0 5e-14
cpar_gw1_e9_rt gw1_e9_rt 0 5e-14
cpar_gw3_e9_rt gw3_e9_rt 0 5e-14
cpar_gw1_e9_vm gw1_e9_vm 0 5e-14
cpar_gw3_e9_vm gw3_e9_vm 0 5e-14
cpar_gw1_e9_vmd gw1_e9_vmd 0 5e-14
cpar_gw3_e9_vmd gw3_e9_vmd 0 5e-14
cpar_gw1_e9_vms gw1_e9_vms 0 5e-14
cpar_gw3_e9_vms gw3_e9_vms 0 5e-14
cpar_gw1_gb gw1_gb 0 5e-14
cpar_gw3_gb gw3_gb 0 5e-14
cpar_gw1_op_ad gw1_op_ad 0 5e-14
cpar_gw3_op_ad gw3_op_ad 0 5e-14
cpar_gw1_op_adn gw1_op_adn 0 5e-14
cpar_gw3_op_adn gw3_op_adn 0 5e-14
cpar_gw1_op_an gw1_op_an 0 5e-14
cpar_gw3_op_an gw3_op_an 0 5e-14
cpar_gw1_op_aq gw1_op_aq 0 5e-14
cpar_gw3_op_aq gw3_op_aq 0 5e-14
cpar_gw1_op_aqb gw1_op_aqb 0 5e-14
cpar_gw3_op_aqb gw3_op_aqb 0 5e-14
cpar_gw1_op_at gw1_op_at 0 5e-14
cpar_gw3_op_at gw3_op_at 0 5e-14
cpar_gw1_op_p gw1_op_p 0 5e-14
cpar_gw3_op_p gw3_op_p 0 5e-14
cpar_gw1_op_pb gw1_op_pb 0 5e-14
cpar_gw3_op_pb gw3_op_pb 0 5e-14
cpar_gw1_op_tt gw1_op_tt 0 5e-14
cpar_gw3_op_tt gw3_op_tt 0 5e-14
cpar_gw2_and_a0_nb gw2_and_a0_nb 0 5e-14
cpar_gw2_and_a1_nb gw2_and_a1_nb 0 5e-14
cpar_gw2_and_a2_nb gw2_and_a2_nb 0 5e-14
cpar_gw2_and_a3_nb gw2_and_a3_nb 0 5e-14
cpar_gw2_and_a4_nb gw2_and_a4_nb 0 5e-14
cpar_gw2_and_a5_nb gw2_and_a5_nb 0 5e-14
cpar_gw2_and_a6_nb gw2_and_a6_nb 0 5e-14
cpar_gw2_and_a7_nb gw2_and_a7_nb 0 5e-14
cpar_gw2_and_a8_nb gw2_and_a8_nb 0 5e-14
cpar_gw2_and_g0 gw2_and_g0 0 5e-14
cpar_gw2_and_g1 gw2_and_g1 0 5e-14
cpar_gw2_and_g2 gw2_and_g2 0 5e-14
cpar_gw2_and_g3 gw2_and_g3 0 5e-14
cpar_gw2_and_g4 gw2_and_g4 0 5e-14
cpar_gw2_and_g5 gw2_and_g5 0 5e-14
cpar_gw2_and_g6 gw2_and_g6 0 5e-14
cpar_gw2_and_g7 gw2_and_g7 0 5e-14
cpar_gw2_and_g8 gw2_and_g8 0 5e-14
cpar_gw2_b1 gw2_b1 0 5e-14
cpar_gw2_b10 gw2_b10 0 5e-14
cpar_gw2_b10_n gw2_b10_n 0 5e-14
cpar_gw2_b10_q gw2_b10_q 0 5e-14
cpar_gw2_b10_t gw2_b10_t 0 5e-14
cpar_gw2_b1_n gw2_b1_n 0 5e-14
cpar_gw2_b1_q gw2_b1_q 0 5e-14
cpar_gw2_b1_t gw2_b1_t 0 5e-14
cpar_gw2_b2 gw2_b2 0 5e-14
cpar_gw2_b2_n gw2_b2_n 0 5e-14
cpar_gw2_b2_q gw2_b2_q 0 5e-14
cpar_gw2_b2_t gw2_b2_t 0 5e-14
cpar_gw2_b3 gw2_b3 0 5e-14
cpar_gw2_b3_n gw2_b3_n 0 5e-14
cpar_gw2_b3_q gw2_b3_q 0 5e-14
cpar_gw2_b3_t gw2_b3_t 0 5e-14
cpar_gw2_b4 gw2_b4 0 5e-14
cpar_gw2_b4_n gw2_b4_n 0 5e-14
cpar_gw2_b4_q gw2_b4_q 0 5e-14
cpar_gw2_b4_t gw2_b4_t 0 5e-14
cpar_gw2_b5 gw2_b5 0 5e-14
cpar_gw2_b5_n gw2_b5_n 0 5e-14
cpar_gw2_b5_q gw2_b5_q 0 5e-14
cpar_gw2_b5_t gw2_b5_t 0 5e-14
cpar_gw2_b6 gw2_b6 0 5e-14
cpar_gw2_b6_n gw2_b6_n 0 5e-14
cpar_gw2_b6_q gw2_b6_q 0 5e-14
cpar_gw2_b6_t gw2_b6_t 0 5e-14
cpar_gw2_b7 gw2_b7 0 5e-14
cpar_gw2_b7_n gw2_b7_n 0 5e-14
cpar_gw2_b7_q gw2_b7_q 0 5e-14
cpar_gw2_b7_t gw2_b7_t 0 5e-14
cpar_gw2_b8 gw2_b8 0 5e-14
cpar_gw2_b8_n gw2_b8_n 0 5e-14
cpar_gw2_b8_q gw2_b8_q 0 5e-14
cpar_gw2_b8_t gw2_b8_t 0 5e-14
cpar_gw2_b9 gw2_b9 0 5e-14
cpar_gw2_b9_n gw2_b9_n 0 5e-14
cpar_gw2_b9_q gw2_b9_q 0 5e-14
cpar_gw2_b9_t gw2_b9_t 0 5e-14
cpar_gw2_cin_cg gw2_cin_cg 0 5e-14
cpar_gw2_cin_ena gw2_cin_ena 0 5e-14
cpar_gw2_cin_local_p gw2_cin_local_p 0 5e-14
cpar_gw2_col_h gw2_col_h 0 5e-14
cpar_gw2_col_kd1 gw2_col_kd1 0 5e-14
cpar_gw2_col_knb gw2_col_knb 0 5e-14
cpar_gw2_col_ko1 gw2_col_ko1 0 5e-14
cpar_gw2_col_ktail gw2_col_ktail 0 5e-14
cpar_gw2_col_q gw2_col_q 0 5e-14
cpar_gw2_col_qb gw2_col_qb 0 5e-14
cpar_gw2_col_rec gw2_col_rec 0 5e-14
cpar_gw2_col_rt gw2_col_rt 0 5e-14
cpar_gw2_col_vm gw2_col_vm 0 5e-14
cpar_gw2_col_vmd gw2_col_vmd 0 5e-14
cpar_gw2_col_vms gw2_col_vms 0 5e-14
cpar_gw2_e10_h gw2_e10_h 0 5e-14
cpar_gw2_e10_kd1 gw2_e10_kd1 0 5e-14
cpar_gw2_e10_knb gw2_e10_knb 0 5e-14
cpar_gw2_e10_ko1 gw2_e10_ko1 0 5e-14
cpar_gw2_e10_ktail gw2_e10_ktail 0 5e-14
cpar_gw2_e10_q gw2_e10_q 0 5e-14
cpar_gw2_e10_qb gw2_e10_qb 0 5e-14
cpar_gw2_e10_rec gw2_e10_rec 0 5e-14
cpar_gw2_e10_rt gw2_e10_rt 0 5e-14
cpar_gw2_e10_vm gw2_e10_vm 0 5e-14
cpar_gw2_e10_vmd gw2_e10_vmd 0 5e-14
cpar_gw2_e10_vms gw2_e10_vms 0 5e-14
cpar_gw2_e1_h gw2_e1_h 0 5e-14
cpar_gw2_e1_kd1 gw2_e1_kd1 0 5e-14
cpar_gw2_e1_knb gw2_e1_knb 0 5e-14
cpar_gw2_e1_ko1 gw2_e1_ko1 0 5e-14
cpar_gw2_e1_ktail gw2_e1_ktail 0 5e-14
cpar_gw2_e1_q gw2_e1_q 0 5e-14
cpar_gw2_e1_qb gw2_e1_qb 0 5e-14
cpar_gw2_e1_rec gw2_e1_rec 0 5e-14
cpar_gw2_e1_rt gw2_e1_rt 0 5e-14
cpar_gw2_e1_vm gw2_e1_vm 0 5e-14
cpar_gw2_e1_vmd gw2_e1_vmd 0 5e-14
cpar_gw2_e1_vms gw2_e1_vms 0 5e-14
cpar_gw2_e2_h gw2_e2_h 0 5e-14
cpar_gw2_e2_kd1 gw2_e2_kd1 0 5e-14
cpar_gw2_e2_knb gw2_e2_knb 0 5e-14
cpar_gw2_e2_ko1 gw2_e2_ko1 0 5e-14
cpar_gw2_e2_ktail gw2_e2_ktail 0 5e-14
cpar_gw2_e2_q gw2_e2_q 0 5e-14
cpar_gw2_e2_qb gw2_e2_qb 0 5e-14
cpar_gw2_e2_rec gw2_e2_rec 0 5e-14
cpar_gw2_e2_rt gw2_e2_rt 0 5e-14
cpar_gw2_e2_vm gw2_e2_vm 0 5e-14
cpar_gw2_e2_vmd gw2_e2_vmd 0 5e-14
cpar_gw2_e2_vms gw2_e2_vms 0 5e-14
cpar_gw2_e3_h gw2_e3_h 0 5e-14
cpar_gw2_e3_kd1 gw2_e3_kd1 0 5e-14
cpar_gw2_e3_knb gw2_e3_knb 0 5e-14
cpar_gw2_e3_ko1 gw2_e3_ko1 0 5e-14
cpar_gw2_e3_ktail gw2_e3_ktail 0 5e-14
cpar_gw2_e3_q gw2_e3_q 0 5e-14
cpar_gw2_e3_qb gw2_e3_qb 0 5e-14
cpar_gw2_e3_rec gw2_e3_rec 0 5e-14
cpar_gw2_e3_rt gw2_e3_rt 0 5e-14
cpar_gw2_e3_vm gw2_e3_vm 0 5e-14
cpar_gw2_e3_vmd gw2_e3_vmd 0 5e-14
cpar_gw2_e3_vms gw2_e3_vms 0 5e-14
cpar_gw2_e4_h gw2_e4_h 0 5e-14
cpar_gw2_e4_kd1 gw2_e4_kd1 0 5e-14
cpar_gw2_e4_knb gw2_e4_knb 0 5e-14
cpar_gw2_e4_ko1 gw2_e4_ko1 0 5e-14
cpar_gw2_e4_ktail gw2_e4_ktail 0 5e-14
cpar_gw2_e4_q gw2_e4_q 0 5e-14
cpar_gw2_e4_qb gw2_e4_qb 0 5e-14
cpar_gw2_e4_rec gw2_e4_rec 0 5e-14
cpar_gw2_e4_rt gw2_e4_rt 0 5e-14
cpar_gw2_e4_vm gw2_e4_vm 0 5e-14
cpar_gw2_e4_vmd gw2_e4_vmd 0 5e-14
cpar_gw2_e4_vms gw2_e4_vms 0 5e-14
cpar_gw2_e5_h gw2_e5_h 0 5e-14
cpar_gw2_e5_kd1 gw2_e5_kd1 0 5e-14
cpar_gw2_e5_knb gw2_e5_knb 0 5e-14
cpar_gw2_e5_ko1 gw2_e5_ko1 0 5e-14
cpar_gw2_e5_ktail gw2_e5_ktail 0 5e-14
cpar_gw2_e5_q gw2_e5_q 0 5e-14
cpar_gw2_e5_qb gw2_e5_qb 0 5e-14
cpar_gw2_e5_rec gw2_e5_rec 0 5e-14
cpar_gw2_e5_rt gw2_e5_rt 0 5e-14
cpar_gw2_e5_vm gw2_e5_vm 0 5e-14
cpar_gw2_e5_vmd gw2_e5_vmd 0 5e-14
cpar_gw2_e5_vms gw2_e5_vms 0 5e-14
cpar_gw2_e6_h gw2_e6_h 0 5e-14
cpar_gw2_e6_kd1 gw2_e6_kd1 0 5e-14
cpar_gw2_e6_knb gw2_e6_knb 0 5e-14
cpar_gw2_e6_ko1 gw2_e6_ko1 0 5e-14
cpar_gw2_e6_ktail gw2_e6_ktail 0 5e-14
cpar_gw2_e6_q gw2_e6_q 0 5e-14
cpar_gw2_e6_qb gw2_e6_qb 0 5e-14
cpar_gw2_e6_rec gw2_e6_rec 0 5e-14
cpar_gw2_e6_rt gw2_e6_rt 0 5e-14
cpar_gw2_e6_vm gw2_e6_vm 0 5e-14
cpar_gw2_e6_vmd gw2_e6_vmd 0 5e-14
cpar_gw2_e6_vms gw2_e6_vms 0 5e-14
cpar_gw2_e7_h gw2_e7_h 0 5e-14
cpar_gw2_e7_kd1 gw2_e7_kd1 0 5e-14
cpar_gw2_e7_knb gw2_e7_knb 0 5e-14
cpar_gw2_e7_ko1 gw2_e7_ko1 0 5e-14
cpar_gw2_e7_ktail gw2_e7_ktail 0 5e-14
cpar_gw2_e7_q gw2_e7_q 0 5e-14
cpar_gw2_e7_qb gw2_e7_qb 0 5e-14
cpar_gw2_e7_rec gw2_e7_rec 0 5e-14
cpar_gw2_e7_rt gw2_e7_rt 0 5e-14
cpar_gw2_e7_vm gw2_e7_vm 0 5e-14
cpar_gw2_e7_vmd gw2_e7_vmd 0 5e-14
cpar_gw2_e7_vms gw2_e7_vms 0 5e-14
cpar_gw2_e8_h gw2_e8_h 0 5e-14
cpar_gw2_e8_kd1 gw2_e8_kd1 0 5e-14
cpar_gw2_e8_knb gw2_e8_knb 0 5e-14
cpar_gw2_e8_ko1 gw2_e8_ko1 0 5e-14
cpar_gw2_e8_ktail gw2_e8_ktail 0 5e-14
cpar_gw2_e8_q gw2_e8_q 0 5e-14
cpar_gw2_e8_qb gw2_e8_qb 0 5e-14
cpar_gw2_e8_rec gw2_e8_rec 0 5e-14
cpar_gw2_e8_rt gw2_e8_rt 0 5e-14
cpar_gw2_e8_vm gw2_e8_vm 0 5e-14
cpar_gw2_e8_vmd gw2_e8_vmd 0 5e-14
cpar_gw2_e8_vms gw2_e8_vms 0 5e-14
cpar_gw2_e9_h gw2_e9_h 0 5e-14
cpar_gw2_e9_kd1 gw2_e9_kd1 0 5e-14
cpar_gw2_e9_knb gw2_e9_knb 0 5e-14
cpar_gw2_e9_ko1 gw2_e9_ko1 0 5e-14
cpar_gw2_e9_ktail gw2_e9_ktail 0 5e-14
cpar_gw2_e9_q gw2_e9_q 0 5e-14
cpar_gw2_e9_qb gw2_e9_qb 0 5e-14
cpar_gw2_e9_rec gw2_e9_rec 0 5e-14
cpar_gw2_e9_rt gw2_e9_rt 0 5e-14
cpar_gw2_e9_vm gw2_e9_vm 0 5e-14
cpar_gw2_e9_vmd gw2_e9_vmd 0 5e-14
cpar_gw2_e9_vms gw2_e9_vms 0 5e-14
cpar_gw2_gb gw2_gb 0 5e-14
cpar_gw2_op_ad gw2_op_ad 0 5e-14
cpar_gw2_op_adn gw2_op_adn 0 5e-14
cpar_gw2_op_an gw2_op_an 0 5e-14
cpar_gw2_op_aq gw2_op_aq 0 5e-14
cpar_gw2_op_aqb gw2_op_aqb 0 5e-14
cpar_gw2_op_at gw2_op_at 0 5e-14
cpar_gw2_op_p gw2_op_p 0 5e-14
cpar_gw2_op_pb gw2_op_pb 0 5e-14
cpar_gw2_op_tt gw2_op_tt 0 5e-14
cpar_hsw1_h1 hsw1_h1 0 5e-14
cpar_hsw3_h1 hsw3_h1 0 5e-14
cpar_hsw1_sd hsw1_sd 0 5e-14
cpar_hsw3_sd hsw3_sd 0 5e-14
cpar_hsw2_h1 hsw2_h1 0 5e-14
cpar_hsw2_sd hsw2_sd 0 5e-14
cpar_hw1 hw1 0 5e-14
cpar_hw3 hw3 0 5e-14
cpar_hw2 hw2 0 5e-14
cpar_ilim_n ilim_n 0 5e-14
cpar_ilimp_n ilimp_n 0 5e-14
cpar_iref_n iref_n 0 5e-14
cpar_irefp_n irefp_n 0 5e-14
cpar_istep_n istep_n 0 5e-14
cpar_por_hold por_hold 0 5e-14
cpar_por_ok por_ok 0 5e-14
cpar_porc porc 0 5e-14
cpar_porx porx 0 5e-14
cpar_s1_anb s1_anb 0 5e-14
cpar_s1_atl s1_atl 0 5e-14
cpar_s1_da s1_da 0 5e-14
cpar_s1_db s1_db 0 5e-14
cpar_s1_m s1_m 0 5e-14
cpar_s1_s s1_s 0 5e-14
cpar_s1_tl s1_tl 0 5e-14
cpar_s1_ya s1_ya 0 5e-14
cpar_s1_yb s1_yb 0 5e-14
cpar_s1_za s1_za 0 5e-14
cpar_s1_zb s1_zb 0 5e-14
cpar_s2_anb s2_anb 0 5e-14
cpar_s2_atl s2_atl 0 5e-14
cpar_s2_da s2_da 0 5e-14
cpar_s2_db s2_db 0 5e-14
cpar_s2_m s2_m 0 5e-14
cpar_s2_s s2_s 0 5e-14
cpar_s2_tl s2_tl 0 5e-14
cpar_s2_ya s2_ya 0 5e-14
cpar_s2_yb s2_yb 0 5e-14
cpar_s2_za s2_za 0 5e-14
cpar_s2_zb s2_zb 0 5e-14
cpar_s3_anb s3_anb 0 5e-14
cpar_s3_atl s3_atl 0 5e-14
cpar_s3_da s3_da 0 5e-14
cpar_s3_db s3_db 0 5e-14
cpar_s3_m s3_m 0 5e-14
cpar_s3_s s3_s 0 5e-14
cpar_s3_tl s3_tl 0 5e-14
cpar_s3_ya s3_ya 0 5e-14
cpar_s3_yb s3_yb 0 5e-14
cpar_s3_za s3_za 0 5e-14
cpar_s3_zb s3_zb 0 5e-14
cpar_vdd vdd 0 5e-14
cpar_vmid vmid 0 5e-14
cpar_vrest vrest 0 5e-14
cpar_vthe vthe 0 5e-14
cpar_vthr vthr 0 5e-14
cpar_spw1 spw1 0 5e-14
cpar_spw2 spw2 0 5e-14
cpar_spw3 spw3 0 5e-14
cpar_spwi1_cg spwi1_cg 0 5e-14
cpar_spwi1_ena spwi1_ena 0 5e-14
cpar_spwi1_local_p spwi1_local_p 0 5e-14
cpar_spwi2_cg spwi2_cg 0 5e-14
cpar_spwi2_ena spwi2_ena 0 5e-14
cpar_spwi2_local_p spwi2_local_p 0 5e-14
cpar_spwi3_cg spwi3_cg 0 5e-14
cpar_spwi3_ena spwi3_ena 0 5e-14
cpar_spwi3_local_p spwi3_local_p 0 5e-14
cpar_spws12 spws12 0 5e-14
cpar_spws23 spws23 0 5e-14
rspwrs12 spw1 spws12 200000
cspwcs12 spws12 0 1e-12
rspwrt12 spws12 spw2 800000
csgw12f_cm sgw12f_vm 0 1e-07
rsgw12f_rm sgw12f_vm vrest 1e+06
rsgw12f_kb vdd sgw12f_knb 1e+06
nsgw12f_kmb sgw12f_knb sgw12f_knb 0 0 nch W=4e-06 L=4e-06
nsgw12f_kmt sgw12f_ktail sgw12f_knb 0 0 nch W=4e-06 L=4e-06
nsgw12f_km1 sgw12f_kd1 sgw12f_vm sgw12f_ktail 0 nch W=4e-06 L=4e-06
nsgw12f_km2 sgw12f_ko1 sgw12f_h sgw12f_ktail 0 nch W=4e-06 L=4e-06
nsgw12f_km3 sgw12f_kd1 sgw12f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw12f_km4 sgw12f_ko1 sgw12f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw12f_kporclamp sgw12f_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nsgw12f_ki1p sgw12f_qb sgw12f_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_ki1n sgw12f_qb sgw12f_ko1 0 0 nch W=1.2e-06 L=5e-07
nsgw12f_ki2p sgw12f_q sgw12f_qb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_ki2n sgw12f_q sgw12f_qb 0 0 nch W=1.2e-06 L=5e-07
rsgw12f_hra sgw12f_h vthr 1e+06
rsgw12f_hrf sgw12f_h sgw12f_qb 1.9e+07
csgw12f_hc sgw12f_h 0 2.1e-09
nsgw12f_dis sgw12f_vm sgw12f_q sgw12f_vmd 0 nch W=4e-06 L=1e-06
rsgw12f_rdis sgw12f_vmd vrest 75000
nsgw12f_rp sgw12f_rt sgw12f_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw12f_rrc sgw12f_rt sgw12f_rec 10000
csgw12f_rc sgw12f_rec 0 1e-07
rsgw12f_rr sgw12f_rec 0 8.2e+06
nsgw12f_sh1 sgw12f_vm sgw12f_rec sgw12f_vms 0 nch W=2e-06 L=1e-06
nsgw12f_sh2 sgw12f_vms sgw12f_qb vrest 0 nch W=2e-06 L=1e-06
nsgw12f_porh sgw12f_h por_hold vthr 0 nch W=2e-06 L=1e-06
nsgw12f_porm sgw12f_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nsgw12f_op_tsw sgw12f_op_tt sgw12f_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw12f_op_trc sgw12f_op_tt sgw12f_op_at 10000
csgw12f_op_tc sgw12f_op_at 0 1e-07
rsgw12f_op_trl sgw12f_op_at 0 2.2e+07
nsgw12f_op_sh1p sgw12f_op_an sgw12f_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_op_sh1n sgw12f_op_an sgw12f_op_at 0 0 nch W=1.2e-06 L=5e-07
nsgw12f_op_sh2p sgw12f_op_aq sgw12f_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_op_sh2n sgw12f_op_aq sgw12f_op_an 0 0 nch W=1.2e-06 L=5e-07
nsgw12f_op_abp sgw12f_op_aqb sgw12f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_op_abn sgw12f_op_aqb sgw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rsgw12f_op_dr sgw12f_op_aq sgw12f_op_ad 1e+06
csgw12f_op_dc sgw12f_op_ad 0 3.3e-07
nsgw12f_op_d2p sgw12f_op_adn sgw12f_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_op_d2n sgw12f_op_adn sgw12f_op_ad 0 0 nch W=1.2e-06 L=5e-07
nsgw12f_op_gpa sgw12f_op_pb sgw12f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_op_gpb sgw12f_op_pb sgw12f_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rsgw12f_op_grpd sgw12f_op_pb 0 1e+06
nsgw12f_op_op sgw12f_op_p sgw12f_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12f_op_on sgw12f_op_p sgw12f_op_pb 0 0 nch W=1.2e-06 L=5e-07
rsgw12f_ota_b vdd sgw12f_ota_nb 3.3e+06
nsgw12f_ota_mb sgw12f_ota_nb sgw12f_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw12f_ota_mt sgw12f_ota_tail sgw12f_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw12f_ota_m1 sgw12f_ota_d1 spw1 sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
nsgw12f_ota_m2 sgw12f_vm spws12 sgw12f_ota_tail 0 nch W=1e-05 L=2e-06
nsgw12f_ota_m3 sgw12f_ota_d1 sgw12f_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
nsgw12f_ota_m4 sgw12f_vm sgw12f_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
csgw12r_cm sgw12r_vm 0 1e-07
rsgw12r_rm sgw12r_vm vrest 1e+06
rsgw12r_kb vdd sgw12r_knb 1e+06
nsgw12r_kmb sgw12r_knb sgw12r_knb 0 0 nch W=4e-06 L=4e-06
nsgw12r_kmt sgw12r_ktail sgw12r_knb 0 0 nch W=4e-06 L=4e-06
nsgw12r_km1 sgw12r_kd1 sgw12r_vm sgw12r_ktail 0 nch W=4e-06 L=4e-06
nsgw12r_km2 sgw12r_ko1 sgw12r_h sgw12r_ktail 0 nch W=4e-06 L=4e-06
nsgw12r_km3 sgw12r_kd1 sgw12r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw12r_km4 sgw12r_ko1 sgw12r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw12r_kporclamp sgw12r_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nsgw12r_ki1p sgw12r_qb sgw12r_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_ki1n sgw12r_qb sgw12r_ko1 0 0 nch W=1.2e-06 L=5e-07
nsgw12r_ki2p sgw12r_q sgw12r_qb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_ki2n sgw12r_q sgw12r_qb 0 0 nch W=1.2e-06 L=5e-07
rsgw12r_hra sgw12r_h vthr 1e+06
rsgw12r_hrf sgw12r_h sgw12r_qb 1.9e+07
csgw12r_hc sgw12r_h 0 2.1e-09
nsgw12r_dis sgw12r_vm sgw12r_q sgw12r_vmd 0 nch W=4e-06 L=1e-06
rsgw12r_rdis sgw12r_vmd vrest 75000
nsgw12r_rp sgw12r_rt sgw12r_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw12r_rrc sgw12r_rt sgw12r_rec 10000
csgw12r_rc sgw12r_rec 0 1e-07
rsgw12r_rr sgw12r_rec 0 8.2e+06
nsgw12r_sh1 sgw12r_vm sgw12r_rec sgw12r_vms 0 nch W=2e-06 L=1e-06
nsgw12r_sh2 sgw12r_vms sgw12r_qb vrest 0 nch W=2e-06 L=1e-06
nsgw12r_porh sgw12r_h por_hold vthr 0 nch W=2e-06 L=1e-06
nsgw12r_porm sgw12r_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nsgw12r_op_tsw sgw12r_op_tt sgw12r_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw12r_op_trc sgw12r_op_tt sgw12r_op_at 10000
csgw12r_op_tc sgw12r_op_at 0 1e-07
rsgw12r_op_trl sgw12r_op_at 0 2.2e+07
nsgw12r_op_sh1p sgw12r_op_an sgw12r_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_op_sh1n sgw12r_op_an sgw12r_op_at 0 0 nch W=1.2e-06 L=5e-07
nsgw12r_op_sh2p sgw12r_op_aq sgw12r_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_op_sh2n sgw12r_op_aq sgw12r_op_an 0 0 nch W=1.2e-06 L=5e-07
nsgw12r_op_abp sgw12r_op_aqb sgw12r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_op_abn sgw12r_op_aqb sgw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rsgw12r_op_dr sgw12r_op_aq sgw12r_op_ad 1e+06
csgw12r_op_dc sgw12r_op_ad 0 3.3e-07
nsgw12r_op_d2p sgw12r_op_adn sgw12r_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_op_d2n sgw12r_op_adn sgw12r_op_ad 0 0 nch W=1.2e-06 L=5e-07
nsgw12r_op_gpa sgw12r_op_pb sgw12r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_op_gpb sgw12r_op_pb sgw12r_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rsgw12r_op_grpd sgw12r_op_pb 0 1e+06
nsgw12r_op_op sgw12r_op_p sgw12r_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw12r_op_on sgw12r_op_p sgw12r_op_pb 0 0 nch W=1.2e-06 L=5e-07
rsgw12r_ota_b vdd sgw12r_ota_nb 3.3e+06
nsgw12r_ota_mb sgw12r_ota_nb sgw12r_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw12r_ota_mt sgw12r_ota_tail sgw12r_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw12r_ota_m1 sgw12r_ota_d1 spws12 sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
nsgw12r_ota_m2 sgw12r_vm spw1 sgw12r_ota_tail 0 nch W=1e-05 L=2e-06
nsgw12r_ota_m3 sgw12r_ota_d1 sgw12r_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
nsgw12r_ota_m4 sgw12r_vm sgw12r_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
nthw12f_st_mh thw12f_mi hw1 thw12f_st_x 0 nch W=2e-06 L=4e-06
nthw12f_st_mp thw12f_st_x gw2_op_aq 0 0 nch W=4e-06 L=1e-06
cthw12f_cm thw12f_vm 0 1.5e-06
rthw12f_rm thw12f_vm vrest 1e+06
rthw12f_kb vdd thw12f_knb 1e+06
nthw12f_kmb thw12f_knb thw12f_knb 0 0 nch W=4e-06 L=4e-06
nthw12f_kmt thw12f_ktail thw12f_knb 0 0 nch W=4e-06 L=4e-06
nthw12f_km1 thw12f_kd1 thw12f_vm thw12f_ktail 0 nch W=4e-06 L=4e-06
nthw12f_km2 thw12f_ko1 thw12f_h thw12f_ktail 0 nch W=4e-06 L=4e-06
nthw12f_km3 thw12f_kd1 thw12f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw12f_km4 thw12f_ko1 thw12f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw12f_kporclamp thw12f_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nthw12f_ki1p thw12f_qb thw12f_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_ki1n thw12f_qb thw12f_ko1 0 0 nch W=1.2e-06 L=5e-07
nthw12f_ki2p thw12f_q thw12f_qb vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_ki2n thw12f_q thw12f_qb 0 0 nch W=1.2e-06 L=5e-07
rthw12f_hra thw12f_h vthr 1e+06
rthw12f_hrf thw12f_h thw12f_qb 1.9e+07
cthw12f_hc thw12f_h 0 2.1e-09
nthw12f_dis thw12f_vm thw12f_q thw12f_vmd 0 nch W=4e-06 L=1e-06
rthw12f_rdis thw12f_vmd vrest 12000
nthw12f_rp thw12f_rt thw12f_qb vdd vsrc pch W=2e-06 L=1e-06
rthw12f_rrc thw12f_rt thw12f_rec 10000
cthw12f_rc thw12f_rec 0 1e-07
rthw12f_rr thw12f_rec 0 8.2e+06
nthw12f_sh1 thw12f_vm thw12f_rec thw12f_vms 0 nch W=2e-06 L=1e-06
nthw12f_sh2 thw12f_vms thw12f_qb vrest 0 nch W=2e-06 L=1e-06
nthw12f_porh thw12f_h por_hold vthr 0 nch W=2e-06 L=1e-06
nthw12f_porm thw12f_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nthw12f_op_tsw thw12f_op_tt thw12f_qb vdd vsrc pch W=2e-06 L=1e-06
rthw12f_op_trc thw12f_op_tt thw12f_op_at 10000
cthw12f_op_tc thw12f_op_at 0 1e-07
rthw12f_op_trl thw12f_op_at 0 2.2e+07
nthw12f_op_sh1p thw12f_op_an thw12f_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_op_sh1n thw12f_op_an thw12f_op_at 0 0 nch W=1.2e-06 L=5e-07
nthw12f_op_sh2p thw12f_op_aq thw12f_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_op_sh2n thw12f_op_aq thw12f_op_an 0 0 nch W=1.2e-06 L=5e-07
nthw12f_op_abp thw12f_op_aqb thw12f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_op_abn thw12f_op_aqb thw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rthw12f_op_dr thw12f_op_aq thw12f_op_ad 1e+06
cthw12f_op_dc thw12f_op_ad 0 3.3e-07
nthw12f_op_d2p thw12f_op_adn thw12f_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_op_d2n thw12f_op_adn thw12f_op_ad 0 0 nch W=1.2e-06 L=5e-07
nthw12f_op_gpa thw12f_op_pb thw12f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_op_gpb thw12f_op_pb thw12f_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rthw12f_op_grpd thw12f_op_pb 0 1e+06
nthw12f_op_op thw12f_op_p thw12f_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nthw12f_op_on thw12f_op_p thw12f_op_pb 0 0 nch W=1.2e-06 L=5e-07
nthw12f_rm_md thw12f_mi thw12f_mi vdd vsrc pch W=4e-06 L=2e-06
nthw12f_rm_mo thw12f_vm thw12f_mi vdd vsrc pch W=1e-06 L=8e-06
nthw12r_st_mh thw12r_mi hw2 thw12r_st_x 0 nch W=2e-06 L=4e-06
nthw12r_st_mp thw12r_st_x gw1_op_aq 0 0 nch W=4e-06 L=1e-06
cthw12r_cm thw12r_vm 0 1.5e-06
rthw12r_rm thw12r_vm vrest 1e+06
rthw12r_kb vdd thw12r_knb 1e+06
nthw12r_kmb thw12r_knb thw12r_knb 0 0 nch W=4e-06 L=4e-06
nthw12r_kmt thw12r_ktail thw12r_knb 0 0 nch W=4e-06 L=4e-06
nthw12r_km1 thw12r_kd1 thw12r_vm thw12r_ktail 0 nch W=4e-06 L=4e-06
nthw12r_km2 thw12r_ko1 thw12r_h thw12r_ktail 0 nch W=4e-06 L=4e-06
nthw12r_km3 thw12r_kd1 thw12r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw12r_km4 thw12r_ko1 thw12r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw12r_kporclamp thw12r_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nthw12r_ki1p thw12r_qb thw12r_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_ki1n thw12r_qb thw12r_ko1 0 0 nch W=1.2e-06 L=5e-07
nthw12r_ki2p thw12r_q thw12r_qb vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_ki2n thw12r_q thw12r_qb 0 0 nch W=1.2e-06 L=5e-07
rthw12r_hra thw12r_h vthr 1e+06
rthw12r_hrf thw12r_h thw12r_qb 1.9e+07
cthw12r_hc thw12r_h 0 2.1e-09
nthw12r_dis thw12r_vm thw12r_q thw12r_vmd 0 nch W=4e-06 L=1e-06
rthw12r_rdis thw12r_vmd vrest 12000
nthw12r_rp thw12r_rt thw12r_qb vdd vsrc pch W=2e-06 L=1e-06
rthw12r_rrc thw12r_rt thw12r_rec 10000
cthw12r_rc thw12r_rec 0 1e-07
rthw12r_rr thw12r_rec 0 8.2e+06
nthw12r_sh1 thw12r_vm thw12r_rec thw12r_vms 0 nch W=2e-06 L=1e-06
nthw12r_sh2 thw12r_vms thw12r_qb vrest 0 nch W=2e-06 L=1e-06
nthw12r_porh thw12r_h por_hold vthr 0 nch W=2e-06 L=1e-06
nthw12r_porm thw12r_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nthw12r_op_tsw thw12r_op_tt thw12r_qb vdd vsrc pch W=2e-06 L=1e-06
rthw12r_op_trc thw12r_op_tt thw12r_op_at 10000
cthw12r_op_tc thw12r_op_at 0 1e-07
rthw12r_op_trl thw12r_op_at 0 2.2e+07
nthw12r_op_sh1p thw12r_op_an thw12r_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_op_sh1n thw12r_op_an thw12r_op_at 0 0 nch W=1.2e-06 L=5e-07
nthw12r_op_sh2p thw12r_op_aq thw12r_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_op_sh2n thw12r_op_aq thw12r_op_an 0 0 nch W=1.2e-06 L=5e-07
nthw12r_op_abp thw12r_op_aqb thw12r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_op_abn thw12r_op_aqb thw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rthw12r_op_dr thw12r_op_aq thw12r_op_ad 1e+06
cthw12r_op_dc thw12r_op_ad 0 3.3e-07
nthw12r_op_d2p thw12r_op_adn thw12r_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_op_d2n thw12r_op_adn thw12r_op_ad 0 0 nch W=1.2e-06 L=5e-07
nthw12r_op_gpa thw12r_op_pb thw12r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_op_gpb thw12r_op_pb thw12r_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rthw12r_op_grpd thw12r_op_pb 0 1e+06
nthw12r_op_op thw12r_op_p thw12r_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nthw12r_op_on thw12r_op_p thw12r_op_pb 0 0 nch W=1.2e-06 L=5e-07
nthw12r_rm_md thw12r_mi thw12r_mi vdd vsrc pch W=4e-06 L=2e-06
nthw12r_rm_mo thw12r_vm thw12r_mi vdd vsrc pch W=1e-06 L=8e-06
ncdw12f_hsf_sw cdw12f_hsf_sd sgw12f_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw12f_hsf_rr cdw12f_hsf_sd cdw12f_hsf_h1 100000
ccdw12f_hsf_c1 cdw12f_hsf_h1 0 1e-06
rcdw12f_hsf_r2 cdw12f_hsf_h1 cdw12f_hs 1e+06
ccdw12f_hsf_c2 cdw12f_hs 0 4.7e-07
rcdw12f_hsf_rl cdw12f_hs 0 4.7e+06
ncdw12f_hcf_sw cdw12f_hcf_sd sgw12r_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw12f_hcf_rr cdw12f_hcf_sd cdw12f_hcf_h1 100000
ccdw12f_hcf_c1 cdw12f_hcf_h1 0 1e-06
rcdw12f_hcf_r2 cdw12f_hcf_h1 cdw12f_hc 1e+06
ccdw12f_hcf_c2 cdw12f_hc 0 4.7e-07
rcdw12f_hcf_rl cdw12f_hc 0 4.7e+06
ccdw12f_cm cdw12f_vm 0 1.5e-06
rcdw12f_rm cdw12f_vm vrest 1e+06
rcdw12f_kb vdd cdw12f_knb 1e+06
ncdw12f_kmb cdw12f_knb cdw12f_knb 0 0 nch W=4e-06 L=4e-06
ncdw12f_kmt cdw12f_ktail cdw12f_knb 0 0 nch W=4e-06 L=4e-06
ncdw12f_km1 cdw12f_kd1 cdw12f_vm cdw12f_ktail 0 nch W=4e-06 L=4e-06
ncdw12f_km2 cdw12f_ko1 cdw12f_h cdw12f_ktail 0 nch W=4e-06 L=4e-06
ncdw12f_km3 cdw12f_kd1 cdw12f_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw12f_km4 cdw12f_ko1 cdw12f_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw12f_kporclamp cdw12f_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ncdw12f_ki1p cdw12f_qb cdw12f_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_ki1n cdw12f_qb cdw12f_ko1 0 0 nch W=1.2e-06 L=5e-07
ncdw12f_ki2p cdw12f_q cdw12f_qb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_ki2n cdw12f_q cdw12f_qb 0 0 nch W=1.2e-06 L=5e-07
rcdw12f_hra cdw12f_h vthr 1e+06
rcdw12f_hrf cdw12f_h cdw12f_qb 1.9e+07
ccdw12f_hc cdw12f_h 0 2.1e-09
ncdw12f_dis cdw12f_vm cdw12f_q cdw12f_vmd 0 nch W=4e-06 L=1e-06
rcdw12f_rdis cdw12f_vmd vrest 12000
ncdw12f_rp cdw12f_rt cdw12f_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw12f_rrc cdw12f_rt cdw12f_rec 10000
ccdw12f_rc cdw12f_rec 0 1e-07
rcdw12f_rr cdw12f_rec 0 8.2e+06
ncdw12f_sh1 cdw12f_vm cdw12f_rec cdw12f_vms 0 nch W=2e-06 L=1e-06
ncdw12f_sh2 cdw12f_vms cdw12f_qb vrest 0 nch W=2e-06 L=1e-06
ncdw12f_porh cdw12f_h por_hold vthr 0 nch W=2e-06 L=1e-06
ncdw12f_porm cdw12f_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ncdw12f_op_tsw cdw12f_op_tt cdw12f_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw12f_op_trc cdw12f_op_tt cdw12f_op_at 10000
ccdw12f_op_tc cdw12f_op_at 0 1e-07
rcdw12f_op_trl cdw12f_op_at 0 2.2e+07
ncdw12f_op_sh1p cdw12f_op_an cdw12f_op_at vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_op_sh1n cdw12f_op_an cdw12f_op_at 0 0 nch W=1.2e-06 L=5e-07
ncdw12f_op_sh2p cdw12f_op_aq cdw12f_op_an vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_op_sh2n cdw12f_op_aq cdw12f_op_an 0 0 nch W=1.2e-06 L=5e-07
ncdw12f_op_abp cdw12f_op_aqb cdw12f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_op_abn cdw12f_op_aqb cdw12f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rcdw12f_op_dr cdw12f_op_aq cdw12f_op_ad 1e+06
ccdw12f_op_dc cdw12f_op_ad 0 3.3e-07
ncdw12f_op_d2p cdw12f_op_adn cdw12f_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_op_d2n cdw12f_op_adn cdw12f_op_ad 0 0 nch W=1.2e-06 L=5e-07
ncdw12f_op_gpa cdw12f_op_pb cdw12f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_op_gpb cdw12f_op_pb cdw12f_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rcdw12f_op_grpd cdw12f_op_pb 0 1e+06
ncdw12f_op_op cdw12f_op_p cdw12f_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_op_on cdw12f_op_p cdw12f_op_pb 0 0 nch W=1.2e-06 L=5e-07
ncdw12f_st_mh cdw12f_mi cdw12f_hs cdw12f_st_x 0 nch W=2e-06 L=4e-06
ncdw12f_st_mp cdw12f_st_x thw12f_op_aq 0 0 nch W=4e-06 L=1e-06
ncdw12f_rm_md cdw12f_mi cdw12f_mi vdd vsrc pch W=4e-06 L=2e-06
ncdw12f_rm_mo cdw12f_vm cdw12f_mi vdd vsrc pch W=1e-06 L=8e-06
ncdw12f_cbuf1_p cdw12f_hcb cdw12f_hc vdd vsrc pch W=8e-07 L=1.2e-05
ncdw12f_cbuf1_n cdw12f_hcb cdw12f_hc 0 0 nch W=2.4e-06 L=1.2e-05
ncdw12f_cbuf2_p cdw12f_hcg cdw12f_hcb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12f_cbuf2_n cdw12f_hcg cdw12f_hcb 0 0 nch W=1.2e-06 L=5e-07
ncdw12f_kh cdw12f_vm cdw12f_hcg cdw12f_kx 0 nch W=2e-06 L=4e-06
ncdw12f_kp cdw12f_kx thw12f_op_aq vrest 0 nch W=4e-06 L=1e-06
ncdw12r_hsf_sw cdw12r_hsf_sd sgw12r_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw12r_hsf_rr cdw12r_hsf_sd cdw12r_hsf_h1 100000
ccdw12r_hsf_c1 cdw12r_hsf_h1 0 1e-06
rcdw12r_hsf_r2 cdw12r_hsf_h1 cdw12r_hs 1e+06
ccdw12r_hsf_c2 cdw12r_hs 0 4.7e-07
rcdw12r_hsf_rl cdw12r_hs 0 4.7e+06
ncdw12r_hcf_sw cdw12r_hcf_sd sgw12f_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw12r_hcf_rr cdw12r_hcf_sd cdw12r_hcf_h1 100000
ccdw12r_hcf_c1 cdw12r_hcf_h1 0 1e-06
rcdw12r_hcf_r2 cdw12r_hcf_h1 cdw12r_hc 1e+06
ccdw12r_hcf_c2 cdw12r_hc 0 4.7e-07
rcdw12r_hcf_rl cdw12r_hc 0 4.7e+06
ccdw12r_cm cdw12r_vm 0 1.5e-06
rcdw12r_rm cdw12r_vm vrest 1e+06
rcdw12r_kb vdd cdw12r_knb 1e+06
ncdw12r_kmb cdw12r_knb cdw12r_knb 0 0 nch W=4e-06 L=4e-06
ncdw12r_kmt cdw12r_ktail cdw12r_knb 0 0 nch W=4e-06 L=4e-06
ncdw12r_km1 cdw12r_kd1 cdw12r_vm cdw12r_ktail 0 nch W=4e-06 L=4e-06
ncdw12r_km2 cdw12r_ko1 cdw12r_h cdw12r_ktail 0 nch W=4e-06 L=4e-06
ncdw12r_km3 cdw12r_kd1 cdw12r_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw12r_km4 cdw12r_ko1 cdw12r_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw12r_kporclamp cdw12r_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ncdw12r_ki1p cdw12r_qb cdw12r_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_ki1n cdw12r_qb cdw12r_ko1 0 0 nch W=1.2e-06 L=5e-07
ncdw12r_ki2p cdw12r_q cdw12r_qb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_ki2n cdw12r_q cdw12r_qb 0 0 nch W=1.2e-06 L=5e-07
rcdw12r_hra cdw12r_h vthr 1e+06
rcdw12r_hrf cdw12r_h cdw12r_qb 1.9e+07
ccdw12r_hc cdw12r_h 0 2.1e-09
ncdw12r_dis cdw12r_vm cdw12r_q cdw12r_vmd 0 nch W=4e-06 L=1e-06
rcdw12r_rdis cdw12r_vmd vrest 12000
ncdw12r_rp cdw12r_rt cdw12r_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw12r_rrc cdw12r_rt cdw12r_rec 10000
ccdw12r_rc cdw12r_rec 0 1e-07
rcdw12r_rr cdw12r_rec 0 8.2e+06
ncdw12r_sh1 cdw12r_vm cdw12r_rec cdw12r_vms 0 nch W=2e-06 L=1e-06
ncdw12r_sh2 cdw12r_vms cdw12r_qb vrest 0 nch W=2e-06 L=1e-06
ncdw12r_porh cdw12r_h por_hold vthr 0 nch W=2e-06 L=1e-06
ncdw12r_porm cdw12r_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ncdw12r_op_tsw cdw12r_op_tt cdw12r_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw12r_op_trc cdw12r_op_tt cdw12r_op_at 10000
ccdw12r_op_tc cdw12r_op_at 0 1e-07
rcdw12r_op_trl cdw12r_op_at 0 2.2e+07
ncdw12r_op_sh1p cdw12r_op_an cdw12r_op_at vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_op_sh1n cdw12r_op_an cdw12r_op_at 0 0 nch W=1.2e-06 L=5e-07
ncdw12r_op_sh2p cdw12r_op_aq cdw12r_op_an vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_op_sh2n cdw12r_op_aq cdw12r_op_an 0 0 nch W=1.2e-06 L=5e-07
ncdw12r_op_abp cdw12r_op_aqb cdw12r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_op_abn cdw12r_op_aqb cdw12r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rcdw12r_op_dr cdw12r_op_aq cdw12r_op_ad 1e+06
ccdw12r_op_dc cdw12r_op_ad 0 3.3e-07
ncdw12r_op_d2p cdw12r_op_adn cdw12r_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_op_d2n cdw12r_op_adn cdw12r_op_ad 0 0 nch W=1.2e-06 L=5e-07
ncdw12r_op_gpa cdw12r_op_pb cdw12r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_op_gpb cdw12r_op_pb cdw12r_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rcdw12r_op_grpd cdw12r_op_pb 0 1e+06
ncdw12r_op_op cdw12r_op_p cdw12r_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_op_on cdw12r_op_p cdw12r_op_pb 0 0 nch W=1.2e-06 L=5e-07
ncdw12r_st_mh cdw12r_mi cdw12r_hs cdw12r_st_x 0 nch W=2e-06 L=4e-06
ncdw12r_st_mp cdw12r_st_x thw12r_op_aq 0 0 nch W=4e-06 L=1e-06
ncdw12r_rm_md cdw12r_mi cdw12r_mi vdd vsrc pch W=4e-06 L=2e-06
ncdw12r_rm_mo cdw12r_vm cdw12r_mi vdd vsrc pch W=1e-06 L=8e-06
ncdw12r_cbuf1_p cdw12r_hcb cdw12r_hc vdd vsrc pch W=8e-07 L=1.2e-05
ncdw12r_cbuf1_n cdw12r_hcb cdw12r_hc 0 0 nch W=2.4e-06 L=1.2e-05
ncdw12r_cbuf2_p cdw12r_hcg cdw12r_hcb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw12r_cbuf2_n cdw12r_hcg cdw12r_hcb 0 0 nch W=1.2e-06 L=5e-07
ncdw12r_kh cdw12r_vm cdw12r_hcg cdw12r_kx 0 nch W=2e-06 L=4e-06
ncdw12r_kp cdw12r_kx thw12r_op_aq vrest 0 nch W=4e-06 L=1e-06
nagw12f_refn agw12f_local_p iref_n 0 0 nch W=4e-06 L=4e-06
nagw12f_refp agw12f_local_p agw12f_local_p vdd vsrc pch W=4e-06 L=4e-06
nagw12f_eni_p agw12f_ena cdw12f_op_aqb vdd vsrc pch W=2.4e-06 L=5e-07
nagw12f_eni_n agw12f_ena cdw12f_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nagw12f_cp load_pos agw12f_cg vdd vsrc pch W=4e-06 L=4e-06
nagw12f_bias agw12f_local_p cdw12f_op_aqb agw12f_cg vsrc pch W=1.2e-06 L=1e-06
nagw12f_off agw12f_cg agw12f_ena vdd vsrc pch W=2.4e-06 L=1e-06
nagw12r_refn agw12r_local_p iref_n 0 0 nch W=4e-06 L=4e-06
nagw12r_refp agw12r_local_p agw12r_local_p vdd vsrc pch W=4e-06 L=4e-06
nagw12r_eni_p agw12r_ena cdw12r_op_aqb vdd vsrc pch W=2.4e-06 L=5e-07
nagw12r_eni_n agw12r_ena cdw12r_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nagw12r_cp load_neg agw12r_cg vdd vsrc pch W=4e-06 L=4e-06
nagw12r_bias agw12r_local_p cdw12r_op_aqb agw12r_cg vsrc pch W=1.2e-06 L=1e-06
nagw12r_off agw12r_cg agw12r_ena vdd vsrc pch W=2.4e-06 L=1e-06
cpar_agw12f_cg agw12f_cg 0 5e-14
cpar_agw12f_ena agw12f_ena 0 5e-14
cpar_agw12f_local_p agw12f_local_p 0 5e-14
cpar_agw12r_cg agw12r_cg 0 5e-14
cpar_agw12r_ena agw12r_ena 0 5e-14
cpar_agw12r_local_p agw12r_local_p 0 5e-14
cpar_cdw12f_h cdw12f_h 0 5e-14
cpar_cdw12f_hc cdw12f_hc 0 5e-14
cpar_cdw12f_hcb cdw12f_hcb 0 5e-14
cpar_cdw12f_hcf_h1 cdw12f_hcf_h1 0 5e-14
cpar_cdw12f_hcf_sd cdw12f_hcf_sd 0 5e-14
cpar_cdw12f_hcg cdw12f_hcg 0 5e-14
cpar_cdw12f_hs cdw12f_hs 0 5e-14
cpar_cdw12f_hsf_h1 cdw12f_hsf_h1 0 5e-14
cpar_cdw12f_hsf_sd cdw12f_hsf_sd 0 5e-14
cpar_cdw12f_kd1 cdw12f_kd1 0 5e-14
cpar_cdw12f_knb cdw12f_knb 0 5e-14
cpar_cdw12f_ko1 cdw12f_ko1 0 5e-14
cpar_cdw12f_ktail cdw12f_ktail 0 5e-14
cpar_cdw12f_kx cdw12f_kx 0 5e-14
cpar_cdw12f_mi cdw12f_mi 0 5e-14
cpar_cdw12f_op_ad cdw12f_op_ad 0 5e-14
cpar_cdw12f_op_adn cdw12f_op_adn 0 5e-14
cpar_cdw12f_op_an cdw12f_op_an 0 5e-14
cpar_cdw12f_op_aq cdw12f_op_aq 0 5e-14
cpar_cdw12f_op_aqb cdw12f_op_aqb 0 5e-14
cpar_cdw12f_op_at cdw12f_op_at 0 5e-14
cpar_cdw12f_op_p cdw12f_op_p 0 5e-14
cpar_cdw12f_op_pb cdw12f_op_pb 0 5e-14
cpar_cdw12f_op_tt cdw12f_op_tt 0 5e-14
cpar_cdw12f_q cdw12f_q 0 5e-14
cpar_cdw12f_qb cdw12f_qb 0 5e-14
cpar_cdw12f_rec cdw12f_rec 0 5e-14
cpar_cdw12f_rt cdw12f_rt 0 5e-14
cpar_cdw12f_st_x cdw12f_st_x 0 5e-14
cpar_cdw12f_vm cdw12f_vm 0 5e-14
cpar_cdw12f_vmd cdw12f_vmd 0 5e-14
cpar_cdw12f_vms cdw12f_vms 0 5e-14
cpar_cdw12r_h cdw12r_h 0 5e-14
cpar_cdw12r_hc cdw12r_hc 0 5e-14
cpar_cdw12r_hcb cdw12r_hcb 0 5e-14
cpar_cdw12r_hcf_h1 cdw12r_hcf_h1 0 5e-14
cpar_cdw12r_hcf_sd cdw12r_hcf_sd 0 5e-14
cpar_cdw12r_hcg cdw12r_hcg 0 5e-14
cpar_cdw12r_hs cdw12r_hs 0 5e-14
cpar_cdw12r_hsf_h1 cdw12r_hsf_h1 0 5e-14
cpar_cdw12r_hsf_sd cdw12r_hsf_sd 0 5e-14
cpar_cdw12r_kd1 cdw12r_kd1 0 5e-14
cpar_cdw12r_knb cdw12r_knb 0 5e-14
cpar_cdw12r_ko1 cdw12r_ko1 0 5e-14
cpar_cdw12r_ktail cdw12r_ktail 0 5e-14
cpar_cdw12r_kx cdw12r_kx 0 5e-14
cpar_cdw12r_mi cdw12r_mi 0 5e-14
cpar_cdw12r_op_ad cdw12r_op_ad 0 5e-14
cpar_cdw12r_op_adn cdw12r_op_adn 0 5e-14
cpar_cdw12r_op_an cdw12r_op_an 0 5e-14
cpar_cdw12r_op_aq cdw12r_op_aq 0 5e-14
cpar_cdw12r_op_aqb cdw12r_op_aqb 0 5e-14
cpar_cdw12r_op_at cdw12r_op_at 0 5e-14
cpar_cdw12r_op_p cdw12r_op_p 0 5e-14
cpar_cdw12r_op_pb cdw12r_op_pb 0 5e-14
cpar_cdw12r_op_tt cdw12r_op_tt 0 5e-14
cpar_cdw12r_q cdw12r_q 0 5e-14
cpar_cdw12r_qb cdw12r_qb 0 5e-14
cpar_cdw12r_rec cdw12r_rec 0 5e-14
cpar_cdw12r_rt cdw12r_rt 0 5e-14
cpar_cdw12r_st_x cdw12r_st_x 0 5e-14
cpar_cdw12r_vm cdw12r_vm 0 5e-14
cpar_cdw12r_vmd cdw12r_vmd 0 5e-14
cpar_cdw12r_vms cdw12r_vms 0 5e-14
cpar_sgw12f_h sgw12f_h 0 5e-14
cpar_sgw12f_kd1 sgw12f_kd1 0 5e-14
cpar_sgw12f_knb sgw12f_knb 0 5e-14
cpar_sgw12f_ko1 sgw12f_ko1 0 5e-14
cpar_sgw12f_ktail sgw12f_ktail 0 5e-14
cpar_sgw12f_op_ad sgw12f_op_ad 0 5e-14
cpar_sgw12f_op_adn sgw12f_op_adn 0 5e-14
cpar_sgw12f_op_an sgw12f_op_an 0 5e-14
cpar_sgw12f_op_aq sgw12f_op_aq 0 5e-14
cpar_sgw12f_op_aqb sgw12f_op_aqb 0 5e-14
cpar_sgw12f_op_at sgw12f_op_at 0 5e-14
cpar_sgw12f_op_p sgw12f_op_p 0 5e-14
cpar_sgw12f_op_pb sgw12f_op_pb 0 5e-14
cpar_sgw12f_op_tt sgw12f_op_tt 0 5e-14
cpar_sgw12f_ota_d1 sgw12f_ota_d1 0 5e-14
cpar_sgw12f_ota_nb sgw12f_ota_nb 0 5e-14
cpar_sgw12f_ota_tail sgw12f_ota_tail 0 5e-14
cpar_sgw12f_q sgw12f_q 0 5e-14
cpar_sgw12f_qb sgw12f_qb 0 5e-14
cpar_sgw12f_rec sgw12f_rec 0 5e-14
cpar_sgw12f_rt sgw12f_rt 0 5e-14
cpar_sgw12f_vm sgw12f_vm 0 5e-14
cpar_sgw12f_vmd sgw12f_vmd 0 5e-14
cpar_sgw12f_vms sgw12f_vms 0 5e-14
cpar_sgw12r_h sgw12r_h 0 5e-14
cpar_sgw12r_kd1 sgw12r_kd1 0 5e-14
cpar_sgw12r_knb sgw12r_knb 0 5e-14
cpar_sgw12r_ko1 sgw12r_ko1 0 5e-14
cpar_sgw12r_ktail sgw12r_ktail 0 5e-14
cpar_sgw12r_op_ad sgw12r_op_ad 0 5e-14
cpar_sgw12r_op_adn sgw12r_op_adn 0 5e-14
cpar_sgw12r_op_an sgw12r_op_an 0 5e-14
cpar_sgw12r_op_aq sgw12r_op_aq 0 5e-14
cpar_sgw12r_op_aqb sgw12r_op_aqb 0 5e-14
cpar_sgw12r_op_at sgw12r_op_at 0 5e-14
cpar_sgw12r_op_p sgw12r_op_p 0 5e-14
cpar_sgw12r_op_pb sgw12r_op_pb 0 5e-14
cpar_sgw12r_op_tt sgw12r_op_tt 0 5e-14
cpar_sgw12r_ota_d1 sgw12r_ota_d1 0 5e-14
cpar_sgw12r_ota_nb sgw12r_ota_nb 0 5e-14
cpar_sgw12r_ota_tail sgw12r_ota_tail 0 5e-14
cpar_sgw12r_q sgw12r_q 0 5e-14
cpar_sgw12r_qb sgw12r_qb 0 5e-14
cpar_sgw12r_rec sgw12r_rec 0 5e-14
cpar_sgw12r_rt sgw12r_rt 0 5e-14
cpar_sgw12r_vm sgw12r_vm 0 5e-14
cpar_sgw12r_vmd sgw12r_vmd 0 5e-14
cpar_sgw12r_vms sgw12r_vms 0 5e-14
cpar_thw12f_h thw12f_h 0 5e-14
cpar_thw12f_kd1 thw12f_kd1 0 5e-14
cpar_thw12f_knb thw12f_knb 0 5e-14
cpar_thw12f_ko1 thw12f_ko1 0 5e-14
cpar_thw12f_ktail thw12f_ktail 0 5e-14
cpar_thw12f_mi thw12f_mi 0 5e-14
cpar_thw12f_op_ad thw12f_op_ad 0 5e-14
cpar_thw12f_op_adn thw12f_op_adn 0 5e-14
cpar_thw12f_op_an thw12f_op_an 0 5e-14
cpar_thw12f_op_aq thw12f_op_aq 0 5e-14
cpar_thw12f_op_aqb thw12f_op_aqb 0 5e-14
cpar_thw12f_op_at thw12f_op_at 0 5e-14
cpar_thw12f_op_p thw12f_op_p 0 5e-14
cpar_thw12f_op_pb thw12f_op_pb 0 5e-14
cpar_thw12f_op_tt thw12f_op_tt 0 5e-14
cpar_thw12f_q thw12f_q 0 5e-14
cpar_thw12f_qb thw12f_qb 0 5e-14
cpar_thw12f_rec thw12f_rec 0 5e-14
cpar_thw12f_rt thw12f_rt 0 5e-14
cpar_thw12f_st_x thw12f_st_x 0 5e-14
cpar_thw12f_vm thw12f_vm 0 5e-14
cpar_thw12f_vmd thw12f_vmd 0 5e-14
cpar_thw12f_vms thw12f_vms 0 5e-14
cpar_thw12r_h thw12r_h 0 5e-14
cpar_thw12r_kd1 thw12r_kd1 0 5e-14
cpar_thw12r_knb thw12r_knb 0 5e-14
cpar_thw12r_ko1 thw12r_ko1 0 5e-14
cpar_thw12r_ktail thw12r_ktail 0 5e-14
cpar_thw12r_mi thw12r_mi 0 5e-14
cpar_thw12r_op_ad thw12r_op_ad 0 5e-14
cpar_thw12r_op_adn thw12r_op_adn 0 5e-14
cpar_thw12r_op_an thw12r_op_an 0 5e-14
cpar_thw12r_op_aq thw12r_op_aq 0 5e-14
cpar_thw12r_op_aqb thw12r_op_aqb 0 5e-14
cpar_thw12r_op_at thw12r_op_at 0 5e-14
cpar_thw12r_op_p thw12r_op_p 0 5e-14
cpar_thw12r_op_pb thw12r_op_pb 0 5e-14
cpar_thw12r_op_tt thw12r_op_tt 0 5e-14
cpar_thw12r_q thw12r_q 0 5e-14
cpar_thw12r_qb thw12r_qb 0 5e-14
cpar_thw12r_rec thw12r_rec 0 5e-14
cpar_thw12r_rt thw12r_rt 0 5e-14
cpar_thw12r_st_x thw12r_st_x 0 5e-14
cpar_thw12r_vm thw12r_vm 0 5e-14
cpar_thw12r_vmd thw12r_vmd 0 5e-14
cpar_thw12r_vms thw12r_vms 0 5e-14
rspwrs23 spw2 spws23 200000
cspwcs23 spws23 0 1e-12
rspwrt23 spws23 spw3 800000
csgw23f_cm sgw23f_vm 0 1e-07
rsgw23f_rm sgw23f_vm vrest 1e+06
rsgw23f_kb vdd sgw23f_knb 1e+06
nsgw23f_kmb sgw23f_knb sgw23f_knb 0 0 nch W=4e-06 L=4e-06
nsgw23f_kmt sgw23f_ktail sgw23f_knb 0 0 nch W=4e-06 L=4e-06
nsgw23f_km1 sgw23f_kd1 sgw23f_vm sgw23f_ktail 0 nch W=4e-06 L=4e-06
nsgw23f_km2 sgw23f_ko1 sgw23f_h sgw23f_ktail 0 nch W=4e-06 L=4e-06
nsgw23f_km3 sgw23f_kd1 sgw23f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw23f_km4 sgw23f_ko1 sgw23f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw23f_kporclamp sgw23f_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nsgw23f_ki1p sgw23f_qb sgw23f_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_ki1n sgw23f_qb sgw23f_ko1 0 0 nch W=1.2e-06 L=5e-07
nsgw23f_ki2p sgw23f_q sgw23f_qb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_ki2n sgw23f_q sgw23f_qb 0 0 nch W=1.2e-06 L=5e-07
rsgw23f_hra sgw23f_h vthr 1e+06
rsgw23f_hrf sgw23f_h sgw23f_qb 1.9e+07
csgw23f_hc sgw23f_h 0 2.1e-09
nsgw23f_dis sgw23f_vm sgw23f_q sgw23f_vmd 0 nch W=4e-06 L=1e-06
rsgw23f_rdis sgw23f_vmd vrest 75000
nsgw23f_rp sgw23f_rt sgw23f_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw23f_rrc sgw23f_rt sgw23f_rec 10000
csgw23f_rc sgw23f_rec 0 1e-07
rsgw23f_rr sgw23f_rec 0 8.2e+06
nsgw23f_sh1 sgw23f_vm sgw23f_rec sgw23f_vms 0 nch W=2e-06 L=1e-06
nsgw23f_sh2 sgw23f_vms sgw23f_qb vrest 0 nch W=2e-06 L=1e-06
nsgw23f_porh sgw23f_h por_hold vthr 0 nch W=2e-06 L=1e-06
nsgw23f_porm sgw23f_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nsgw23f_op_tsw sgw23f_op_tt sgw23f_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw23f_op_trc sgw23f_op_tt sgw23f_op_at 10000
csgw23f_op_tc sgw23f_op_at 0 1e-07
rsgw23f_op_trl sgw23f_op_at 0 2.2e+07
nsgw23f_op_sh1p sgw23f_op_an sgw23f_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_op_sh1n sgw23f_op_an sgw23f_op_at 0 0 nch W=1.2e-06 L=5e-07
nsgw23f_op_sh2p sgw23f_op_aq sgw23f_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_op_sh2n sgw23f_op_aq sgw23f_op_an 0 0 nch W=1.2e-06 L=5e-07
nsgw23f_op_abp sgw23f_op_aqb sgw23f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_op_abn sgw23f_op_aqb sgw23f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rsgw23f_op_dr sgw23f_op_aq sgw23f_op_ad 1e+06
csgw23f_op_dc sgw23f_op_ad 0 3.3e-07
nsgw23f_op_d2p sgw23f_op_adn sgw23f_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_op_d2n sgw23f_op_adn sgw23f_op_ad 0 0 nch W=1.2e-06 L=5e-07
nsgw23f_op_gpa sgw23f_op_pb sgw23f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_op_gpb sgw23f_op_pb sgw23f_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rsgw23f_op_grpd sgw23f_op_pb 0 1e+06
nsgw23f_op_op sgw23f_op_p sgw23f_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23f_op_on sgw23f_op_p sgw23f_op_pb 0 0 nch W=1.2e-06 L=5e-07
rsgw23f_ota_b vdd sgw23f_ota_nb 3.3e+06
nsgw23f_ota_mb sgw23f_ota_nb sgw23f_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw23f_ota_mt sgw23f_ota_tail sgw23f_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw23f_ota_m1 sgw23f_ota_d1 spw2 sgw23f_ota_tail 0 nch W=1e-05 L=2e-06
nsgw23f_ota_m2 sgw23f_vm spws23 sgw23f_ota_tail 0 nch W=1e-05 L=2e-06
nsgw23f_ota_m3 sgw23f_ota_d1 sgw23f_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
nsgw23f_ota_m4 sgw23f_vm sgw23f_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
csgw23r_cm sgw23r_vm 0 1e-07
rsgw23r_rm sgw23r_vm vrest 1e+06
rsgw23r_kb vdd sgw23r_knb 1e+06
nsgw23r_kmb sgw23r_knb sgw23r_knb 0 0 nch W=4e-06 L=4e-06
nsgw23r_kmt sgw23r_ktail sgw23r_knb 0 0 nch W=4e-06 L=4e-06
nsgw23r_km1 sgw23r_kd1 sgw23r_vm sgw23r_ktail 0 nch W=4e-06 L=4e-06
nsgw23r_km2 sgw23r_ko1 sgw23r_h sgw23r_ktail 0 nch W=4e-06 L=4e-06
nsgw23r_km3 sgw23r_kd1 sgw23r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw23r_km4 sgw23r_ko1 sgw23r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nsgw23r_kporclamp sgw23r_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nsgw23r_ki1p sgw23r_qb sgw23r_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_ki1n sgw23r_qb sgw23r_ko1 0 0 nch W=1.2e-06 L=5e-07
nsgw23r_ki2p sgw23r_q sgw23r_qb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_ki2n sgw23r_q sgw23r_qb 0 0 nch W=1.2e-06 L=5e-07
rsgw23r_hra sgw23r_h vthr 1e+06
rsgw23r_hrf sgw23r_h sgw23r_qb 1.9e+07
csgw23r_hc sgw23r_h 0 2.1e-09
nsgw23r_dis sgw23r_vm sgw23r_q sgw23r_vmd 0 nch W=4e-06 L=1e-06
rsgw23r_rdis sgw23r_vmd vrest 75000
nsgw23r_rp sgw23r_rt sgw23r_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw23r_rrc sgw23r_rt sgw23r_rec 10000
csgw23r_rc sgw23r_rec 0 1e-07
rsgw23r_rr sgw23r_rec 0 8.2e+06
nsgw23r_sh1 sgw23r_vm sgw23r_rec sgw23r_vms 0 nch W=2e-06 L=1e-06
nsgw23r_sh2 sgw23r_vms sgw23r_qb vrest 0 nch W=2e-06 L=1e-06
nsgw23r_porh sgw23r_h por_hold vthr 0 nch W=2e-06 L=1e-06
nsgw23r_porm sgw23r_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nsgw23r_op_tsw sgw23r_op_tt sgw23r_qb vdd vsrc pch W=2e-06 L=1e-06
rsgw23r_op_trc sgw23r_op_tt sgw23r_op_at 10000
csgw23r_op_tc sgw23r_op_at 0 1e-07
rsgw23r_op_trl sgw23r_op_at 0 2.2e+07
nsgw23r_op_sh1p sgw23r_op_an sgw23r_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_op_sh1n sgw23r_op_an sgw23r_op_at 0 0 nch W=1.2e-06 L=5e-07
nsgw23r_op_sh2p sgw23r_op_aq sgw23r_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_op_sh2n sgw23r_op_aq sgw23r_op_an 0 0 nch W=1.2e-06 L=5e-07
nsgw23r_op_abp sgw23r_op_aqb sgw23r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_op_abn sgw23r_op_aqb sgw23r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rsgw23r_op_dr sgw23r_op_aq sgw23r_op_ad 1e+06
csgw23r_op_dc sgw23r_op_ad 0 3.3e-07
nsgw23r_op_d2p sgw23r_op_adn sgw23r_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_op_d2n sgw23r_op_adn sgw23r_op_ad 0 0 nch W=1.2e-06 L=5e-07
nsgw23r_op_gpa sgw23r_op_pb sgw23r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_op_gpb sgw23r_op_pb sgw23r_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rsgw23r_op_grpd sgw23r_op_pb 0 1e+06
nsgw23r_op_op sgw23r_op_p sgw23r_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nsgw23r_op_on sgw23r_op_p sgw23r_op_pb 0 0 nch W=1.2e-06 L=5e-07
rsgw23r_ota_b vdd sgw23r_ota_nb 3.3e+06
nsgw23r_ota_mb sgw23r_ota_nb sgw23r_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw23r_ota_mt sgw23r_ota_tail sgw23r_ota_nb 0 0 nch W=4e-06 L=4e-06
nsgw23r_ota_m1 sgw23r_ota_d1 spws23 sgw23r_ota_tail 0 nch W=1e-05 L=2e-06
nsgw23r_ota_m2 sgw23r_vm spw2 sgw23r_ota_tail 0 nch W=1e-05 L=2e-06
nsgw23r_ota_m3 sgw23r_ota_d1 sgw23r_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
nsgw23r_ota_m4 sgw23r_vm sgw23r_ota_d1 vdd vsrc pch W=1e-05 L=2e-06
nthw23f_st_mh thw23f_mi hw2 thw23f_st_x 0 nch W=2e-06 L=4e-06
nthw23f_st_mp thw23f_st_x gw3_op_aq 0 0 nch W=4e-06 L=1e-06
cthw23f_cm thw23f_vm 0 1.5e-06
rthw23f_rm thw23f_vm vrest 1e+06
rthw23f_kb vdd thw23f_knb 1e+06
nthw23f_kmb thw23f_knb thw23f_knb 0 0 nch W=4e-06 L=4e-06
nthw23f_kmt thw23f_ktail thw23f_knb 0 0 nch W=4e-06 L=4e-06
nthw23f_km1 thw23f_kd1 thw23f_vm thw23f_ktail 0 nch W=4e-06 L=4e-06
nthw23f_km2 thw23f_ko1 thw23f_h thw23f_ktail 0 nch W=4e-06 L=4e-06
nthw23f_km3 thw23f_kd1 thw23f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw23f_km4 thw23f_ko1 thw23f_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw23f_kporclamp thw23f_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nthw23f_ki1p thw23f_qb thw23f_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_ki1n thw23f_qb thw23f_ko1 0 0 nch W=1.2e-06 L=5e-07
nthw23f_ki2p thw23f_q thw23f_qb vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_ki2n thw23f_q thw23f_qb 0 0 nch W=1.2e-06 L=5e-07
rthw23f_hra thw23f_h vthr 1e+06
rthw23f_hrf thw23f_h thw23f_qb 1.9e+07
cthw23f_hc thw23f_h 0 2.1e-09
nthw23f_dis thw23f_vm thw23f_q thw23f_vmd 0 nch W=4e-06 L=1e-06
rthw23f_rdis thw23f_vmd vrest 12000
nthw23f_rp thw23f_rt thw23f_qb vdd vsrc pch W=2e-06 L=1e-06
rthw23f_rrc thw23f_rt thw23f_rec 10000
cthw23f_rc thw23f_rec 0 1e-07
rthw23f_rr thw23f_rec 0 8.2e+06
nthw23f_sh1 thw23f_vm thw23f_rec thw23f_vms 0 nch W=2e-06 L=1e-06
nthw23f_sh2 thw23f_vms thw23f_qb vrest 0 nch W=2e-06 L=1e-06
nthw23f_porh thw23f_h por_hold vthr 0 nch W=2e-06 L=1e-06
nthw23f_porm thw23f_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nthw23f_op_tsw thw23f_op_tt thw23f_qb vdd vsrc pch W=2e-06 L=1e-06
rthw23f_op_trc thw23f_op_tt thw23f_op_at 10000
cthw23f_op_tc thw23f_op_at 0 1e-07
rthw23f_op_trl thw23f_op_at 0 2.2e+07
nthw23f_op_sh1p thw23f_op_an thw23f_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_op_sh1n thw23f_op_an thw23f_op_at 0 0 nch W=1.2e-06 L=5e-07
nthw23f_op_sh2p thw23f_op_aq thw23f_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_op_sh2n thw23f_op_aq thw23f_op_an 0 0 nch W=1.2e-06 L=5e-07
nthw23f_op_abp thw23f_op_aqb thw23f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_op_abn thw23f_op_aqb thw23f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rthw23f_op_dr thw23f_op_aq thw23f_op_ad 1e+06
cthw23f_op_dc thw23f_op_ad 0 3.3e-07
nthw23f_op_d2p thw23f_op_adn thw23f_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_op_d2n thw23f_op_adn thw23f_op_ad 0 0 nch W=1.2e-06 L=5e-07
nthw23f_op_gpa thw23f_op_pb thw23f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_op_gpb thw23f_op_pb thw23f_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rthw23f_op_grpd thw23f_op_pb 0 1e+06
nthw23f_op_op thw23f_op_p thw23f_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nthw23f_op_on thw23f_op_p thw23f_op_pb 0 0 nch W=1.2e-06 L=5e-07
nthw23f_rm_md thw23f_mi thw23f_mi vdd vsrc pch W=4e-06 L=2e-06
nthw23f_rm_mo thw23f_vm thw23f_mi vdd vsrc pch W=1e-06 L=8e-06
nthw23r_st_mh thw23r_mi hw3 thw23r_st_x 0 nch W=2e-06 L=4e-06
nthw23r_st_mp thw23r_st_x gw2_op_aq 0 0 nch W=4e-06 L=1e-06
cthw23r_cm thw23r_vm 0 1.5e-06
rthw23r_rm thw23r_vm vrest 1e+06
rthw23r_kb vdd thw23r_knb 1e+06
nthw23r_kmb thw23r_knb thw23r_knb 0 0 nch W=4e-06 L=4e-06
nthw23r_kmt thw23r_ktail thw23r_knb 0 0 nch W=4e-06 L=4e-06
nthw23r_km1 thw23r_kd1 thw23r_vm thw23r_ktail 0 nch W=4e-06 L=4e-06
nthw23r_km2 thw23r_ko1 thw23r_h thw23r_ktail 0 nch W=4e-06 L=4e-06
nthw23r_km3 thw23r_kd1 thw23r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw23r_km4 thw23r_ko1 thw23r_kd1 vdd vsrc pch W=4e-06 L=4e-06
nthw23r_kporclamp thw23r_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
nthw23r_ki1p thw23r_qb thw23r_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_ki1n thw23r_qb thw23r_ko1 0 0 nch W=1.2e-06 L=5e-07
nthw23r_ki2p thw23r_q thw23r_qb vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_ki2n thw23r_q thw23r_qb 0 0 nch W=1.2e-06 L=5e-07
rthw23r_hra thw23r_h vthr 1e+06
rthw23r_hrf thw23r_h thw23r_qb 1.9e+07
cthw23r_hc thw23r_h 0 2.1e-09
nthw23r_dis thw23r_vm thw23r_q thw23r_vmd 0 nch W=4e-06 L=1e-06
rthw23r_rdis thw23r_vmd vrest 12000
nthw23r_rp thw23r_rt thw23r_qb vdd vsrc pch W=2e-06 L=1e-06
rthw23r_rrc thw23r_rt thw23r_rec 10000
cthw23r_rc thw23r_rec 0 1e-07
rthw23r_rr thw23r_rec 0 8.2e+06
nthw23r_sh1 thw23r_vm thw23r_rec thw23r_vms 0 nch W=2e-06 L=1e-06
nthw23r_sh2 thw23r_vms thw23r_qb vrest 0 nch W=2e-06 L=1e-06
nthw23r_porh thw23r_h por_hold vthr 0 nch W=2e-06 L=1e-06
nthw23r_porm thw23r_vm por_hold vrest 0 nch W=2e-06 L=1e-06
nthw23r_op_tsw thw23r_op_tt thw23r_qb vdd vsrc pch W=2e-06 L=1e-06
rthw23r_op_trc thw23r_op_tt thw23r_op_at 10000
cthw23r_op_tc thw23r_op_at 0 1e-07
rthw23r_op_trl thw23r_op_at 0 2.2e+07
nthw23r_op_sh1p thw23r_op_an thw23r_op_at vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_op_sh1n thw23r_op_an thw23r_op_at 0 0 nch W=1.2e-06 L=5e-07
nthw23r_op_sh2p thw23r_op_aq thw23r_op_an vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_op_sh2n thw23r_op_aq thw23r_op_an 0 0 nch W=1.2e-06 L=5e-07
nthw23r_op_abp thw23r_op_aqb thw23r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_op_abn thw23r_op_aqb thw23r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rthw23r_op_dr thw23r_op_aq thw23r_op_ad 1e+06
cthw23r_op_dc thw23r_op_ad 0 3.3e-07
nthw23r_op_d2p thw23r_op_adn thw23r_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_op_d2n thw23r_op_adn thw23r_op_ad 0 0 nch W=1.2e-06 L=5e-07
nthw23r_op_gpa thw23r_op_pb thw23r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_op_gpb thw23r_op_pb thw23r_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rthw23r_op_grpd thw23r_op_pb 0 1e+06
nthw23r_op_op thw23r_op_p thw23r_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
nthw23r_op_on thw23r_op_p thw23r_op_pb 0 0 nch W=1.2e-06 L=5e-07
nthw23r_rm_md thw23r_mi thw23r_mi vdd vsrc pch W=4e-06 L=2e-06
nthw23r_rm_mo thw23r_vm thw23r_mi vdd vsrc pch W=1e-06 L=8e-06
ncdw23f_hsf_sw cdw23f_hsf_sd sgw23f_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw23f_hsf_rr cdw23f_hsf_sd cdw23f_hsf_h1 100000
ccdw23f_hsf_c1 cdw23f_hsf_h1 0 1e-06
rcdw23f_hsf_r2 cdw23f_hsf_h1 cdw23f_hs 1e+06
ccdw23f_hsf_c2 cdw23f_hs 0 4.7e-07
rcdw23f_hsf_rl cdw23f_hs 0 4.7e+06
ncdw23f_hcf_sw cdw23f_hcf_sd sgw23r_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw23f_hcf_rr cdw23f_hcf_sd cdw23f_hcf_h1 100000
ccdw23f_hcf_c1 cdw23f_hcf_h1 0 1e-06
rcdw23f_hcf_r2 cdw23f_hcf_h1 cdw23f_hc 1e+06
ccdw23f_hcf_c2 cdw23f_hc 0 4.7e-07
rcdw23f_hcf_rl cdw23f_hc 0 4.7e+06
ccdw23f_cm cdw23f_vm 0 1.5e-06
rcdw23f_rm cdw23f_vm vrest 1e+06
rcdw23f_kb vdd cdw23f_knb 1e+06
ncdw23f_kmb cdw23f_knb cdw23f_knb 0 0 nch W=4e-06 L=4e-06
ncdw23f_kmt cdw23f_ktail cdw23f_knb 0 0 nch W=4e-06 L=4e-06
ncdw23f_km1 cdw23f_kd1 cdw23f_vm cdw23f_ktail 0 nch W=4e-06 L=4e-06
ncdw23f_km2 cdw23f_ko1 cdw23f_h cdw23f_ktail 0 nch W=4e-06 L=4e-06
ncdw23f_km3 cdw23f_kd1 cdw23f_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw23f_km4 cdw23f_ko1 cdw23f_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw23f_kporclamp cdw23f_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ncdw23f_ki1p cdw23f_qb cdw23f_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_ki1n cdw23f_qb cdw23f_ko1 0 0 nch W=1.2e-06 L=5e-07
ncdw23f_ki2p cdw23f_q cdw23f_qb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_ki2n cdw23f_q cdw23f_qb 0 0 nch W=1.2e-06 L=5e-07
rcdw23f_hra cdw23f_h vthr 1e+06
rcdw23f_hrf cdw23f_h cdw23f_qb 1.9e+07
ccdw23f_hc cdw23f_h 0 2.1e-09
ncdw23f_dis cdw23f_vm cdw23f_q cdw23f_vmd 0 nch W=4e-06 L=1e-06
rcdw23f_rdis cdw23f_vmd vrest 12000
ncdw23f_rp cdw23f_rt cdw23f_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw23f_rrc cdw23f_rt cdw23f_rec 10000
ccdw23f_rc cdw23f_rec 0 1e-07
rcdw23f_rr cdw23f_rec 0 8.2e+06
ncdw23f_sh1 cdw23f_vm cdw23f_rec cdw23f_vms 0 nch W=2e-06 L=1e-06
ncdw23f_sh2 cdw23f_vms cdw23f_qb vrest 0 nch W=2e-06 L=1e-06
ncdw23f_porh cdw23f_h por_hold vthr 0 nch W=2e-06 L=1e-06
ncdw23f_porm cdw23f_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ncdw23f_op_tsw cdw23f_op_tt cdw23f_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw23f_op_trc cdw23f_op_tt cdw23f_op_at 10000
ccdw23f_op_tc cdw23f_op_at 0 1e-07
rcdw23f_op_trl cdw23f_op_at 0 2.2e+07
ncdw23f_op_sh1p cdw23f_op_an cdw23f_op_at vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_op_sh1n cdw23f_op_an cdw23f_op_at 0 0 nch W=1.2e-06 L=5e-07
ncdw23f_op_sh2p cdw23f_op_aq cdw23f_op_an vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_op_sh2n cdw23f_op_aq cdw23f_op_an 0 0 nch W=1.2e-06 L=5e-07
ncdw23f_op_abp cdw23f_op_aqb cdw23f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_op_abn cdw23f_op_aqb cdw23f_op_aq 0 0 nch W=1.2e-06 L=5e-07
rcdw23f_op_dr cdw23f_op_aq cdw23f_op_ad 1e+06
ccdw23f_op_dc cdw23f_op_ad 0 3.3e-07
ncdw23f_op_d2p cdw23f_op_adn cdw23f_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_op_d2n cdw23f_op_adn cdw23f_op_ad 0 0 nch W=1.2e-06 L=5e-07
ncdw23f_op_gpa cdw23f_op_pb cdw23f_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_op_gpb cdw23f_op_pb cdw23f_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rcdw23f_op_grpd cdw23f_op_pb 0 1e+06
ncdw23f_op_op cdw23f_op_p cdw23f_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_op_on cdw23f_op_p cdw23f_op_pb 0 0 nch W=1.2e-06 L=5e-07
ncdw23f_st_mh cdw23f_mi cdw23f_hs cdw23f_st_x 0 nch W=2e-06 L=4e-06
ncdw23f_st_mp cdw23f_st_x thw23f_op_aq 0 0 nch W=4e-06 L=1e-06
ncdw23f_rm_md cdw23f_mi cdw23f_mi vdd vsrc pch W=4e-06 L=2e-06
ncdw23f_rm_mo cdw23f_vm cdw23f_mi vdd vsrc pch W=1e-06 L=8e-06
ncdw23f_cbuf1_p cdw23f_hcb cdw23f_hc vdd vsrc pch W=8e-07 L=1.2e-05
ncdw23f_cbuf1_n cdw23f_hcb cdw23f_hc 0 0 nch W=2.4e-06 L=1.2e-05
ncdw23f_cbuf2_p cdw23f_hcg cdw23f_hcb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23f_cbuf2_n cdw23f_hcg cdw23f_hcb 0 0 nch W=1.2e-06 L=5e-07
ncdw23f_kh cdw23f_vm cdw23f_hcg cdw23f_kx 0 nch W=2e-06 L=4e-06
ncdw23f_kp cdw23f_kx thw23f_op_aq vrest 0 nch W=4e-06 L=1e-06
ncdw23r_hsf_sw cdw23r_hsf_sd sgw23r_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw23r_hsf_rr cdw23r_hsf_sd cdw23r_hsf_h1 100000
ccdw23r_hsf_c1 cdw23r_hsf_h1 0 1e-06
rcdw23r_hsf_r2 cdw23r_hsf_h1 cdw23r_hs 1e+06
ccdw23r_hsf_c2 cdw23r_hs 0 4.7e-07
rcdw23r_hsf_rl cdw23r_hs 0 4.7e+06
ncdw23r_hcf_sw cdw23r_hcf_sd sgw23f_op_aqb vdd vsrc pch W=4e-06 L=5e-07
rcdw23r_hcf_rr cdw23r_hcf_sd cdw23r_hcf_h1 100000
ccdw23r_hcf_c1 cdw23r_hcf_h1 0 1e-06
rcdw23r_hcf_r2 cdw23r_hcf_h1 cdw23r_hc 1e+06
ccdw23r_hcf_c2 cdw23r_hc 0 4.7e-07
rcdw23r_hcf_rl cdw23r_hc 0 4.7e+06
ccdw23r_cm cdw23r_vm 0 1.5e-06
rcdw23r_rm cdw23r_vm vrest 1e+06
rcdw23r_kb vdd cdw23r_knb 1e+06
ncdw23r_kmb cdw23r_knb cdw23r_knb 0 0 nch W=4e-06 L=4e-06
ncdw23r_kmt cdw23r_ktail cdw23r_knb 0 0 nch W=4e-06 L=4e-06
ncdw23r_km1 cdw23r_kd1 cdw23r_vm cdw23r_ktail 0 nch W=4e-06 L=4e-06
ncdw23r_km2 cdw23r_ko1 cdw23r_h cdw23r_ktail 0 nch W=4e-06 L=4e-06
ncdw23r_km3 cdw23r_kd1 cdw23r_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw23r_km4 cdw23r_ko1 cdw23r_kd1 vdd vsrc pch W=4e-06 L=4e-06
ncdw23r_kporclamp cdw23r_ko1 por_hold 0 0 nch W=4e-06 L=1e-06
ncdw23r_ki1p cdw23r_qb cdw23r_ko1 vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_ki1n cdw23r_qb cdw23r_ko1 0 0 nch W=1.2e-06 L=5e-07
ncdw23r_ki2p cdw23r_q cdw23r_qb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_ki2n cdw23r_q cdw23r_qb 0 0 nch W=1.2e-06 L=5e-07
rcdw23r_hra cdw23r_h vthr 1e+06
rcdw23r_hrf cdw23r_h cdw23r_qb 1.9e+07
ccdw23r_hc cdw23r_h 0 2.1e-09
ncdw23r_dis cdw23r_vm cdw23r_q cdw23r_vmd 0 nch W=4e-06 L=1e-06
rcdw23r_rdis cdw23r_vmd vrest 12000
ncdw23r_rp cdw23r_rt cdw23r_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw23r_rrc cdw23r_rt cdw23r_rec 10000
ccdw23r_rc cdw23r_rec 0 1e-07
rcdw23r_rr cdw23r_rec 0 8.2e+06
ncdw23r_sh1 cdw23r_vm cdw23r_rec cdw23r_vms 0 nch W=2e-06 L=1e-06
ncdw23r_sh2 cdw23r_vms cdw23r_qb vrest 0 nch W=2e-06 L=1e-06
ncdw23r_porh cdw23r_h por_hold vthr 0 nch W=2e-06 L=1e-06
ncdw23r_porm cdw23r_vm por_hold vrest 0 nch W=2e-06 L=1e-06
ncdw23r_op_tsw cdw23r_op_tt cdw23r_qb vdd vsrc pch W=2e-06 L=1e-06
rcdw23r_op_trc cdw23r_op_tt cdw23r_op_at 10000
ccdw23r_op_tc cdw23r_op_at 0 1e-07
rcdw23r_op_trl cdw23r_op_at 0 2.2e+07
ncdw23r_op_sh1p cdw23r_op_an cdw23r_op_at vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_op_sh1n cdw23r_op_an cdw23r_op_at 0 0 nch W=1.2e-06 L=5e-07
ncdw23r_op_sh2p cdw23r_op_aq cdw23r_op_an vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_op_sh2n cdw23r_op_aq cdw23r_op_an 0 0 nch W=1.2e-06 L=5e-07
ncdw23r_op_abp cdw23r_op_aqb cdw23r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_op_abn cdw23r_op_aqb cdw23r_op_aq 0 0 nch W=1.2e-06 L=5e-07
rcdw23r_op_dr cdw23r_op_aq cdw23r_op_ad 1e+06
ccdw23r_op_dc cdw23r_op_ad 0 3.3e-07
ncdw23r_op_d2p cdw23r_op_adn cdw23r_op_ad vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_op_d2n cdw23r_op_adn cdw23r_op_ad 0 0 nch W=1.2e-06 L=5e-07
ncdw23r_op_gpa cdw23r_op_pb cdw23r_op_aq vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_op_gpb cdw23r_op_pb cdw23r_op_adn vdd vsrc pch W=2.4e-06 L=5e-07
rcdw23r_op_grpd cdw23r_op_pb 0 1e+06
ncdw23r_op_op cdw23r_op_p cdw23r_op_pb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_op_on cdw23r_op_p cdw23r_op_pb 0 0 nch W=1.2e-06 L=5e-07
ncdw23r_st_mh cdw23r_mi cdw23r_hs cdw23r_st_x 0 nch W=2e-06 L=4e-06
ncdw23r_st_mp cdw23r_st_x thw23r_op_aq 0 0 nch W=4e-06 L=1e-06
ncdw23r_rm_md cdw23r_mi cdw23r_mi vdd vsrc pch W=4e-06 L=2e-06
ncdw23r_rm_mo cdw23r_vm cdw23r_mi vdd vsrc pch W=1e-06 L=8e-06
ncdw23r_cbuf1_p cdw23r_hcb cdw23r_hc vdd vsrc pch W=8e-07 L=1.2e-05
ncdw23r_cbuf1_n cdw23r_hcb cdw23r_hc 0 0 nch W=2.4e-06 L=1.2e-05
ncdw23r_cbuf2_p cdw23r_hcg cdw23r_hcb vdd vsrc pch W=2.4e-06 L=5e-07
ncdw23r_cbuf2_n cdw23r_hcg cdw23r_hcb 0 0 nch W=1.2e-06 L=5e-07
ncdw23r_kh cdw23r_vm cdw23r_hcg cdw23r_kx 0 nch W=2e-06 L=4e-06
ncdw23r_kp cdw23r_kx thw23r_op_aq vrest 0 nch W=4e-06 L=1e-06
nagw23f_refn agw23f_local_p iref_n 0 0 nch W=4e-06 L=4e-06
nagw23f_refp agw23f_local_p agw23f_local_p vdd vsrc pch W=4e-06 L=4e-06
nagw23f_eni_p agw23f_ena cdw23f_op_aqb vdd vsrc pch W=2.4e-06 L=5e-07
nagw23f_eni_n agw23f_ena cdw23f_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nagw23f_cp load_pos agw23f_cg vdd vsrc pch W=4e-06 L=4e-06
nagw23f_bias agw23f_local_p cdw23f_op_aqb agw23f_cg vsrc pch W=1.2e-06 L=1e-06
nagw23f_off agw23f_cg agw23f_ena vdd vsrc pch W=2.4e-06 L=1e-06
nagw23r_refn agw23r_local_p iref_n 0 0 nch W=4e-06 L=4e-06
nagw23r_refp agw23r_local_p agw23r_local_p vdd vsrc pch W=4e-06 L=4e-06
nagw23r_eni_p agw23r_ena cdw23r_op_aqb vdd vsrc pch W=2.4e-06 L=5e-07
nagw23r_eni_n agw23r_ena cdw23r_op_aqb 0 0 nch W=1.2e-06 L=5e-07
nagw23r_cp load_neg agw23r_cg vdd vsrc pch W=4e-06 L=4e-06
nagw23r_bias agw23r_local_p cdw23r_op_aqb agw23r_cg vsrc pch W=1.2e-06 L=1e-06
nagw23r_off agw23r_cg agw23r_ena vdd vsrc pch W=2.4e-06 L=1e-06
cpar_agw23f_cg agw23f_cg 0 5e-14
cpar_agw23f_ena agw23f_ena 0 5e-14
cpar_agw23f_local_p agw23f_local_p 0 5e-14
cpar_agw23r_cg agw23r_cg 0 5e-14
cpar_agw23r_ena agw23r_ena 0 5e-14
cpar_agw23r_local_p agw23r_local_p 0 5e-14
cpar_cdw23f_h cdw23f_h 0 5e-14
cpar_cdw23f_hc cdw23f_hc 0 5e-14
cpar_cdw23f_hcb cdw23f_hcb 0 5e-14
cpar_cdw23f_hcf_h1 cdw23f_hcf_h1 0 5e-14
cpar_cdw23f_hcf_sd cdw23f_hcf_sd 0 5e-14
cpar_cdw23f_hcg cdw23f_hcg 0 5e-14
cpar_cdw23f_hs cdw23f_hs 0 5e-14
cpar_cdw23f_hsf_h1 cdw23f_hsf_h1 0 5e-14
cpar_cdw23f_hsf_sd cdw23f_hsf_sd 0 5e-14
cpar_cdw23f_kd1 cdw23f_kd1 0 5e-14
cpar_cdw23f_knb cdw23f_knb 0 5e-14
cpar_cdw23f_ko1 cdw23f_ko1 0 5e-14
cpar_cdw23f_ktail cdw23f_ktail 0 5e-14
cpar_cdw23f_kx cdw23f_kx 0 5e-14
cpar_cdw23f_mi cdw23f_mi 0 5e-14
cpar_cdw23f_op_ad cdw23f_op_ad 0 5e-14
cpar_cdw23f_op_adn cdw23f_op_adn 0 5e-14
cpar_cdw23f_op_an cdw23f_op_an 0 5e-14
cpar_cdw23f_op_aq cdw23f_op_aq 0 5e-14
cpar_cdw23f_op_aqb cdw23f_op_aqb 0 5e-14
cpar_cdw23f_op_at cdw23f_op_at 0 5e-14
cpar_cdw23f_op_p cdw23f_op_p 0 5e-14
cpar_cdw23f_op_pb cdw23f_op_pb 0 5e-14
cpar_cdw23f_op_tt cdw23f_op_tt 0 5e-14
cpar_cdw23f_q cdw23f_q 0 5e-14
cpar_cdw23f_qb cdw23f_qb 0 5e-14
cpar_cdw23f_rec cdw23f_rec 0 5e-14
cpar_cdw23f_rt cdw23f_rt 0 5e-14
cpar_cdw23f_st_x cdw23f_st_x 0 5e-14
cpar_cdw23f_vm cdw23f_vm 0 5e-14
cpar_cdw23f_vmd cdw23f_vmd 0 5e-14
cpar_cdw23f_vms cdw23f_vms 0 5e-14
cpar_cdw23r_h cdw23r_h 0 5e-14
cpar_cdw23r_hc cdw23r_hc 0 5e-14
cpar_cdw23r_hcb cdw23r_hcb 0 5e-14
cpar_cdw23r_hcf_h1 cdw23r_hcf_h1 0 5e-14
cpar_cdw23r_hcf_sd cdw23r_hcf_sd 0 5e-14
cpar_cdw23r_hcg cdw23r_hcg 0 5e-14
cpar_cdw23r_hs cdw23r_hs 0 5e-14
cpar_cdw23r_hsf_h1 cdw23r_hsf_h1 0 5e-14
cpar_cdw23r_hsf_sd cdw23r_hsf_sd 0 5e-14
cpar_cdw23r_kd1 cdw23r_kd1 0 5e-14
cpar_cdw23r_knb cdw23r_knb 0 5e-14
cpar_cdw23r_ko1 cdw23r_ko1 0 5e-14
cpar_cdw23r_ktail cdw23r_ktail 0 5e-14
cpar_cdw23r_kx cdw23r_kx 0 5e-14
cpar_cdw23r_mi cdw23r_mi 0 5e-14
cpar_cdw23r_op_ad cdw23r_op_ad 0 5e-14
cpar_cdw23r_op_adn cdw23r_op_adn 0 5e-14
cpar_cdw23r_op_an cdw23r_op_an 0 5e-14
cpar_cdw23r_op_aq cdw23r_op_aq 0 5e-14
cpar_cdw23r_op_aqb cdw23r_op_aqb 0 5e-14
cpar_cdw23r_op_at cdw23r_op_at 0 5e-14
cpar_cdw23r_op_p cdw23r_op_p 0 5e-14
cpar_cdw23r_op_pb cdw23r_op_pb 0 5e-14
cpar_cdw23r_op_tt cdw23r_op_tt 0 5e-14
cpar_cdw23r_q cdw23r_q 0 5e-14
cpar_cdw23r_qb cdw23r_qb 0 5e-14
cpar_cdw23r_rec cdw23r_rec 0 5e-14
cpar_cdw23r_rt cdw23r_rt 0 5e-14
cpar_cdw23r_st_x cdw23r_st_x 0 5e-14
cpar_cdw23r_vm cdw23r_vm 0 5e-14
cpar_cdw23r_vmd cdw23r_vmd 0 5e-14
cpar_cdw23r_vms cdw23r_vms 0 5e-14
cpar_sgw23f_h sgw23f_h 0 5e-14
cpar_sgw23f_kd1 sgw23f_kd1 0 5e-14
cpar_sgw23f_knb sgw23f_knb 0 5e-14
cpar_sgw23f_ko1 sgw23f_ko1 0 5e-14
cpar_sgw23f_ktail sgw23f_ktail 0 5e-14
cpar_sgw23f_op_ad sgw23f_op_ad 0 5e-14
cpar_sgw23f_op_adn sgw23f_op_adn 0 5e-14
cpar_sgw23f_op_an sgw23f_op_an 0 5e-14
cpar_sgw23f_op_aq sgw23f_op_aq 0 5e-14
cpar_sgw23f_op_aqb sgw23f_op_aqb 0 5e-14
cpar_sgw23f_op_at sgw23f_op_at 0 5e-14
cpar_sgw23f_op_p sgw23f_op_p 0 5e-14
cpar_sgw23f_op_pb sgw23f_op_pb 0 5e-14
cpar_sgw23f_op_tt sgw23f_op_tt 0 5e-14
cpar_sgw23f_ota_d1 sgw23f_ota_d1 0 5e-14
cpar_sgw23f_ota_nb sgw23f_ota_nb 0 5e-14
cpar_sgw23f_ota_tail sgw23f_ota_tail 0 5e-14
cpar_sgw23f_q sgw23f_q 0 5e-14
cpar_sgw23f_qb sgw23f_qb 0 5e-14
cpar_sgw23f_rec sgw23f_rec 0 5e-14
cpar_sgw23f_rt sgw23f_rt 0 5e-14
cpar_sgw23f_vm sgw23f_vm 0 5e-14
cpar_sgw23f_vmd sgw23f_vmd 0 5e-14
cpar_sgw23f_vms sgw23f_vms 0 5e-14
cpar_sgw23r_h sgw23r_h 0 5e-14
cpar_sgw23r_kd1 sgw23r_kd1 0 5e-14
cpar_sgw23r_knb sgw23r_knb 0 5e-14
cpar_sgw23r_ko1 sgw23r_ko1 0 5e-14
cpar_sgw23r_ktail sgw23r_ktail 0 5e-14
cpar_sgw23r_op_ad sgw23r_op_ad 0 5e-14
cpar_sgw23r_op_adn sgw23r_op_adn 0 5e-14
cpar_sgw23r_op_an sgw23r_op_an 0 5e-14
cpar_sgw23r_op_aq sgw23r_op_aq 0 5e-14
cpar_sgw23r_op_aqb sgw23r_op_aqb 0 5e-14
cpar_sgw23r_op_at sgw23r_op_at 0 5e-14
cpar_sgw23r_op_p sgw23r_op_p 0 5e-14
cpar_sgw23r_op_pb sgw23r_op_pb 0 5e-14
cpar_sgw23r_op_tt sgw23r_op_tt 0 5e-14
cpar_sgw23r_ota_d1 sgw23r_ota_d1 0 5e-14
cpar_sgw23r_ota_nb sgw23r_ota_nb 0 5e-14
cpar_sgw23r_ota_tail sgw23r_ota_tail 0 5e-14
cpar_sgw23r_q sgw23r_q 0 5e-14
cpar_sgw23r_qb sgw23r_qb 0 5e-14
cpar_sgw23r_rec sgw23r_rec 0 5e-14
cpar_sgw23r_rt sgw23r_rt 0 5e-14
cpar_sgw23r_vm sgw23r_vm 0 5e-14
cpar_sgw23r_vmd sgw23r_vmd 0 5e-14
cpar_sgw23r_vms sgw23r_vms 0 5e-14
cpar_thw23f_h thw23f_h 0 5e-14
cpar_thw23f_kd1 thw23f_kd1 0 5e-14
cpar_thw23f_knb thw23f_knb 0 5e-14
cpar_thw23f_ko1 thw23f_ko1 0 5e-14
cpar_thw23f_ktail thw23f_ktail 0 5e-14
cpar_thw23f_mi thw23f_mi 0 5e-14
cpar_thw23f_op_ad thw23f_op_ad 0 5e-14
cpar_thw23f_op_adn thw23f_op_adn 0 5e-14
cpar_thw23f_op_an thw23f_op_an 0 5e-14
cpar_thw23f_op_aq thw23f_op_aq 0 5e-14
cpar_thw23f_op_aqb thw23f_op_aqb 0 5e-14
cpar_thw23f_op_at thw23f_op_at 0 5e-14
cpar_thw23f_op_p thw23f_op_p 0 5e-14
cpar_thw23f_op_pb thw23f_op_pb 0 5e-14
cpar_thw23f_op_tt thw23f_op_tt 0 5e-14
cpar_thw23f_q thw23f_q 0 5e-14
cpar_thw23f_qb thw23f_qb 0 5e-14
cpar_thw23f_rec thw23f_rec 0 5e-14
cpar_thw23f_rt thw23f_rt 0 5e-14
cpar_thw23f_st_x thw23f_st_x 0 5e-14
cpar_thw23f_vm thw23f_vm 0 5e-14
cpar_thw23f_vmd thw23f_vmd 0 5e-14
cpar_thw23f_vms thw23f_vms 0 5e-14
cpar_thw23r_h thw23r_h 0 5e-14
cpar_thw23r_kd1 thw23r_kd1 0 5e-14
cpar_thw23r_knb thw23r_knb 0 5e-14
cpar_thw23r_ko1 thw23r_ko1 0 5e-14
cpar_thw23r_ktail thw23r_ktail 0 5e-14
cpar_thw23r_mi thw23r_mi 0 5e-14
cpar_thw23r_op_ad thw23r_op_ad 0 5e-14
cpar_thw23r_op_adn thw23r_op_adn 0 5e-14
cpar_thw23r_op_an thw23r_op_an 0 5e-14
cpar_thw23r_op_aq thw23r_op_aq 0 5e-14
cpar_thw23r_op_aqb thw23r_op_aqb 0 5e-14
cpar_thw23r_op_at thw23r_op_at 0 5e-14
cpar_thw23r_op_p thw23r_op_p 0 5e-14
cpar_thw23r_op_pb thw23r_op_pb 0 5e-14
cpar_thw23r_op_tt thw23r_op_tt 0 5e-14
cpar_thw23r_q thw23r_q 0 5e-14
cpar_thw23r_qb thw23r_qb 0 5e-14
cpar_thw23r_rec thw23r_rec 0 5e-14
cpar_thw23r_rt thw23r_rt 0 5e-14
cpar_thw23r_st_x thw23r_st_x 0 5e-14
cpar_thw23r_vm thw23r_vm 0 5e-14
cpar_thw23r_vmd thw23r_vmd 0 5e-14
cpar_thw23r_vms thw23r_vms 0 5e-14
cldpos load_pos vmid 1e-06
rldpos load_pos vmid 100000
cldneg load_neg vmid 1e-06
rldneg load_neg vmid 100000
cpar_load_neg load_neg 0 5e-14
cpar_load_pos load_pos 0 5e-14
