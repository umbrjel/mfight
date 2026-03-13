import arcade


class PlayView(arcade.View):
    def __init__(self):
        super().__init__()

        self.background_color = arcade.color.AMAZON

    def on_draw(self):
        self.clear()

        arcade.draw_text(
            "Tela de jogo",
            self.window.width / 2,
            self.window.height / 2,
            arcade.color.BLACK,
            font_size=30,
            anchor_x="center",
        )

    def on_key_press(self, symbol: int, modifiers: int) -> bool | None:
        if symbol in [arcade.key.RETURN, arcade.key.PAUSE]:
            from views.pause_view import PauseView

            self.window.show_view(PauseView(self))
