.temp 20
.options klu method=gear reltol=1e-5 abstol=1e-16 trtol=1
.save v(@axis@_xplus_input) v(@axis@_xplus_displacement) v(@axis@_xplus_cap_plus) v(@axis@_xplus_cap_minus) v(@axis@_xplus_sensed) v(@axis@_xplus_base) v(@axis@_xplus_port) v(@axis@_xplus_port_drive) v(@axis@_xplus_zero) v(@axis@_xplus_rail) v(@axis@_xplus_aqb) v(xg_@axis@_xplus.reverse_front_p_col_q)
.save v(xg_@axis@_xplus.reverse_front_p_e1_q) v(xg_@axis@_xplus.reverse_front_p_e2_q) v(xg_@axis@_xplus.reverse_front_p_e3_q) v(xg_@axis@_xplus.reverse_front_p_e4_q) v(xg_@axis@_xplus.reverse_front_p_e5_q) v(xg_@axis@_xplus.reverse_front_p_e6_q) v(xg_@axis@_xplus.reverse_front_p_e7_q) v(xg_@axis@_xplus.reverse_front_p_e8_q) v(xg_@axis@_xplus.reverse_front_p_e9_q) v(xg_@axis@_xplus.reverse_front_p_e10_q) v(@axis@_xminus_input) v(@axis@_xminus_displacement)
.save v(@axis@_xminus_cap_plus) v(@axis@_xminus_cap_minus) v(@axis@_xminus_sensed) v(@axis@_xminus_base) v(@axis@_xminus_port) v(@axis@_xminus_port_drive) v(@axis@_xminus_zero) v(@axis@_xminus_rail) v(@axis@_xminus_aqb) v(xg_@axis@_xminus.reverse_front_p_col_q) v(xg_@axis@_xminus.reverse_front_p_e1_q) v(xg_@axis@_xminus.reverse_front_p_e2_q)
.save v(xg_@axis@_xminus.reverse_front_p_e3_q) v(xg_@axis@_xminus.reverse_front_p_e4_q) v(xg_@axis@_xminus.reverse_front_p_e5_q) v(xg_@axis@_xminus.reverse_front_p_e6_q) v(xg_@axis@_xminus.reverse_front_p_e7_q) v(xg_@axis@_xminus.reverse_front_p_e8_q) v(xg_@axis@_xminus.reverse_front_p_e9_q) v(xg_@axis@_xminus.reverse_front_p_e10_q) v(@axis@_gyro_demod) v(@axis@_gyro_port) v(@axis@_gyro_port_drive) v(@axis@_gyro_zero)
.save v(@axis@_gyro_rail) v(@axis@_gyro_aqb) v(xg_@axis@_gyro.reverse_front_p_col_q) v(xg_@axis@_gyro.reverse_front_p_e1_q) v(xg_@axis@_gyro.reverse_front_p_e2_q) v(xg_@axis@_gyro.reverse_front_p_e3_q) v(xg_@axis@_gyro.reverse_front_p_e4_q) v(xg_@axis@_gyro.reverse_front_p_e5_q) v(xg_@axis@_gyro.reverse_front_p_e6_q) v(xg_@axis@_gyro.reverse_front_p_e7_q) v(xg_@axis@_gyro.reverse_front_p_e8_q) v(xg_@axis@_gyro.reverse_front_p_e9_q)
.save v(xg_@axis@_gyro.reverse_front_p_e10_q) v(rail_edge_@axis@) v(mid_edge_@axis@) v(space_plus_edge_@axis@) v(space_minus_edge_@axis@) v(space_div_edge_@axis@) v(sigma_q_edge_@axis@) v(sigma_p_edge_@axis@) v(sigma_vm_edge_@axis@) v(rail_@axis@_whole) v(mid_@axis@_whole) v(rest_@axis@_whole)
.save v(h2_@axis@_whole) v(tm_@axis@_whole) v(tq_@axis@_whole) v(load_@axis@_whole) v(reverse_iref_n_@axis@_whole) @c.xfr_@axis@_whole.creverse_full_pn_cm[i] @c.xfr_@axis@_whole.cpar_reverse_full_pn_vm[i] v(rail_@axis@_gyro_cut) v(mid_@axis@_gyro_cut) v(rest_@axis@_gyro_cut) v(h2_@axis@_gyro_cut) v(tm_@axis@_gyro_cut)
.save v(tq_@axis@_gyro_cut) v(load_@axis@_gyro_cut) v(reverse_iref_n_@axis@_gyro_cut) @c.xfr_@axis@_gyro_cut.creverse_full_pn_cm[i] @c.xfr_@axis@_gyro_cut.cpar_reverse_full_pn_vm[i] v(rail_@axis@_stone_cut) v(mid_@axis@_stone_cut) v(rest_@axis@_stone_cut) v(h2_@axis@_stone_cut) v(tm_@axis@_stone_cut) v(tq_@axis@_stone_cut) v(load_@axis@_stone_cut)
.save v(reverse_iref_n_@axis@_stone_cut) @c.xfr_@axis@_stone_cut.creverse_full_pn_cm[i] @c.xfr_@axis@_stone_cut.cpar_reverse_full_pn_vm[i] v(@axis@_xplus_por) v(xg_@axis@_xplus.reverse_porc) v(xg_@axis@_xplus.reverse_porx) v(xg_@axis@_xplus.reverse_por_ok) v(xg_@axis@_xplus.reverse_front_x_m) v(xg_@axis@_xplus.reverse_iref_n) v(@axis@_xminus_por) v(xg_@axis@_xminus.reverse_porc) v(xg_@axis@_xminus.reverse_porx)
.save v(xg_@axis@_xminus.reverse_por_ok) v(xg_@axis@_xminus.reverse_front_x_m) v(xg_@axis@_xminus.reverse_iref_n) v(@axis@_gyro_por) v(xg_@axis@_gyro.reverse_porc) v(xg_@axis@_gyro.reverse_porx) v(xg_@axis@_gyro.reverse_por_ok) v(xg_@axis@_gyro.reverse_front_x_m) v(xg_@axis@_gyro.reverse_iref_n) v(por_edge_@axis@) v(xbias_edge_@axis@.reverse_porc) v(xbias_edge_@axis@.reverse_porx)
.save v(xbias_edge_@axis@.reverse_por_ok) v(por_@axis@_whole) v(xbias_@axis@_whole.reverse_porc) v(xbias_@axis@_whole.reverse_porx) v(xbias_@axis@_whole.reverse_por_ok) v(por_@axis@_gyro_cut) v(xbias_@axis@_gyro_cut.reverse_porc) v(xbias_@axis@_gyro_cut.reverse_porx) v(xbias_@axis@_gyro_cut.reverse_por_ok) v(por_@axis@_stone_cut) v(xbias_@axis@_stone_cut.reverse_porc) v(xbias_@axis@_stone_cut.reverse_porx)
.save v(xbias_@axis@_stone_cut.reverse_por_ok)
.save v(h1_@axis@_gyro_cut) v(h1_@axis@_stone_cut) v(h1_@axis@_whole) v(reverse_iref_n_edge_@axis@)
.tran 5e-06 @stop@ 0 0.000125
.control
pre_osdi ./ekv26_linux.osdi
set num_threads=1
set filetype=binary
echo TG3_READY_OP_ATTEMPTED
op
let ready_00 = abs(v(@axis@_xplus_port)-v(@axis@_xplus_zero)) < 0.001
let ready_01 = abs(v(xg_@axis@_xplus.reverse_front_x_m)-v(@axis@_xplus_port)) < 0.001
let ready_02 = v(xg_@axis@_xplus.reverse_front_p_col_q) < 0.5*v(@axis@_xplus_rail)
let ready_03 = abs(v(@axis@_xminus_port)-v(@axis@_xminus_zero)) < 0.001
let ready_04 = abs(v(xg_@axis@_xminus.reverse_front_x_m)-v(@axis@_xminus_port)) < 0.001
let ready_05 = v(xg_@axis@_xminus.reverse_front_p_col_q) < 0.5*v(@axis@_xminus_rail)
let ready_06 = abs(v(@axis@_gyro_port)-v(@axis@_gyro_zero)) < 0.001
let ready_07 = abs(v(xg_@axis@_gyro.reverse_front_x_m)-v(@axis@_gyro_port)) < 0.001
let ready_08 = v(xg_@axis@_gyro.reverse_front_p_col_q) < 0.5*v(@axis@_gyro_rail)
let ready_09 = (v(@axis@_xplus_por) < 0.5*v(@axis@_xplus_rail)) * (v(xg_@axis@_xplus.reverse_por_ok) > 0.5*v(@axis@_xplus_rail))
let ready_10 = (v(@axis@_xplus_rail) > 2.8999999999999999) * (v(xg_@axis@_xplus.reverse_iref_n) > 0) * (v(xg_@axis@_xplus.reverse_iref_n) < v(@axis@_xplus_rail))
let ready_11 = (v(@axis@_xminus_por) < 0.5*v(@axis@_xminus_rail)) * (v(xg_@axis@_xminus.reverse_por_ok) > 0.5*v(@axis@_xminus_rail))
let ready_12 = (v(@axis@_xminus_rail) > 2.8999999999999999) * (v(xg_@axis@_xminus.reverse_iref_n) > 0) * (v(xg_@axis@_xminus.reverse_iref_n) < v(@axis@_xminus_rail))
let ready_13 = (v(@axis@_gyro_por) < 0.5*v(@axis@_gyro_rail)) * (v(xg_@axis@_gyro.reverse_por_ok) > 0.5*v(@axis@_gyro_rail))
let ready_14 = (v(@axis@_gyro_rail) > 2.8999999999999999) * (v(xg_@axis@_gyro.reverse_iref_n) > 0) * (v(xg_@axis@_gyro.reverse_iref_n) < v(@axis@_gyro_rail))
let ready_15 = (v(por_edge_@axis@) < 0.5*v(rail_edge_@axis@)) * (v(xbias_edge_@axis@.reverse_por_ok) > 0.5*v(rail_edge_@axis@))
let ready_16 = (v(rail_edge_@axis@) > 2.8999999999999999) * (v(reverse_iref_n_edge_@axis@) > 0) * (v(reverse_iref_n_edge_@axis@) < v(rail_edge_@axis@))
let ready_17 = (v(por_@axis@_whole) < 0.5*v(rail_@axis@_whole)) * (v(xbias_@axis@_whole.reverse_por_ok) > 0.5*v(rail_@axis@_whole))
let ready_18 = (v(rail_@axis@_whole) > 2.8999999999999999) * (v(reverse_iref_n_@axis@_whole) > 0) * (v(reverse_iref_n_@axis@_whole) < v(rail_@axis@_whole))
let ready_19 = (v(por_@axis@_gyro_cut) < 0.5*v(rail_@axis@_gyro_cut)) * (v(xbias_@axis@_gyro_cut.reverse_por_ok) > 0.5*v(rail_@axis@_gyro_cut))
let ready_20 = (v(rail_@axis@_gyro_cut) > 2.8999999999999999) * (v(reverse_iref_n_@axis@_gyro_cut) > 0) * (v(reverse_iref_n_@axis@_gyro_cut) < v(rail_@axis@_gyro_cut))
let ready_21 = (v(por_@axis@_stone_cut) < 0.5*v(rail_@axis@_stone_cut)) * (v(xbias_@axis@_stone_cut.reverse_por_ok) > 0.5*v(rail_@axis@_stone_cut))
let ready_22 = (v(rail_@axis@_stone_cut) > 2.8999999999999999) * (v(reverse_iref_n_@axis@_stone_cut) > 0) * (v(reverse_iref_n_@axis@_stone_cut) < v(rail_@axis@_stone_cut))
let ready_23 = v(sigma_q_edge_@axis@) < 0.5*v(rail_edge_@axis@)
let ready_24 = (v(tq_@axis@_whole) < 0.5*v(rail_@axis@_whole)) * (abs(v(load_@axis@_whole)-v(mid_@axis@_whole)) < 0.01)
let ready_25 = (v(tq_@axis@_gyro_cut) < 0.5*v(rail_@axis@_gyro_cut)) * (abs(v(load_@axis@_gyro_cut)-v(mid_@axis@_gyro_cut)) < 0.01)
let ready_26 = (v(tq_@axis@_stone_cut) < 0.5*v(rail_@axis@_stone_cut)) * (abs(v(load_@axis@_stone_cut)-v(mid_@axis@_stone_cut)) < 0.01)
let warm_ready = ready_00 * ready_01 * ready_02 * ready_03 * ready_04 * ready_05 * ready_06 * ready_07 * ready_08 * ready_09 * ready_10 * ready_11 * ready_12 * ready_13 * ready_14 * ready_15 * ready_16 * ready_17 * ready_18 * ready_19 * ready_20 * ready_21 * ready_22 * ready_23 * ready_24 * ready_25 * ready_26
write READY_OP.raw v(h1_@axis@_gyro_cut) v(h1_@axis@_stone_cut) v(h1_@axis@_whole) v(h2_@axis@_gyro_cut) v(h2_@axis@_stone_cut) v(h2_@axis@_whole) v(load_@axis@_gyro_cut) v(load_@axis@_stone_cut) v(load_@axis@_whole) v(mid_@axis@_gyro_cut) v(mid_@axis@_stone_cut) v(mid_@axis@_whole) v(por_edge_@axis@) v(por_@axis@_gyro_cut) v(por_@axis@_stone_cut) v(por_@axis@_whole) v(rail_edge_@axis@) v(rail_@axis@_gyro_cut) v(rail_@axis@_stone_cut) v(rail_@axis@_whole) v(reverse_iref_n_edge_@axis@) v(reverse_iref_n_@axis@_gyro_cut) v(reverse_iref_n_@axis@_stone_cut) v(reverse_iref_n_@axis@_whole) v(sigma_q_edge_@axis@) v(tm_@axis@_gyro_cut) v(tm_@axis@_stone_cut) v(tm_@axis@_whole) v(tq_@axis@_gyro_cut) v(tq_@axis@_stone_cut) v(tq_@axis@_whole) v(xbias_edge_@axis@.reverse_por_ok) v(xbias_@axis@_gyro_cut.reverse_por_ok) v(xbias_@axis@_stone_cut.reverse_por_ok) v(xbias_@axis@_whole.reverse_por_ok) v(xg_@axis@_gyro.reverse_front_p_col_q) v(xg_@axis@_gyro.reverse_front_x_m) v(xg_@axis@_gyro.reverse_iref_n) v(xg_@axis@_gyro.reverse_por_ok) v(xg_@axis@_xminus.reverse_front_p_col_q) v(xg_@axis@_xminus.reverse_front_x_m) v(xg_@axis@_xminus.reverse_iref_n) v(xg_@axis@_xminus.reverse_por_ok) v(xg_@axis@_xplus.reverse_front_p_col_q) v(xg_@axis@_xplus.reverse_front_x_m) v(xg_@axis@_xplus.reverse_iref_n) v(xg_@axis@_xplus.reverse_por_ok) v(@axis@_gyro_por) v(@axis@_gyro_port) v(@axis@_gyro_rail) v(@axis@_gyro_zero) v(@axis@_xminus_por) v(@axis@_xminus_port) v(@axis@_xminus_rail) v(@axis@_xminus_zero) v(@axis@_xplus_por) v(@axis@_xplus_port) v(@axis@_xplus_rail) v(@axis@_xplus_zero) ready_00 ready_01 ready_02 ready_03 ready_04 ready_05 ready_06 ready_07 ready_08 ready_09 ready_10 ready_11 ready_12 ready_13 ready_14 ready_15 ready_16 ready_17 ready_18 ready_19 ready_20 ready_21 ready_22 ready_23 ready_24 ready_25 ready_26 warm_ready
echo TG3_READY_GATE $&warm_ready
if warm_ready
  echo TG3_READY_TRANSIENT_STARTED
  run accepted.raw
  rusage all
end
quit
.endc
.end
