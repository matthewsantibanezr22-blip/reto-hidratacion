import flet as ft

class RegisterView:
    def __init__(self, page: ft.Page, db):
        self.page = page
        self.db = db

    def build(self):
        titulo = ft.Text("Crear Cuenta", size=30, color=ft.Colors.BLUE_900, weight=ft.FontWeight.BOLD)
        
        input_nombre = ft.TextField(label="Nombre de Usuario", prefix_icon=ft.Icons.PERSON_OUTLINE, border_color=ft.Colors.BLUE_400)
        input_password = ft.TextField(label="Contraseña", password=True, can_reveal_password=True)

        mensaje = ft.Text("")

        def registrar(e):
            if input_nombre.value and input_password.value:
                if self.db.registrar_usuario(input_nombre.value, input_password.value):
                    self.page.go("/login")
                else:
                    mensaje.value = "El usuario ya existe ❌"
                    mensaje.color = ft.Colors.RED
            else:
                mensaje.value = "Llena todos los campos ⚠️"
                mensaje.color = ft.Colors.ORANGE
            
            self.page.update()

        return ft.Column(
            controls=[
                titulo,
                input_nombre,
                input_password,
                mensaje,
                ft.ElevatedButton("Finalizar Registro", on_click=registrar),
                ft.TextButton("¿Ya tienes cuenta? Inicia sesión", on_click=lambda _: self.page.go("/login"))
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )