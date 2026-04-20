import flet as ft

class WelcomeView:
    def __init__(self, page: ft.Page):
        # Encapsulamos la página para que todo el objeto tenga acceso a ella
        self.page = page

    def build(self):
        # CORRECCIÓN: Usamos el nombre del atributo tal como existe en la librería actual
        # ft.icons.WATER_DROP (en minúsculas internamente, pero invocado así)
        # Si prefieres el icono relleno es WATER_DROP, si es el contorno es WATER_DROP_OUTLINED
        icono = ft.Icon(
            icon=ft.Icons.WATER_DROP, 
            color=ft.Colors.BLUE_400, 
            size=100
        )
        
        titulo = ft.Text(
            "¡Bienvenido a HydroBoost!", 
            size=30, 
            color=ft.Colors.BLUE_900,
            weight=ft.FontWeight.BOLD
        )
        
        # El botón usa un evento on_click que accede a la página guardada en el objeto
        boton = ft.ElevatedButton(
            "Entrar", 
            bgcolor=ft.Colors.CYAN_700, 
            color=ft.Colors.WHITE,
            on_click=lambda e: self.page.go("/login")
        )

        # Organizamos nuestros "objetos" visuales en un contenedor
        columna_principal = ft.Column(
            controls=[icono, titulo, boton],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
        
        return columna_principal

# Estructura principal para ejecutar la aplicación
def main(page: ft.Page):
    page.title = "HydroBoost App"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    
    # Creamos una instancia de nuestra clase (el objeto)
    vista_bienvenida = WelcomeView(page)
    
    # Agregamos el resultado del método build() a la pantalla
    page.add(vista_bienvenida.build())

if __name__ == "__main__":
    ft.app(target=main)