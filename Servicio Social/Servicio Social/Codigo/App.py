from PIL import Image, ImageTk
from tkinter import simpledialog
from tkinter import messagebox
import tkinter as tk
import socket
import csv
import os


class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Login')
        
        # Cargar la imagen y usarla como fondo
        self.bg_image = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Inicio\\Inicio.png")  # Reemplaza con la ruta de tu imagen
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        # Crear un Canvas y colocar la imagen de fondo en él
        self.canvas = tk.Canvas(self, width=self.bg_image.width, height=self.bg_image.height)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        # Cargar una segunda imagen para superponerla
        self.FotoUsuario = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Inicio\\FotoUsuario.png")  # Reemplaza con la ruta de tu imagen superpuesta
        self.FotoUsuario = self.FotoUsuario.resize((200, 200))  # Redimensionar si es necesario
        self.SobrePoner = ImageTk.PhotoImage(self.FotoUsuario)
        self.canvas.create_image(160, 50, image=self.SobrePoner, anchor="nw")  # Posicionar la imagen superpuesta
        # Cargar logotipo de facultad de ingenieria
        self.LogoFI = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Inicio\\FILogo.png")
        self.LogoFI = self.LogoFI.resize((100, 100)) # Redimensionar si es necesario
        self.SobrePonerFI = ImageTk.PhotoImage(self.LogoFI)
        self.canvas.create_image(360, 50, image=self.SobrePonerFI, anchor="nw") # Posicionar imagen superpuesta
        # Cargar logotipo de UNAM
        self.LogoUNAM = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Inicio\\UNAM Logo.png")
        self.LogoUNAM = self.LogoUNAM.resize((100, 100)) # Redimensionar si es necesario
        self.SobrePonerUNAM = ImageTk.PhotoImage(self.LogoUNAM)
        self.canvas.create_image(50, 50, image=self.SobrePonerUNAM, anchor="nw") # Posicionar imagen superpuesta
        # Insertar texto=Administrador, en el Canvas
        texto_Admin = "Administrador"
        self.canvas.create_text(118, 250, anchor="nw", text=texto_Admin, fill="white", font=("Helvetica", 35))
        # Insertar texto=Laboratorio de computacion grafica, en el Canvas
        texto_lab = "Laboratorio de Computación Grafica"
        self.canvas.create_text(100, 310, anchor="nw", text=texto_lab, fill="white", font=("Helvetica", 15))
        # Insertar texto=Nombre, en el Canvas
        texto_Nombre = "Nombre"
        self.canvas.create_text(100, 350, anchor="nw", text=texto_Nombre, fill="white", font=("Helvetica", 15))
        # Insertar texto=Contraseña, en el Canvas
        texto_Contra = "Contraseña"
        self.canvas.create_text(100, 430, anchor="nw", text=texto_Contra, fill="white", font=("Helvetica", 15))
        # Crear campos de entrada para el nombre de usuario y la contraseña
        self.username_input = tk.Entry(self, width=24, font=("Helvetica", 15))  # Cambia el tamaño de la fuente según sea necesario
        self.canvas.create_window(100, 385, anchor="nw", window=self.username_input,width=320, height=40)  # Reemplaza con la posición deseada

        self.password_input = tk.Entry(self, font=("Helvetica", 15), show="*")  # Cambia el tamaño de la fuente según sea necesario
        self.canvas.create_window(100, 470, anchor="nw", window=self.password_input,width=320, height=40)  # Reemplaza con la posición deseada

        # Cargar una imagen y usarla como botón
        self.button_image = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Inicio\\BotonInicio.png")  # Reemplaza con la ruta de tu imagen
        self.button_image = self.button_image.resize((200, 50))  # Redimensionar la imagen a 150x50 píxeles
        self.button_photo = ImageTk.PhotoImage(self.button_image)
        self.login_button = tk.Button(self, image=self.button_photo, command=self.menuPerfil, borderwidth=0, highlightthickness=0)
        self.canvas.create_window(160, 540, anchor="nw", window=self.login_button)  # Reemplaza con la posición deseada
        
        # Establecer el tamaño de la ventana al tamaño de la imagen
        self.geometry(f"{self.bg_image.width}x{self.bg_image.height}")

        # Evitar que la ventana sea redimensionable
        self.resizable(False, False) 

    def menuPerfil(self):
        
        username = self.username_input.get()  # Obtener texto del campo de entrada
        password = self.password_input.get()  # Obtener texto del campo de entrada
        # Lógica de inicio de sesión aquí
        if username == 'admin' and password == 'admin':
            print("Login successful")
            self.username_input.delete(0, "end")
            self.password_input.delete(0, "end")
            self.withdraw() #Oculta la pantalla principal
        else:
            print("Login failed")
            messagebox.showerror("Error de acceso", "Usuario o contraseña incorrectos.")
            self.username_input.delete(0, "end")
            self.password_input.delete(0, "end")
            return

        VentanaMenu = tk.Toplevel(self)
        VentanaMenu.title("Perfil")
        
        # Cargar la imagen de fondo para la nueva ventana
        new_bg_image = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\FondoPerfil.png")  # Reemplaza con la ruta de tu imagen
        new_bg_photo = ImageTk.PhotoImage(new_bg_image)

        # Crear un Canvas y colocar la imagen de fondo en la nueva ventana
        new_canvas = tk.Canvas(VentanaMenu, width=new_bg_image.width, height=new_bg_image.height)
        new_canvas.pack(fill="both", expand=True)
        new_canvas.create_image(0, 0, image=new_bg_photo, anchor="nw")
        
        # Foto de Perfil
        FotoUsuario2 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\FotoUsuario.png")  # Reemplaza con la ruta de tu imagen superpuesta
        FotoUsuarioSobrePoner2 = ImageTk.PhotoImage(FotoUsuario2)
        new_canvas.create_image(40, 115, image=FotoUsuarioSobrePoner2, anchor="nw")  # Posicionar la imagen superpuesta

        # Icono Nombre
        IconoNombre = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\IconoNombre.png")  # Reemplaza con la ruta de tu imagen superpuesta
        IconoNombreSobrePoner = ImageTk.PhotoImage(IconoNombre)
        new_canvas.create_image(250, 140, image=IconoNombreSobrePoner, anchor="nw")  # Posicionar la imagen superpuesta

        # Icono Nodo
        IconoNodo = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\IconoNodo.png")  # Reemplaza con la ruta de tu imagen superpuesta
        IconoNodoSobrePoner = ImageTk.PhotoImage(IconoNodo)
        new_canvas.create_image(248, 190, image=IconoNodoSobrePoner, anchor="nw")  # Posicionar la imagen superpuesta

        # Icono Editar
        IconoEditar = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\IconoEditar.png")  # Reemplaza con la ruta de tu imagen superpuesta
        IconoEditarSobrePoner = ImageTk.PhotoImage(IconoEditar)
        new_canvas.create_image(248, 240, image=IconoEditarSobrePoner, anchor="nw")  # Posicionar la imagen superpuesta

        # Cuadro Nuevo Usuario
        CuadroOpcion0 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\CuadroOpcion.png")  # Reemplaza con la ruta de tu imagen superpuesta
        CuadroOpcionSobrePoner0 = ImageTk.PhotoImage(CuadroOpcion0)
        new_canvas.create_image(30, 310, image=CuadroOpcionSobrePoner0, anchor="nw")  # Posicionar la imagen superpuesta

        # Icono Nuevo Usuario
        IconoCrearUsuario = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\IconoCrearUsuario.png")  # Reemplaza con la ruta de tu imagen superpuesta
        IconoCrearUsuarioSobrePoner = ImageTk.PhotoImage(IconoCrearUsuario)
        new_canvas.create_image(55, 315, image=IconoCrearUsuarioSobrePoner, anchor="nw")  # Posicionar la imagen superpuesta

        # Cuadro Borrar Usuario
        CuadroOpcion1 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\CuadroOpcion.png")  # Reemplaza con la ruta de tu imagen superpuesta
        CuadroOpcionSobrePoner1 = ImageTk.PhotoImage(CuadroOpcion1)
        new_canvas.create_image(30, 390, image=CuadroOpcionSobrePoner1, anchor="nw")  # Posicionar la imagen superpuesta

        # Icono Borrar Usuario
        IconoBorrarUsuario = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\IconoBorrarUsuario.png")  # Reemplaza con la ruta de tu imagen superpuesta
        IconoCrearBorrarSobrePoner = ImageTk.PhotoImage(IconoBorrarUsuario)
        new_canvas.create_image(55, 395, image=IconoCrearBorrarSobrePoner, anchor="nw")  # Posicionar la imagen superpuesta

        # Cuadro Administrar Usuario
        CuadroOpcion2 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\CuadroOpcion.png")  # Reemplaza con la ruta de tu imagen superpuesta
        CuadroOpcionSobrePoner2 = ImageTk.PhotoImage(CuadroOpcion2)
        new_canvas.create_image(30, 470, image=CuadroOpcionSobrePoner2, anchor="nw")  # Posicionar la imagen superpuesta

        # Icono Administrar Usuario
        IconoAdminUsuario = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\IconoAdminUsuario.png")  # Reemplaza con la ruta de tu imagen superpuesta
        IconoAdminUsuarioSobrePoner = ImageTk.PhotoImage(IconoAdminUsuario)
        new_canvas.create_image(55, 475, image=IconoAdminUsuarioSobrePoner, anchor="nw")  # Posicionar la imagen superpuesta

        # Cuadro Administrar Programa
        CuadroOpcion3 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\CuadroOpcion.png")  # Reemplaza con la ruta de tu imagen superpuesta
        CuadroOpcionSobrePoner3 = ImageTk.PhotoImage(CuadroOpcion3)
        new_canvas.create_image(30, 550, image=CuadroOpcionSobrePoner3, anchor="nw")  # Posicionar la imagen superpuesta

        # Icono Administrar Programa
        IconoAdminPro = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\IconoAdminPro.png")  # Reemplaza con la ruta de tu imagen superpuesta
        IconoAdminProSobrePoner = ImageTk.PhotoImage(IconoAdminPro)
        new_canvas.create_image(55, 555, image=IconoAdminProSobrePoner, anchor="nw")  # Posicionar la imagen superpuesta

        # Insertar texto=Su Perfil, en el Canvas
        texto_Perfil = "Su Perfil"
        new_canvas.create_text(150, 30, anchor="nw", text=texto_Perfil, fill="white", font=("Helvetica", 40))

        texto_IconoNombre = new_canvas.create_text(280, 140, anchor="nw", text=os.getlogin(), fill="white", font=("Helvetica", 18))

        host = socket.gethostname()
        IPAddr = socket.gethostbyname(host)
        texto_IconoNodo = new_canvas.create_text(280, 190, anchor="nw", text=IPAddr, fill="white", font=("Helvetica", 18))

        texto_CreaUsuario = new_canvas.create_text(120, 325, anchor="nw", text="Crear Usuario Nuevo", fill="black", font=("Helvetica", 18))

        texto_BorrarUsuario = new_canvas.create_text(120, 405, anchor="nw", text="Borrar Usuario", fill="black", font=("Helvetica", 18))

        texto_AdminUsuario = new_canvas.create_text(120, 485, anchor="nw", text="Administrar Usuario", fill="black", font=("Helvetica", 18))

        texto_AdminPrograma = new_canvas.create_text(120, 565, anchor="nw", text="Administrar Programas", fill="black", font=("Helvetica", 18))

        # Boton Salir
        botonFondo = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\BotonSalir.png")  # Reemplaza con la ruta de tu imagen
        botonImagen = ImageTk.PhotoImage(botonFondo)
        botonSalir = tk.Button(VentanaMenu, image=botonImagen, command=lambda: self.close_new_window(VentanaMenu), borderwidth=0, highlightthickness=0)
        new_canvas.create_window(160, 630, anchor="nw", window=botonSalir)  # Reemplaza con la posición deseada

        # Flecha->Crear Nuevo Usuario
        flechaFondo0 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\Flecha.png")  # Reemplaza con la ruta de tu imagen
        flechaImagen0 = ImageTk.PhotoImage(flechaFondo0)
        flechaBoton0 = tk.Button(VentanaMenu, image=flechaImagen0, command=lambda: self.close_new_window(VentanaMenu), borderwidth=0, highlightthickness=0)
        new_canvas.create_window(410, 320, anchor="nw", window=flechaBoton0)  # Reemplaza con la posición deseada

        # Flecha->Borrar Usuario
        flechaFondo1 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\Flecha.png")  # Reemplaza con la ruta de tu imagen
        flechaImagen1 = ImageTk.PhotoImage(flechaFondo1)
        flechaBoton1 = tk.Button(VentanaMenu, image=flechaImagen1, command=lambda: self.close_new_window(VentanaMenu), borderwidth=0, highlightthickness=0)
        new_canvas.create_window(410, 400, anchor="nw", window=flechaBoton1)  # Reemplaza con la posición deseada

        # Flecha->Administrar Usuario
        flechaFondo2 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\Flecha.png")  # Reemplaza con la ruta de tu imagen
        flechaImagen2 = ImageTk.PhotoImage(flechaFondo2)
        flechaBoton2 = tk.Button(VentanaMenu, image=flechaImagen2, command=lambda: self.close_new_window(VentanaMenu), borderwidth=0, highlightthickness=0)
        new_canvas.create_window(410, 480, anchor="nw", window=flechaBoton2)  # Reemplaza con la posición deseada

        # Flecha->Administrar Programa
        flechaFondo3 = Image.open("C:\\Users\\Toman\\Desktop\\Sistema gestion\\Servicio Social\\Servicio Social\\Codigo\\imagenes\\Menu\\Flecha.png")  # Reemplaza con la ruta de tu imagen
        flechaImagen3 = ImageTk.PhotoImage(flechaFondo3)
        flechaBoton3 = tk.Button(VentanaMenu, image=flechaImagen3, command=lambda: self.close_new_window(VentanaMenu), borderwidth=0, highlightthickness=0)
        new_canvas.create_window(410, 560, anchor="nw", window=flechaBoton3)  # Reemplaza con la posición deseada

        # Crear un botón "transparente"
        boton_transparente = tk.Button(VentanaMenu, text="Editar", fg='white', bd=0, highlightthickness=0, font=("Helvetica", 18),command=lambda: self.editar_label(new_canvas, texto_IconoNombre,texto_IconoNodo))
        boton_transparente.configure(bg="#%02x%02x%02x" % (71,181,190))  # Configurar el fondo del botón como el color de fondo de la ventana
        boton_transparente.place(x=280, y=230)

        # Mantener una referencia a las imágenes para evitar que sean eliminadas por el recolector de basura
        VentanaMenu.bg_photo = new_bg_photo
        VentanaMenu.FotoUsuarioSobrePoner2 = FotoUsuarioSobrePoner2
        VentanaMenu.IconoNombreSobrePoner=IconoNombreSobrePoner
        VentanaMenu.IconoNodoSobrePoner=IconoNodoSobrePoner
        VentanaMenu.IconoEditarSobrePoner=IconoEditarSobrePoner
        VentanaMenu.CuadroOpcionSobrePoner0=CuadroOpcionSobrePoner0
        VentanaMenu.CuadroOpcionSobrePoner1=CuadroOpcionSobrePoner1
        VentanaMenu.CuadroOpcionSobrePoner2=CuadroOpcionSobrePoner2
        VentanaMenu.CuadroOpcionSobrePoner3=CuadroOpcionSobrePoner3
        VentanaMenu.IconoCrearUsuarioSobrePoner=IconoCrearUsuarioSobrePoner
        VentanaMenu.IconoCrearBorrarSobrePoner=IconoCrearBorrarSobrePoner
        VentanaMenu.IconoAdminUsuarioSobrePoner=IconoAdminUsuarioSobrePoner
        VentanaMenu.IconoAdminProSobrePoner=IconoAdminProSobrePoner
        VentanaMenu.botonImagen = botonImagen
        VentanaMenu.flechaImagen0=flechaImagen0
        VentanaMenu.flechaImagen1=flechaImagen1
        VentanaMenu.flechaImagen2=flechaImagen2
        VentanaMenu.flechaImagen3=flechaImagen3
        # Evitar que la ventana sea redimensionable
        VentanaMenu.resizable(False, False)
    
    def editar_label(self, canvas, nombre,nodo):
        print("hola")
        nuevo_Nombre = simpledialog.askstring("Editar texto", "Ingrese el nuevo nombre:")
        if nuevo_Nombre:
            canvas.itemconfig(nombre, text=nuevo_Nombre)
        nuevo_Contra = simpledialog.askstring("Editar texto", "Ingrese el nuevo nodo:")
        if nuevo_Contra:
            canvas.itemconfig(nodo, text=nuevo_Contra)

    def close_new_window(self, new_window):
        # Destruir la nueva ventana
        new_window.destroy()
        # Volver a mostrar la ventana principal
        self.deiconify()

if __name__ == '__main__':
    window = LoginWindow()
    window.mainloop()
