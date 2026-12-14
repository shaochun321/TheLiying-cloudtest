.temp 20
.options klu method=gear reltol=1e-5 abstol=1e-16 trtol=1
.save v(xplus_drive) v(xy_xplus_p_at) v(xy_xplus_n_at) v(xy_xplus_input) v(xy_xplus_displacement) v(xy_xplus_cap_plus) v(xy_xplus_cap_minus) v(xy_xplus_sensed) v(xy_xplus_base) v(xy_xplus_port) v(xy_xplus_zero) v(xy_xplus_rail)
.save v(xy_xplus_por) v(xy_xplus_p) v(xy_xplus_aqb) v(xg_xy_xplus.reverse_por_ok) v(xg_xy_xplus.reverse_iref_n) v(xg_xy_xplus.reverse_front_x_m) v(xg_xy_xplus.reverse_front_p_col_q) v(xg_xy_xplus.reverse_front_p_e1_q) v(xg_xy_xplus.reverse_front_p_e2_q) v(xg_xy_xplus.reverse_front_p_e3_q) v(xg_xy_xplus.reverse_front_p_e4_q) v(xg_xy_xplus.reverse_front_p_e5_q)
.save v(xg_xy_xplus.reverse_front_p_e6_q) v(xg_xy_xplus.reverse_front_p_e7_q) v(xg_xy_xplus.reverse_front_p_e8_q) v(xg_xy_xplus.reverse_front_p_e9_q) v(xg_xy_xplus.reverse_front_p_e10_q) v(xg_xy_xplus.reverse_front_n_col_q) v(xg_xy_xplus.reverse_front_n_e1_q) v(xg_xy_xplus.reverse_front_n_e2_q) v(xg_xy_xplus.reverse_front_n_e3_q) v(xg_xy_xplus.reverse_front_n_e4_q) v(xg_xy_xplus.reverse_front_n_e5_q) v(xg_xy_xplus.reverse_front_n_e6_q)
.save v(xg_xy_xplus.reverse_front_n_e7_q) v(xg_xy_xplus.reverse_front_n_e8_q) v(xg_xy_xplus.reverse_front_n_e9_q) v(xg_xy_xplus.reverse_front_n_e10_q) v(xg_xy_xplus.reverse_front_n_op_aqb) v(xg_xy_xplus.reverse_front_n_op_p) v(xminus_drive) v(xy_xminus_p_at) v(xy_xminus_n_at) v(xy_xminus_input) v(xy_xminus_displacement) v(xy_xminus_cap_plus)
.save v(xy_xminus_cap_minus) v(xy_xminus_sensed) v(xy_xminus_base) v(xy_xminus_port) v(xy_xminus_zero) v(xy_xminus_rail) v(xy_xminus_por) v(xy_xminus_p) v(xy_xminus_aqb) v(xg_xy_xminus.reverse_por_ok) v(xg_xy_xminus.reverse_iref_n) v(xg_xy_xminus.reverse_front_x_m)
.save v(xg_xy_xminus.reverse_front_p_col_q) v(xg_xy_xminus.reverse_front_p_e1_q) v(xg_xy_xminus.reverse_front_p_e2_q) v(xg_xy_xminus.reverse_front_p_e3_q) v(xg_xy_xminus.reverse_front_p_e4_q) v(xg_xy_xminus.reverse_front_p_e5_q) v(xg_xy_xminus.reverse_front_p_e6_q) v(xg_xy_xminus.reverse_front_p_e7_q) v(xg_xy_xminus.reverse_front_p_e8_q) v(xg_xy_xminus.reverse_front_p_e9_q) v(xg_xy_xminus.reverse_front_p_e10_q) v(xg_xy_xminus.reverse_front_n_col_q)
.save v(xg_xy_xminus.reverse_front_n_e1_q) v(xg_xy_xminus.reverse_front_n_e2_q) v(xg_xy_xminus.reverse_front_n_e3_q) v(xg_xy_xminus.reverse_front_n_e4_q) v(xg_xy_xminus.reverse_front_n_e5_q) v(xg_xy_xminus.reverse_front_n_e6_q) v(xg_xy_xminus.reverse_front_n_e7_q) v(xg_xy_xminus.reverse_front_n_e8_q) v(xg_xy_xminus.reverse_front_n_e9_q) v(xg_xy_xminus.reverse_front_n_e10_q) v(xg_xy_xminus.reverse_front_n_op_aqb) v(xg_xy_xminus.reverse_front_n_op_p)
.save v(relation_mid) v(relation_rail) v(relation_por) v(relation_iref) v(xbias_relation.reverse_por_ok) v(common_load) v(space_plus) v(space_minus) v(space_div) @ccommon_load[i] v(sigma_f_q) v(sigma_f_p)
.save v(sigma_f_vm) v(sigma_f_load) v(sigma_f_aqb) @c.xs_edge.creverse_full_sgw12f_cm[i] @c.xs_edge.cpar_reverse_full_sgw12f_vm[i] v(sigma_r_q) v(sigma_r_p) v(sigma_r_vm) v(sigma_r_load) v(sigma_r_aqb) @c.xs_edge.creverse_full_sgw12r_cm[i] @c.xs_edge.cpar_reverse_full_sgw12r_vm[i]
.save v(xs_edge.adapted_p) v(xs_edge.adapted_m) v(xs_edge.xcm.ntail) v(xs_edge.xcm.ptail) v(xs_edge.xcm.pd1) v(xs_edge.xcm.pd2) v(xs_edge.xcm.nd1) v(xs_edge.xcm.nd2) v(xg_xy_xplus.reverse_front_p_and_g8) v(xg_xy_xplus.reverse_front_p_gb) v(xg_xy_xplus.reverse_front_p_cin_cg) v(xg_xy_xplus.reverse_front_p_col_vm)
.save v(xg_xy_xplus.reverse_front_p_op_at) v(xg_xy_xplus.reverse_front_p_op_aq) v(xg_xy_xplus.reverse_front_p_op_an) v(xg_xy_xplus.reverse_front_n_and_g8) v(xg_xy_xplus.reverse_front_n_gb) v(xg_xy_xplus.reverse_front_n_cin_cg) v(xg_xy_xplus.reverse_front_n_col_vm) v(xg_xy_xplus.reverse_front_n_op_at) v(xg_xy_xplus.reverse_front_n_op_aq) v(xg_xy_xplus.reverse_front_n_op_an) v(xg_xy_xminus.reverse_front_p_and_g8) v(xg_xy_xminus.reverse_front_p_gb)
.save v(xg_xy_xminus.reverse_front_p_cin_cg) v(xg_xy_xminus.reverse_front_p_col_vm) v(xg_xy_xminus.reverse_front_p_op_at) v(xg_xy_xminus.reverse_front_p_op_aq) v(xg_xy_xminus.reverse_front_p_op_an) v(xg_xy_xminus.reverse_front_n_and_g8) v(xg_xy_xminus.reverse_front_n_gb) v(xg_xy_xminus.reverse_front_n_cin_cg) v(xg_xy_xminus.reverse_front_n_col_vm) v(xg_xy_xminus.reverse_front_n_op_at) v(xg_xy_xminus.reverse_front_n_op_aq) v(xg_xy_xminus.reverse_front_n_op_an)
.save v(b1_nb) v(b1_pb) v(b1_xminus_sp) v(b1_xminus_sz) v(b1_xminus_tail) v(b1_xplus_sp) v(b1_xplus_sz) v(b1_xplus_tail)
.save @c.xload_f.cpar_reverse_full_pn_load[i] @c.xload_f.creverse_full_pn_load[i] @c.xload_r.cpar_reverse_full_pn_load[i] @c.xload_r.creverse_full_pn_load[i] @r.xs_edge.rreverse_full_sgw12f_rm[i] @r.xs_edge.rreverse_full_sgw12r_rm[i] i(v.xbias_relation.vreverse_src) i(v.xg_xy_xminus.vreverse_src) i(v.xg_xy_xplus.vreverse_src) v(relation_irefp)
.save v(relation_rest) v(relation_vsrc) v(xs_edge.reverse_full_sgw12f_rec) v(xs_edge.reverse_full_sgw12r_rec) v(xy_xminus_vsrc) v(xy_xplus_vsrc) @rxplus_common[i] @rxminus_common[i] @rcommon_load[i]
.tran 5e-06 @stop@ 0 0.000125
.control
pre_osdi ./ekv26_linux.osdi
set num_threads=1
set filetype=binary
echo TG3_READY_OP_ATTEMPTED
op
let ready_000 = v(xg_xy_xplus.reverse_front_p_col_q) < 0.5*v(xy_xplus_rail)
let ready_001 = v(xg_xy_xplus.reverse_front_n_col_q) < 0.5*v(xy_xplus_rail)
let ready_002 = (v(xy_xplus_por)<0.5*v(xy_xplus_rail)) * (v(xg_xy_xplus.reverse_por_ok)>0.5*v(xy_xplus_rail))
let ready_003 = abs(v(xy_xplus_port)-v(xy_xplus_zero)) < 0.001
let ready_004 = abs(v(xg_xy_xplus.reverse_front_x_m)-v(xy_xplus_port)) < 0.001
let ready_005 = v(xg_xy_xminus.reverse_front_p_col_q) < 0.5*v(xy_xminus_rail)
let ready_006 = v(xg_xy_xminus.reverse_front_n_col_q) < 0.5*v(xy_xminus_rail)
let ready_007 = (v(xy_xminus_por)<0.5*v(xy_xminus_rail)) * (v(xg_xy_xminus.reverse_por_ok)>0.5*v(xy_xminus_rail))
let ready_008 = abs(v(xy_xminus_port)-v(xy_xminus_zero)) < 0.001
let ready_009 = abs(v(xg_xy_xminus.reverse_front_x_m)-v(xy_xminus_port)) < 0.001
let ready_010 = (v(relation_rail)>2.8999999999999999) * (v(relation_iref)>0) * (v(relation_iref)<v(relation_rail))
let ready_011 = (v(relation_por)<0.5*v(relation_rail)) * (v(xbias_relation.reverse_por_ok)>0.5*v(relation_rail))
let ready_012 = abs(v(common_load)-v(relation_mid)) < 0.01
let ready_013 = (v(sigma_f_q) < 0.5*v(relation_rail)) * (abs(v(sigma_f_load)-v(relation_mid)) < 0.01)
let ready_014 = (v(sigma_r_q) < 0.5*v(relation_rail)) * (abs(v(sigma_r_load)-v(relation_mid)) < 0.01)
let warm_ready = ready_000 * ready_001 * ready_002 * ready_003 * ready_004 * ready_005 * ready_006 * ready_007 * ready_008 * ready_009 * ready_010 * ready_011 * ready_012 * ready_013 * ready_014
write READY_OP.raw v(common_load) v(relation_iref) v(relation_mid) v(relation_por) v(relation_rail) v(sigma_f_load) v(sigma_f_q) v(sigma_r_load) v(sigma_r_q) v(xbias_relation.reverse_por_ok) v(xg_xy_xminus.reverse_front_n_col_q) v(xg_xy_xminus.reverse_front_p_col_q) v(xg_xy_xminus.reverse_front_x_m) v(xg_xy_xminus.reverse_por_ok) v(xg_xy_xplus.reverse_front_n_col_q) v(xg_xy_xplus.reverse_front_p_col_q) v(xg_xy_xplus.reverse_front_x_m) v(xg_xy_xplus.reverse_por_ok) v(xy_xminus_por) v(xy_xminus_port) v(xy_xminus_rail) v(xy_xminus_zero) v(xy_xplus_por) v(xy_xplus_port) v(xy_xplus_rail) v(xy_xplus_zero) ready_000 ready_001 ready_002 ready_003 ready_004 ready_005 ready_006 ready_007 ready_008 ready_009 ready_010 ready_011 ready_012 ready_013 ready_014 warm_ready
echo TG3_READY_GATE $&warm_ready
if warm_ready
echo TG3_READY_TRANSIENT_STARTED
run accepted.raw
rusage all
end
quit
.endc
.end
