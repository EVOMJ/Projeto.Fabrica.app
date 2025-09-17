# tema das aulas|home
import flet as ft

def main(page: ft.Page):
    page.title = "Home - Sistema Escolar"
    page.window_width = 450
    page.window_height = 600
    page.theme_mode = "dark"   # modo escuro
    page.bgcolor = "#0A192F"   # azul escuro de fundo
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # Cabeçalho tipo "Home"
    header = ft.Text(
        "📚 Sistema Escolar - Cálculo de Média",
        size=20,
        weight="bold",
        color="white"
    )

    # Campos de notas
    nota1 = ft.TextField(label="Nota 1", width=250, text_align="center", bgcolor="#112240", color="white")
    nota2 = ft.TextField(label="Nota 2", width=250, text_align="center", bgcolor="#112240", color="white")
    nota3 = ft.TextField(label="Nota 3", width=250, text_align="center", bgcolor="#112240", color="white")

    resultado = ft.Text(value="", size=18, weight="bold")

    def calcular(e):
        try:
            n1 = float(nota1.value)
            n2 = float(nota2.value)
            n3 = float(nota3.value)
            media = (n1 + n2 + n3) / 3

            if media >= 7:
                resultado.value = f"Média: {media:.2f} ✅ Aprovado"
                resultado.color = "green"
            elif media >= 5:
                resultado.value = f"Média: {media:.2f} ⚠️ Recuperação"
                resultado.color = "orange"
            else:
                resultado.value = f"Média: {media:.2f} ❌ Reprovado"
                resultado.color = "red"

        except:
            resultado.value = "Digite apenas números válidos!"
            resultado.color = "red"

        page.update()

    # Botão estilizado
    botao = ft.ElevatedButton(
        "Calcular Média",
        on_click=calcular,
        bgcolor="#1F4068",
        color="white",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10))
    )

    # Layout central
    page.add(
        ft.Column(
            [
                header,
                ft.Divider(color="white", height=20),
                nota1,
                nota2,
                nota3,
                botao,
                resultado
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15
        )
    )

ft.app(main)
