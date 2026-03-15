import arcade
from arcade.gui import (
    UIAnchorLayout,
    UIBoxLayout,
    UILabel,
    UIManager,
    UISpace,
    UITextureButton,
)
from entities.chars import Fighter, Roster
from settings import ASSETS_PATH


class SelectionView(arcade.View):
    def __init__(self):
        super().__init__()

        self.background_color = arcade.color.AMAZON
        self.roster = Roster()
        self.ui = UIManager()

    def on_show_view(self) -> None:
        self.ui.enable()
        self._build_ui()

    def on_hide_view(self) -> None:
        self.ui.disable()

    def _on_char_selected(self, event, fighter: Fighter):
        from views.play_view import PlayView

        self.window.show_view(PlayView(fighter))
        print(f"LOG: O Lutador {fighter.name} foi escolhido. ")

    def _build_ui(self):
        anchor = UIAnchorLayout()
        vlayout = UIBoxLayout(vertical=True)
        spacer = UISpace(height=150)
        select_box = UIBoxLayout(vertical=False, space_between=20)
        text_select = UILabel(text="Selecione um Lutador", font_size=36, align="center")

        for char in self.roster.get_list():
            avatar_texture = arcade.load_texture(
                str(ASSETS_PATH / "imgs" / f"{char.avatar}")
            )
            char_button = UITextureButton(
                text=char.name, width=194, height=259, texture=avatar_texture
            )
            char_button.place_text(anchor_x="center", anchor_y="bottom")

            char_button.on_click = lambda event, c=char: self._on_char_selected(
                event, c
            )
            select_box.add(char_button)

        vlayout.add(text_select)
        vlayout.add(spacer)
        vlayout.add(select_box)

        anchor.add(vlayout)
        self.ui.add(anchor)

    def on_draw(self):
        self.clear()
        self.ui.draw()

    def on_key_press(self, symbol: int, modifiers: int) -> bool | None:
        if symbol == arcade.key.ESCAPE:
            from views.menu_view import MenuView

            self.window.show_view(MenuView())
