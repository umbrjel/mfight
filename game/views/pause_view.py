import arcade
from arcade.gui import (
    UIAnchorLayout,
    UIBoxLayout,
    UIFlatButton,
    UILabel,
    UIManager,
    UISpace,
)


class PauseView(arcade.View):
    def __init__(self, play_view):
        super().__init__()

        self.play_view = play_view
        self.background_color = arcade.color.AMAZON
        self.ui = UIManager()

    def on_show_view(self) -> None:
        self.ui.enable()
        self._build_ui()

    def on_hide_view(self) -> None:
        self.ui.disable()

    def _on_start_clicked(self, event):
        self.window.show_view(self.play_view)

    def _on_exit_clicked(self, event):
        from views.menu_view import MenuView

        self.window.show_view(MenuView())

    def _build_ui(self):
        anchor = UIAnchorLayout()
        vlayout = UIBoxLayout(vertical=True)
        title = UILabel(text="Jogo Pausado", font_size=48, align="center")
        spacer = UISpace(height=150)

        menu_layout = UIBoxLayout(vertical=True, space_between=10)

        start_button = UIFlatButton(text="Retornar", width=200)
        start_button.on_click = self._on_start_clicked

        exit_button = UIFlatButton(text="Sair", width=200)
        exit_button.on_click = self._on_exit_clicked

        menu_layout.add(start_button)
        menu_layout.add(exit_button)

        vlayout.add(title)
        vlayout.add(spacer)
        vlayout.add(menu_layout)

        anchor.add(vlayout)
        self.ui.add(anchor)

    def on_draw(self):
        self.clear()
        self.ui.draw()
