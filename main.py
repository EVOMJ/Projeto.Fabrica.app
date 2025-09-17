import flet as ft

def main(page: ft.Page):
    page.title = "Média dos Alunos"
    page.window_width = 400
    page.window_height = 500
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER  # Centraliza horizontalmente
    page.theme_mode = "dark"
    # Campos de notas
    nota1 = ft.TextField(label="Nota 1", width=200)
    nota2 = ft.TextField(label="Nota 2", width=200)
    nota3 = ft.TextField(label="Nota 3", width=200)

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

    # Botão
    botao = ft.ElevatedButton("Calcular Média", on_click=calcular)

    # Adicionando ao layout
    page.add(
        ft.Column(
            [
                nota1,
                nota2,
                nota3,
                botao,
                resultado
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15
        )
    )

ft.app(main)

# centralizasao
