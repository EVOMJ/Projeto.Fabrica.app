import flet as ft

def main(page: ft.Page):
    page.title = "Temas das Aulas da Fabrica"
    page.theme_mode = "dark"  # Deixa escuro
    page.bgcolor = "#0d1117"  # Preto com tom elegante
    page.window_width = 500
    page.window_height = 600
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Lista de temas das aulas
    temas = [
        "Python",
        "Java",
        "HTML",
        "C#",
        "C++",
        "Flet",
        "Json"
    ]

    # Estilo dos cards
    def criar_card(texto):
        return ft.Container(
            content=ft.Text(texto, size=20, weight="bold", color="white"),
            padding=15,
            border_radius=15,
            bgcolor="#1f2937",  # azul escuro puxado pro preto
            alignment=ft.alignment.center,
            width=300,
            ink=True
        )

    # Criando os cards de temas
    cards = [criar_card(tema) for tema in temas]

    page.add(
        ft.Column(
            [
                ft.Text("Temas das Aulas da Fabrica", size=28, weight="bold", color="lightblue"),
                ft.Divider(height=20, color="blue"),
                ft.Column(cards, spacing=15, alignment=ft.MainAxisAlignment.CENTER)
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

ft.app(target=main)
