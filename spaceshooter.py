import arcade


SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Space Shooter"
class GameWindow(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)

        def on_draw(self):
            arcade.start_render()

def main():
            window = GameWindow()
            arcade.run()

if __name__ == "__main__":
    main()