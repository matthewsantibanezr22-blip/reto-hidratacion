import flet as ft

class DashboardView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.vasos_tomados = 0
        
        self.texto_contador = ft.Text(
            value=f"{self.vasos_tomados}", 
            size=70, 
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.RED_600
        )
        
        self.mensaje_motivador = ft.Text(
            value="¡No has tomado agua aún! 😱",
            size=18,
            color=ft.Colors.BLUE_GREY_700,
            text_align=ft.TextAlign.CENTER
        )

        self.tarjeta_progreso = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text("Vasos Consumidos", size=20, weight=ft.FontWeight.W_500),
                    self.texto_contador,
                    self.mensaje_motivador,
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=ft.Colors.RED_50,
            padding=30,
            border_radius=25,
            border=ft.border.all(2, ft.Colors.RED_100),
            animate=ft.Animation(duration=600, curve=ft.AnimationCurve.EASE_OUT)
        )

    def actualizar_estilos(self):
        if self.vasos_tomados == 0:
            color_principal = ft.Colors.RED_600
            fondo = ft.Colors.RED_50
            borde = ft.Colors.RED_100
            mensaje = "¡No has tomado agua aún! 😱"
        elif self.vasos_tomados < 8:
            color_principal = ft.Colors.AMBER_600
            fondo = ft.Colors.AMBER_50
            borde = ft.Colors.AMBER_100
            mensaje = "Sigue hidratándote, vas por buen camino. 💧"
        else:
            color_principal = ft.Colors.GREEN_600
            fondo = ft.Colors.GREEN_50
            borde = ft.Colors.GREEN_100
            mensaje = "¡Felicidades lo has conseguido! 🎉"

        self.texto_contador.value = str(self.vasos_tomados)
        self.texto_contador.color = color_principal
        self.mensaje_motivador.value = mensaje
        self.tarjeta_progreso.bgcolor = fondo
        self.tarjeta_progreso.border = ft.border.all(2, borde)
        self.page.update()

    def registrar_vaso(self, e):
        self.vasos_tomados += 1
        self.actualizar_estilos()

    def reiniciar_conteo(self, e):
        self.vasos_tomados = 0
        self.actualizar_estilos()

    def build(self):
        def logout(e):
            # 🔐 eliminar sesión
            self.page.user_logged = None
            self.page.go("/")

        boton_sumar = ft.ElevatedButton(
            "¡Tomar un vaso!",
            icon=ft.Icons.WATER_DROP,
            bgcolor=ft.Colors.BLUE_600,
            color=ft.Colors.WHITE,
            height=60,
            width=280,
            on_click=self.registrar_vaso
        )

        boton_salir = ft.TextButton(
            "Cerrar Sesión",
            icon=ft.Icons.LOGOUT,
            on_click=logout
        )

        layout = ft.Column(
            controls=[
                ft.Text("HydroBoost", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                ft.Container(height=10),
                self.tarjeta_progreso,
                ft.Container(height=20),
                boton_sumar,
                ft.Container(height=10),
                ft.TextButton(
                    "Reiniciar día", 
                    icon=ft.Icons.REFRESH, 
                    icon_color=ft.Colors.GREY_600,
                    on_click=self.reiniciar_conteo
                ),
                ft.Container(height=30),
                boton_salir
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )

        return layout