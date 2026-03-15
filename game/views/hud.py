import arcade
from entities.chars import Fighter
from settings import WINDOW_HEIGHT, WINDOW_WIDTH


class LifeBar:
    WIDTH = 500
    HEIGHT = 30

    def __init__(self, fighter: Fighter, align_left=True) -> None:
        self.fighter = fighter
        self.align_left = align_left
        self.x = self._set_x()
        self.y = WINDOW_HEIGHT - self.HEIGHT

    def _set_x(self):
        if self.align_left:
            return (self.WIDTH / 2) + 10
        else:
            return WINDOW_WIDTH - (self.WIDTH / 2) - 10

    def _draw_bars(self):
        arcade.draw_rect_filled(
            arcade.rect.XYWH(self.x, self.y, self.WIDTH, self.HEIGHT), arcade.color.BLUE
        )

        if self.align_left:
            new_x = self.x - (self.WIDTH - self.fighter.hp) / 2
        else:
            new_x = self.x + (self.WIDTH - self.fighter.hp) / 2

        arcade.draw_rect_filled(
            arcade.rect.XYWH(new_x, self.y, self.fighter.hp, self.HEIGHT),
            arcade.color.RED_DEVIL,
        )

    def _draw_names(self):
        if self.align_left:
            text_x = 20
            text_x_anchor = "left"
        else:
            text_x = WINDOW_WIDTH - 20
            text_x_anchor = "right"

        arcade.draw_text(
            self.fighter.name,
            text_x,
            self.y - 6,
            arcade.color.WHITE,
            font_size=14,
            anchor_x=text_x_anchor,
        )

    def draw(self):
        self._draw_bars()
        self._draw_names()
