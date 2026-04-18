#------------------------------------------------------ LIBRERÍAS --------------------------------------------------------
from tkinter import *
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import ttk
from tkinter import Tk, Frame, Canvas, Scrollbar, HORIZONTAL, VERTICAL, BOTH, X, Y, BOTTOM, RIGHT, LEFT, S, N, W, E
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import string
from PIL import ImageTk, Image
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure 
from matplotlib.collections import LineCollection
'Base de datos'
import sqlite3
import shutil
import os
'txt'
from io import open 
'Paquetes propios'
from modelos.Vel_crit import *
from modelos.Materiales import *
from modelos.Singularidad_1 import*
from modelos.cal_fuerzas import*
#---------------------------------------------------VENTANA PRINCIPAL---------------------------------------------------
'Raiz'
raiz=Tk()
raiz.title("SHAFIB")
raiz.resizable(False,False)
raiz.iconbitmap("LSHAFIB.ico")
raiz.geometry("950x650")
raiz.config(bg="black")	

#---------------------------------------------------PESTAÑAS-------------------------------------------------------------
notebook=ttk.Notebook(raiz)
notebook.pack(fill="both",expand="yes")
pes0=ttk.Frame(notebook)
pes1=ttk.Frame(notebook)
pes2=ttk.Frame(notebook)
pes3=ttk.Frame(notebook)
notebook.add(pes0,text=" Datos ")
notebook.add(pes1,text=" Resistencia ")
notebook.add(pes2,text=" Rigidez ")
notebook.add(pes3,text=" Resonancia ")
#-------------------------------------- VARIABLES ----------------------------------------------------------------------
nelem=""
potr=""
dr=""
apr=""
acr=""
n=""
lt=0
lon=""
pos=""
tor=StringVar()
longi=StringVar()
vang=StringVar()
opc_ka=StringVar()

Sy_cont=StringVar()
Sut_cont=StringVar()
E_cont=StringVar()

db_pots=StringVar()
db_poss=StringVar()
db_ds=StringVar()
db_apress=StringVar()
db_ahels=StringVar()
db_apass=StringVar()
db_acons=StringVar()
db_pesos=StringVar()
cond2=StringVar()
cond2.set('Seleccione')
cond=StringVar()
cond.set('Seleccione')
db_casos=StringVar()
db_casos.set('Seleccione')
db_xforce=StringVar()
db_yforce=StringVar()
db_zforce=StringVar()
db_xmoment=StringVar()
db_ymoment=StringVar()
db_zmoment=StringVar()
ty=0

def clear_str():
	db_pots.set('')
	db_poss.set('')
	db_ds.set('')
	db_apress.set('')
	db_ahels.set('')
	db_apass.set('')
	db_acons.set('')
	db_pesos.set('')
	cond2.set('Seleccione')
	cond.set('Seleccione')
	db_casos.set('Seleccione')


addr=0
addc=0
addh=0
addp=0
#-------------------------------------- IMÁGENES ------------------------------------------------------------------------
new=Image.open("new.png")
new=new.resize((20,20),Image.Resampling.LANCZOS)
new=ImageTk.PhotoImage(new)

bot_enrecto=Image.open("bot_enrecto.png")
eforces=bot_enrecto.resize((325,225),Image.Resampling.LANCZOS)
eforces=ImageTk.PhotoImage(eforces)

bot_apoyom=Image.open("bot_apoyom.png")
bot_apoyom=bot_apoyom.resize((130,140),Image.Resampling.LANCZOS)
bot_apoyom=ImageTk.PhotoImage(bot_apoyom)

bot_apoyof=Image.open("bot_apoyof.png")
bot_apoyof=bot_apoyof.resize((130,140),Image.Resampling.LANCZOS)
bot_apoyof=ImageTk.PhotoImage(bot_apoyof)

bot_enhelicoidal=Image.open("bot_enhelicoidal.png")
bot_enhelicoidal=bot_enhelicoidal.resize((325,525),Image.Resampling.LANCZOS)
bot_enhelicoidal=ImageTk.PhotoImage(bot_enhelicoidal)

bot_enconico=Image.open("bot_enconico.png")
bot_enconico=bot_enconico.resize((330,475),Image.Resampling.LANCZOS)
bot_enconico=ImageTk.PhotoImage(bot_enconico)

bot_polea=Image.open("bot_polea.png")
bot_polea=bot_polea.resize((330,475),Image.Resampling.LANCZOS)
bot_polea=ImageTk.PhotoImage(bot_polea)

bot_puntual=Image.open("bot_puntual.png")
bot_puntual=bot_puntual.resize((330,175),Image.Resampling.LANCZOS)
bot_puntual=ImageTk.PhotoImage(bot_puntual)


'Para barra de herramientas'
erecto=Image.open("erecto.png")
erecto=erecto.resize((20,20),Image.Resampling.LANCZOS)
erecto=ImageTk.PhotoImage(erecto)
ehelicoidal=Image.open("ehelicoidal.png")
ehelicoidal=ehelicoidal.resize((20,20),Image.Resampling.LANCZOS)
ehelicoidal=ImageTk.PhotoImage(ehelicoidal)
econico=Image.open("econico.png")
econico=econico.resize((20,20),Image.Resampling.LANCZOS)
econico=ImageTk.PhotoImage(econico)
polea=Image.open("polea.png")
polea=polea.resize((20,20),Image.Resampling.LANCZOS)
polea=ImageTk.PhotoImage(polea)
apoyof=Image.open("apoyof.png")
apoyof=apoyof.resize((20,20),Image.Resampling.LANCZOS)
apoyof=ImageTk.PhotoImage(apoyof)
apoyom=Image.open("apoyom.png")
apoyom=apoyom.resize((20,20),Image.Resampling.LANCZOS)
apoyom=ImageTk.PhotoImage(apoyom)
puntual=Image.open("puntual.png")
puntual=puntual.resize((20,20),Image.Resampling.LANCZOS)
puntual=ImageTk.PhotoImage(puntual)

#------------------------------------- FUNCIONES BÁSICAS---------------------------------------------------------------
'Ventanas emergentes'
def acercade():
	messagebox.showinfo("SHAFIB","SHAFIB Versión 1.0.0. \nDesarrollado por Bryan Infante")

def confirmar():
	conf=messagebox.askokcancel("Salir","¿Desea salir de la aplicación?")
	if conf==True:
		try:
			miConexion.close()
		except:
			'none'
		finally:
			raiz.destroy()

#----------------------------------------- Guardar/Abrir fichero--------------------------------------------------------

def guardarfichero():
	# Mostrar el cuadro de diálogo para seleccionar la ruta de destino
	ruta_archivo = filedialog.asksaveasfilename(defaultextension=".db", filetypes=[("Archivos de base de datos", "*.db")])
	if ruta_archivo:
		try:
			try:
				# Tabla para propiedades
				miConexion=sqlite3.connect("Elementos.db")
				miCursor=miConexion.cursor()
				miCursor.execute('''
        			CREATE TABLE PROPIEDADES(
        				ID INTEGER PRIMARY KEY AUTOINCREMENT,
        				LT NUMERIC,
        				VAN NUMERIC,
        				E NUMERIC,
        				SY NUMERIC,
        				SUT NUMERIC,
        				MAT VARCHAR(50),
        				ACAB VARCHAR(50),
        				SF NUMERIC,
        				CON VARCHAR(50))
        			''')
			except:
				miCursor.execute('DELETE FROM PROPIEDADES;',);
			finally:
				miConexion.commit()
			'Insertar vector'
			vec=[long1.get(),nan1.get(),ME1.get(),Sy1.get(),Sut1.get(),combo2.get(),combo.get(),saf_face.get(),combo3.get()]
			miCursor.execute("INSERT INTO PROPIEDADES VALUES(NULL,?,?,?,?,?,?,?,?,?)",vec)
			miConexion.commit()
			miConexion.close()
			# Ruta y nombre de la base de datos original
			nombreorigen="Elementos.db"
			base_datos_original = os.path.join(os.getcwd(), nombreorigen)
			# Ruta y nombre de la copia de la base de datos
			copia_basedatos = ruta_archivo
			#Crear copia de base de datos
			shutil.copyfile(base_datos_original, copia_basedatos)
			messagebox.showinfo("Éxito", "Los datos se han guardado correctamente.")
		except sqlite3.Error as error:
			messagebox.showerror("Error", f"No se pudo guardar los datos: {error}")
	else:
		messagebox.showwarning("Advertencia", "No se ha seleccionado una ruta de destino.")

def abrirfichero():
	global miCursor,miConexion
	# Mostrar el cuadro de diálogo para seleccionar el archivo a abrir
	ruta_archivo = filedialog.askopenfilename(filetypes=[("Archivos de base de datos", "*.db")])
	if ruta_archivo:
		try:
			# Ruta y nombre de la base de datos original
			nombreorigen="Elementos.db"
			base_datos_original = os.path.join(os.getcwd(), nombreorigen)
			# Ruta y nombre de la copia de la base de datos
			copia_basedatos = ruta_archivo
			#Crear copia de base de datos
			shutil.copyfile(copia_basedatos,base_datos_original)
			miConexion = sqlite3.connect(base_datos_original)
			miCursor = miConexion.cursor()
			iniciar_abrir()
			READ_BDSHAFIB()
			if combo.get():
				fun_ka(None)

		except sqlite3.Error as error:
			messagebox.showerror("Error", f"No se pudo abrir el archivo: {error}")
	else:
		messagebox.showwarning("Advertencia", "No se ha seleccionado ningún archivo.")

def iniciar_abrir():
	global ax, canvas, lt,n
	miCursor.execute("SELECT * FROM PROPIEDADES")
	fila = miCursor.fetchone()
	lt=fila[1]
	n=fila[2]
	E=fila[3]
	Sy=fila[4]
	Sut=fila[5]
	mat=fila[6]
	acab=fila[7]
	sf=fila[8]
	con=fila[9]


	'Figuras módulo datos'
	canvass = tk.Canvas(fgra)
	scrollbar = ttk.Scrollbar(fgra, orient="vertical", command=canvass.yview)
	scrollable_frame = ttk.Frame(canvass)

	scrollable_frame.bind(
    	"<Configure>",
    	lambda e: canvass.configure(
        	scrollregion=canvass.bbox("all")
    	)
	)

	canvass.create_window((0, 0), window=scrollable_frame, anchor="nw")
	canvass.configure(yscrollcommand=scrollbar.set,width="620",heigh="580")
	plt.style.use("seaborn-v0_8-white")
	fig,ax=plt.subplots(3,1,dpi=90,figsize=(7,8),facecolor="white")
	'Foramto del gráfico' 
	canv_dat()

	fig.tight_layout()
	canvas=FigureCanvasTkAgg(fig,master=scrollable_frame)
	canvas.draw()
	canvas.get_tk_widget().pack(side=tk.TOP,fill=tk.BOTH,expand=1)
	canvass.pack(side="left", fill="both", expand=True)
	scrollbar.pack(side="right", fill="y")

	#Ejecutar funciones
	showfdat()
	showrun()
	lien_ray()
	figres()
	fig_desp1()
	fig_desp2()

	'escribir datos iniciales'
	return (vang.set(n),longi.set(lt), E_cont.set(E),Sy_cont.set(Sy),Sut_cont.set(Sut),
		combo2.set(mat),combo.set(acab),saf_face.insert(tk.END, sf),combo3.set(con)
		)



#-----------------------Nuevo--------------------------------------------------------------------

def nuevo():
	global lon,nan,denapoyo
	denapoyo=0
	vnuevo=Toplevel()
	vnuevo.iconbitmap("LSHAFIB.ico")
	vnuevo.resizable(False,False)
	vnuevo.geometry("220x125")
	vnuevo.title("Nuevo árbol de transmisión")

	'longitud'
	Label(vnuevo,text="Longitud").grid(row=0,column=0)
	Label(vnuevo,text="[mm]").grid(row=0,column=3)
	lon=Entry(vnuevo)
	lon.grid(row=0,column=1,pady=10)
	lon.config(justify="center")
	'velocidad angular'
	Label(vnuevo,text="Vel. ang.").grid(row=1,column=0)
	Label(vnuevo,text="[rpm]").grid(row=1,column=3)
	nan=Entry(vnuevo)
	nan.grid(row=1,column=1,pady=10)
	nan.config(justify="center")
	b1=Button(vnuevo,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[datosini(),showfdat(),vnuevo.destroy(),showrun(),lien_ray(),figres(),fig_desp1(),fig_desp2()])
	b1.config(width="8")
	b1.place(x=35,y=90)
	b2=Button(vnuevo,text="Cancelar",bg='#2F3D40',fg="white",command=vnuevo.destroy)
	b2.config(width="8")
	b2.place(x=120,y=90)



#--------------------------------------- INTERFACES BARRA DE HERRAMIENTAS------------------------------------------------------------------
def enrecto():
	global tor,potr,apr,dr,pos,ac,peso_e,table_e,b_ed,b_el,b1,b2,b3
	vrecto=Toplevel()
	vrecto.iconbitmap("LSHAFIB.ico")
	vrecto.resizable(False,False)
	vrecto.geometry("800x575")
	vrecto.title("Engrane recto")
	'Frame datos'
	f_er=Frame(vrecto)
	f_er.pack()
	f_er.config(width=450,heigh=250)
	f_er.place(x=0,y=0)
	f_er.grid_propagate(False)
	tite1=Label(f_er,text="Ingrese estos datos",fg="white")
	tite1.config(width="64",heigh="0",bg="#3D5A73")
	tite1.grid(row=0,columnspan=5)

	'lectura potencia'
	Label(f_er,text="Potencia").grid(row=2,column=0)
	Label(f_er,text="[kW]").grid(row=2,column=3)
	potr=Entry(f_er,textvariable=db_pots)
	potr.grid(row=2,column=1,pady=10)
	potr.config(justify="center")
	alter=["Recibida","Entregada"]
	Lpot=Label(f_er,text="Condición potencia",bg="#28403D",fg="white")
	Lpot.config(width="18")
	Lpot.place(x=311,y=44)
	opcion=OptionMenu(f_er,cond,*alter)
	opcion.config(width="15")
	opcion.grid(row=2,column=4)

	'Lectura posición'
	Label(f_er,text="Posición").grid(row=1,column=0)
	Label(f_er,text="[mm]").grid(row=1,column=3)
	pos=Entry(f_er,textvariable=db_poss)
	pos.grid(row=1,column=1,pady=10)
	pos.config(justify="center")

	'Lectura diámetro'
	Label(f_er,text="Diámetro").grid(row=3,column=0)
	Label(f_er,text="[mm]").grid(row=3,column=3)
	dr=Entry(f_er,textvariable=db_ds)
	dr.grid(row=3,column=1,pady=10)
	dr.config(justify="center")

	'Lectura ángulo de presión'
	Label(f_er,text="Áng. Pres.").grid(row=4,column=0)
	Label(f_er,text="[deg]").grid(row=4,column=3)
	apr=Entry(f_er,textvariable=db_apress)
	apr.grid(row=4,column=1,pady=10)
	apr.config(justify="center")

	'Lectura ángulo de contacto'
	Label(f_er,text="Áng. Cont.").grid(row=5,column=0)
	Label(f_er,text="[deg]").grid(row=5,column=3)
	ac=Entry(f_er,textvariable=db_acons)
	ac.grid(row=5,column=1,pady=10)
	ac.config(justify="center")

	'Lectura de peso'
	Label(f_er,text="Peso.").grid(row=6,column=0)
	Label(f_er,text="[N]").grid(row=6,column=3)
	peso_e=Entry(f_er,textvariable=db_pesos)
	peso_e.grid(row=6,column=1,pady=10)
	peso_e.config(justify="center")


	'gráfica'
	f_er1=Frame(vrecto)
	f_er1.pack()
	f_er1.config(width=350,heigh=575,bg="#455559")
	f_er1.place(x=450,y=0)
	f_er1.grid_propagate(False)
	tite2=Label(f_er1,text="Engrane recto",fg="white")
	tite2.config(width="50",heigh="0",bg="#2F3D40")
	tite2.grid(row=0,column=0)
	framer=Label(f_er1,image=eforces,bg="white")
	framer.grid(row=1,column=0,pady=10)

	'botones'
	f_er2=Frame(vrecto)
	f_er2.pack()
	f_er2.config(width=450,heigh=25)
	f_er2.place(x=0,y=275)
	b3=Button(f_er2,text="Calcular",bg='#2F3D40',fg="white",command=dat_engranerecto)
	b3.config(width="10",heigh="0")
	b3.grid(row=0,column=0,padx=35)
	b1=Button(f_er2,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[acept_egranerecto(),clear_str(),vrecto.destroy()])
	b1.config(width="10",heigh="0")
	b1.grid(row=0,column=1,padx=35)
	b2=Button(f_er2,text="Cancelar",bg='#2F3D40',fg="white",command=lambda:[clear_str(),vrecto.destroy()])
	b2.config(width="10",heigh="0")
	b2.grid(row=0,column=3,padx=35)
	'-----------------------------------------Botones para edición'
	b_ed=Button(f_er2,text="Confirmar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),acept_egranerecto(),clear_str(),vrecto.destroy()])
	b_ed.config(width="10",heigh="0")
	b_ed.grid(row=0,column=1,padx=15)
	b_ed.grid_remove()
	b_el=Button(f_er2,text="Eliminar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),clear_str(),vrecto.destroy()])
	b_el.config(width="10",heigh="0")
	b_el.grid(row=0,column=2,padx=15)
	b_el.grid_remove()
	
	'Resultados'
	f_er3=Frame(vrecto)
	f_er3.pack()
	f_er3.config(width=450,heigh=250)
	f_er3.place(x=0,y=325)
	tite3=Label(f_er3,text="Resumen Fuerzas calculadas",fg="white")
	tite3.config(width="63",heigh="0",bg="#3D5A73")
	tite3.grid(row=0,columnspan=4)
	table_e = tk.Text(f_er3,width="53",heigh="13",bg="white",wrap="none")
	textVsb = tk.Scrollbar(f_er3, orient="vertical", command=table_e.yview)
	textHsb = tk.Scrollbar(f_er3, orient="horizontal", command=table_e.xview)
	table_e.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
	table_e.grid(row=1, columnspan=3, sticky="nsew")
	textVsb.grid(row=1, column=3, sticky="ns")
	textHsb.grid(row=2, columnspan=3, sticky="ew")

	'------------------------------------------------Cerrar'
	def on_closing():
		clear_str()
		vrecto.destroy()
	    
	vrecto.protocol("WM_DELETE_WINDOW", on_closing)


def enhelicoidal():
	global n,tor,potr,apr,dr,pos,ah,ac,peso_e,table_e,b_ed,b_el,b1,b2,b3
	vrecto=Toplevel()
	vrecto.iconbitmap("LSHAFIB.ico")
	vrecto.resizable(False,False)
	vrecto.geometry("800x575")
	vrecto.title("Engrane helicoidal")
	'Frame datos'
	f_er=Frame(vrecto)
	f_er.pack()
	f_er.config(width=450,heigh=250)
	f_er.place(x=0,y=0)
	f_er.grid_propagate(False)
	tite1=Label(f_er,text="Ingrese estos datos",fg="white")
	tite1.config(width="64",heigh="0",bg="#3D5A73")
	tite1.place(x=0,y=0)

	'lectura potencia'
	Label(f_er,text="Potencia").place(x=10,y=75)
	Label(f_er,text="[kW]").place(x=210,y=75)
	potr=Entry(f_er,textvariable=db_pots)
	potr.place(x=75,y=75)
	potr.config(justify="center")
	alter=["Recibida","Entregada"]
	Lpot=Label(f_er,text="Condición potencia",bg="#28403D",fg="white")
	Lpot.config(width="18")
	Lpot.place(x=277,y=50)
	opcion=OptionMenu(f_er,cond,*alter)
	opcion.config(width="15")
	opcion.place(x=275,y=71)

	'Dirección carga axial'
	direcciones=["+x","-x"]
	Lwa=Label(f_er,text="Dirección carga axial",bg="#28403D",fg="white")
	Lwa.config(width="18")
	Lwa.place(x=277,y=125)
	opcion2=OptionMenu(f_er,cond2,*direcciones)
	opcion2.config(width="15")
	opcion2.place(x=275,y=146)

	'Lectura posición'
	Label(f_er,text="Posición").place(x=10,y=50)
	Label(f_er,text="[mm]").place(x=210,y=50)
	pos=Entry(f_er,textvariable=db_poss)
	pos.place(x=75,y=50)
	pos.config(justify="center")

	'Lectura diámetro'
	Label(f_er,text="Diámetro").place(x=10,y=100)
	Label(f_er,text="[mm]").place(x=210,y=100)
	dr=Entry(f_er,textvariable=db_ds)
	dr.place(x=75,y=100)
	dr.config(justify="center")

	'Lectura ángulo de presión'
	Label(f_er,text="Áng. Pres.").place(x=10,y=125)
	Label(f_er,text="[deg]").place(x=210,y=125)
	apr=Entry(f_er,textvariable=db_apress)
	apr.place(x=75,y=125)
	apr.config(justify="center")

	'Lectura ángulo de hélice'
	Label(vrecto,text="Áng. Hél.").place(x=10,y=150)
	Label(vrecto,text="[deg]").place(x=210,y=150)
	ah=Entry(vrecto,textvariable=db_ahels)
	ah.place(x=75,y=150)
	ah.config(justify="center")

	'Lectura ángulo de contacto'
	Label(f_er,text="Áng. Cont.").place(x=10,y=175)
	Label(f_er,text="[deg]").place(x=210,y=175)
	ac=Entry(f_er,textvariable=db_acons)
	ac.place(x=75,y=175)
	ac.config(justify="center")

	'Lectura de peso'
	Label(f_er,text="Peso.").place(x=10,y=200)
	Label(f_er,text="[N]").place(x=210,y=200)
	peso_e=Entry(f_er,textvariable=db_pesos)
	peso_e.place(x=75,y=200)
	peso_e.config(justify="center")

	'gráfica'
	f_er1=Frame(vrecto)
	f_er1.pack()
	f_er1.config(width=350,heigh=575,bg="#455559")
	f_er1.place(x=450,y=0)
	f_er1.grid_propagate(False)
	tite2=Label(f_er1,text="Engrane helicoidal",fg="white")
	tite2.config(width="50",heigh="0",bg="#2F3D40")
	tite2.grid(row=0,column=0)
	framer=Label(f_er1,image=bot_enhelicoidal,bg="white")
	framer.grid(row=1,column=0,pady=10)

	'botones'
	f_er2=Frame(vrecto)
	f_er2.pack()
	f_er2.config(width=450,heigh=25)
	f_er2.place(x=0,y=275)
	b3=Button(f_er2,text="Calcular",bg='#2F3D40',fg="white",command=dat_engranehelicoidal)
	b3.config(width="10",heigh="0")
	b3.grid(row=0,column=0,padx=35)
	b1=Button(f_er2,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[acept_helicoidal(),clear_str(),vrecto.destroy()])
	b1.config(width="10",heigh="0")
	b1.grid(row=0,column=1,padx=35)
	b2=Button(f_er2,text="Cancelar",bg='#2F3D40',fg="white",command=lambda:[clear_str(),vrecto.destroy()])
	b2.config(width="10",heigh="0")
	b2.grid(row=0,column=3,padx=35)
	'-----------------------------------------Botones para edición'
	b_ed=Button(f_er2,text="Confirmar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),acept_helicoidal(),clear_str(),vrecto.destroy()])
	b_ed.config(width="10",heigh="0")
	b_ed.grid(row=0,column=1,padx=15)
	b_ed.grid_remove()
	b_el=Button(f_er2,text="Eliminar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),clear_str(),vrecto.destroy()])
	b_el.config(width="10",heigh="0")
	b_el.grid(row=0,column=2,padx=15)
	b_el.grid_remove()
	
	'Resultados'
	f_er3=Frame(vrecto)
	f_er3.pack()
	f_er3.config(width=450,heigh=250)
	f_er3.place(x=0,y=325)
	tite3=Label(f_er3,text="Resumen Fuerzas calculadas",fg="white")
	tite3.config(width="63",heigh="0",bg="#3D5A73")
	tite3.grid(row=0,columnspan=4)
	table_e = tk.Text(f_er3,width="53",heigh="13",bg="white",wrap="none")
	textVsb = tk.Scrollbar(f_er3, orient="vertical", command=table_e.yview)
	textHsb = tk.Scrollbar(f_er3, orient="horizontal", command=table_e.xview)
	table_e.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
	table_e.grid(row=1, columnspan=3, sticky="nsew")
	textVsb.grid(row=1, column=3, sticky="ns")
	textHsb.grid(row=2, columnspan=3, sticky="ew")

	'------------------------------------------------Cerrar'
	def on_closing():
		clear_str()
		vrecto.destroy()
	    
	vrecto.protocol("WM_DELETE_WINDOW", on_closing)


def enconico():
	global n,tor,potr,apr,dr,pos,ap,ac,peso_e,table_e,b_ed,b_el,b1,b2,b3
	
	vrecto=Toplevel()
	vrecto.iconbitmap("LSHAFIB.ico")
	vrecto.resizable(False,False)
	vrecto.geometry("800x575")
	vrecto.title("Engrane cónico")
	'Frame datos'
	f_er=Frame(vrecto)
	f_er.pack()
	f_er.config(width=450,heigh=250)
	f_er.place(x=0,y=0)
	f_er.grid_propagate(False)
	tite1=Label(f_er,text="Ingrese estos datos",fg="white")
	tite1.config(width="64",heigh="0",bg="#3D5A73")
	tite1.place(x=0,y=0)

	'lectura potencia'
	Label(f_er,text="Potencia").place(x=10,y=75)
	Label(f_er,text="[kW]").place(x=210,y=75)
	potr=Entry(f_er,textvariable=db_pots)
	potr.place(x=75,y=75)
	potr.config(justify="center")
	alter=["Recibida","Entregada"]
	Lpot=Label(f_er,text="Condición potencia",bg="#28403D",fg="white")
	Lpot.config(width="18")
	Lpot.place(x=277,y=50)
	opcion=OptionMenu(f_er,cond,*alter)
	opcion.config(width="15")
	opcion.place(x=275,y=71)

	'Dirección carga axial'
	direcciones=["+x","-x"]
	Lwa=Label(f_er,text="Dirección carga axial",bg="#28403D",fg="white")
	Lwa.config(width="18")
	Lwa.place(x=277,y=125)
	opcion2=OptionMenu(f_er,cond2,*direcciones)
	opcion2.config(width="15")
	opcion2.place(x=275,y=146)

	'Lectura posición'
	Label(f_er,text="Posición").place(x=10,y=50)
	Label(f_er,text="[mm]").place(x=210,y=50)
	pos=Entry(f_er,textvariable=db_poss)
	pos.place(x=75,y=50)
	pos.config(justify="center")

	'Lectura diámetro'
	Label(f_er,text="Diámetro").place(x=10,y=100)
	Label(f_er,text="[mm]").place(x=210,y=100)
	dr=Entry(f_er,textvariable=db_ds)
	dr.place(x=75,y=100)
	dr.config(justify="center")

	'Lectura ángulo de presión'
	Label(f_er,text="Áng. Pres.").place(x=10,y=125)
	Label(f_er,text="[deg]").place(x=210,y=125)
	apr=Entry(f_er,textvariable=db_apress)
	apr.place(x=75,y=125)
	apr.config(justify="center")

	'Lectura ángulo de paso'
	Label(vrecto,text="Áng. Paso.").place(x=10,y=150)
	Label(vrecto,text="[deg]").place(x=210,y=150)
	ap=Entry(vrecto,textvariable=db_apass)
	ap.place(x=75,y=150)
	ap.config(justify="center")

	'Lectura ángulo de contacto'
	Label(f_er,text="Áng. Cont.").place(x=10,y=175)
	Label(f_er,text="[deg]").place(x=210,y=175)
	ac=Entry(f_er,textvariable=db_acons)
	ac.place(x=75,y=175)
	ac.config(justify="center")

	'Lectura de peso'
	Label(f_er,text="Peso.").place(x=10,y=200)
	Label(f_er,text="[N]").place(x=210,y=200)
	peso_e=Entry(f_er,textvariable=db_pesos)
	peso_e.place(x=75,y=200)
	peso_e.config(justify="center")

	'gráfica'
	f_er1=Frame(vrecto)
	f_er1.pack()
	f_er1.config(width=350,heigh=575,bg="#455559")
	f_er1.place(x=450,y=0)
	f_er1.grid_propagate(False)
	tite2=Label(f_er1,text="Engrane cónico",fg="white")
	tite2.config(width="50",heigh="0",bg="#2F3D40")
	tite2.grid(row=0,column=0)
	framer=Label(f_er1,image=bot_enconico,bg="white")
	framer.place(x=9,y=60)

	'botones'
	f_er2=Frame(vrecto)
	f_er2.pack()
	f_er2.config(width=450,heigh=25)
	f_er2.place(x=0,y=275)
	b3=Button(f_er2,text="Calcular",bg='#2F3D40',fg="white",command=dat_engraneconico)
	b3.config(width="10",heigh="0")
	b3.grid(row=0,column=0,padx=35)
	b1=Button(f_er2,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[acept_conico(),clear_str(),vrecto.destroy()])
	b1.config(width="10",heigh="0")
	b1.grid(row=0,column=1,padx=35)
	b2=Button(f_er2,text="Cancelar",bg='#2F3D40',fg="white",command=lambda:[clear_str(),vrecto.destroy()])
	b2.config(width="10",heigh="0")
	b2.grid(row=0,column=2,padx=35)
	'-----------------------------------------Botones para edición'
	b_ed=Button(f_er2,text="Confirmar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),acept_conico(),clear_str(),vrecto.destroy()])
	b_ed.config(width="10",heigh="0")
	b_ed.grid(row=0,column=1,padx=15)
	b_ed.grid_remove()
	b_el=Button(f_er2,text="Eliminar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),clear_str(),vrecto.destroy()])
	b_el.config(width="10",heigh="0")
	b_el.grid(row=0,column=2,padx=15)
	b_el.grid_remove()
	
	'Resultados'
	f_er3=Frame(vrecto)
	f_er3.pack()
	f_er3.config(width=450,heigh=250)
	f_er3.place(x=0,y=325)
	tite3=Label(f_er3,text="Resumen Fuerzas calculadas",fg="white")
	tite3.config(width="63",heigh="0",bg="#3D5A73")
	tite3.grid(row=0,columnspan=4)
	table_e = tk.Text(f_er3,width="53",heigh="13",bg="white",wrap="none")
	textVsb = tk.Scrollbar(f_er3, orient="vertical", command=table_e.yview)
	textHsb = tk.Scrollbar(f_er3, orient="horizontal", command=table_e.xview)
	table_e.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
	table_e.grid(row=1, columnspan=3, sticky="nsew")
	textVsb.grid(row=1, column=3, sticky="ns")
	textHsb.grid(row=2, columnspan=3, sticky="ew")

	'------------------------------------------------Cerrar'
	def on_closing():
		clear_str()
		vrecto.destroy()
	    
	vrecto.protocol("WM_DELETE_WINDOW", on_closing)


def poleai():
	global n,tor,potr,dr,rt,pos,an_y,an_b,peso_e,table_e,b_ed,b_el,b1,b2,b3

	vrecto=Toplevel()
	vrecto.iconbitmap("LSHAFIB.ico")
	vrecto.resizable(False,False)
	vrecto.geometry("800x575")
	vrecto.title("Polea")
	'Frame datos'
	f_er=Frame(vrecto)
	f_er.pack()
	f_er.config(width=450,heigh=250)
	f_er.place(x=0,y=0)
	f_er.grid_propagate(False)
	tite1=Label(f_er,text="Ingrese estos datos",fg="white")
	tite1.config(width="64",heigh="0",bg="#3D5A73")
	tite1.place(x=0,y=0)

	'lectura potencia'
	Label(f_er,text="Potencia").place(x=10,y=75)
	Label(f_er,text="[kW]").place(x=210,y=75)
	potr=Entry(f_er,textvariable=db_pots)
	potr.place(x=75,y=75)
	potr.config(justify="center")
	alter=["Recibida","Entregada"]
	Lpot=Label(f_er,text="Condición potencia",bg="#28403D",fg="white")
	Lpot.config(width="18")
	Lpot.place(x=277,y=50)
	opcion=OptionMenu(f_er,cond,*alter)
	opcion.config(width="15")
	opcion.place(x=275,y=71)

	'Caso de polea'
	direcciones=["Caso A","Caso B"]
	Lwa=Label(f_er,text="Caso de estudio",bg="#28403D",fg="white")
	Lwa.config(width="18")
	Lwa.place(x=277,y=125)
	opcion2=OptionMenu(f_er,db_casos,*direcciones)
	opcion2.config(width="15")
	opcion2.place(x=275,y=146)

	'Lectura posición'
	Label(f_er,text="Posición").place(x=10,y=50)
	Label(f_er,text="[mm]").place(x=210,y=50)
	pos=Entry(f_er,textvariable=db_poss)
	pos.place(x=75,y=50)
	pos.config(justify="center")

	'Lectura diámetro'
	Label(f_er,text="Diámetro").place(x=10,y=100)
	Label(f_er,text="[mm]").place(x=210,y=100)
	dr=Entry(f_er,textvariable=db_ds)
	dr.place(x=75,y=100)
	dr.config(justify="center")

	'Disposición angular'
	Label(f_er,text=u'\u03B3').place(x=10,y=125)
	Label(f_er,text="[deg]").place(x=210,y=125)
	an_y=Entry(f_er,textvariable=db_apress)
	an_y.place(x=75,y=125)
	an_y.config(justify="center")

	'Ángulo de banda'
	Label(vrecto,text=u'\u03B2').place(x=10,y=150)
	Label(vrecto,text="[deg]").place(x=210,y=150)
	an_b=Entry(vrecto,textvariable=db_ahels)
	an_b.place(x=75,y=150)
	an_b.config(justify="center")

	'Lectura ángulo de contacto'
	Label(f_er,text="T1/T2").place(x=10,y=175)
	Label(f_er,text="[deg]").place(x=210,y=175)
	rt=Entry(f_er,textvariable=db_acons)
	rt.place(x=75,y=175)
	rt.config(justify="center")

	'Lectura de peso'
	Label(f_er,text="Peso").place(x=10,y=200)
	Label(f_er,text="[N]").place(x=210,y=200)
	peso_e=Entry(f_er,textvariable=db_pesos)
	peso_e.place(x=75,y=200)
	peso_e.config(justify="center")

	'gráfica'
	f_er1=Frame(vrecto)
	f_er1.pack()
	f_er1.config(width=350,heigh=575,bg="#455559")
	f_er1.place(x=450,y=0)
	f_er1.grid_propagate(False)
	tite2=Label(f_er1,text="Polea",fg="white")
	tite2.config(width="50",heigh="0",bg="#2F3D40")
	tite2.grid(row=0,column=0)
	framer=Label(f_er1,image=bot_polea,bg="#455559")
	framer.place(x=9,y=60)

	'botones'
	f_er2=Frame(vrecto)
	f_er2.pack()
	f_er2.config(width=450,heigh=25)
	f_er2.place(x=0,y=275)
	b3=Button(f_er2,text="Calcular",bg='#2F3D40',fg="white",command=dat_polea)
	b3.config(width="10",heigh="0")
	b3.grid(row=0,column=0,padx=35)
	b1=Button(f_er2,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[acept_polea(),clear_str(),vrecto.destroy()])
	b1.config(width="10",heigh="0")
	b1.grid(row=0,column=1,padx=35)
	b2=Button(f_er2,text="Cancelar",bg='#2F3D40',fg="white",command=lambda:[clear_str(),vrecto.destroy()])
	b2.config(width="10",heigh="0")
	b2.grid(row=0,column=2,padx=35)
	'-----------------------------------------Botones para edición'
	b_ed=Button(f_er2,text="Confirmar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),acept_polea(),clear_str(),vrecto.destroy()])
	b_ed.config(width="10",heigh="0")
	b_ed.grid(row=0,column=1,padx=15)
	b_ed.grid_remove()
	b_el=Button(f_er2,text="Eliminar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),clear_str(),vrecto.destroy()])
	b_el.config(width="10",heigh="0")
	b_el.grid(row=0,column=2,padx=15)
	b_el.grid_remove()
	
	'Resultados'
	f_er3=Frame(vrecto)
	f_er3.pack()
	f_er3.config(width=450,heigh=250)
	f_er3.place(x=0,y=325)
	tite3=Label(f_er3,text="Resumen Fuerzas calculadas",fg="white")
	tite3.config(width="63",heigh="0",bg="#3D5A73")
	tite3.grid(row=0,columnspan=4)
	table_e = tk.Text(f_er3,width="53",heigh="13",bg="white",wrap="none")
	textVsb = tk.Scrollbar(f_er3, orient="vertical", command=table_e.yview)
	textHsb = tk.Scrollbar(f_er3, orient="horizontal", command=table_e.xview)
	table_e.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
	table_e.grid(row=1, columnspan=3, sticky="nsew")
	textVsb.grid(row=1, column=3, sticky="ns")
	textHsb.grid(row=2, columnspan=3, sticky="ew")

	'------------------------------------------------Cerrar'
	def on_closing():
		clear_str()
		vrecto.destroy()
	    
	vrecto.protocol("WM_DELETE_WINDOW", on_closing)

def apoyo1():
	'Apoyo móvil'
	global pos,b_edp,b_elp
	vap1=Toplevel()
	vap1.iconbitmap("LSHAFIB.ico")
	vap1.resizable(False,False)
	vap1.geometry("400x180")
	vap1.title("Rodamiento radial")
	'gráfica'
	framer=Label(vap1,image=bot_apoyom)
	framer.config(width="175",heigh="146")
	framer.place(x=225,y=25)

	'Lectura posición'
	tite=Label(vap1,text="Ingreso de datos",fg="white")
	tite.config(width="57",heigh="0",bg="#3D5A73")
	tite.place(x=0,y=0)
	Label(vap1,text="Posición").place(x=0,y=60)
	Label(vap1,text="[mm]").place(x=175,y=60)
	pos=Entry(vap1,textvariable=db_poss)
	pos.place(x=50,y=60)
	pos.config(justify="center")


	'Aceptar/Cancelar'
	b1=Button(vap1,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[enapoyo1(),clear_str(),vap1.destroy()])
	b1.config(width="10")
	b1.place(x=25,y=120)
	b2=Button(vap1,text="Cancelar",bg='#2F3D40',fg="white",command=lambda:[clear_str(),vap1.destroy()])
	b2.config(width="10")
	b2.place(x=120,y=120)
	'-----------------------------------------Botones para edición'
	b_edp=Button(vap1,text="Confirmar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),enapoyo1(),clear_str(),vap1.destroy()])
	b_edp.config(width="10")
	b_edp.place_forget()
	b_elp=Button(vap1,text="Eliminar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),clear_str(),vap1.destroy()])
	b_elp.config(width="10",heigh="0")
	b_elp.place_forget()

	'------------------------------------------------Cerrar'
	def on_closing():
		clear_str()
		vap1.destroy()
	    
	vap1.protocol("WM_DELETE_WINDOW", on_closing)

def apoyo2():
	'Apoyo fijo'
	global pos,b_edp,b_elp
	vap1=Toplevel()
	vap1.iconbitmap("LSHAFIB.ico")
	vap1.resizable(False,False)
	vap1.geometry("400x180")
	vap1.title("Rodamiento radial/axial")
	'gráfica'
	framer=Label(vap1,image=bot_apoyof)
	framer.config(width="175",heigh="146")
	framer.place(x=225,y=25)

	'Lectura posición'
	tite=Label(vap1,text="Ingreso de datos",fg="white")
	tite.config(width="57",heigh="0",bg="#3D5A73")
	tite.place(x=0,y=0)
	Label(vap1,text="Posición").place(x=0,y=60)
	Label(vap1,text="[mm]").place(x=175,y=60)
	pos=Entry(vap1,textvariable=db_poss)
	pos.place(x=50,y=60)
	pos.config(justify="center")


	'Aceptar/Cancelar'
	b1=Button(vap1,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[enapoyo2(),clear_str(),vap1.destroy()])
	b1.config(width="10")
	b1.place(x=25,y=120)
	b2=Button(vap1,text="Cancelar",bg='#2F3D40',fg="white",command=lambda:[clear_str(),vap1.destroy()])
	b2.config(width="10")
	b2.place(x=120,y=120)
	'-----------------------------------------Botones para edición'
	b_edp=Button(vap1,text="Confirmar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),enapoyo2(),clear_str(),vap1.destroy()])
	b_edp.config(width="10")
	b_edp.place_forget()
	b_elp=Button(vap1,text="Eliminar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),clear_str(),vap1.destroy()])
	b_elp.config(width="10",heigh="0")
	b_elp.place_forget()

	'------------------------------------------------Cerrar'
	def on_closing():
		clear_str()
		vap1.destroy()
	    
	vap1.protocol("WM_DELETE_WINDOW", on_closing)



def puntuali():
	global pos,ent_Fx,ent_Fy,ent_Fz,ent_Mx,ent_My,ent_Mz,ent_peso,b_ed,b_el,b1,b2,b3

	top_puntual=Toplevel()
	top_puntual.iconbitmap("LSHAFIB.ico")
	top_puntual.resizable(False,False)
	top_puntual.geometry("625x350")
	top_puntual.title("Carga puntual")
	'Frame datos'
	f_er=Frame(top_puntual)
	f_er.pack()
	f_er.config(width=275,heigh=250)
	f_er.place(x=0,y=0)
	f_er.grid_propagate(False)
	tite1=Label(f_er,text="Ingrese estos datos",fg="white")
	tite1.config(width="39",heigh="0",bg="#3D5A73")
	tite1.place(x=0,y=0)

	'Lectura posición'
	Label(f_er,text="Posición").place(x=10,y=50)
	Label(f_er,text="[mm]").place(x=210,y=50)
	pos=Entry(f_er,textvariable=db_poss)
	pos.place(x=75,y=50)
	pos.config(justify="center")

	'lectura Fx'
	Label(f_er,text="Fx").place(x=10,y=75)
	Label(f_er,text="[N]").place(x=210,y=75)
	ent_Fx=Entry(f_er,textvariable=db_xforce)
	ent_Fx.place(x=75,y=75)
	ent_Fx.config(justify="center")

	'Lectura Fy'
	Label(f_er,text="Fy").place(x=10,y=100)
	Label(f_er,text="[N]").place(x=210,y=100)
	ent_Fy=Entry(f_er,textvariable=db_yforce)
	ent_Fy.place(x=75,y=100)
	ent_Fy.config(justify="center")

	'Lectura Fz'
	Label(f_er,text="Fz").place(x=10,y=125)
	Label(f_er,text="[N]").place(x=210,y=125)
	ent_Fz=Entry(f_er,textvariable=db_zforce)
	ent_Fz.place(x=75,y=125)
	ent_Fz.config(justify="center")

	'Lectura Mx'
	Label(f_er,text="Mx").place(x=10,y=150)
	Label(f_er,text="[Nm]").place(x=210,y=150)
	ent_Mx=Entry(f_er,textvariable=db_xmoment)
	ent_Mx.place(x=75,y=150)
	ent_Mx.config(justify="center")

	'Lectura My'
	Label(f_er,text="My").place(x=10,y=175)
	Label(f_er,text="[Nm]").place(x=210,y=175)
	ent_My=Entry(f_er,textvariable=db_ymoment)
	ent_My.place(x=75,y=175)
	ent_My.config(justify="center")

	'Lectura Mz'
	Label(f_er,text="Mz").place(x=10,y=200)
	Label(f_er,text="[Nm]").place(x=210,y=200)
	ent_Mz=Entry(f_er,textvariable=db_zmoment)
	ent_Mz.place(x=75,y=200)
	ent_Mz.config(justify="center")

	'Lectura Peso'
	Label(f_er,text="Peso").place(x=10,y=225)
	Label(f_er,text="[N]").place(x=210,y=225)
	ent_peso=Entry(f_er,textvariable=db_pesos)
	ent_peso.place(x=75,y=225)
	ent_peso.config(justify="center")

	'gráfica'
	f_er1=Frame(top_puntual)
	f_er1.pack()
	f_er1.config(width=350,heigh=250,bg="#455559")
	f_er1.place(x=275,y=0)
	f_er1.grid_propagate(False)
	tite2=Label(f_er1,text="Dirección",fg="white")
	tite2.config(width="50",heigh="0",bg="#2F3D40")
	tite2.grid(row=0,column=0)
	framer=Label(f_er1,image=bot_puntual,bg="white")
	framer.place(x=9,y=40)

	'botones'
	f_er2=Frame(top_puntual)
	f_er2.pack()
	f_er2.config(width=625,heigh=30)
	f_er2.place(x=0,y=275)
	
	b1=Button(f_er2,text="Aceptar",bg='#2F3D40',fg="white",command=lambda:[acept_puntual(),clear_str(),top_puntual.destroy()])
	b1.config(width="10",heigh="0")
	b1.place(x=175,y=0)
	b2=Button(f_er2,text="Cancelar",bg='#2F3D40',fg="white",command=lambda:[clear_str(),top_puntual.destroy()])
	b2.config(width="10",heigh="0")
	b2.place(x=325,y=0)
	'-----------------------------------------Botones para edición'
	b_ed=Button(f_er2,text="Confirmar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),acept_puntual(),clear_str(),top_puntual.destroy()])
	b_ed.config(width="10",heigh="0")
	b_ed.grid(row=0,column=1,padx=15)
	b_ed.grid_remove()
	b_el=Button(f_er2,text="Eliminar",bg='#2F3D40',fg="white",command=lambda:[DEL_BD(),clear_str(),top_puntual.destroy()])
	b_el.config(width="10",heigh="0")
	b_el.grid(row=0,column=2,padx=15)
	b_el.grid_remove()
	

	'------------------------------------------------Cerrar'
	def on_closing():
		clear_str()
		top_puntual.destroy()
	    
	top_puntual.protocol("WM_DELETE_WINDOW", on_closing)




#-----------------------------------------------------------FUNCIONES DE CÁLCULO-------------------------------------------------------------------

#--------------------------------------------------Crear base de datos-------------------------------------------------------
def CREATE_BDSHAFIB():
	global miCursor,miConexion
	miConexion=sqlite3.connect("Elementos.db")
	miCursor=miConexion.cursor()
	try:
		miCursor.execute('''
			CREATE TABLE ELEMENTOS(
				ID INTEGER PRIMARY KEY AUTOINCREMENT,
				ELEMENTO VARCHAR(50),
				DX INTEGER,
				DY INTEGER,
				DZ INTEGER,
				AXY INTEGER,
				AXZ INTEGER,
				POS NUMERIC,
				POT NUMERIC,
				D NUMERIC,
				APRES NUMERIC,
				AHEL NUMERIC,
				APAS NUMERIC,
				ACONT NUMERIC,
				PESO NUMERIC,
				COND_POT VARCHAR(10),
				DIR_AX VARCHAR(10),
				CASO VARCHAR(10),
				FX NUMERIC,
				FY NUMERIC,
				FZ NUMERIC,
				MY NUMERIC,
				MZ NUMERIC,
				MTOR NUMERIC,
				DPE NUMERIC)

			''')
	except:
		miCursor.execute('DELETE FROM ELEMENTOS;',);
	finally:
		miConexion.commit()


#-----------------------------------Insertar elementos a base de datos----------------------------------------------------------------
def ADD_BDSHAFIB(v_elem):
	'Eliminar repetidos'
	miCursor.execute('DELETE FROM ELEMENTOS WHERE POS=(?)',(v_elem[6],))
	'Insertar vector'
	miCursor.execute("INSERT INTO ELEMENTOS VALUES(NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",v_elem)

	READ_BDSHAFIB()

	miConexion.commit()

def READ_BDSHAFIB():
	global L,defoy,defo,Fy,Fz,Mtor,Vpeso,Vdef_p,graf_elem,id_elem,L_apoy
	edit_elem=[]
	id_elem=[]
	graf_elem=[]
	L=[]
	defo=[]
	defoz=[]
	Fy=[]
	Fz=[]
	Vpeso=[]
	Mtor=[]
	Vdef_p=[]
	L_apoy=[]
	'Read'
	miCursor.execute("SELECT * FROM ELEMENTOS ORDER BY POS")
	elementos=miCursor.fetchall()
	for elemento in elementos:
		add_dy=[elemento[2],elemento[3],elemento[5]]
		add_dz=[elemento[2],elemento[4],elemento[6]]
		add_fy=[elemento[18],elemento[19],elemento[21]]
		add_fz=[elemento[18],elemento[20],elemento[22]]

		if elemento[1]!='Nodo':                                  #Actualizar comobox
			id_elem.append(elemento[0])
			edit_elem.append(elemento[1])
			combo_elementos(edit_elem)
		if elemento[1]=='R.Radial' or elemento[1]=='R.Rad/Ax':   #Distancia entre apoyos
			L_apoy.append(elemento[7])

		graf_elem.append(elemento[1])
		L.append(elemento[7])
		defo+=add_dy
		Fy+=add_fy
		Fz+=add_fz
		Vpeso.append(elemento[14])
		Mtor.append(elemento[23])
		Vdef_p.append(elemento[24])

	print("L=",L)
	print("defoy=",defo)
	print("Fy=",Fy)
	print("Fz=",Fz)
	print("Peso=",Vpeso)
	print("Torque=",Mtor)
	print("DEf_permisible=",Vdef_p)
	print("Distancia entre apoyos=",L_apoy)
	graf_dat()
	miConexion.commit()


def UPDATE_BDSHAFIB(event):
	global ID
	selection=combo4.get()
	pos_e=combo4.current()
	ID=id_elem[pos_e]

	miCursor.execute('SELECT * FROM ELEMENTOS WHERE ID=(?)',(ID,))
	db_sel=miCursor.fetchall()
	for sel in db_sel:
		db_pos=sel[7]
		db_pot=sel[8]
		db_d=sel[9]
		db_apres=sel[10]
		db_ahel=sel[11]
		db_apas=sel[12]
		db_acon=sel[13]
		db_peso=sel[14]
		db_cpot=sel[15]
		db_dax=sel[16]
		db_caso=sel[17]
		db_xfor=sel[18]
		db_yfor=sel[19]
		db_zfor=sel[20]
		db_xmom=sel[23]
		db_ymom=sel[22]
		db_zmom=sel[21]


	if selection=='E.Recto':
		enrecto()
		b_ed.grid()
		b_el.grid()
		b3.grid(row=0,column=0,padx=15)
		b1.grid(row=0,column=1,padx=15)
		b2.grid(row=0,column=3,padx=15)
	elif selection=='E.Conico':
		enconico()
		b_ed.grid()
		b_el.grid()
		b3.grid(row=0,column=0,padx=15)
		b1.grid(row=0,column=1,padx=15)
		b2.grid(row=0,column=3,padx=15)
	elif selection=='E.Helicoidal':
		enhelicoidal()
		b_ed.grid()
		b_el.grid()
		b3.grid(row=0,column=0,padx=15)
		b1.grid(row=0,column=1,padx=15)
		b2.grid(row=0,column=3,padx=15)
	elif selection=='Polea':
		poleai()
		b_ed.grid()
		b_el.grid()
		b3.grid(row=0,column=0,padx=15)
		b1.grid(row=0,column=1,padx=15)
		b2.grid(row=0,column=3,padx=15)
	elif selection=='C.Puntual':
		puntuali()
		b_ed.place(x=175,y=0)
		b_el.place(x=325,y=0)
	elif selection=='R.Radial':
		apoyo1()
		b_edp.place(x=25,y=120)
		b_elp.place(x=120,y=120)
	else:
		apoyo2()
		b_edp.place(x=25,y=120)
		b_elp.place(x=120,y=120)

	return(
		db_poss.set(db_pos),db_pots.set(db_pot),db_ds.set(db_d),db_apress.set(db_apres),db_ahels.set(db_ahel),db_apass.set(db_apas),
		db_acons.set(db_acon),db_pesos.set(abs(db_peso)),cond.set(db_cpot),cond2.set(db_dax),db_casos.set(db_caso),
		db_xforce.set(db_xfor), db_yforce.set(db_yfor-db_peso), db_zforce.set(db_zfor), db_xmoment.set(db_xmom),
		db_ymoment.set(db_ymom/1000),db_zmoment.set(db_zmom/1000)
		)
	miConexion.commit()

def DEL_BD():
	miCursor.execute('SELECT POS FROM ELEMENTOS WHERE ID=(?)',(ID,))
	pos_delete=miCursor.fetchall()
	for pos_del in pos_delete:
		if pos_del[0]==0:
			ADD_BDSHAFIB(ini)
		elif pos_del[0]==lt:
			ADD_BDSHAFIB(fin)
	
	'Eliminar elemento'
	miCursor.execute('DELETE FROM ELEMENTOS WHERE ID=(?)',(ID,))
	READ_BDSHAFIB()
	miConexion.commit()

#------------------------------------------------Gráficos Datos------------------------------------------------------------------
def graf_dat():
	denapoyo=0
	ax[0].clear()
	ax[1].clear()
	ax[2].clear()
	canv_dat()
	j=0
	for i in range(len(L)):

		'Graficar discretización'
		ax[0].plot(L[i],0,"o",ms=5,mfc="k",mec="k") 
		ax[1].plot(L[i],0,"o",ms=3,mfc="k",mec="k")
		ax[2].plot(L[i],0,"o",ms=3,mfc="k",mec="k")


		'Graficar fuerzas en x'
		if Fy[j]!=0:
			ax[1].annotate("", (L[i],0), xycoords='data', xytext=((lt/15)*(Fy[j]/abs(Fy[j])),0),textcoords='offset points',
			arrowprops=dict(arrowstyle="<-",color='#3D5A73',lw=2),horizontalalignment='center', verticalalignment='center')
			ax[1].annotate("{:.2f}".format(abs(Fy[j])), (L[i],0.08), xycoords='data', xytext=((lt/30)*(Fy[j]/abs(Fy[j])),0.08),color="#3D5A73",textcoords='offset points',
				horizontalalignment='center', verticalalignment='bottom')
			ax[2].annotate("", (L[i],0), xycoords='data', xytext=((lt/15)*(Fy[j]/abs(Fy[j])),0),textcoords='offset points',
			arrowprops=dict(arrowstyle="<-",color='#3D5A73',lw=2),horizontalalignment='center', verticalalignment='center')
			ax[2].annotate("{:.2f}".format(abs(Fy[j])), (L[i],0.08), xycoords='data', xytext=((lt/30)*(Fy[j]/abs(Fy[j])),0.08),color="#3D5A73",textcoords='offset points',
				horizontalalignment='center', verticalalignment='bottom')
		
		'Graficar fuerzas en y'
		if Fy[j+1]!=0:
			ax[1].annotate("{:.2f}".format(abs(Fy[j+1])), (L[i],0), xycoords='data', xytext=(0,45*-(Fy[j+1]/abs(Fy[j+1]))), textcoords='offset points',
    		arrowprops=dict(arrowstyle="->",color='#3D5A73',lw=2),horizontalalignment='center', verticalalignment='bottom')

		if abs(Fy[j+2])>0.001:
			if Fy[j+2]<0:
				ax[1].annotate(r"$\circlearrowright$",(L[i],0),textcoords=("offset points"),xytext=(-3,-15),ha='center',size=35,weight="ultralight")
				ax[1].annotate("{:.2f}".format(abs(Fy[j+2]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')
			else:
				ax[1].annotate(r"$\circlearrowleft$",(L[i],0),textcoords=("offset points"),xytext=(0,-15),ha='center',size=35,weight="ultralight")
				ax[1].annotate("{:.2f}".format(abs(Fy[j+2]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')
			

		'Graficar fuerzas en z'
		if Fz[j+1]!=0:
			ax[2].annotate("{:.2f}".format(abs(Fz[j+1])), (L[i],0), xycoords='data', xytext=(0,45*-(Fz[j+1]/abs(Fz[j+1]))), textcoords='offset points',
    		arrowprops=dict(arrowstyle="->",color='#3D5A73',lw=2),horizontalalignment='center', verticalalignment='bottom')

		if abs(Fz[j+2])>0.001:
			if Fz[j+2]<0:
				ax[2].annotate(r"$\circlearrowright$",(L[i],0),textcoords=("offset points"),xytext=(-3,-15),ha='center',size=35,weight="ultralight")
				ax[2].annotate("{:.2f}".format(abs(Fz[j+2]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')
			else:
				ax[2].annotate(r"$\circlearrowleft$",(L[i],0),textcoords=("offset points"),xytext=(0,-15),ha='center',size=35,weight="ultralight")
				ax[2].annotate("{:.2f}".format(abs(Fz[j+2]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')
		
		'Graficar Representación'
		if graf_elem[i]=='E.Recto' or graf_elem[i]=='E.Conico' or graf_elem[i]=='E.Helicoidal' or graf_elem[i]=='Polea' or graf_elem[i]=='C.Puntual':
			ax[0].annotate(graf_elem[i],(L[i],0),textcoords=("offset points"),xytext=(0,25),ha='center')

		elif graf_elem[i]=='R.Radial':
			ax[0].annotate(r"$\bullet$",(L[i],0),textcoords=("offset points"),xytext=(-4,-25),ha='center',size=60,color="#3D5A73")
			axray[0].annotate(r"$\bullet$",(L[i],0),textcoords=("offset points"),xytext=(-4,-25),ha='center',size=60,color="#3D5A73")
			ax[1].annotate(('R'+ string.ascii_lowercase[denapoyo]+'y'), (L[i],0), xycoords='data', xytext=(0,-45), textcoords='offset points',
			arrowprops=dict(arrowstyle="->",color='#182625',lw=2),horizontalalignment='center', verticalalignment='bottom')
			ax[2].annotate(('R'+ string.ascii_lowercase[denapoyo]+'z'), (L[i],0), xycoords='data', xytext=(0,-45), textcoords='offset points', 
			arrowprops=dict(arrowstyle="->",color='#182625',lw=2),horizontalalignment='center', verticalalignment='bottom')
			denapoyo=denapoyo+1


		elif graf_elem[i]=='R.Rad/Ax':
			ax[0].plot(L[i],0, marker=6,markersize=20,mfc="#3D5A73",mec="#3D5A73")
			axray[0].plot(L[i],0, marker=6,markersize=20,mfc="#3D5A73",mec="#3D5A73")
			ax[1].annotate(('R'+ string.ascii_lowercase[denapoyo]+'y'), (L[i],0), xycoords='data', xytext=(0,-45),textcoords='offset points',
			arrowprops=dict(arrowstyle="->",color='#182625',lw=2),horizontalalignment='center', verticalalignment='bottom')
			ax[1].annotate(('R'+ string.ascii_lowercase[denapoyo]+'x'), (L[i],0), xycoords='data', xytext=(lt/15,0), backgroundcolor="w", textcoords='offset points',
			arrowprops=dict(arrowstyle="<-",color='#182625',lw=2),horizontalalignment='right', verticalalignment='center')
			ax[2].annotate(('R'+ string.ascii_lowercase[denapoyo]+'z'), (L[i],0), xycoords='data', xytext=(0,-45), textcoords='offset points', 
			arrowprops=dict(arrowstyle="->",color='#182625',lw=2),horizontalalignment='center', verticalalignment='bottom')
			ax[2].annotate(('R'+ string.ascii_lowercase[denapoyo]+'x'), (L[i],0), xycoords='data', xytext=(lt/15,0), backgroundcolor="w", textcoords='offset points',
			arrowprops=dict(arrowstyle="<-",color='#182625',lw=2),horizontalalignment='right', verticalalignment='center')
			denapoyo=denapoyo+1

		j=j+3

	canvas.draw()





#--------------------Engrane Recto---------------------------------------------------------------------------

def dat_engranerecto():
	global posicion,potr,fuerza,apr,dr,fx,fy,fty,fz,ac,cond,My,Mz,canvas,pos,torque,peso_e,table_e,peso,dfa_p
	'Obtención de datps'
	posicion=float(pos.get())
	kw=float(potr.get())
	d_prim=float(dr.get())
	a_pres=float(apr.get())
	acon=float(ac.get())
	peso_v=peso_e.get()
	if len(peso_v)==0:
		messagebox.showinfo(message="No se analizará el peso \n de este elemento", title="Atención")
		peso_v=float(0)
	else:
		peso_v=float(peso_v)
	cond_pot=format(cond.get())

	'llamar módulo de cálculo'
	wry,wty,wrz,wtz,fy,fz,peso,fty,torque=f_recto(posicion,kw,d_prim,a_pres,acon,peso_v,cond_pot,n)
	
	'Tabla de resultados'
	tabla_f=['Tangencial','Radial','Peso','Total']
	tabla_compy=[wty,wry,peso,fty]
	tabla_compz=[wtz,wrz,0,fz]

	table_e.delete('1.0', END)
	df_e = pd.DataFrame({"Fuerza": tabla_f,"Componente y": np.round(tabla_compy,decimals=2),
		"Componente z": np.round(tabla_compz,decimals=2)})
	table_e.insert(tk.INSERT, "Fuerzas [N]     Momentos [Nm] \n")
	table_e.insert(tk.INSERT, "\n")
	table_e.insert(tk.INSERT, df_e.to_string())

	v_elem=['E.Recto',1,1,1,1,1,posicion,kw,d_prim,a_pres,0,0,acon,peso_v,cond_pot,'None','None',0,fty,fz,0,0,torque,0.001]
	return(v_elem)

def acept_egranerecto():
	v_elem=dat_engranerecto()
	ADD_BDSHAFIB(v_elem)


#--------------------------------Engrane helicoidal-------------------------------------------------------------------------------
def dat_engranehelicoidal():
	global potr,fuerza,apr,dr,ah,ac,cond,fx,fz,fy,fty,Mz,My,canvas,pos,torque,peso_e,table_e,peso,cond2
	'Obtención de datos'
	posicion=float(pos.get())
	kw=float(potr.get())
	d_prim=float(dr.get())
	a_pres=float(apr.get())
	a_hel=float(ah.get())
	acon=float(ac.get())
	peso_v=peso_e.get()
	if len(peso_v)==0:
		messagebox.showinfo(message="No se analizará el peso \n de este elemento", title="Atención")
		peso_v=float(0)
	else:
		peso_v=float(peso_v)
	cond_pot=format(cond.get())
	cond_ax=format(cond2.get())

	'Llamar módulo de cálculo'
	wt,wr,wa,wry,wty,wrz,wtz,fx,fy,fz,peso,fty,My,Mz,torque=f_helicoidal(posicion,kw,d_prim,a_pres,a_hel,acon,peso_v,cond_pot,cond_ax,n)

	'Tabla de resultados'
	tabla_f=['Tangencial','Radial','Axial','Peso','Total']
	tabla_ft=[wt,wr,wa,peso,np.nan]
	tabla_compx=[0,0,wa,0,fx]
	tabla_compy=[wty,wry,0,peso,fty]
	tabla_compz=[wtz,wrz,0,0,fz]
	tabla_momexy=[0,0,My/1000,0,My/1000]
	tabla_momexz=[0,0,Mz/1000,0,Mz/1000]

	table_e.delete('1.0', END)
	df_e = pd.DataFrame({"Fuerza": tabla_f,"Calculado":np.round(tabla_ft,decimals=2),"Comp. x":np.round(tabla_compx,decimals=2),
		"Comp. y": np.round(tabla_compy,decimals=2),"Comp. z": np.round(tabla_compz,decimals=2),
		"M xy":np.round(tabla_momexy,decimals=2),"M xz":np.round(tabla_momexz,decimals=2)})
	table_e.insert(tk.INSERT, "Fuerzas [N]     Momentos [Nm] \n")
	table_e.insert(tk.INSERT, "\n")
	table_e.insert(tk.INSERT, df_e.to_string())

	
	v_elem=['E.Helicoidal',1,1,1,1,1,posicion,kw,d_prim,a_pres,a_hel,0,acon,peso,cond_pot,cond_ax,'None',fx,fty,fz,My,Mz,torque,0.001]
	return(v_elem)

def acept_helicoidal():
	v_elem=dat_engranehelicoidal()
	ADD_BDSHAFIB(v_elem)

	
#------------------------------- Engrane cónico----------------------------------------------------------------------------------
def dat_engraneconico():
	global pos,potr,dr,apr,ap,ac,peso_e,cond,cond2,table_e
	'Obtención de datos'
	posicion=float(pos.get())
	kw=float(potr.get())
	d_prim=float(dr.get())
	a_pres=float(apr.get())
	a_pas=float(ap.get())
	acon=float(ac.get())
	peso_v=peso_e.get()
	if len(peso_v)==0:
		messagebox.showinfo(message="No se analizará el peso \n de este elemento", title="Atención")
		peso_v=float(0)
	else:
		peso_v=float(peso_v)
	cond_pot=format(cond.get())
	cond_ax=format(cond2.get())

	'Llamar módulo de cálculo'
	wt,wr,wa,wry,wty,wrz,wtz,fx,fy,fz,peso,fty,My,Mz,torque=f_conico(posicion,kw,d_prim,a_pres,a_pas,acon,peso_v,cond_pot,cond_ax,n)

	'Tabla de resultados'
	tabla_f=['Tangencial','Radial','Axial','Peso','Total']
	tabla_ft=[wt,wr,wa,peso,np.nan]
	tabla_compx=[0,0,wa,0,fx]
	tabla_compy=[wty,wry,0,peso,fty]
	tabla_compz=[wtz,wrz,0,0,fz]
	tabla_momexy=[0,0,My/1000,0,My/1000]
	tabla_momexz=[0,0,Mz/1000,0,Mz/1000]

	table_e.delete('1.0', END)
	df_e = pd.DataFrame({"Fuerza": tabla_f,"Calculado":np.round(tabla_ft,decimals=2),"Comp. x":np.round(tabla_compx,decimals=2),
		"Comp. y": np.round(tabla_compy,decimals=2),"Comp. z": np.round(tabla_compz,decimals=2),
		"M xy":np.round(tabla_momexy,decimals=2),"M xz":np.round(tabla_momexz,decimals=2)})
	table_e.insert(tk.INSERT, "Fuerzas [N]     Momentos [Nm] \n")
	table_e.insert(tk.INSERT, "\n")
	table_e.insert(tk.INSERT, df_e.to_string())

	v_elem=['E.Conico',1,1,1,1,1,posicion,kw,d_prim,a_pres,0,a_pas,acon,peso,cond_pot,cond_ax,'None',fx,fty,fz,My,Mz,torque,0.001]
	return(v_elem)

def acept_conico():
	v_elem=dat_engraneconico()
	ADD_BDSHAFIB(v_elem)
	 

#----------------------------------------------Polea---------------------------------------------------------------------------
def dat_polea():
	global posicion,potr,dr,rt,an_y,an_b,cond,fx,fz,fy,fty,My,Mz,canvas,pos,torque,peso_e,table_e,peso,cont_boton,dfa_p
	'Obtención de datos'
	posicion=float(pos.get())
	kw=float(potr.get())
	d_prim=float(dr.get())
	a_geo=float(an_y.get())
	a_ban=float(an_b.get())
	r_ten=float(rt.get())
	peso_v=peso_e.get()
	if len(peso_v)==0:
		messagebox.showinfo(message="No se analizará el peso \n de este elemento", title="Atención")
		peso_v=float(0)
	else:
		peso_v=float(peso_v)
	cond_pot=format(cond.get())
	cond_cas=format(db_casos.get())

	'Llamar módulo de cálculo'
	t1,t1y,t1z,t2,t2y,t2z,fx,fy,fz,peso,fty,torque=f_polea(posicion,kw,d_prim,a_geo,a_ban,r_ten,peso_v,cond_pot,cond_cas,n)

	'Tabla de resultados'
	tabla_f=['T1','T2','Peso','Total']
	tabla_ft=[t1,t2,peso,np.nan]
	tabla_compx=[0,0,0,fx]
	tabla_compy=[t1y,t2y,peso,fty]
	tabla_compz=[t1z,t2z,0,fz]

	table_e.delete('1.0', END)
	df_e = pd.DataFrame({"Fuerza": tabla_f,"Calculado":np.round(tabla_ft,decimals=2),"Comp. x":np.round(tabla_compx,decimals=2),
		"Comp. y": np.round(tabla_compy,decimals=2),"Comp. z": np.round(tabla_compz,decimals=2)})
	table_e.insert(tk.INSERT, "Fuerzas [N] \n")
	table_e.insert(tk.INSERT, "\n")
	table_e.insert(tk.INSERT, df_e.to_string())

	v_elem=['Polea',1,1,1,1,1,posicion,kw,d_prim,a_geo,a_ban,0,r_ten,peso,cond_pot,'None',cond_cas,fx,fty,fz,0,0,torque,0.001]
	return(v_elem)

def acept_polea():
	v_elem=dat_polea()
	ADD_BDSHAFIB(v_elem)
 
#----------------------------------------------Carga Puntual-------------------------------------------------------------------
def dat_puntual():
	global posicion,fx,fz,fy,fty,My,Mz,canvas,pos,torque,peso,cont_boton,dfa_p
	'Obtención de datos'
	posicion=float(pos.get())
	fx=float(ent_Fx.get())
	fy=float(ent_Fy.get())
	fz=float(ent_Fz.get())

	Mx=float(ent_Mx.get())
	My=float(ent_My.get())*1000
	Mz=float(ent_Mz.get())*1000
	kw=0
	peso=float(ent_peso.get())*-1
	fty=fy+peso

	v_elem=['C.Puntual',1,1,1,1,1,posicion,kw,0,0,0,0,0,peso,'None','None','None',fx,fty,fz,Mz,-My,Mx,0.01] ##Recordar pues - My por fallo
	return(v_elem)

def acept_puntual():
	v_elem=dat_puntual()
	ADD_BDSHAFIB(v_elem)





#---------------------------------------------Apoyo radial----------------------------------------------------------------------
def enapoyo1():
	global pos,pos_rig1
	posicion=float(pos.get())
	v_elem=['R.Radial',1,0,0,1,1,posicion,0,0,0,0,0,0,0,'None','None','None',0,0,0,0,0,0,0.01]
	ADD_BDSHAFIB(v_elem)


#-----------------------------------------Apoyo radial/axial--------------------------------------------------------------------
def enapoyo2():
	global pos,pos_rig2
	posicion=float(pos.get())
	v_elem=['R.Rad/Ax',0,0,0,1,1,posicion,0,0,0,0,0,0,0,'None','None','None',0,0,0,0,0,0,0.01]
	ADD_BDSHAFIB(v_elem)










#---------------------------------------------------------FUNCIONES PESTAÑA DE DATOS-------------------------------------------------------

#------------------------------------ Vectores iniciales------------------------------------------
def datosini():
	global n,tor,lon,lt,ax,canvas,longi,vang,defo_rigidez,ini,fin,y,t
	n=(float(nan.get())*2*np.pi/60)
	lt=float(lon.get())
	'Crear base de datos' 
	CREATE_BDSHAFIB()
	ini=['Nodo',1,1,1,1,1,0,0,0,0,0,0,0,0,'None','None','None',0,0,0,0,0,0,1]
	fin=['Nodo',1,1,1,1,1,lt,0,0,0,0,0,0,0,'None','None','None',0,0,0,0,0,0,1]
	
	'Figuras módulo datos'
	canvass = tk.Canvas(fgra)
	scrollbar = ttk.Scrollbar(fgra, orient="vertical", command=canvass.yview)
	scrollable_frame = ttk.Frame(canvass)

	scrollable_frame.bind(
    	"<Configure>",
    	lambda e: canvass.configure(
        	scrollregion=canvass.bbox("all")
    	)
	)

	canvass.create_window((0, 0), window=scrollable_frame, anchor="nw")
	canvass.configure(yscrollcommand=scrollbar.set,width="620",heigh="580")
	plt.style.use("seaborn-v0_8-white")
	fig,ax=plt.subplots(3,1,dpi=90,figsize=(7,8),facecolor="white")
	'Foramto del gráfico' 
	canv_dat()

	fig.tight_layout()
	canvas=FigureCanvasTkAgg(fig,master=scrollable_frame)
	canvas.draw()
	# creating the Matplotlib toolbar
	#toolbar = NavigationToolbar2Tk(canvas)
	#toolbar.update()
	canvas.get_tk_widget().pack(side=tk.TOP,fill=tk.BOTH,expand=1)
	canvass.pack(side="left", fill="both", expand=True)
	scrollbar.pack(side="right", fill="y")
	ADD_BDSHAFIB(ini)
	ADD_BDSHAFIB(fin)

	'escribir datos iniciales'
	return vang.set(nan.get()),longi.set(lon.get())

def canv_dat():
	t=np.arange(0,lt,0.5)
	y=np.ones(len(t))*0
	ax[0].set_title("Representación",color="black",fontsize="10",position=(0.08,0.85))
	ax[0].xaxis.grid() 
	ax[0].axis([-50, lt+50, -1,1])
	ax[0].set_yticklabels([])
	ax[0].set_facecolor("white")
	ax[0].axhline(linewidth=2,color="w")
	ax[0].plot(t,y,color="#B4BEC9",linewidth="10")

	ax[1].set_title("Fuerzas [N] Momentos[Nm]",color="black",fontsize="10",position=(0.14,0.85)) 
	ax[1].axis([-50, lt+50, -1,1])
	ax[1].set_yticklabels([])
	ax[1].set_facecolor("white")
	ax[1].axhline(linewidth=2,color="w")
	ax[1].set_xlabel("Eje x",color="black",size=10)
	ax[1].set_ylabel("Eje y",color="black",size=10)
	ax[1].set_xticklabels([])
	ax[1].plot(t,y,color="black")

	ax[2].set_title("Fuerzas [N] Momentos[Nm]",color="black",fontsize="10",position=(0.14,0.85)) 
	ax[2].axis([-50, lt+50, -1,1])
	ax[2].set_yticklabels([])
	ax[2].set_facecolor("white")
	ax[2].axhline(linewidth=2,color="w")
	ax[2].set_xlabel("Eje x",color="black",size=10)
	ax[2].set_ylabel("Eje z",color="black",size=10)
	ax[2].set_xticklabels([])
	ax[2].plot(t,y,color="black")


def run():
	global L,E,nelem,Fz,Fy,defo,ME,Sy,Sut,El,Mr,Mry,saf_fac
	ME=float(ME1.get())
	Sy=float(Sy1.get())
	Sut=float(Sut1.get())
	saf_fac=(float(saf_face.get()))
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
	#print(El)
	print('Reacciones en z**')
	print(Reacz)
	print('Reacciones en y**')
	print(Reacy)
	'Método de elemento finito'
	E=np.ones(nelem)*ME
	'diámetro para reacciones'
	d=np.ones(nelem)*10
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
		print('Matriz elemental: ',i+1)
		print(M)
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

	if np.linalg.det(Ms)!=0:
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
	else:
		messagebox.showwarning(message="El sistema es inestable, revisar apoyos o propiedades del material", title="Atención")
		Mr,Mry=singularidad(L,E,nelem,defo,Fz,Fy,d)

#----------------------------------------------------- FUNCIONES ADICIONALES DATOS -----------------------------------------------------
#Propiedades material:

def prop_mat(event):
	selection = combo2.get()
	print('selection=',selection)
	Sy,Sut,E=fun_mat(selection)
	return Sy_cont.set(Sy),Sut_cont.set(Sut),E_cont.set(E)

#Factores que modifican Se
def fun_ka(event):
	global Sut,ka
	tka=[['Maquinado',1.58,-0.085],['Laminado en frío',4.51,-0.265],['Laminado en caliente',57.7,-0.718],
	['Salido de forja',272,-0.995]]
	Sut=float(Sut1.get())
	selection = combo.get()	
	tka=np.array(tka)
	pos=np.where(tka[:,0] == selection)
	a=float(tka[pos,1])
	b=float(tka[pos,2])
	ka=a*Sut**b
	print('ka=',ka)
	return(ka)

def fun_kd():
	pass

#----------------------------------------------------- FUNCIONES MÓDULO RESISTENCIA-----------------------------------------------------
	
def figres():
	global ax1,canvas1
	'Figuras módulo datos'
	canvass = tk.Canvas(frame11)
	scrollbar = ttk.Scrollbar(frame11, orient="vertical", command=canvass.yview)
	scrollable_frame = ttk.Frame(canvass)

	scrollable_frame.bind(
    	"<Configure>",
    	lambda e: canvass.configure(
        	scrollregion=canvass.bbox("all")
    	)
	)

	canvass.create_window((0, 0), window=scrollable_frame, anchor="nw")
	canvass.configure(yscrollcommand=scrollbar.set,width="530",heigh="600")
	t=np.arange(0,lt,0.5)
	y=np.ones(len(t))*0
	plt.style.use("seaborn-v0_8-white")
	fig1,ax1=plt.subplots(6,1,dpi=90,figsize=(6,18),facecolor="white") 
	ax1[0].set_title("Fuerzas [N] Momentos[Nm]",color="black",fontsize="10",position=(0.16,0.85))
	ax1[0].axis([-50, lt+50, -1,1])
	ax1[0].set_yticklabels([])
	ax1[0].set_facecolor("white")
	ax1[0].set_xlabel("Eje x",color="black",size=10)
	ax1[0].set_ylabel("Eje y",color="black",size=10)
	ax1[0].axhline(linewidth=2,color="w")
	ax1[0].plot(t,y,color="black")

	ax1[1].set_title("Cortante [N]",color="black",fontsize="10",position=(0.08,0.85))
	ax1[1].set_yticklabels([]) 
	ax1[1].set_facecolor("white")
	ax1[1].set_xlabel("Eje x",color="black",size=10)
	ax1[1].set_ylabel("Eje y",color="black",size=10)
	ax1[1].axhline(linewidth=2,color="w")
	ax1[1].plot(t,y,color="black")

	ax1[2].set_title("Momento flector [Nm]",color="black",fontsize="10",position=(0.13,0.85))
	ax1[2].set_yticklabels([])  
	ax1[2].set_facecolor("white")
	ax1[2].set_xlabel("Eje x",color="black",size=10)
	ax1[2].set_ylabel("Eje y",color="black",size=10)
	ax1[2].axhline(linewidth=2,color="w")
	ax1[2].plot(t,y,color="black")

	ax1[3].set_title("Fuerzas [N] Momentos[Nm]",color="black",fontsize="10",position=(0.16,0.85))
	ax1[3].axis([-50, lt+50, -1,1])
	ax1[3].set_yticklabels([])
	ax1[3].set_facecolor("white")
	ax1[3].set_xlabel("Eje x",color="black",size=10)
	ax1[3].set_ylabel("Eje z",color="black",size=10)
	ax1[3].axhline(linewidth=2,color="w")
	ax1[3].plot(t,y,color="black")

	ax1[4].set_title("Cortante [N]",color="black",fontsize="10",position=(0.08,0.85))
	ax1[4].set_yticklabels([])  
	ax1[4].set_facecolor("white")
	ax1[4].axhline(linewidth=2,color="w")
	ax1[4].set_xlabel("Eje x",color="black",size=10)
	ax1[4].set_ylabel("Eje z",color="black",size=10)
	ax1[4].plot(t,y,color="black")

	ax1[5].set_title("Momento flector [Nm]",color="black",fontsize="10",position=(0.13,0.85))
	ax1[5].set_yticklabels([])  
	ax1[5].set_facecolor("white")
	ax1[5].axhline(linewidth=2,color="w")
	ax1[5].set_xlabel("Eje x",color="black",size=10)
	ax1[5].set_ylabel("Eje z",color="black",size=10)
	ax1[5].plot(t,y,color="black")


	fig1.tight_layout()
	canvas1=FigureCanvasTkAgg(fig1,master=scrollable_frame)
	canvas1.draw()
	# creating the Matplotlib toolbar
	toolbar = NavigationToolbar2Tk(canvas1)
	toolbar.update()
	canvas1.get_tk_widget().pack(side=tk.TOP,fill=tk.BOTH,expand=1)
	canvass.pack(side="left", fill="both", expand=True)
	scrollbar.pack(side="right", fill="y")

def cuerpolibre():
	global Mr,Mry,L,canvas1,ax1
	j=1
	for i in range(len(L)):
		if abs(Mr[j])>0.0001:
			'Plano xz'
			ax1[3].annotate("{:.2f}".format(abs(Mr[j])), (L[i],0), xycoords='data', xytext=(0,45*-(Mr[j]/abs(Mr[j]))), textcoords='offset points',
			arrowprops=dict(arrowstyle="->",facecolor='black'),horizontalalignment='center', verticalalignment='bottom')

		if Mr[j+1]==0 or abs(Mr[j+1])<0.0001:
				'nada'
		else:
			if Mr[j+1]<0:
				ax1[3].annotate(r"$\circlearrowright$",(L[i],0),textcoords=("offset points"),xytext=(-3,-15),ha='center',size=35,weight="ultralight")
				ax1[3].annotate("{:.2f}".format(abs(Mr[j+1]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')
			else:
				ax1[3].annotate(r"$\circlearrowleft$",(L[i],0),textcoords=("offset points"),xytext=(0,-15),ha='center',size=35,weight="ultralight")
				ax1[3].annotate("{:.2f}".format(abs(Mr[j+1]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')


		if abs(Mry[j])>0.0001:	
			'Plano xy'
			ax1[0].annotate("{:.2f}".format(abs(Mry[j])), (L[i],0), xycoords='data', xytext=(0,45*-(Mry[j]/abs(Mry[j]))), textcoords='offset points',
			arrowprops=dict(arrowstyle="->",facecolor='black'),horizontalalignment='center', verticalalignment='bottom')
		
		if Mry[j+1]==0 or abs(Mry[j+1])<0.0001:
				'nada'
		else:
			if Mry[j+1]<0:
				ax1[0].annotate(r"$\circlearrowright$",(L[i],0),textcoords=("offset points"),xytext=(-3,-15),ha='center',size=35,weight="ultralight")
				ax1[0].annotate("{:.2f}".format(abs(Mry[j+1]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')
			else:
				ax1[0].annotate(r"$\circlearrowleft$",(L[i],0),textcoords=("offset points"),xytext=(0,-15),ha='center',size=35,weight="ultralight")
				ax1[0].annotate("{:.2f}".format(abs(Mry[j+1]/1000)),(L[i],0),textcoords=("offset points"),xytext=(-30,-15),backgroundcolor="white",ha='center')

		j=j+3
		canvas1.draw()

def cortante():
	global L,El,Fy,Fz,Mr,ax1
	j=1
	contenedor=0
	contenedory=0
	constante=0
	for i in range(len(El)):
		x=np.arange(L[i],L[i+1],0.5)
		'Diagrama de cortante'
		if j==1:
			'plano xz'
			z=np.ones(len(x))*Mr[j]
			contenedor=Mr[j]
			ax1[4].plot([0,Mr[j]],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[4].annotate("{:.2f}".format(contenedor),(L[i],contenedor),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			ax1[4].annotate("{:.2f}".format(contenedor),(L[i+1],contenedor),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			'plano xy'
			z2=np.ones(len(x))*Mry[j]
			contenedory=Mry[j]
			ax1[1].plot([0,Mry[j]],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[1].annotate("{:.2f}".format(contenedory),(L[i],contenedory),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			ax1[1].annotate("{:.2f}".format(contenedory),(L[i+1],contenedory),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)

		else:
			'Plano xz'
			contenedor=contenedor+Mr[j]
			z=np.ones(len(x))*contenedor
			ax1[4].plot([L[i],L[i]],[contenedor-Mr[j],contenedor],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[4].annotate("{:.2f}".format(contenedor),(L[i],contenedor),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			'Plano xy'
			contenedory=contenedory+Mry[j]
			z2=np.ones(len(x))*contenedory
			ax1[1].plot([L[i],L[i]],[contenedory-Mry[j],contenedory],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[1].annotate("{:.2f}".format(contenedory),(L[i],contenedory),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)

		if i==(len(El)-1):
			'plano xz'
			ax1[4].plot([L[i+1],L[i+1]],[contenedor,0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[4].annotate("{:.2f}".format(contenedor),(L[i+1],contenedor),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			'plano xy'
			ax1[1].plot([L[i+1],L[i+1]],[contenedory,0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[1].annotate("{:.2f}".format(contenedory),(L[i+1],contenedory),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)

		ax1[4].plot(x,z,color="#3D5A73")
		# Relleno de área bajo la curva con color
		ax1[4].fill_between(x, z, color='lightblue', alpha=0.5)
		# Rayado inclinado en el área bajo la curva
		ax1[4].fill_between(x, z, color='none', hatch='////', edgecolor='blue', linewidth=0.0)

		ax1[1].plot(x,z2,color="#3D5A73")
		# Relleno de área bajo la curva con color
		ax1[1].fill_between(x, z2, color='lightblue', alpha=0.5)
		# Rayado inclinado en el área bajo la curva
		ax1[1].fill_between(x, z2, color='none', hatch='////', edgecolor='blue', linewidth=0.0)
		j=j+3
		canvas1.draw()

		
def flector():
	global L,El,Fy,Fz,Mr,Mry,ax1,Mfz,lt,Mfy,ty
	Mfz=[]
	Mfy=[]
	j=1
	contenedor=0
	constante=0
	contenedory=0
	constantey=0
	for i in range(len(L)):
		if j==1:
			'Momento flector xz'
			contenedor=Mr[j]
			constante=-Mr[j+1]/1000
			ax1[5].plot([L[i],L[i]],[constante,0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="red")
			'Momento flector xy'
			contenedory=Mry[j]
			constantey=-Mry[j+1]/1000
			ax1[2].plot([L[i],L[i]],[constantey,0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="red")
		else:

			'Momento flector xz'
			xf=np.arange(L[i-1],L[i],0.001)
			contenedor=contenedor+Mr[j]
			constante=constante+(-Mr[j]*(L[i]/1000)-Mr[j+1]/1000)
			fmfz=lambda x: constante-(-Mr[j]*(L[i]/1000)-Mr[j+1]/1000)+(x/1000)*(contenedor-Mr[j])
			mfz=fmfz(xf)
			Mfz=np.insert(Mfz,i-1,mfz[0])
			ax1[5].plot(xf,mfz,color="red")
			# Relleno de área bajo la curva con color
			ax1[5].fill_between(xf,mfz, color=(1.0, 0.8, 0.8), alpha=0.5)
			# Rayado inclinado en el área bajo la curva
			ax1[5].fill_between(xf,mfz, color='none', hatch='////', edgecolor='red', linewidth=0.0)
			ax1[5].plot(L[i],mfz[-1],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[5].plot(L[i-1],mfz[0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[5].plot([L[i],L[i]],[mfz[-1],mfz[-1]-Mr[j+1]/1000],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[5].annotate("{:.2f}".format(mfz[-1]),(L[i],mfz[-1]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			ax1[5].annotate("{:.2f}".format(mfz[0]),(L[i-1],mfz[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)

			'Momento flector xy'
			contenedory=contenedory+Mry[j]
			constantey=constantey+(-Mry[j]*(L[i]/1000)-Mry[j+1]/1000)
			fmfy=lambda x: constantey-(-Mry[j]*(L[i]/1000)-Mry[j+1]/1000)+(x/1000)*(contenedory-Mry[j])
			mfy=fmfy(xf)
			Mfy=np.insert(Mfy,i-1,max(mfy[0],ty))
			ty=mfy[-1]
			ax1[2].plot(xf,mfy,color="red")
			# Relleno de área bajo la curva con color
			ax1[2].fill_between(xf,mfy, color=(1.0, 0.8, 0.8), alpha=0.2)
			# Rayado inclinado en el área bajo la curva
			ax1[2].fill_between(xf,mfy, color='none', hatch='////', edgecolor='red', linewidth=0.0)
			ax1[2].plot(L[i],mfy[-1],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[2].plot(L[i-1],mfy[0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[2].plot([L[i],L[i]],[mfy[-1],mfy[-1]-Mry[j+1]/1000],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="#3D5A73")
			ax1[2].annotate("{:.2f}".format(mfy[-1]),(L[i],mfy[-1]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			ax1[2].annotate("{:.2f}".format(mfy[0]),(L[i-1],mfy[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)

		if i==(len(L)-1):
			'Momento flector xz'
			ax1[5].plot([L[i],L[i]],[mfz[-1],0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="red")
			Mfz=np.insert(Mfz,i,mfz[-1])
			'Momento flector xy'
			ax1[2].plot([L[i],L[i]],[mfy[-1],0],marker="o",ms=2,mfc="#3D5A73",mec="#3D5A73",color="red")
			Mfy=np.insert(Mfy,i,mfy[-1])

		j=j+3
		canvas1.draw()
		print(Mfz)

def momentopunto():
	global Mtor,Mfz,Mfy,L,Tm,Ma
	Ma=np.zeros([len(L)])
	Tm_t=np.zeros([len(L)])
	Tm=np.zeros([len(L)])
	for i in range(len(L)):
		if i==0:
			Tm_t[i]=Mtor[i]
		else:
			Tm_t[i]=Tm_t[i-1]+Mtor[i]
		if Mtor[i]==0 and Tm_t[i]!=0:
			Tm[i]=Tm_t[i]
		else:
			Tm[i]=Mtor[i]
	Ma=(Mfy**2+Mfz**2)**0.5
	print('Momentos amplitud')
	print(Ma)
	print('Torques medios')
	print(Tm)

def diam_resistencia():
	global Ma,Tm,Sy,Sut,Md,L,saf_fac,Md_it1,saf_fac
	Md=np.zeros([len(L)])
	k=0.60
	kf=1.7
	kfs=1.5
	Se=k*0.5*Sut

	for i in range(len(L)):
		Md[i]=((16*saf_fac/np.pi)*(4*(kf*Ma[i]*1000/Se)**2+3*(kfs*Tm[i]*1000/Sy)**2)**0.5)**(1/3)
	
	df = pd.DataFrame({"Ma[Nm]": np.round(Ma,decimals=2),"Tm[Nm]": np.round(Tm,decimals=2)," kt ":np.ones([len(Md)])*kf," kts ":np.ones([len(Md)])*kfs,
		" kf ":np.ones([len(Md)])*kf," kfs ":np.ones([len(Md)])*kfs," ka ":np.nan," kb ":np.nan," kc ":np.nan,
		" k ":np.ones([len(Md)])*k,"Se[Mpa]":np.nan," d1[mm] ": np.round(Md,decimals=2),"   n   ":np.ones([len(Md)])*saf_fac})
	
	table.delete('1.0', END)
	table.insert(tk.INSERT, "\n")
	table.insert(tk.INSERT, "Valores calculados \n")
	table.insert(tk.INSERT, df.to_string())
	table.insert(tk.INSERT, "\n")
	Md=Md.tolist()
	Md_it1=Md*1
	print('Diámetros por resistencia')
	print(Md)




#---------------------------------------------------------ITERACIONES POR RESISTENCIA------------------------------------------------
#---------------------------- Tablas ---------------------------------------------
tf=np.array([[6,0.87868,-0.33243],[3,0.893334,-0.30860],[2,0.90879,-0.28598],
[1.5,0.93836,-0.25759],[1.2,0.97098,-0.21796],[1.1,0.95120,-0.23757],
[1.07,0.97527,-0.20958],[1.05,0.98061,-0.19653],[1.03,0.98061,-0.18381],
[1.02,0.96048,-0.17711],[1.01,0.91938,-0.17032]])
tt=np.array([[2,0.86331,-0.23865],[1.33,0.84897,-0.23161],[1.2,0.83425,-0.21649],
[1.09,0.90331,-0.12692]])
#---------------------------- factores de Marin-----------------------------------

def fun_kb(dtra):
    if dtra<8:
        kb=1
    elif dtra>=2.79 and dtra<=51:
        kb=1.24*dtra**-0.107

    elif dtra>51 and dtra<=254:
        kb=1.51*dtra**-0.157
    else:
        kb=0.6
    return (kb)
	
def fun_itres():
	global saf_fac,r,Sy,Sut,Md,Ma,Tm,ka,Md_res
	ader=0
	Sut_ksi=Sut*0.145038
	'sqrt(a) para sensibilidad de la muesca'
	raf=(0.246-3.08*Sut_ksi*10**-3+1.51*(Sut_ksi**2)*10**-5-2.67*(Sut_ksi**3)*10**-8)*25.4**0.5
	rat=(0.19-2.51*Sut_ksi*10**-3+1.35*(Sut_ksi**2)*10**-5-2.67*(Sut_ksi**3)*10**-8)*25.4**0.5
	'Vector para respuestas finales'
	Md_res=(Md)
	kt_tab=np.ones([len(Md)])
	kts_tab=np.ones([len(Md)])
	kf_tab=np.ones([len(Md)])
	kfs_tab=np.ones([len(Md)])
	kb_tab=np.ones([len(Md)])
	k_tab=np.ones([len(Md)])
	Se_tab=np.ones([len(Md)])
	n_tab=np.ones([len(Md)])
#-----------------Modificación del vector diámetros-----------------------------------------------
	'Inseretar sección auxiliar'
	dmax=max(Md)
	pmax=Md.index(dmax)
	if dmax==Md[-1]:
	    Md=np.insert(Md,pmax,dmax*1.2)
	    ader=0
	else:
	    Md=np.insert(Md,pmax+1,dmax*1.2)
	    ader=1
	print("Md con sección auxiliar",Md)

	'Redondeo base=x (múltiplos de x)'
	Md=np.array(Md)
	base=1
	Md= base * np.ceil(Md/base)
	print("Md a múltiplos de x=",Md)


	'Reducción de saltos de sección por derecha'
	Md=Md.tolist()
	pmax=Md.index(max(Md))
	for i in range(pmax,(len(Md)-1)):
	    if abs(Md[i]-Md[i+1])>20:
	        imenor=Md[i:i+2].index(min(Md[i:i+2]))+i
	        Md[imenor]=Md[imenor]+(abs(Md[i]-Md[i+1])-20)
	print("Nuevo Md=",Md)

	'Reducción de saltos de sección por izquierda'
	for i in range(pmax,0,-1):
	    if abs(Md[i]-Md[i-1])>20:
	        imenor=Md[i-1:i+1].index(min(Md[i-1:i+1]))+(i-1)
	        Md[imenor]=Md[imenor]+(abs(Md[i]-Md[i-1])-20)
	print("Nuevo Md=",Md)

	#---------------- Cálculo de nuevo factor de seguridad---------------------------------------------
	dmax=max(Md)
	pmax=Md.index(dmax)
	print("máximo=",dmax)
	print("posición=",pmax)

	#--------- Factores de seguridad por izquierda ------------------------------------------------
	if ader==1:
	    for i in range(pmax,0,-1):
	        print("----------------------------------------- Análisis por izquierda---------------------------------------------------------")
	        fac_rec=0
	        j=0
	        print("----------------------------------- Análisis de diámetro",i+1," ---------------------------------------------------")
	        d=min(Md[i],Md[i-1])
	        D=max(Md[i],Md[i-1])
	        r=d*0.1
	        dtra=Md[i-1]
	        while fac_rec<saf_fac:
	            if i==pmax:
	                D=D+j
	                d=d+j
	                dtra=dtra+j
	                print("d=",d)
	                print("D=",D)
	                rela=D/d
	            else:
	                d=d+j
	                dtra=dtra+j
	                print("d=",d)
	                print("D=",D)
	                rela=D/d

	            'kt para flexión'
	            cer=tf[:,0].flat[np.abs(tf[:,0]-rela).argmin()]
	            pos=np.where(tf[:,0] == cer)
	            A=tf[pos,1]
	            B=tf[pos,2]
	            kt=A*(r/d)**B
	            print("el valor más cercano es")
	            print(cer)
	            print("en la posición")
	            print(pos)
	            print("A=",A)
	            print("B=",B)
	            print("kt=",kt)

	            'Cálculo de kf'
	            kf=1+(kt-1)/(1+raf/np.sqrt(r))
	            print("kf=",kf)


	            'kts para torsión'
	            cert=tt[:,0].flat[np.abs(tt[:,0]-rela).argmin()]
	            post=np.where(tt[:,0] == cert)
	            At=tt[post,1]
	            Bt=tt[post,2]
	            kts=At*(r/d)**Bt
	            print("el valor más cercano es")
	            print(cert)
	            print("en la posición")
	            print(post)
	            print("A=",At)
	            print("B=",Bt)
	            print("kts=",kts)

	            'Cálculo de kfs'
	            kfs=1+(kts-1)/(1+rat/np.sqrt(r))
	            print("kfs=",kfs)

	            'Factores que modifican el límite a la fatiga'
	            kb=fun_kb(dtra)
	            kc=0.814
	            k=ka*kb*kc
	            print("ka=",ka)
	            print("kb=",kb)
	            print("kc=",kc)
	            print("k=",k)

	            'Límite de resistencia a la fatiga'
	            Se=0.5*k*Sut
	            print("Se=",Se)

	            'Cálculo del factor de seguridad'
	            fac_rec=((16/(np.pi*dtra**3))*(4*(kf*Ma[i-1]*1000/Se)**2+3*(kfs*Tm[i-1]*1000/Sy)**2)**0.5)**-1
	            print("factor recalculado",fac_rec)
	            j=1
	            Md[i-1]=dtra
	            Md[i]=D
	            Md_res[i-1]=dtra
	            kt_tab[i-1]=kt
	            kts_tab[i-1]=kts
	            kf_tab[i-1]=kf
	            kfs_tab[i-1]=kfs
	            k_tab[i-1]=k
	            Se_tab[i-1]=Se
	            kb_tab[i-1]=kb
	            n_tab[i-1]=fac_rec

	            

	    print("Finalísimo=",Md_res)


	#------------- Factores de seguridad por derecha ------------------------------------------------


	    for i in range(pmax,len(Md)-1):
	        print("----------------------------------------- Análisis por derecha---------------------------------------------------------")
	        fac_rec=0
	        j=0
	        print("----------------------------------- Análisis de diámetro",i+1," ---------------------------------------------------")
	        d=min(Md[i:i+2])
	        D=max(Md[i:i+2])
	        r=d*0.1
	        dtra=Md[i+1]
	        while fac_rec<saf_fac:
	            d=d+j
	            dtra=dtra+j
	            print("d=",d)
	            print("D=",D)
	            rela=D/d

	            'kt para flexión'
	            cer=tf[:,0].flat[np.abs(tf[:,0]-rela).argmin()]
	            pos=np.where(tf[:,0] == cer)
	            A=tf[pos,1]
	            B=tf[pos,2]
	            kt=A*(r/d)**B
	            print("el valor más cercano es")
	            print(cer)
	            print("en la posición")
	            print(pos)
	            print("A=",A)
	            print("B=",B)
	            print("kt=",kt)

	            'Cálculo de kf'
	            kf=1+(kt-1)/(1+raf/np.sqrt(r))
	            print("kf=",kf)


	            'kts para torsión'
	            cert=tt[:,0].flat[np.abs(tt[:,0]-rela).argmin()]
	            post=np.where(tt[:,0] == cert)
	            At=tt[post,1]
	            Bt=tt[post,2]
	            kts=At*(r/d)**Bt
	            print("el valor más cercano es")
	            print(cert)
	            print("en la posición")
	            print(post)
	            print("A=",At)
	            print("B=",Bt)
	            print("kts=",kts)

	            'Cálculo de kfs'
	            kfs=1+(kts-1)/(1+rat/np.sqrt(r))
	            print("kfs=",kfs)

	            'Factores que modifican el límite a la fatiga'
	            kb=fun_kb(dtra)
	            kc=0.814
	            k=ka*kb*kc
	            print("ka=",ka)
	            print("kb=",kb)
	            print("kc=",kc)
	            print("k=",k)

	            'Límite de resistencia a la fatiga'
	            Se=0.5*k*Sut
	            print("Se=",Se)

	            'Cálculo del factor de seguridad'
	            fac_rec=((16/(np.pi*dtra**3))*(4*(kf*Ma[i]*1000/Se)**2+3*(kfs*Tm[i]*1000/Sy)**2)**0.5)**-1
	            print("factor recalculado",fac_rec)
	            j=1
	            Md_res[i]=dtra
	            Md_res[i]=dtra
	            kt_tab[i]=kt
	            kts_tab[i]=kts
	            kf_tab[i]=kf
	            kfs_tab[i]=kfs
	            Se_tab[i]=Se
	            k_tab[i]=k
	            kb_tab[i]=kb
	            n_tab[i]=fac_rec

	    print("Finalísimo=",Md_res)

	else:
	#-------------- Factores de seguridad por derecha ------------------------------------------------

	    for i in range(pmax,len(Md)-1):
	        print("----------------------------------------- Análisis por derecha---------------------------------------------------------")
	        fac_rec=0
	        j=0
	        print("----------------------------------- Análisis de diámetro",i+1," ---------------------------------------------------")
	        d=min(Md[i:i+2])
	        D=max(Md[i:i+2])
	        r=d*0.1
	        dtra=Md[i+1]
	        while fac_rec<saf_fac:
	            D=D+j
	            d=d+j
	            dtra=dtra+j
	            print("d=",d)
	            print("D=",D)
	            rela=D/d
	            
	            'kt para flexión'
	            cer=tf[:,0].flat[np.abs(tf[:,0]-rela).argmin()]
	            pos=np.where(tf[:,0] == cer)
	            A=tf[pos,1]
	            B=tf[pos,2]
	            kt=A*(r/d)**B
	            print("el valor más cercano es")
	            print(cer)
	            print("en la posición")
	            print(pos)
	            print("A=",A)
	            print("B=",B)
	            print("kt=",kt)

	            'Cálculo de kf'
	            kf=1+(kt-1)/(1+raf/np.sqrt(r))
	            print("kf=",kf)


	            'kts para torsión'
	            cert=tt[:,0].flat[np.abs(tt[:,0]-rela).argmin()]
	            post=np.where(tt[:,0] == cert)
	            At=tt[post,1]
	            Bt=tt[post,2]
	            kts=At*(r/d)**Bt
	            print("el valor más cercano es")
	            print(cert)
	            print("en la posición")
	            print(post)
	            print("A=",At)
	            print("B=",Bt)
	            print("kts=",kts)

	            'Cálculo de kfs'
	            kfs=1+(kts-1)/(1+rat/np.sqrt(r))
	            print("kfs=",kfs)

	            'Factores que modifican el límite a la fatiga'
	            ka=0.9
	            kb=kbb(dtra)
	            kc=0.814
	            k=ka*kb*kc
	            print("ka=",ka)
	            print("kb=",kb)
	            print("kc=",kc)
	            print("k=",k)

	            'Límite de resistencia a la fatiga'
	            Se=0.5*k*Sut
	            print("Se=",Se)

	            'Cálculo del factor de seguridad'
	            fac_rec=((16/(np.pi*dtra**3))*(4*(kf*Ma[i]*1000/Se)**2+3*(kfs*Tm[i]*1000/Sy)**2)**0.5)**-1
	            print("factor recalculado",fac_rec)
	            j=1
	            Md_res[i]=dtra
	            Md_res[i]=dtra
	            kt_tab[i]=kt
	            kts_tab[i]=kts
	            kf_tab[i]=kf
	            kfs_tab[i]=kfs
	            k_tab[i]=k
	            Se_tab[i]=Se
	            kb_tab[i]=kb
	            n_tab[i]=fac_rec

	    print("Finalísimo=",Md_res)

	    for i in range(pmax,0,-1):
	        print("----------------------------------------- Análisis por izquierda---------------------------------------------------------")
	        fac_rec=0
	        j=0
	        print("----------------------------------- Análisis de diámetro",i+1," ---------------------------------------------------")
	        d=min(Md[i],Md[i-1])
	        D=max(Md[i],Md[i-1])
	        r=d*0.1
	        dtra=Md[i-1]
	        while fac_rec<saf_fac:
	            d=d+j
	            dtra=dtra+j
	            print("d=",d)
	            print("D=",D)
	            rela=D/d

	            'kt para flexión'
	            cer=tf[:,0].flat[np.abs(tf[:,0]-rela).argmin()]
	            pos=np.where(tf[:,0] == cer)
	            A=tf[pos,1]
	            B=tf[pos,2]
	            kt=A*(r/d)**B
	            print("el valor más cercano es")
	            print(cer)
	            print("en la posición")
	            print(pos)
	            print("A=",A)
	            print("B=",B)
	            print("kt=",kt)

	            'Cálculo de kf'
	            kf=1+(kt-1)/(1+raf/np.sqrt(r))
	            print("kf=",kf)


	            'kts para torsión'
	            cert=tt[:,0].flat[np.abs(tt[:,0]-rela).argmin()]
	            post=np.where(tt[:,0] == cert)
	            At=tt[post,1]
	            Bt=tt[post,2]
	            kts=At*(r/d)**Bt
	            print("el valor más cercano es")
	            print(cert)
	            print("en la posición")
	            print(post)
	            print("A=",At)
	            print("B=",Bt)
	            print("kts=",kts)

	            'Cálculo de kfs'
	            kfs=1+(kts-1)/(1+rat/np.sqrt(r))
	            print("kfs=",kfs)

	            'Factores que modifican el límite a la fatiga'
	            ka=0.9
	            kb=kbb(dtra)
	            kc=0.814
	            k=ka*kb*kc
	            print("ka=",ka)
	            print("kb=",kb)
	            print("kc=",kc)
	            print("k=",k)

	            'Límite de resistencia a la fatiga'
	            Se=0.5*k*Sut
	            print("Se=",Se)

	            'Cálculo del factor de seguridad'
	            fac_rec=((16/(np.pi*dtra**3))*(4*(kf*Ma[i-1]*1000/Se)**2+3*(kfs*Tm[i-1]*1000/Sy)**2)**0.5)**-1
	            print("factor recalculado",fac_rec)
	            j=1
	            Md[i-1]=dtra
	            Md[i]=D
	            Md_res[i-1]=dtra
	            kt_tab[i-1]=kt
	            kts_tab[i-1]=kts
	            kf_tab[i-1]=kf
	            kfs_tab[i-1]=kfs
	            k_tab[i-1]=k
	            Se_tab[i-1]=Se
	            kb_tab[i-1]=kb
	            n_tab[i-1]=fac_rec

	    print("Finalísimo=",Md_res)

	'Datos para la tabla'
	df = pd.DataFrame({"Ma[Nm]": np.round(Ma,decimals=2),"Tm[Nm]": np.round(Tm,decimals=2)," kt ":np.round(kt_tab,decimals=2),
		" kts ":np.round(kts_tab,decimals=2)," kf ":np.round(kf_tab,decimals=2)," kfs ":np.round(kfs_tab,decimals=2),
		" ka ":np.ones([len(Md_res)])*np.round(ka,decimals=2)," kb ":np.round(kb_tab,decimals=2)," kc ":np.ones([len(Md_res)])*0.81,
		" k ":np.round(k_tab,decimals=2),"Se[Mpa]":np.round(Se_tab,decimals=2),"d1[mm] ": np.round(Md_res,decimals=2),
		"   n   ":np.round(n_tab,decimals=2)})
	df.style.set_caption('Mi Tabla').format("{:.6f}")
	table.insert(tk.INSERT, "Valores finales \n")
	table.insert(tk.INSERT, "\n")
	table.insert(tk.INSERT, df.to_string())

#------------------------------------------------------- Gráfica eje diseñado --------------------------------------------------------
def Mdforit1():
	global Md_it1
	Md_it=Md_it1
	gra_ejeit1(Md_it)

def Mdforit2():
	global Md_res
	Md_it=Md_res
	gra_ejeit1(Md_it)

def gra_ejeit1(Md_it):
	global Md_graf1,L,El,lt,Md2,Vdf_rig
	canvas_eje.delete("all")
	Md2=[]
	L1=[]
	dmax=max(Md_it)
	pmax=Md_it.index(dmax)
	if dmax==Md_it[-1]:
	    Md2=np.insert(Md_it,pmax,np.ceil(dmax*1.2))
	    ader=0
	else:
	    Md2=np.insert(Md_it,pmax+1,np.ceil(dmax*1.2))
	    ader=1
	  
	Vdf_rig=Md2
	Md_graf1=Md2.tolist()
	L1=np.insert(L,0,L[0]-50)
	L1=np.insert(L1,len(L)+1,L[-1]+50)
	El_graf=np.zeros(len(L1)-1)
	for i in range(len(El_graf)):
		El_graf[i]=L1[i+1]-L1[i]
	posmax=Md_graf1.index(max(Md_graf1))
	facx=(390-60)/(lt+100)
	facy=(280-100)/max(Md_graf1)
	dh=lt/(3*(lt//100))
	L2=(np.array(L1)+np.ones(len(L1))*50)*facx
	Md2=np.array(Md_graf1)*facy
	for i in range(posmax):
		canvas_eje.create_rectangle(L2[i]+35,140+Md2[i]/2,L2[i+1]+35,140-Md2[i]/2,width=2,fill="#28403D")
		'flechas horizontales'
		canvas_eje.create_line(L2[i]+30,140+Md2[posmax]/2+45,L2[i+1]+30,140+Md2[posmax]/2+45,arrow=tk.BOTH)
		canvas_eje.create_text((L2[i]+30+L2[i+1]+30)/2, 140+Md2[posmax]/2+35, text="{:.2f}".format(El_graf[i]))
		'flechas verticales'
		canvas_eje.create_line((L2[i]+35+L2[i+1]+35)/2,140-Md2[i]/2,(L2[i]+35+L2[i+1]+35)/2,140-Md2[i]/2-20,arrow=tk.FIRST)
		canvas_eje.create_line((L2[i]+35+L2[i+1]+35)/2,140+Md2[i]/2,(L2[i]+35+L2[i+1]+35)/2,140+Md2[i]/2+20,arrow=tk.FIRST)
		canvas_eje.create_text((L2[i]+35+L2[i+1]+35)/2, 140-Md2[i]/2-35, text="{:.2f}".format(Md_graf1[i]))

	for i in range(posmax,(len(L2)-1)):
		canvas_eje.create_rectangle(L2[i]+25,140+Md2[i]/2,L2[i+1]+25,140-Md2[i]/2,width=2,fill="#28403D")
		canvas_eje.create_line(L2[i]+30,140+Md2[posmax]/2+45,L2[i+1]+30,140+Md2[posmax]/2+45,arrow=tk.BOTH)
		canvas_eje.create_text((L2[i]+30+L2[i+1]+30)/2, 140+Md2[posmax]/2+35, text="{:.2f}".format(El_graf[i]))
		canvas_eje.create_line((L2[i]+25+L2[i+1]+25)/2,140-Md2[i]/2,(L2[i]+25+L2[i+1]+25)/2,140-Md2[i]/2-20,arrow=tk.FIRST)
		canvas_eje.create_line((L2[i]+25+L2[i+1]+25)/2,140+Md2[i]/2,(L2[i]+25+L2[i+1]+25)/2,140+Md2[i]/2+20,arrow=tk.FIRST)
		canvas_eje.create_text((L2[i]+25+L2[i+1]+25)/2, 140-Md2[i]/2-35, text="{:.2f}".format(Md_graf1[i]))

	canvas_eje.create_line(0,140,(lt+200)*facx,140,dash=(10,5))
	canvas_eje.create_text(15, 10, text="[mm]")










#---------------------------------------------------FUNCIONES MÓDULO DE RIGIDEZ -----------------------------------------------------

def rigidez_ini():
	global Vdf_rig,uy_r,uz_r,d,des_t,ang_t,yperm
	for i in range(len(L_apoy)-1):    #Menor distancia entre apoyos
		temp=abs(L_apoy[i]-L_apoy[i+1])
		if i==0:
			d_apoy=temp
		elif temp<d_apoy:
			d_apoy=temp
	yperm=0.0002*d_apoy
	vec_diam=np.delete(Vdf_rig,0)
	d=np.delete(vec_diam,-1)
	print("vector diámetros = ",vec_diam)

	'Calcular primeros desplazamientos'
	mef(d)
	dim=int(len(uy_r)/3)
	des_t=np.zeros(dim)
	ang_t=np.zeros(dim)*1
	j=0
	for i in range(0,len(uy_r),3):
		des_t[j]=(uy_r[i]**2+uy_r[i+1]**2+uz_r[i+1]**2)**0.5
		ang_t[j]=(uy_r[i+2]**2+uz_r[i+2]**2)**0.5
		j=j+1
	print("deformaciones totales")
	print(des_t)
	print("des_t máx",max(des_t))
	graf_despini()

def rigidez_fin():
	global d,des_t,ang_t,Vdef_p,yperm
	while (max(des_t)>yperm):
		d=d+np.ones(len(d))
		print("Nuevos diámetros",d)
		mef(d)
		j=0
		for i in range(0,len(uy_r),3):
			des_t[j]=(uy_r[i]**2+uy_r[i+1]**2+uz_r[i+1]**2)**0.5
			ang_t[j]=(uy_r[i+2]**2+uz_r[i+2]**2)**0.5
			j=j+1
		print("des_t=",des_t)
		print("ang_t",ang_t)
	print("diámetros finales")
	print(d)
	print("Ángulo total")
	print(ang_t)

	'Comporbar las deflexiones en la ubicación de elementos'
	for i in range(len(Vdef_p)):
		while ang_t[i]>Vdef_p[i]:
			d=d+np.ones(len(d))
			print("Nuevos diámetros",d)
			mef(d)
			j=0
			for h in range(0,len(uy_r),3):
				ang_t[j]=(uy_r[h+2]**2+uz_r[h+2]**2)**0.5
				j=j+1
		print("newd=",d)
	graf_despfin()


def mef(d):
	global L,E,nelem,Fz,Fy,defo,Sy,Sut,El,uy_r,uz_r
	print("Función mef")
	print("diámetro recibido")
	print(d)
	print("Begin")
	Reacz=Fz
	Reacy=Fy
	d=np.array(d)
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
			Reacz=np.delete(Reacz,i-a)
			Reacy=np.delete(Reacy,i-a)
			a=a+1

	if np.linalg.det(Ms)!=0:
		'Deformaciones/Reacciones xz'
		defoz=np.zeros([len(defo)])
		uz_r=np.dot(np.linalg.inv(Ms),Reacz)
	
		'Deformaciones/Reacciones xy'
		defoy=np.zeros([len(defo)])
		uy_r=np.dot(np.linalg.inv(Ms),Reacy)

		j=0
		for i in range(len(defo)):
			if defo[i]==1:
				defoz[i]=uz_r[j]
				defoy[i]=uy_r[j]
				j=j+1

		'plano xz'
		uz_r=np.transpose(defoz)
		Vreac_z=np.dot(Mg,uz_r)
		'plano yz'
		uy_r=np.transpose(defoy)
		Vreac_y=np.dot(Mg,uy_r)

		print("deformaciones en z")
		print(uz_r)
		print("Reacciones en xz")
		print(Vreac_z)

		print("deformaciones en y")
		print(uy_r)
		print("Reacciones en xy")
		print(Vreac_y)

	else:
		messagebox.showwarning(message="El sistema es inestable, revisar apoyos o propiedades del material", title="Atención")


#-----------------------------------------------------Gráficas desplazamientos iniciales-----------------------------------
def graf_despini():
	global uz_r,uy_r,d,Lon_r,nelem,yperm,Vdef_p,d
	estado=0
	Lon_r=np.zeros([len(L)])+L
	sp=0
	graf_desplazamientos(uy_r,d,sp,estado)
	sp=1
	graf_desplazamientos(uz_r,d,sp,estado)

	'Tabla de resultados'
	col_x=np.zeros(nelem+1)
	col_y=np.zeros(nelem+1)
	col_z=np.zeros(nelem+1)
	col_res=np.zeros(nelem+1)
	col_thetay=np.zeros(nelem+1)
	col_thetaz=np.zeros(nelem+1)
	col_thetay=np.zeros(nelem+1)
	col_thetares=np.zeros(nelem+1)
	col_perm=np.ones(nelem+1)*yperm
	col_d=np.insert(d,nelem,d[-1])

	j=0
	for i in range(nelem+1):
		'Desplazamientos lineales'
		col_x[i]=uy_r[j]
		col_y[i]=uy_r[j+1]
		col_z[i]=uz_r[j+1]
		col_res[i]=(uy_r[j]**2+uy_r[j+1]**2+uz_r[j+1]**2)**0.5
		'Desplazamientos angulares'
		col_thetay[i]=uy_r[j+2]
		col_thetaz[i]=uz_r[j+2]
		col_thetares[i]=(uy_r[j+2]**2+uz_r[j+2]**2)**0.5
		j=j+3

	df_lin1 = pd.DataFrame({"Diámetro":np.round(col_d,decimals=2),"x":np.round(col_x,decimals=4),"y":np.round(col_y,decimals=4),"z":np.round(col_z,decimals=4),
		"Resultante": np.round(col_res,decimals=4),"Permisible":np.round(col_perm,decimals=4)})

	table_ini.delete('1.0', END)
	table_ini.insert(tk.INSERT, "Desplazamiento lineal [mm] \n")
	table_ini.insert(tk.INSERT, df_lin1.to_string())
	table_ini.insert(tk.INSERT, "\n ")

	df_ang1 = pd.DataFrame({"Diámetro":np.round(col_d,decimals=2),"xy":np.round(col_thetay,decimals=4),"xz":np.round(col_thetaz,decimals=4),
		"Resultante":np.round(col_thetares,decimals=4),"Permisible":np.round(Vdef_p,decimals=4)})
	table_ini.insert(tk.INSERT, "\n Desplazamiento angular [rad] \n")
	table_ini.insert(tk.INSERT, df_ang1.to_string())
	table_ini.insert(tk.INSERT, "\n")

#-----------------------------------------------------Gráficas desplazamientos finales-------------------------------------
def graf_despfin():
	global uz_r,uy_r,d,Lon_r
	estado=1
	Lon_r=np.zeros([len(L)])+L
	sp=0
	graf_desplazamientos(uy_r,d,sp,estado)
	sp=1
	graf_desplazamientos(uz_r,d,sp,estado)

	'Tabla de resultados'
	col_x=np.zeros(nelem+1)
	col_y=np.zeros(nelem+1)
	col_z=np.zeros(nelem+1)
	col_res=np.zeros(nelem+1)
	col_thetay=np.zeros(nelem+1)
	col_thetaz=np.zeros(nelem+1)
	col_thetay=np.zeros(nelem+1)
	col_thetares=np.zeros(nelem+1)
	col_perm=np.ones(nelem+1)*yperm
	col_d=np.insert(d,nelem,d[-1])

	j=0
	for i in range(nelem+1):
		'Desplazamientos lineales'
		col_x[i]=uy_r[j]
		col_y[i]=uy_r[j+1]
		col_z[i]=uz_r[j+1]
		col_res[i]=(uy_r[j]**2+uy_r[j+1]**2+uz_r[j+1]**2)**0.5
		'Desplazamientos angulares'
		col_thetay[i]=uy_r[j+2]
		col_thetaz[i]=uz_r[j+2]
		col_thetares[i]=(uy_r[j+2]**2+uz_r[j+2]**2)**0.5
		j=j+3

	df_lin2 = pd.DataFrame({"Diámetro":np.round(col_d,decimals=2),"x":np.round(col_x,decimals=4),"y":np.round(col_y,decimals=4),"z":np.round(col_z,decimals=4),
		"Resultante": np.round(col_res,decimals=4),"Permisible":np.round(col_perm,decimals=4)})
	table_fin.insert(tk.INSERT, "Desplazamiento lineal [mm] \n")
	table_fin.insert(tk.INSERT, df_lin2.to_string())
	table_fin.insert(tk.INSERT, "\n ")

	df_ang1 = pd.DataFrame({"Diámetro":np.round(col_d,decimals=2),"xy":np.round(col_thetay,decimals=4),"xz":np.round(col_thetaz,decimals=4),
		"Resultante":np.round(col_thetares,decimals=4),"Permisible":np.round(Vdef_p,decimals=4)})
	table_fin.insert(tk.INSERT, "\n Desplazamiento angular [rad] \n")
	table_fin.insert(tk.INSERT, df_ang1.to_string())
	table_fin.insert(tk.INSERT, "\n")



#----------------------------------------------------- función para vector desplazamiento --------------------------------------
def graf_desplazamientos(u,d,sp,estado):
	global nelem,E,Lon_r
	I=np.pi*d**4/64
	j=0
	val_x=[]
	val_y=[]
	for i in range(nelem):
		fact=np.dot(np.linalg.inv([[Lon_r[i]**3/6,Lon_r[i]**2/2,Lon_r[i],1],[Lon_r[i]**2/2,Lon_r[i],1,0],[Lon_r[i+1]**3/6,Lon_r[i+1]**2/2,Lon_r[i+1],1],
			[Lon_r[i+1]**2/2,Lon_r[i+1],1,0]]),[E[i]*I[i]*u[j+1],E[i]*I[i]*u[j+2],E[i]*I[i]*u[j+4],E[i]*I[i]*u[j+5]])
		j=j+3
		print('factores=',fact)
		#x=np.arange(float(Lon_r[i]),float(Lon_r[i+1])+0.01,0.1)
		x=np.linspace(float(Lon_r[i]),float(Lon_r[i+1]),500)
		fun_desp=lambda x: ((fact[0]*x**3)/6+(fact[1]*x**2)/2+fact[2]*x+fact[3])/(E[i]*I[i])
		graf_desp=fun_desp(x)

		val_x=np.append(val_x,x)
		val_y=np.append(val_y,graf_desp)
		'Lineas de color'
		points = np.array([val_x,val_y]).T.reshape(-1, 1, 2)
		segments = np.concatenate([points[:-1], points[1:]], axis=1)
		norm = plt.Normalize(0,max(abs(val_y.min()),abs(val_y.max())))
		lc = LineCollection(segments, cmap='jet', norm=norm)
		# Set the values used for colormapping
		lc.set_array(abs(val_y))
		lc.set_linewidth(2)
		'Gráfica de desplazamientos'
		if estado==0:
			axd1[sp].plot(x,graf_desp)
			axd1[sp].annotate("{:.4f}".format(abs(graf_desp[0])),(L[i],graf_desp[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			axd1[sp].annotate("{:.4f}".format(abs(graf_desp[-1])),(L[i+1],graf_desp[-1]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			
		elif estado==1:
			axd2[sp].plot(x,graf_desp,color="#3D5A73")
			axd2[sp].annotate("{:.4f}".format(abs(graf_desp[0])),(L[i],graf_desp[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			axd2[sp].annotate("{:.4f}".format(abs(graf_desp[-1])),(L[i+1],graf_desp[-1]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
		else:
			axray[sp].plot(x,graf_desp,color="#3D5A73")
			axray[sp].annotate("{:.4f}".format(abs(graf_desp[0])),(L[i],graf_desp[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)
			axray[sp].annotate("{:.4f}".format(abs(graf_desp[-1])),(L[i+1],graf_desp[-1]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='center',size=9)


		print('función=',graf_desp)

	if estado==0:
		line = axd1[sp].add_collection(lc)
		figd1.colorbar(line, ax=axd1[sp])
	elif estado==1:
		line = axd2[sp].add_collection(lc)
		figd2.colorbar(line, ax=axd2[sp])
	else:
		line = axray[sp].add_collection(lc)
		figray.colorbar(line, ax=axray[sp])
	canvas_d1.draw()
	canvas_d2.draw()

#--------------------------------------------------- canvas desplazamientos -----------------------------------------------------


#-------------------------------- Figuras para gráficas desplazamiento inicial ---------------------------------------------------
def fig_desp1():
	global figd1,axd1,canvas_d1
	'Figuras módulo datos'
	canvas_desp1 = tk.Canvas(frame21)
	scrollbar = ttk.Scrollbar(frame21, orient="vertical", command=canvas_desp1.yview)
	scrollable_frame = ttk.Frame(canvas_desp1)

	scrollable_frame.bind(
    	"<Configure>",
    	lambda e: canvas_desp1.configure(
        	scrollregion=canvas_desp1.bbox("all")
    	)
	)

	canvas_desp1.create_window((0, 0), window=scrollable_frame, anchor="nw")
	canvas_desp1.configure(yscrollcommand=scrollbar.set,width="530",heigh="271")
	t=np.arange(0,lt,0.5)
	y=np.ones(len(t))*0
	plt.style.use("seaborn-v0_8-white")
	figd1,axd1=plt.subplots(2,1,dpi=90,figsize=(6,6),facecolor="white") 
	axd1[0].set_title("Desplazamientos iniciales y [mm]",color="black",fontsize="10",position=(0.19,0.85))
	axd1[0].xaxis.grid() 
	#axd1[0].set_yticklabels([])
	axd1[0].set_facecolor("white")
	axd1[0].set_xlabel("Eje x",color="black",size=10)
	axd1[0].set_ylabel("Eje y",color="black",size=10)
	axd1[0].axhline(linewidth=2,color="w")
	axd1[0].plot(t,y,color="black")

	axd1[1].set_title("Desplazamientos iniciales z [mm]",color="black",fontsize="10",position=(0.19,0.85))
	axd1[1].xaxis.grid() 
	#axd1[1].set_yticklabels([]) 
	axd1[1].set_facecolor("white")
	axd1[1].set_xlabel("Eje x",color="black",size=10)
	axd1[1].set_ylabel("Eje z",color="black",size=10)
	axd1[1].axhline(linewidth=2,color="w")
	axd1[1].plot(t,y,color="black")

	figd1.tight_layout()
	canvas_d1=FigureCanvasTkAgg(figd1,master=scrollable_frame)
	canvas_d1.draw()
	# creating the Matplotlib toolbar
	toolbar = NavigationToolbar2Tk(canvas_d1)
	toolbar.update()
	canvas_d1.get_tk_widget().pack(side=tk.TOP,fill=tk.BOTH,expand=1)
	canvas_desp1.pack(side="left", fill="both", expand=True)
	scrollbar.pack(side="right", fill="y")

#------------------------------- Figuras gráfico desplazamiento final------------------------------------------------------------------

def fig_desp2():
	global figd2,axd2,canvas_d2
	'Figuras módulo datos'
	canvas_desp2 = tk.Canvas(frame22)
	scrollbar = ttk.Scrollbar(frame22, orient="vertical", command=canvas_desp2.yview)
	scrollable_frame = ttk.Frame(canvas_desp2)

	scrollable_frame.bind(
    	"<Configure>",
    	lambda e: canvas_desp2.configure(
        	scrollregion=canvas_desp2.bbox("all")
    	)
	)

	canvas_desp2.create_window((0, 0), window=scrollable_frame, anchor="nw")
	canvas_desp2.configure(yscrollcommand=scrollbar.set,width="530",heigh="271")
	t=np.arange(0,lt,0.5)
	y=np.ones(len(t))*0
	plt.style.use("seaborn-v0_8-white")
	figd2,axd2=plt.subplots(2,1,dpi=90,figsize=(6,6),facecolor="white") 
	axd2[0].set_title("Desplazamientos finales y [mm]",color="black",fontsize="10",position=(0.19,0.85))
	axd2[0].xaxis.grid() 
	#axd2[0].set_yticklabels([])
	axd2[0].set_facecolor("white")
	axd2[0].set_xlabel("Eje x",color="black",size=10)
	axd2[0].set_ylabel("Eje y",color="black",size=10)
	axd2[0].axhline(linewidth=2,color="w")
	axd2[0].plot(t,y,color="black")

	axd2[1].set_title("Desplazamientos finales z [mm]",color="black",fontsize="10",position=(0.19,0.85))
	axd2[1].xaxis.grid() 
	#axd2[1].set_yticklabels([]) 
	axd2[1].set_facecolor("white")
	axd2[1].set_xlabel("Eje x",color="black",size=10)
	axd2[1].set_ylabel("Eje z",color="black",size=10)
	axd2[1].axhline(linewidth=2,color="w")
	axd2[1].plot(t,y,color="black")

	figd2.tight_layout()
	canvas_d2=FigureCanvasTkAgg(figd2,master=scrollable_frame)
	canvas_d2.draw()
	# creating the Matplotlib toolbar
	toolbar = NavigationToolbar2Tk(canvas_d2)
	toolbar.update()
	canvas_d2.get_tk_widget().pack(side=tk.TOP,fill=tk.BOTH,expand=1)
	canvas_desp2.pack(side="left", fill="both", expand=True)
	scrollbar.pack(side="right", fill="y")






#---------------------------------------------------- FUNCIONES MÓDULO DE RESONANCIA ---------------------------------------------------
def lien_ray():
	global figray,axray,canvasr
	'Figuras módulo datos'
	canvas_ray = tk.Canvas(frame32)
	scrollbar = ttk.Scrollbar(frame32, orient="vertical", command=canvas_ray.yview)
	scrollable_frame = ttk.Frame(canvas_ray)

	scrollable_frame.bind(
    	"<Configure>",
    	lambda e: canvas_ray.configure(
        	scrollregion=canvas_ray.bbox("all")
    	)
	)

	canvas_ray.create_window((0, 0), window=scrollable_frame, anchor="nw")
	canvas_ray.configure(yscrollcommand=scrollbar.set,width="530",heigh="575")
	t=np.arange(0,lt,0.5)
	y=np.ones(len(t))*0
	plt.style.use("seaborn-v0_8-white")
	figray,axray=plt.subplots(2,1,dpi=90,figsize=(6,5.75),facecolor="white") 
	axray[0].set_title("Peso de elementos [N]",color="black",fontsize="10",position=(0.13,0.85))
	axray[0].xaxis.grid() 
	#axray[0].set_yticklabels([])
	axray[0].set_facecolor("white")
	axray[0].set_xlabel("Eje x",color="black",size=10)
	axray[0].set_ylabel("Eje y",color="black",size=10)
	axray[0].axhline(linewidth=2,color="w")
	axray[0].plot(t,y,color="black")

	axray[1].set_title("Deformaciones [mm]",color="black",fontsize="10",position=(0.12,0.85))
	axray[1].xaxis.grid() 
	#axray[1].set_yticklabels([]) 
	axray[1].set_facecolor("white")
	axray[1].set_xlabel("Eje x",color="black",size=10)
	axray[1].set_ylabel("Eje y",color="black",size=10)
	axray[1].axhline(linewidth=2,color="w")
	axray[1].plot(t,y,color="black")

	figray.tight_layout()
	canvasr=FigureCanvasTkAgg(figray,master=scrollable_frame)
	canvasr.draw()
	# creating the Matplotlib toolbar
	toolbar = NavigationToolbar2Tk(canvasr)
	toolbar.update()
	canvasr.get_tk_widget().pack(side=tk.TOP,fill=tk.BOTH,expand=1)
	canvas_ray.pack(side="left", fill="both", expand=True)
	scrollbar.pack(side="right", fill="y")


def draw():
	global L,Vpeso
	for i in range(len(L)):
		axray[0].plot(L[i],0,"o",ms=5,mfc="k",mec="k") 
		axray[1].plot(L[i],0,"o",ms=5,mfc="k",mec="k") 
		if Vpeso[i]!=0:
			axray[0].annotate("{:.2f}".format(abs(Vpeso[i])), (L[i],0), xycoords='data', xytext=(0,45),
				textcoords='offset points',arrowprops=dict(arrowstyle="->",color='#3D5A73',lw=2),horizontalalignment='center', 
				verticalalignment='bottom')
	canvasr.draw()


def llamar_ray():
	global L,defo,nelem,El,E,Vpeso,d,estado
	estado=31
	sp=1
	Vpeso_ray=np.zeros(len(Vpeso))
	Vpeso_ray=Vpeso_ray+Vpeso
	for i in range(nelem+1):
		Vpeso_ray=np.insert(Vpeso_ray,i*3,0)
		Vpeso_ray=np.insert(Vpeso_ray,i*3+2,0)
	print("Vpeso_ray=",Vpeso_ray)
	y_Ray,nc1,peso_ray=Rayleigh(E,nelem,El,d,defo,Vpeso_ray)
	graf_desplazamientos(y_Ray,d,sp,estado)
	canvasr.draw()

	'Tabla de resultados'
	col_y=np.zeros(nelem+1)
	col_peso=np.zeros(nelem+1)
	col_thetay=np.zeros(nelem+1)
	j=0
	for i in range(nelem+1):
		'Desplazamientos lineales/peso'
		col_y[i]=y_Ray[j+1]
		col_peso[i]=peso_ray[j+1]
		'Desplazamientos angulares'
		col_thetay[i]=uy_r[j+2]
		j=j+3

	table_ray.delete('1.0', END)
	df_lin3 = pd.DataFrame({"Fuerzas":np.round(col_peso,decimals=2),"y":np.round(col_y,decimals=4),
		u'\u03B8': np.round(col_thetay,decimals=4)})
	table_ray.insert(tk.INSERT, "Desplazamiento lineal Rayleigh-Ritz [mm] \n")
	table_ray.insert(tk.INSERT, df_lin3.to_string())
	table_ray.insert(tk.INSERT, "\n ")

	table_ray.insert(tk.INSERT, "\n V. Rayleigh-Ritz [rpm] :")
	table_ray.insert(tk.INSERT, str(np.round(nc1,decimals=2)))
	table_ray.insert(tk.INSERT, "\n")

	'Gráfica'
	valx=np.arange(0,L[-1],5)
	valy_op=np.ones([len(valx)])*(n*60/(2*np.pi))

	valy=np.ones(len(valx))*nc1
	plot1.plot(valx,valy_op,color="black")
	plot1.annotate("Operación",(L[0],valy_op[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="#28403D",color="white",ha='left',size=9)
	plot1.plot(valx,valy,color="red")
	plot1.annotate("Rayleigh-Ritz",(L[0],valy[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="red",color="white",ha='left',size=9)
	canvasvc.draw()

def llamar_dun():
	global L,defo,nelem,El,E,Vpeso,d,estado
	Vpeso_dun=np.zeros(len(Vpeso))
	Vpeso_dun=Vpeso_dun+Vpeso
	for i in range(nelem+1):
		Vpeso_dun=np.insert(Vpeso_dun,i*3,0)
		Vpeso_dun=np.insert(Vpeso_dun,i*3+2,0)
	print("Vpeso_dun=",Vpeso_dun)
	y_dun,nc2=Dunkerley(E,nelem,El,d,defo,Vpeso_dun)
	y_dun=np.array(y_dun)

	'Tabla de resultados'
	table_ray.insert(tk.INSERT, "\n ")
	table_ray.insert(tk.INSERT, "Desplazamiento lineal Dunkerley [mm] \n")

	for i in range(len(y_dun[:,0])):
		df_lin3 = pd.DataFrame({"peso "+str(i):np.round(y_dun[i,:],decimals=4)})
		table_ray.insert(tk.INSERT, df_lin3.to_string())
		table_ray.insert(tk.INSERT, "\n")

	table_ray.insert(tk.INSERT, "\n V. Dunkerley [rpm] :")
	table_ray.insert(tk.INSERT, str(np.round(nc2,decimals=2)))
	table_ray.insert(tk.INSERT, "\n")

	'Gráfica'
	valx=np.arange(0,L[-1],5)
	valy=np.ones(len(valx))*nc2
	plot1.plot(valx,valy,color="red")
	plot1.annotate("Dunkerley",(L[0],valy[0]),textcoords=("offset points"),xytext=(0,0),backgroundcolor="red",color="white",ha='left',size=9)
	canvasvc.draw()




def lien_vel():
	global canvasvc,plot1
	#fig = Figure(figsize = (4, 3), dpi = 100)
	# list of squares
	x=np.arange(0,lt,5)
	y=np.zeros(len(x))
	# adding the subplot
	plt.style.use("seaborn-v0_8-white")
	fig,plot1=plt.subplots(1,1,dpi=90,figsize=(4.2,3.5),facecolor="white") 
	plot1.set_title("Velocidades críticas [rpm]",color="black",fontsize="10",position=(0.24,0.85))
	plot1.set_xticklabels([])
	# plotting the graph
	plot1.plot(x,y,color="white")
	# creating the Tkinter canvas
	# containing the Matplotlib figure
	canvasvc = FigureCanvasTkAgg(fig, master = frame34)  
	canvasvc.draw()
	# placing the canvasvc on the Tkinter window
	canvasvc.get_tk_widget().pack()
	# creating the Matplotlib toolbar
	#toolbar = NavigationToolbar2Tk(canvasvc, frame34)
	#toolbar.update()
	# placing the toolbar on the Tkinter window
	#canvasvc.get_tk_widget().pack()


#---------------------------------------------------------BARRA DE MENU---------------------------------------------------------------
'Barra de menú'
barramenu=Menu(raiz)
raiz.config(menu=barramenu)
archivo=Menu(barramenu,tearoff=0)
archivo.add_command(label="Nuevo",command=nuevo)
archivo.add_command(label="Abrir",command=abrirfichero)
archivo.add_command(label="Guardar",command=guardarfichero)
archivo.add_separator()
archivo.add_command(label="Cerrar")
archivo.add_command(label="Salir",command=confirmar)

# herramientas=Menu(barramenu,tearoff=0)
# herramientas.add_command(label="Resistencia")
# herramientas.add_command(label="Rigidez")
# herramientas.add_command(label="Vigas")

ayuda=Menu(barramenu,tearoff=0)
ayuda.add_command(label="Acerca de",command=acercade)
barramenu.add_cascade(label="Archivo",menu=archivo)
#barramenu.add_cascade(label="Herramientas",menu=herramientas)
barramenu.add_cascade(label="Ayuda",menu=ayuda)


#------------------------------------------- VENTANA DATOS----------------------------------------------------------
'Barra de engranes'
frame1=Frame(pes0)
frame1.pack(side=tk.TOP,fill="x",expand="False")
frame1.config(bd=0,relief="ridge",bg="white")

'Frame de datos'
fdat=Frame(pes0)
fdat.pack()
fdat.config(width="300",heigh="617")
fdat.place_forget()
def showfdat(event=None):
	fdat.place(x=0,y=25)

'DATOS'
tit1=Label(fdat,text="Datos",fg="white")
tit1.config(width="42",heigh="0",bg="#3D5A73")
tit1.place(x=0,y=0)
'longitud'
Label(fdat,text="Longitud").place(x=25,y=50)
Label(fdat,text="[mm]").place(x=240,y=50)
long1=Entry(fdat,textvariable=longi)
long1.place(x=100,y=50)
long1.config(justify="center")
'velocidad angular'
Label(fdat,text="Vel. ang.").place(x=25,y=100)
Label(fdat,text="[rpm]").place(x=240,y=100)
nan1=Entry(fdat,textvariable=vang)
nan1.place(x=100,y=100)
nan1.config(justify="center")


'PROPIEDADES DEL MATERIAL'
tit2=Label(fdat,text="Propiedades del material",fg="white")
tit2.config(width="42",heigh="0",bg="#3D5A73")
tit2.place(x=0,y=150)
'Módulo de Young'
Label(fdat,text="E").place(x=25,y=200)
Label(fdat,text="[MPa]").place(x=240,y=200)
ME1=Entry(fdat,textvariable=E_cont)
ME1.place(x=100,y=200)
ME1.config(justify="center")
'Límite de fluencia'
Label(fdat,text="Sy").place(x=25,y=225)
Label(fdat,text="[MPa]").place(x=240,y=225)
Sy1=Entry(fdat,textvariable=Sy_cont)
Sy1.place(x=100,y=225)
Sy1.config(justify="center")
'Esfuerzo último'
Label(fdat,text="Sut").place(x=25,y=250)
Label(fdat,text="[MPa]").place(x=240,y=250)
Sut1=Entry(fdat,textvariable=Sut_cont)
Sut1.place(x=100,y=250)
Sut1.config(justify="center")
'Material'
Label(fdat,text="  Selección material   ",bg="#455559",fg="white").place(x=25,y=300)
combo2 = ttk.Combobox(fdat,width=17,values=["AISI 1020 HR", "AISI 1020 CD", "AISI 1030 HR", "AISI 1030 CD",
	"AISI 1035 HR","AISI 1035 CD","AISI 1040 HR","AISI 1040 CD","AISI 1045 HR","AISI 1045 CD","AISI 1050 HR",
	"AISI 1050 CD"])
combo2.bind("<<ComboboxSelected>>",prop_mat)
combo2.place(x=150, y=300)
'Condición ka'
Label(fdat,text=" Acabado superficial ",bg="#455559",fg="white").place(x=25,y=325)
combo = ttk.Combobox(fdat,width=17,values=["Maquinado", "Laminado en frío", "Laminado en caliente", "Salido de forja"])
combo.bind("<<ComboboxSelected>>", fun_ka)
combo.place(x=150, y=325)


'Parámetros de diseño'
tit03=Label(fdat,text="Parámetros de diseño",fg="white")
tit03.config(width="42",heigh="0",bg="#3D5A73")
tit03.place(x=0,y=375)
Label(fdat,text=" Factor de seguridad ",bg="#455559",fg="white").place(x=25,y=450)
saf_face=Entry(fdat)
saf_face.place(x=150,y=450)
saf_face.config(justify="center")
Label(fdat,text="      Confiabilidad       ",bg="#455559",fg="white",anchor="center").place(x=25,y=500)
combo3 = ttk.Combobox(fdat,width=17,values=["50%", "90%", "95%", "99%","99.9%","99.99%","99.999%","99.9999%"])
combo3.bind("<<ComboboxSelected>>")
combo3.place(x=150, y=500)

def combo_elementos(elem):
	global combo4
	combo4 = ttk.Combobox(frame1,width=17,values=elem)
	combo4['state']='readonly'
	combo4.bind("<<ComboboxSelected>>",UPDATE_BDSHAFIB)
	combo4.grid(row=0, column=9,padx=390)


'Frame gráfica'
fgra=ttk.Frame(pes0)
fgra.pack()
fgra.config(width="650",heigh="617")
fgra.place(x=300,y=25)
#------------------------------------------------------ MÓDULO RESISTENCIA--------------------------------------------------------
'Frame gráfica'
frame11=Frame(pes1)
frame11.pack()
frame11.config(width="550",heigh="617",bg="white")
frame11.place(x=0,y=0)

'Frame tabla resultados'
frame12=Frame(pes1)
frame12.pack()
frame12.config(width="395",heigh="300",bg="white")
frame12.place(x=555,y=0)
tit12=Label(frame12,text="Diámetros calculados",fg="white")
tit12.pack(fill=tk.X,expand=True)
tit12.config(width="55",heigh="0",bg="#3D5A73")
tit12.grid(row=0,columnspan=4)
b12=Button(frame12,bg='#2F3D40',fg="white",text="  Iterar  ",command=fun_itres)
b12.config(width="10",heigh="0")
b12.grid(row=3,column=0)
b13=Button(frame12,bg='#2F3D40',fg="white",text="Graficar d1",command=Mdforit1)
b13.config(width="10",heigh="0")
b13.grid(row=3,column=1)
b14=Button(frame12,bg='#2F3D40',fg="white",text="Graficar df",command=Mdforit2)
b14.config(width="10",heigh="0")
b14.grid(row=3,column=2)

'Text para tabla'
table = tk.Text(frame12,width="46",heigh="14",bg="white",wrap="none")
textVsb = tk.Scrollbar(frame12, orient="vertical", command=table.yview)
textHsb = tk.Scrollbar(frame12, orient="horizontal", command=table.xview)
table.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
table.grid(row=1, columnspan=3, sticky="nsew")
textVsb.grid(row=1, column=3, sticky="ns")
textHsb.grid(row=2, columnspan=3, sticky="ew")

'Frame gráfica diámetros'
frame13=Frame(pes1)
frame13.pack()
frame13.config(width="395",heigh="300",bg="white")
frame13.place(x=555,y=300)
tit12=Label(frame13,text="Configuración calculada",fg="white")
tit12.pack(fill=tk.X,expand=True)
tit12.config(width="55",heigh="0",bg="#3D5A73")
tit12.grid(row=0,columnspan=2)

'Canvas para eje'
canvas_eje = Canvas(frame13,width=390, height=280, bg='white')
canvas_eje.grid(row=1,column=0)



#--------------------------------------------------------- MÓDULO DE RIGIDEZ -----------------------------------------------------

'título desplazamientos iniciales'
tit21=Label(pes2,text="Desplazamientos iniciales",fg="white")
tit21.pack(fill=tk.X,expand=True)
tit21.config(width="78",heigh="0",bg="#182625")
tit21.place(x=0,y=0)
'Frame gráfica desplazamientos iniciales'
frame21=Frame(pes2)
frame21.pack()
frame21.config(width="552",heigh="278",bg="white")
frame21.place(x=0,y=23)
'Título desplazamientos finales'
tit22=Label(pes2,text="Desplazamientos finales",fg="white")
tit22.pack(fill=tk.X,expand=True)
tit22.config(width="78",heigh="0",bg="#182625")
tit22.place(x=0,y=301)
'Frame gráfica desplazamientos finales'
frame22=Frame(pes2)
frame22.pack()
frame22.config(width="552",heigh="278",bg="white")
frame22.place(x=0,y=324)
'Frame tabla resultados iniciales'
frame23=Frame(pes2)
frame23.pack()
frame23.config(width="395",heigh="300")
frame23.place(x=555,y=0)
'Título resultado desplazamientos iniciales'
tit23=Label(frame23,text="Desplazamientos iniciales",fg="white")
tit23.pack(fill=tk.X,expand=True)
tit23.config(width="55",heigh="0",bg="#3D5A73")
tit23.grid(row=0,columnspan=3)
'Botones'
b22=Button(frame23,bg='#2F3D40',fg="white",text="Desp. inicial",command=lambda:[rigidez_ini()])
b22.config(width="12",heigh="0")
b22.grid(row=3,column=0)
b23=Button(frame23,bg='#2F3D40',fg="white",text="Resolver",command=lambda:[rigidez_fin()])
b23.config(width="12",heigh="0")
b23.grid(row=3,column=1)

'Text para tabla desplazamientos iniciales'
table_ini = tk.Text(frame23,width="46",heigh="14",bg="white",wrap="none")
textVsb = tk.Scrollbar(frame23, orient="vertical", command=table_ini.yview)
textHsb = tk.Scrollbar(frame23, orient="horizontal", command=table_ini.xview)
table_ini.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
table_ini.grid(row=1, columnspan=2, sticky="nsew")
textVsb.grid(row=1, column=2, sticky="ns")
textHsb.grid(row=2, columnspan=2, sticky="ew")

'Frame tabla resultados finales'
frame24=Frame(pes2)
frame24.pack()
frame24.config(width="395",heigh="300",bg="white")
frame24.place(x=555,y=300)
'Título resultado desplazamientos finales'
tit24=Label(frame24,text="Desplazamientos finales",fg="white")
tit24.pack(fill=tk.X,expand=True)
tit24.config(width="55",heigh="0",bg="#3D5A73")
tit24.grid(row=0,columnspan=2)
'Text para tabla desplazamientos finales'
table_fin = tk.Text(frame24,width="46",heigh="16",bg="white",wrap="none")
textVsb = tk.Scrollbar(frame24, orient="vertical", command=table_fin.yview)
textHsb = tk.Scrollbar(frame24, orient="horizontal", command=table_fin.xview)
table_fin.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
table_fin.grid(row=1, column=0, sticky="nsew")
textVsb.grid(row=1, column=1, sticky="ns")
textHsb.grid(row=2, columnspan=2, sticky="ew")



#------------------------------------------------------- MÓDULO RESONANCIA--------------------------------------------------------
'Barra de engranes'
frame31=Frame(pes3)
frame31.pack(side=tk.TOP,fill="x",expand="False")
frame31.config(bd=0,relief="ridge")
frame31.config(heigh="25")
b31=Button(frame31,bg='#2F3D40',fg="white",text="Desde rigidez",command=lambda:[draw()])
b31.config(width="12",heigh="0")
b31.grid(row=0,column=0)
# b32=Button(frame31,bg='#2F3D40',fg="white",text="Nuevo")
# b32.config(width="12",heigh="0")
# b32.grid(row=0,column=1,padx=1)
tit33=Label(pes3,text="Desplazamientos Rayleigh-Ritz",fg="white")
tit33.pack(fill=tk.X,expand=True)
tit33.config(width="78",heigh="0",bg="#182625")
tit33.place(x=0,y=29)

'Frame gráfica'
frame32=Frame(pes3)
frame32.pack()
frame32.config(width="552",heigh="555",bg="white")
frame32.place(x=0,y=50)

'Frame tabla resultados'
frame33=Frame(pes3)
frame33.pack()
frame33.config(width="395",heigh="300")
frame33.place(x=555,y=0)
tit31=Label(frame33,text="Velocidades críticas",fg="white")
tit31.pack(fill=tk.X,expand=True)
tit31.config(width="55",heigh="0",bg="#3D5A73")
tit31.grid(row=0,columnspan=3)
b33=Button(frame33,bg='#2F3D40',fg="white",text="V. Rayleigh-Ritz",command=lambda:[lien_vel(),llamar_ray()])
b33.config(width="14",heigh="0")
b33.grid(row=3,column=0)
b34=Button(frame33,bg='#2F3D40',fg="white",text="V. Dunkerley",command=llamar_dun)
b34.config(width="14",heigh="0")
b34.grid(row=3,column=1)

'Text para tabla de velocidades críticas'
table_ray = tk.Text(frame33,width="46",heigh="14",bg="white",wrap="none")
textVsb = tk.Scrollbar(frame33, orient="vertical", command=table_ray.yview)
textHsb = tk.Scrollbar(frame33, orient="horizontal", command=table_ray.xview)
table_ray.configure(yscrollcommand=textVsb.set, xscrollcommand=textHsb.set)
table_ray.grid(row=1, columnspan=2, sticky="nsew")
textVsb.grid(row=1, column=2, sticky="ns")
textHsb.grid(row=2, columnspan=3, sticky="ew")

'Frame gráfica veocidades críticas'
frame34=Frame(pes3)
frame34.pack()
frame34.config(width="395",heigh="300",bg="white")
frame34.place(x=555,y=300)
#canvas_vel = Canvas(frame34,width=390, height=280, bg='white')
#canvas_vel.grid(row=1,column=0)




#--------------------------------------------------------- BOTONES ---------------------------------------------------------------
bnuevo=Button(frame1,width=25,image=new,command=nuevo,bg="white")
bnuevo.grid(row=0,column=0,padx=1)
bapoyof=Button(frame1,width=25,image=apoyof,command=apoyo1,bg="white")
bapoyof.grid(row=0,column=1)
bapoyom=Button(frame1,width=25,image=apoyom,command=apoyo2,bg="white")
bapoyom.grid(row=0,column=2)
berecto=Button(frame1,width=25,image=erecto,command=enrecto,bg="white")
berecto.grid(row=0,column=3)
behelicoidal=Button(frame1,width=25,image=ehelicoidal,command=enhelicoidal,bg="white")
behelicoidal.grid(row=0,column=4)
beconico=Button(frame1,width=25,image=econico,command=enconico,bg="white")
beconico.grid(row=0,column=5)
bpolea=Button(frame1,width=25,image=polea,command=poleai,bg="white")
bpolea.grid(row=0,column=6)
bpuntual=Button(frame1,width=25,image=puntual,command=puntuali,bg="white")
bpuntual.grid(row=0,column=7)
runn=Button(frame1,width=10,text=" Ejecutar ",bg="#28403D",fg="white",command=lambda:[run(),cuerpolibre(),cortante(),flector(),momentopunto(),diam_resistencia()])
def showrun(event=None):
	runn.grid(row=0,column=8,padx=50)


def on_closing():
    if messagebox.askokcancel("Salir", "¿Desea salir de la aplicación?"):
    	try:
    		miConexion=sqlite3.connect("Elementos.db")
    		miCursor=miConexion.cursor()
    		miCursor.execute('DELETE FROM ELEMENTOS;',);
    		miConexion.commit()
    		miConexion.close()
    	except:
    		'none'
    	finally:
    		raiz.destroy()

raiz.protocol("WM_DELETE_WINDOW", on_closing)

raiz.mainloop()

