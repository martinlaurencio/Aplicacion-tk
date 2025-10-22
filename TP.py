import tkinter as tk

ventana= tk.Tk()
ventana.title('Carabook')
ventana.geometry('300x500')
ventana.resizable(False,False)

etiqueta = tk.Label(ventana, text='ingresar usuario')
etiqueta.pack()

ingresar_usuario= tk.Entry(ventana)
ingresar_usuario.pack()
etiqueta_dos= tk.Label(ventana,text='ingresar contraseña')
etiqueta_dos.pack()
ingresar_contrasenia= tk.Entry(ventana)
ingresar_contrasenia.pack()
usuario_correcto= 'admin'
clave_correcta= '1234'
def iniciarsesion():
   usuario= ingresar_usuario.get()
   contrasenia= ingresar_contrasenia.get()

   if usuario== usuario_correcto and contrasenia== clave_correcta:
    mensajeBienvenida.config(text= "Inicio sesion con exito", Fg = "green")
   else:
     mensajeBienvenida.config(text="Usuario o contraseña Error", fg= "red") 
    




mensajeBienvenida = tk.Label(ventana)
mensajeBienvenida.pack(bady=10)