.subckt cm_adapter in_p in_m out_p out_m rail vsrc mid iref_n irefp_n
Nm_tn ntail iref_n 0 0 nch W=4e-06 L=4e-06
Nm_in1 pd1 in_p ntail 0 nch W=6e-06 L=2e-06
Nm_in2 pd2 in_m ntail 0 nch W=6e-06 L=2e-06
Nm_pd1 pd1 pd1 rail vsrc pch W=4e-06 L=4e-06
Nm_po1 out_p pd1 rail vsrc pch W=4e-06 L=4e-06
Nm_pd2 pd2 pd2 rail vsrc pch W=4e-06 L=4e-06
Nm_po2 out_m pd2 rail vsrc pch W=4e-06 L=4e-06
Nm_tp ptail irefp_n rail vsrc pch W=4e-06 L=4e-06
Nm_ip1 nd1 in_p ptail vsrc pch W=10e-06 L=2e-06
Nm_ip2 nd2 in_m ptail vsrc pch W=10e-06 L=2e-06
Nm_nd1 nd1 nd1 0 0 nch W=4e-06 L=4e-06
Nm_no1 out_p nd1 0 0 nch W=4e-06 L=4e-06
Nm_nd2 nd2 nd2 0 0 nch W=4e-06 L=4e-06
Nm_no2 out_m nd2 0 0 nch W=4e-06 L=4e-06
R_cm_p out_p mid 220000
R_cm_m out_m mid 220000
.ends cm_adapter
