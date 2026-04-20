import flet as ft

class LoginView:
    def __init__(self, page: ft.Page, db):
        self.page = page
        self.db = db

    def build(self):
        titulo = ft.Text(value="Iniciar Sesión", size=30, color=ft.Colors.BLUE_900, weight=ft.FontWeight.BOLD)
        
        input_usuario = ft.TextField(label="Nombre de Usuario", border_color=ft.Colors.BLUE_400, prefix_icon=ft.Icons.PERSON)
        input_password = ft.TextField(label="Contraseña", border_color=ft.Colors.BLUE_400, prefix_icon=ft.Icons.LOCK, password=True, can_reveal_password=True)
        
        mensaje = ft.Text("")

        def login(e):
            if self.db.validar_login(input_usuario.value, input_password.value):
                # ✅ guardar sesión moderna
                self.page.user_logged = input_usuario.value
                self.page.go("/dashboard")
            else:
                mensaje.value = "Usuario o contraseña incorrectos ❌"
                mensaje.color = ft.Colors.RED
                self.page.update()

        boton_ingresar = ft.ElevatedButton(
            "Ingresar", 
            bgcolor=ft.Colors.CYAN_700, 
            color=ft.Colors.WHITE, 
            width=200,
            on_click=login
        )
        
        boton_registro = ft.TextButton(
            "¿No tienes cuenta? Regístrate aquí",
            icon=ft.Icons.APP_REGISTRATION,
            icon_color=ft.Colors.BLUE_600,
            on_click=lambda e: self.page.go("/register") 
        )

        return ft.Column(
            controls=[titulo, ft.Container(height=20), input_usuario, input_password, mensaje, ft.Container(height=20), boton_ingresar, boton_registro],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            width=320 
        )