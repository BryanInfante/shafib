#Velocidades críticas
import numpy as np
#def llamar():
#	El=[160,260,260,160]
#	nelem=4
#	E=np.ones(nelem)*199947.98
#	defo=[1,1,1,1,0,1,1,1,1,1,1,1,1,0,1]
#	Vpeso=[-180,0,-180,-160,0]
#	for i in range(nelem+1):
#		Vpeso=np.insert(Vpeso,i*3,0)
#		Vpeso=np.insert(Vpeso,i*3+2,0)
#	print("Vpeso=",Vpeso)
#	diam=[45,50,45,40]
#	d=np.array(diam)
#	Rayleigh(E,nelem,El,d,defo,Vpeso) 
#	print('----------------------------- Dunkerley------------------------------------')
#	Dunkerley(E,nelem,El,d,defo,Vpeso) 


def Rayleigh(E,nelem,El,d,defo,Vpeso_Ray):
#	E=np.ones(nelem)*199947.98
	A=np.ones(nelem)*np.pi*d**2/4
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

	'Matriz simplificada'
	a=0
	Ms=np.array(Mg)
	for i in range(len(defo)):
		if defo[i]==0:
			Ms=np.delete(Ms,i-a,axis=0)
			Ms=np.delete(Ms,i-a,axis=1)
			Vpeso_Ray=np.delete(Vpeso_Ray,i-a)
			a=a+1

			
	if np.linalg.det(Ms)!=0:
		'Deformaciones y pesos'
		defo_Ray=np.zeros([len(defo)])
		y_Ray=np.dot(np.linalg.inv(Ms),Vpeso_Ray)
		j=0
		for i in range(len(defo)):
			if defo[i]==1:
				defo_Ray[i]=y_Ray[j]
				j=j+1

		y_Ray=np.transpose(defo_Ray)
		print('y_Ray=',y_Ray)
		Vpeso_Ray=np.dot(Mg,y_Ray)
		print('pesos=',Vpeso_Ray)
	
		'Velocidad crítica de Rayleigh-Ritz'
		s1=0 
		s2=0
		j=0
		for i in range(len(Vpeso_Ray)):
				s1=s1+abs(Vpeso_Ray[i])*abs(y_Ray[i])
				s2=s2+abs(Vpeso_Ray[i])*y_Ray[i]**2
		nc1=30*(9810*s1/s2)**0.5/np.pi 
	print('Rayleigh=',nc1)
	return(y_Ray,nc1,Vpeso_Ray)


def Dunkerley(E,nelem,El,d,defo,Vpeso_Dun):
#	E=np.ones(nelem)*199947.98
	A=np.ones(nelem)*np.pi*d**2/4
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

	'Matriz simplificada'
	a=0
	Ms=np.array(Mg)
	for i in range(len(defo)):
		if defo[i]==0:
			Ms=np.delete(Ms,i-a,axis=0)
			Ms=np.delete(Ms,i-a,axis=1)
			Vpeso_Dun=np.delete(Vpeso_Dun,i-a)
			a=a+1

	if np.linalg.det(Ms)!=0:
		'Velocidad crítica de Dunkerley'
		mat_dun=[]
		for i in range(len(Vpeso_Dun)):
			fila=[]
			if Vpeso_Dun[i]!=0:
				Vpeso_Dun2=np.zeros([len(Vpeso_Dun)])
				Vpeso_Dun2[i]=Vpeso_Dun2[i]+Vpeso_Dun[i]
				uprel=np.dot(np.linalg.inv(Ms),Vpeso_Dun2)
				for i in range(len(uprel)):
					if Vpeso_Dun[i]!=0:
						fila.append(uprel[i])
				mat_dun.append(fila)
		d_dun=np.diag(mat_dun)
		ndun=[]
		for i in range(len(d_dun)):
			ni=30*(9810/abs(d_dun[i]))**0.5/np.pi
			ndun.append(ni)

		s3=0
		for i in range(len(ndun)):
			s3=s3+1/ndun[i]**2
		nc2=(1/s3)**0.5
		print('Dunkerley=',nc2)
		return(mat_dun,nc2)


#llamar()