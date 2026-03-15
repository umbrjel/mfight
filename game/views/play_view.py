import arcade
from entities.chars import Fighter
from views.hud import LifeBar


class PlayView(arcade.View):
    def __init__(self, fighter: Fighter):
        super().__init__()

        self.player = fighter
        self.player_lifebar = LifeBar(self.player)
        self.computer_lifebar = LifeBar(self.player, align_left=False)
        self.background_color = arcade.color.AMAZON

    def on_draw(self):
        self.clear()
        self.player_lifebar.draw()
        self.computer_lifebar.draw()

        arcade.draw_text(
            f"{self.player.name} foi selecionado",
            self.window.width / 2,
            self.window.height / 2,
            arcade.color.BLACK,
            font_size=30,
            anchor_x="center",
        )

    def on_key_press(self, symbol: int, modifiers: int) -> bool | None:
        if symbol == arcade.key.SPACE:
            self.player.hp = 100
        if symbol in [arcade.key.RETURN, arcade.key.PAUSE]:
            from views.pause_view import PauseView

            self.window.show_view(PauseView(self))
