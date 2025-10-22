import tkinter as tk 

ventana = tk.Tk()
ventana.title('AppTkinter')
ventana.geometry('300x350')
ventana.resizable(False,False)
etiqueta = tk.Label(ventana, text = 'ingresar nombre:')
etiqueta.pack()
ingresar_nombre = tk.Entry (ventana)
ingresar_nombre.pack()
def Saludar():
    nombre = ingresar_nombre.get()
    saludo.config(text=f'Hola {nombre} saludos')

boton = tk.Button(ventana,text= 'saludar',bg='green', command= Saludar)
boton.pack()
saludo = tk.Label (ventana)
saludo.pack()

ventana.mainloop()
