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
