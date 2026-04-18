import numpy as np
def singularidad(L,E,nelem,defo,Fz,Fy,d):
	#global L,E,nelem,Fz,Fy,defo,ME,Sy,Sut,El,Mr,Mry,saf_fac
	a=0
	Reacz=Fz
	Reacy=Fy
	El=np.zeros([len(L)-1])
	for i in range(len(El)):
		El[i]=L[i+1]-L[i]
	nelem=len(El)
	for i in range(len(defo)):
		if defo[i]==0:
			Reacz=np.delete(Reacz,i-a)
			Reacy=np.delete(Reacy,i-a)
			a=a+1
	
	'Método de elemento finito'
	'diámetro para reacciones'
	din=10
	inc_d=0
	dets=0
	while dets==0:
		d=np.ones(nelem)*(din+inc_d)
		print('diámetro inicial',din+inc_d)
		A=np.ones(nelem)*np.pi*(d**2/4)
		I=np.pi*d**4/64
		'Resolución'
		Mg=np.zeros((nelem*3+3,nelem*3+3))
		cont=0
		'Matrices elementales'
		for i in range(nelem):
			K=E[i]*I[i]/El[i]**3
			MR=np.array([[A[i]*El[i]**2/I[i],0,0,-A[i]*El[i]**2/I[i],0,0],
				[0,12,6*El[i],0,-12,6*El[i]],
				[0,6*El[i],4*El[i]**2,0,-6*El[i],2*El[i]**2],
				[-A[i]*El[i]**2/I[i],0,0,A[i]*El[i]**2/I[i],0,0],
				[0,-12,-6*El[i],0,12,-6*El[i]],
				[0,6*El[i],2*El[i]**2,0,-6*El[i],4*El[i]**2]])
			M=K*MR
			for a in range(len(M)):
				for b in range(len(M)):
					Mg[cont+a,cont+b]=Mg[cont+a,cont+b]+M[a,b]
			cont=cont+3
		print("Matriz global")
		print(Mg)

		'Matriz simplificada'
		a=0
		Ms=np.array(Mg)
		for i in range(len(defo)):
			if defo[i]==0:
				Ms=np.delete(Ms,i-a,axis=0)
				Ms=np.delete(Ms,i-a,axis=1)
				a=a+1
		print("Matriz simplificada")
		print(Ms)
		dets=np.linalg.det(Ms)
		inc_d=inc_d+1

	'Deformaciones/Reacciones xz'
	defoz=np.zeros([len(defo)])
	Rz=np.transpose(Reacz)
	u=np.dot(np.linalg.inv(Ms),Rz)
	print('uz')
	print(u)
	'Deformaciones/Reacciones xy'
	defoy=np.zeros([len(defo)])
	Ry=np.transpose(Reacy)
	uy=np.dot(np.linalg.inv(Ms),Ry)
	print('uy')
	print(uy)
	j=0
	for i in range(len(defo)):
		if defo[i]==1:
			defoz[i]=u[j]
			defoy[i]=uy[j]
			j=j+1
	'plano xz'
	cdefoz=np.transpose(defoz)
	Mr=np.dot(Mg,cdefoz)
	'plano yz'
	cdefoy=np.transpose(defoy)
	Mry=np.dot(Mg,cdefoy)

	print("deformaciones en z")
	print(cdefoz)
	print("Reacciones en xz")
	print(Mr)
	print("deformaciones en y")
	print(cdefoy)
	print("Reacciones en xy")
	print(Mry)
	print('defo de run=',defo)

	return(Mr,Mry)