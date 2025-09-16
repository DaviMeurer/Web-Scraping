import flet as ft #ft é uma abreviação para facilitar a chamada

def main(page):

    def acao(e):
        page.add(ft.Text("Olá Mundo"))
        page.update()

    botao = ft.ElevatedButton(text = "Clique", on_click=acao)

    page.add(botao)
ft.app(target=main)