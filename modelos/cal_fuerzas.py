import numpy as np 

def f_recto(posicion,kw,d_prim,a_pres,ac,peso_v,cond,n):
	
	torr=kw*1000/n
	wt=torr/(d_prim/2000)
	wr=wt*np.tan(np.radians(a_pres))

	if cond=="Entregada":
		ang=90
		torque=-torr
	else: 
		ang=270
		torque=torr
	
	wry=-wr*np.sin(np.radians(ac))
	wty=wt*np.sin(np.radians(ac+ang))
	wrz=-wr*np.cos(np.radians(ac))
	wtz=wt*np.cos(np.radians(ac+ang))
	fy=-wr*np.sin(np.radians(ac))+wt*np.sin(np.radians(ac+ang))
	fz=-wr*np.cos(np.radians(ac))+wt*np.cos(np.radians(ac+ang))
	peso=peso_v*-1
	fty=fy+peso

	return(wry,wty,wrz,wtz,fy,fz,peso,fty,torque)


def f_helicoidal(posicion,kw,d_prim,a_pres,a_hel,ac,peso_v,cond,cond2,n):

	torr=kw*1000/n
	ap=np.radians(a_pres)
	ah=np.radians(a_hel)
	phit=np.arctan(np.tan(ap)/np.cos(ah))
	wt=torr/(d_prim/2000)
	wr=wt*np.tan(phit)

	if cond2=="+x":
		ang2=90
		direc=1
	else:
		ang2=270
		direc=-1
	wa=wt*np.tan(ah)*direc
	Ma=abs(wa)*(d_prim/2)

	if cond=="Entregada":
		ang=90
		torque=-torr
	else: 
		ang=270
		torque=torr

	wry=-wr*np.sin(np.radians(ac))
	wty=wt*np.sin(np.radians(ac+ang))
	wrz=-wr*np.cos(np.radians(ac))
	wtz=wt*np.cos(np.radians(ac+ang))

	fx=wa
	fz=-wr*np.cos(np.radians(ac))+wt*np.cos(np.radians(ac+ang))
	fy=-wr*np.sin(np.radians(ac))+wt*np.sin(np.radians(ac+ang))

	"""
	Importante! My se refiere al momento en el plano xy (Mxy) en realidad sería el momento en z
	Mz se refiere al momento en el plano xz (Mxz) en realidad sería el momento en y
	"""
	My=Ma*np.cos(np.radians(ac+ang2))
	Mz=-Ma*np.sin(np.radians(ac+ang2))
	peso=peso_v*-1
	fty=fy+peso

	return(wt,wr,wa,wry,wty,wrz,wtz,fx,fy,fz,peso,fty,My,Mz,torque)
	

def f_conico(posicion,kw,d_prim,a_pres,a_pas,ac,peso_v,cond,cond2,n):

	torr=kw*1000/n
	apres=np.radians(a_pres)
	apas=np.radians(a_pas)

	wt=torr/(d_prim/2000)
	wr=wt*np.tan(apres)*np.cos(apas)

	if cond2=="+x":
		ang2=90
		direc=1
	else:
		ang2=270
		direc=-1
	wa=wt*np.tan(apres)*np.sin(apas)*direc
	Ma=abs(wa)*(d_prim/2)

	if cond=="Entregada":
		ang=90
		torque=-torr
	else: 
		ang=270
		torque=torr

	wry=-wr*np.sin(np.radians(ac))
	wty=wt*np.sin(np.radians(ac+ang))
	wrz=-wr*np.cos(np.radians(ac))
	wtz=wt*np.cos(np.radians(ac+ang))

	fx=wa
	fz=-wr*np.cos(np.radians(ac))+wt*np.cos(np.radians(ac+ang))
	fy=-wr*np.sin(np.radians(ac))+wt*np.sin(np.radians(ac+ang))
	My=Ma*np.cos(np.radians(ac+ang))
	Mz=-Ma*np.sin(np.radians(ac+ang))
	peso=peso_v*-1
	fty=fy+peso

	return(wt,wr,wa,wry,wty,wrz,wtz,fx,fy,fz,peso,fty,My,Mz,torque)


def f_polea(posicion,kw,d_prim,an_y,an_b,rt,peso_v,cond,cond2,n):

	
	torr=kw*1000/n
	t2=torr/((rt-1)*(d_prim/2000))
	t1=t2*rt
	
	if cond=="Entregada":
		torque=-torr
		if cond2=="Caso A":
			ang1=an_y+an_b
			ang2=an_y-an_b
		else:
			ang1=an_y-an_b
			ang2=an_y+an_b
	else: 
		torque=torr
		if cond2=="Caso A":
			ang1=an_y-an_b
			ang2=an_y+an_b
		else:
			ang1=an_y+an_b
			ang2=an_y-an_b
	
	t1z=t1*np.cos(np.radians(ang1))
	t1y=t1*np.sin(np.radians(ang1))
	t2z=t2*np.cos(np.radians(ang2))
	t2y=t2*np.sin(np.radians(ang2))

	fx=0
	fz=t1z+t2z
	fy=t1y+t2y

	peso=peso_v*-1
	fty=fy+peso

	return(t1,t1y,t1z,t2,t2y,t2z,fx,fy,fz,peso,fty,torque)




def enapoyo1():
	global posicion,canvas,ax,az,denapoyo,torque,fty,peso,dfa_p,pos_rig1
	dfa_p=0.01
	torque=0
	fty=0
	peso=0
	pos_rig1=posicion
	ax[0].annotate(r"$\bullet$",(posicion,0),textcoords=("offset points"),xytext=(-4,-25),ha='center',size=60,color="#3D5A73")
	axray[0].annotate(r"$\bullet$",(posicion,0),textcoords=("offset points"),xytext=(-4,-25),ha='center',size=60,color="#3D5A73")
	ax[1].annotate(('R'+ string.ascii_lowercase[denapoyo]+'y'), (posicion,0), xycoords='data', xytext=(0,-45), textcoords='offset points',
	arrowprops=dict(arrowstyle="->",color='#455559',lw=2),horizontalalignment='center', verticalalignment='bottom')
	ax[2].annotate(('R'+ string.ascii_lowercase[denapoyo]+'z'), (posicion,0), xycoords='data', xytext=(0,-45), textcoords='offset points', 
	arrowprops=dict(arrowstyle="->",color='#455559',lw=2),horizontalalignment='center', verticalalignment='bottom')
	denapoyo=denapoyo+1
	canvas.draw()
	#canvasr.draw() 

def enapoyo2():
	global posicion,canvas,ax,az,denapoyo,torque,fty,peso,lt,dfa_p,pos_rig2
	dfa_p=0.01
	torque=0
	fty=0
	peso=0
	pos_rig2=posicion
	ax[0].plot(posicion,0, marker=6,markersize=20,mfc="#3D5A73",mec="#3D5A73")
	axray[0].plot(posicion,0, marker=6,markersize=20,mfc="#3D5A73",mec="#3D5A73")
	ax[1].annotate(('R'+ string.ascii_lowercase[denapoyo]+'y'), (posicion,0), xycoords='data', xytext=(0,-45),textcoords='offset points',
	arrowprops=dict(arrowstyle="->",color='#455559',lw=2),horizontalalignment='center', verticalalignment='bottom')
	#plt.annotate("Test", xy=(20,0.4), backgroundcolor="w", **shared_args)
	ax[1].annotate(('R'+ string.ascii_lowercase[denapoyo]+'x'), (posicion,0), xycoords='data', xytext=(lt/15,0), backgroundcolor="w", textcoords='offset points',
	arrowprops=dict(arrowstyle="<-",color='#455559',lw=2),horizontalalignment='right', verticalalignment='center')
	ax[2].annotate(('R'+ string.ascii_lowercase[denapoyo]+'z'), (posicion,0), xycoords='data', xytext=(0,-45), textcoords='offset points', 
	arrowprops=dict(arrowstyle="->",color='#455559',lw=2),horizontalalignment='center', verticalalignment='bottom')
	ax[2].annotate(('R'+ string.ascii_lowercase[denapoyo]+'x'), (posicion,0), xycoords='data', xytext=(lt/15,0), backgroundcolor="w", textcoords='offset points',
	arrowprops=dict(arrowstyle="<-",color='#455559',lw=2),horizontalalignment='right', verticalalignment='center')
	denapoyo=denapoyo+1
	canvas.draw()
	#canvasr.draw()