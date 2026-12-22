from PIL import Image, ImageTk
from tkinter import simpledialog
from tkinter import messagebox
import tkinter as tk
import socket
import os

# Ruta base de la carpeta de imagenes
BASE_IMG = r"C:\Users\Toman\Desktop\Sistema gestion\Servicio Social\Servicio Social\Codigo\imagenes"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestión")
        self.resizable(False, False)

        # Contenedor principal dentro de la única ventana
        contenedor = tk.Frame(self)
        contenedor.pack(fill="both", expand=True)
        contenedor.grid_rowconfigure(0, weight=1)
        contenedor.grid_columnconfigure(0, weight=1)

        # Creacion de frames
        self.frames = {}
        for VistaClase in (LoginFrame, PerfilFrame, CrearUsuarioFrame):
            frame = VistaClase(parent=contenedor, controller=self)
            self.frames[VistaClase.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.mostrar_vista("LoginFrame")

    def mostrar_vista(self, nombre_vista):
        frame = self.frames[nombre_vista]
        # Ajusta la ventana al tamaño del fondo de la pantalla activa
        self.geometry(f"{frame.ancho}x{frame.alto}")
        frame.tkraise()


class LoginFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Fondo de inicio
        bg_image = Image.open(os.path.join(BASE_IMG, "Inicio", "Inicio.png"))
        self.ancho = bg_image.width
        self.alto = bg_image.height
        self.bg_photo = ImageTk.PhotoImage(bg_image)

        self.canvas = tk.Canvas(self, width=self.ancho, height=self.alto)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # Imágenes superpuestas (guardadas en self para que no se borren)
        foto_usuario = Image.open(os.path.join(BASE_IMG, "Inicio", "FotoUsuario.png")).resize((200, 200))
        self.SobrePoner = ImageTk.PhotoImage(foto_usuario)
        self.canvas.create_image(160, 50, image=self.SobrePoner, anchor="nw")

        logo_fi = Image.open(os.path.join(BASE_IMG, "Inicio", "FILogo.png")).resize((100, 100))
        self.SobrePonerFI = ImageTk.PhotoImage(logo_fi)
        self.canvas.create_image(360, 50, image=self.SobrePonerFI, anchor="nw")

        logo_unam = Image.open(os.path.join(BASE_IMG, "Inicio", "UNAM Logo.png")).resize((100, 100))
        self.SobrePonerUNAM = ImageTk.PhotoImage(logo_unam)
        self.canvas.create_image(50, 50, image=self.SobrePonerUNAM, anchor="nw")

        # Textos en el Canvas
        self.canvas.create_text(118, 250, anchor="nw", text="Administrador", fill="white", font=("Helvetica", 35))
        self.canvas.create_text(100, 310, anchor="nw", text="Laboratorio de Computación Grafica", fill="white", font=("Helvetica", 15))
        self.canvas.create_text(100, 350, anchor="nw", text="Nombre", fill="white", font=("Helvetica", 15))
        self.canvas.create_text(100, 430, anchor="nw", text="Contraseña", fill="white", font=("Helvetica", 15))

        # Entradas de usuario y contraseña
        self.username_input = tk.Entry(self, width=24, font=("Helvetica", 15))
        self.canvas.create_window(100, 385, anchor="nw", window=self.username_input, width=320, height=40)

        self.password_input = tk.Entry(self, font=("Helvetica", 15), show="*")
        self.canvas.create_window(100, 470, anchor="nw", window=self.password_input, width=320, height=40)

        # Botón de iniciar sesión
        button_image = Image.open(os.path.join(BASE_IMG, "Inicio", "BotonInicio.png")).resize((200, 50))
        self.button_photo = ImageTk.PhotoImage(button_image)
        self.login_button = tk.Button(
            self,
            image=self.button_photo,
            command=self.menuPerfil,
            borderwidth=0,
            highlightthickness=0,
        )
        self.canvas.create_window(160, 540, anchor="nw", window=self.login_button)

    def menuPerfil(self):
        username = self.username_input.get().strip()
        password = self.password_input.get()

        if username == "admin" and password == "admin":
            print("Login successful")
            self.username_input.delete(0, "end")
            self.password_input.delete(0, "end")
            # Cambia a PerfilFrame en la misma ventana
            self.controller.mostrar_vista("PerfilFrame")
        else:
            print("Login failed")
            messagebox.showerror("Error de acceso", "Usuario o contraseña incorrectos.")
            self.username_input.delete(0, "end")
            self.password_input.delete(0, "end")


class PerfilFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Fondo de perfil
        new_bg_image = Image.open(os.path.join(BASE_IMG, "Menu", "FondoPerfil.png"))
        self.ancho = new_bg_image.width
        self.alto = new_bg_image.height
        self.bg_photo = ImageTk.PhotoImage(new_bg_image)

        new_canvas = tk.Canvas(self, width=self.ancho, height=self.alto)
        new_canvas.pack(fill="both", expand=True)
        new_canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # Imágenes del menú (guardadas en self para mantener referencia)
        self.FotoUsuarioSobrePoner2 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "FotoUsuario.png")))
        new_canvas.create_image(40, 115, image=self.FotoUsuarioSobrePoner2, anchor="nw")

        self.IconoNombreSobrePoner = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "IconoNombre.png")))
        new_canvas.create_image(250, 140, image=self.IconoNombreSobrePoner, anchor="nw")

        self.IconoNodoSobrePoner = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "IconoNodo.png")))
        new_canvas.create_image(248, 190, image=self.IconoNodoSobrePoner, anchor="nw")

        self.IconoEditarSobrePoner = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "IconoEditar.png")))
        new_canvas.create_image(248, 240, image=self.IconoEditarSobrePoner, anchor="nw")

        self.CuadroOpcionSobrePoner0 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "CuadroOpcion.png")))
        new_canvas.create_image(30, 310, image=self.CuadroOpcionSobrePoner0, anchor="nw")

        self.IconoCrearUsuarioSobrePoner = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "IconoCrearUsuario.png")))
        new_canvas.create_image(55, 315, image=self.IconoCrearUsuarioSobrePoner, anchor="nw")

        self.CuadroOpcionSobrePoner1 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "CuadroOpcion.png")))
        new_canvas.create_image(30, 390, image=self.CuadroOpcionSobrePoner1, anchor="nw")

        self.IconoCrearBorrarSobrePoner = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "IconoBorrarUsuario.png")))
        new_canvas.create_image(55, 395, image=self.IconoCrearBorrarSobrePoner, anchor="nw")

        self.CuadroOpcionSobrePoner2 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "CuadroOpcion.png")))
        new_canvas.create_image(30, 470, image=self.CuadroOpcionSobrePoner2, anchor="nw")

        self.IconoAdminUsuarioSobrePoner = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "IconoAdminUsuario.png")))
        new_canvas.create_image(55, 475, image=self.IconoAdminUsuarioSobrePoner, anchor="nw")

        self.CuadroOpcionSobrePoner3 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "CuadroOpcion.png")))
        new_canvas.create_image(30, 550, image=self.CuadroOpcionSobrePoner3, anchor="nw")

        self.IconoAdminProSobrePoner = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "IconoAdminPro.png")))
        new_canvas.create_image(55, 555, image=self.IconoAdminProSobrePoner, anchor="nw")

        # Textos del perfil
        new_canvas.create_text(150, 30, anchor="nw", text="Su Perfil", fill="white", font=("Helvetica", 40))

        texto_IconoNombre = new_canvas.create_text(280, 140, anchor="nw", text=os.getlogin(), fill="white", font=("Helvetica", 18))

        host = socket.gethostname()
        IPAddr = socket.gethostbyname(host)
        texto_IconoNodo = new_canvas.create_text(280, 190, anchor="nw", text=IPAddr, fill="white", font=("Helvetica", 18))

        new_canvas.create_text(120, 325, anchor="nw", text="Crear Usuario Nuevo", fill="black", font=("Helvetica", 18))
        new_canvas.create_text(120, 405, anchor="nw", text="Borrar Usuario", fill="black", font=("Helvetica", 18))
        new_canvas.create_text(120, 485, anchor="nw", text="Administrar Usuario", fill="black", font=("Helvetica", 18))
        new_canvas.create_text(120, 565, anchor="nw", text="Administrar Programas", fill="black", font=("Helvetica", 18))

        # Botón Salir (regresa a LoginFrame en la misma ventana)
        self.botonImagen = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "BotonSalir.png")))
        botonSalir = tk.Button(
            self,
            image=self.botonImagen,
            command=self.cerrar_sesion,
            borderwidth=0,
            highlightthickness=0,
        )
        new_canvas.create_window(160, 630, anchor="nw", window=botonSalir)

        # Flechas
        self.flechaImagen0 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "Flecha.png")))
        self.flechaImagen1 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "Flecha.png")))
        self.flechaImagen2 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "Flecha.png")))
        self.flechaImagen3 = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "Flecha.png")))

        for y_pos, img in ((320, self.flechaImagen0), (400, self.flechaImagen1), (480, self.flechaImagen2), (560, self.flechaImagen3)):
            flecha_btn = tk.Button(
                self,
                image=img,
                command=lambda: self.controller.mostrar_vista("CrearUsuarioFrame"),
                borderwidth=0,
                highlightthickness=0,
            )
            new_canvas.create_window(410, y_pos, anchor="nw", window=flecha_btn)

        # Botón Editar
        boton_transparente = tk.Button(
            self,
            text="Editar",
            fg="white",
            bd=0,
            highlightthickness=0,
            font=("Helvetica", 18),
            command=lambda: self.editar_label(new_canvas, texto_IconoNombre, texto_IconoNodo),
        )
        boton_transparente.configure(bg="#%02x%02x%02x" % (71, 181, 190))
        boton_transparente.place(x=280, y=230)

    def editar_label(self, canvas, nombre, nodo):
        nuevo_Nombre = simpledialog.askstring("Editar texto", "Ingrese el nuevo nombre:")
        if nuevo_Nombre:
            canvas.itemconfig(nombre, text=nuevo_Nombre)
        nuevo_Contra = simpledialog.askstring("Editar texto", "Ingrese el nuevo nodo:")
        if nuevo_Contra:
            canvas.itemconfig(nodo, text=nuevo_Contra)

    def cerrar_sesion(self):
        self.controller.mostrar_vista("LoginFrame")


class CrearUsuarioFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Fondo del menu
        new_bg_image = Image.open(os.path.join(BASE_IMG, "Menu", "MenuBg.png"))
        self.ancho = new_bg_image.width
        self.alto = new_bg_image.height
        self.bg_photo = ImageTk.PhotoImage(new_bg_image)

        new_canvas = tk.Canvas(self, width=self.ancho, height=self.alto)
        new_canvas.pack(fill="both", expand=True)
        new_canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.BarraSobreponer = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "BarraHor.png")))
        new_canvas.create_image(161, 110, image=self.BarraSobreponer, anchor="nw")

        # Texto
        new_canvas.create_text(33, 40, anchor="nw", text="Creación de Usuario", fill="white", font=("Helvetica", 33))
        new_canvas.create_text(70, 140, anchor="nw", text="Nombre", fill="white", font=("Helvetica", 16))
        new_canvas.create_text(70, 238, anchor="nw", text="Nodo", fill="white", font=("Helvetica", 16))
        new_canvas.create_text(70, 336, anchor="nw", text="Contraseña", fill="white", font=("Helvetica", 16))
        new_canvas.create_text(70, 434, anchor="nw", text="Confirmar contraseña", fill="white", font=("Helvetica", 16))

        # Cajas de entrada de usuario
        self.name_input = tk.Entry(self, width=24, font=("Helvetica", 15))
        new_canvas.create_window(80, 178, anchor="nw", window=self.name_input, width=320, height=40)

        self.node_input = tk.Entry(self, width=24, font=("Helvetica", 15))
        new_canvas.create_window(80, 276, anchor="nw", window=self.node_input, width=320, height=40)

        self.password_input = tk.Entry(self, width=24, font=("Helvetica", 15), show="*")
        new_canvas.create_window(80, 374, anchor="nw", window=self.password_input, width=320, height=40)

        self.passwordconf_input = tk.Entry(self, width=24, font=("Helvetica", 15), show="*")
        new_canvas.create_window(80, 472, anchor="nw", window=self.passwordconf_input, width=320, height=40)

        # Boton salir
        self.BotonSalirImagen = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "BotonSalir.png")))
        botonSalir = tk.Button(
            self,
            image=self.BotonSalirImagen,
            command=lambda: self.controller.mostrar_vista("PerfilFrame"),
            borderwidth=0,
            highlightthickness=0,
        )
        new_canvas.create_window(60, 600, anchor="nw", window=botonSalir)

        # Boton crear
        self.BotonCrearImagen = ImageTk.PhotoImage(Image.open(os.path.join(BASE_IMG, "Menu", "BotonCrear.png")))
        botonCrear = tk.Button(
            self,
            image=self.BotonCrearImagen,
            command=lambda: self.controller.mostrar_vista("PerfilFrame"),
            borderwidth=0,
            highlightthickness=0,
        )
        new_canvas.create_window(299, 600, anchor="nw", window=botonCrear)





class BorrarUsuarioFrame(tk.Frame):
    pass

class AdminUsuarioFrame(tk.Frame):
    pass

class AdminProgramFrame(tk.Frame):
    pass

if __name__ == "__main__":
    app = App()
    app.mainloop()