import numpy as np

def fun_mat(selection):
	t_mat=[['AISI 1020 HR',210,380,199947.98],["AISI 1020 CD",390,470,199947.98],["AISI 1030 HR",260,470,199947.98],
	["AISI 1030 CD",440,520,199947.98],["AISI 1035 HR",270,500,199947.98],["AISI 1035 CD",460,550,199947.98],
	["AISI 1040 HR",290,520,199947.98],["AISI 1040 CD",490,590,199947.98],["AISI 1045 HR",310,570,199947.98],
	["AISI 1045 CD",530,630,199947.98],["AISI 1050 HR",340,620,199947.98],["AISI 1050 CD",580,690,199947.98]]
	t_mat=np.array(t_mat)
	pos=np.where(t_mat[:,0] == selection)
	Sy=float(t_mat[pos,1])
	Sut=float(t_mat[pos,2])
	E=float(t_mat[pos,3])
	return(Sy,Sut,E)

	
	