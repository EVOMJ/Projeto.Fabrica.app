import flet as ft


def main(page: ft.Page):
    page.title = "AlertDialog examples"

    dlg = ft.AlertDialog(
        title=ft.Text("Hello"),
        content=ft.Text("You are notified!"),
        alignment=ft.alignment.center,
        on_dismiss=lambda e: print("Dialog dismissed!"),
        title_padding=ft.padding.all(25),
    )

    dlg_modal = ft.AlertDialog(
        modal=True,
        title=ft.Text("Please confirm"),
        content=ft.Text("Você quer saber sobre Java?"),
        actions=[
            ft.TextButton("Sim", on_click=lambda e: page.close(dlg_modal)),
            ft.TextButton("Não", on_click=lambda e: page.close(dlg_modal)),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
        on_dismiss=lambda e: print("Modal dialog dismissed!"),
    )

    page.add(
        ft.ElevatedButton("Python", on_click=lambda e: page.open(dlg)),
        ft.ElevatedButton("Java", on_click=lambda e: page.open(dlg_modal)),
    )


ft.app(main)