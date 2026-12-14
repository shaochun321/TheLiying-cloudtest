* B1 continuous current exchange, offline design draft.
N_B1_ref b1_nb b1_nb 0 0 nch W=8u L=8u
N_B1_replica b1_pb b1_nb 0 0 nch W=8u L=8u
NP_B1_ref b1_pb b1_pb relation_rail relation_vsrc pch W=8u L=8u
NP_B1_plus space_plus b1_pb relation_rail relation_vsrc pch W=8u L=8u
NP_B1_minus space_minus b1_pb relation_rail relation_vsrc pch W=8u L=8u
N_B1_xplus_signal space_minus xy_xplus_port b1_xplus_sp 0 nch W=10u L=2u
N_B1_xplus_zero space_plus xy_xplus_zero b1_xplus_sz 0 nch W=10u L=2u
N_B1_xplus_tail b1_xplus_tail b1_nb 0 0 nch W=8u L=8u
N_B1_xminus_signal space_plus xy_xminus_port b1_xminus_sp 0 nch W=10u L=2u
N_B1_xminus_zero space_minus xy_xminus_zero b1_xminus_sz 0 nch W=10u L=2u
N_B1_xminus_tail b1_xminus_tail b1_nb 0 0 nch W=8u L=8u
R_B1_ref relation_rail b1_nb 200000
R_B1_xplus_signal b1_xplus_sp b1_xplus_tail 82000
R_B1_xplus_zero b1_xplus_sz b1_xplus_tail 82000
R_B1_xminus_signal b1_xminus_sp b1_xminus_tail 82000
R_B1_xminus_zero b1_xminus_sz b1_xminus_tail 82000
C_b1_nb b1_nb 0 5e-14
C_b1_pb b1_pb 0 5e-14
C_b1_xminus_sp b1_xminus_sp 0 5e-14
C_b1_xminus_sz b1_xminus_sz 0 5e-14
C_b1_xminus_tail b1_xminus_tail 0 5e-14
C_b1_xplus_sp b1_xplus_sp 0 5e-14
C_b1_xplus_sz b1_xplus_sz 0 5e-14
C_b1_xplus_tail b1_xplus_tail 0 5e-14
C_B1_xplus_port xy_xplus_port 0 5e-14
C_B1_xplus_zero xy_xplus_zero 0 5e-14
C_B1_xminus_port xy_xminus_port 0 5e-14
C_B1_xminus_zero xy_xminus_zero 0 5e-14
