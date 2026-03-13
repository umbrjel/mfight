import arcade
from settings import WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH
from views.menu_view import MenuView


def main():
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    window.show_view(MenuView())

    arcade.run()


if __name__ == "__main__":
    main()
