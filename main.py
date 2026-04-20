import flet as ft
from view.welcomeView import WelcomeView
from view.login import LoginView
from view.registerView import RegisterView
from view.dashboard import DashboardView
from models.database import DBManager


def main(page: ft.Page):
    page.title = "HydroBoost"
    page.window_width = 400
    page.window_height = 700
    page.theme_mode = ft.ThemeMode.LIGHT

    # 🔥 inicializamos base de datos
    db = DBManager()

    def cambiar_ruta(e):
        ruta = page.route
        print(f"--- DISPARANDO RUTEADOR: {ruta} ---")

        page.views.clear()

        if ruta == "/":
            content = WelcomeView(page).build()

            page.views.append(
                ft.View(
                    route="/",
                    controls=[content],
                    vertical_alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER 
                )
            )

        elif ruta == "/login":
            content = LoginView(page, db).build()

            page.views.append(
                ft.View(
                    route="/login",
                    controls=[content],
                    vertical_alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            )

        elif ruta == "/register":
            content = RegisterView(page, db).build()

            page.views.append(
                ft.View(
                    route="/register",
                    controls=[content],
                    vertical_alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            )

        elif ruta == "/dashboard":
            # 🔐 PROTECCIÓN
            user = getattr(page, "user_logged", None)

            if not user:
                page.go("/login")
                return

            content = DashboardView(page).build()

            page.views.append(
                ft.View(
                    route="/dashboard",
                    controls=[content],
                    vertical_alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            )

        page.update()

    def retroceder_vista(e):
        page.views.pop()
        vista_anterior = page.views[-1]
        page.go(vista_anterior.route)

    page.on_route_change = cambiar_ruta
    page.on_view_pop = retroceder_vista

    if not page.route:
        page.route = "/"

    cambiar_ruta(None)


ft.app(target=main)