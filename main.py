
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.graphics import Color, Ellipse
from kivy.core.window import Window
from kivy.metrics import dp, sp


class RoundButton(Button):

    def __init__(self, shade, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)

        with self.canvas.before:
            Color(*shade)
            self.circle = Ellipse()

        self.bind(pos=self.update_circle,
                  size=self.update_circle)

    def update_circle(self, *args):
        d = min(self.width, self.height)
        self.circle.size = (d, d)
        self.circle.pos = (
            self.center_x - d / 2,
            self.center_y - d / 2
        )


class Calculator(App):

    def build(self):
        Window.clearcolor = (0.06, 0.06, 0.06, 1)

        self.first = None
        self.operation = None
        self.fresh = True

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )

        self.screen = Label(
            text="0",
            font_size=sp(48),
            size_hint_y=0.25
        )

        layout.add_widget(self.screen)

        grid = GridLayout(
            cols=4,
            spacing=dp(8)
        )

        keys = [
            "AC", "⌫", "%", "÷",
            "7", "8", "9", "×",
            "4", "5", "6", "−",
            "1", "2", "3", "+",
            "±", "0", ".", "="
        ]

        for key in keys:

            if key in ["÷", "×", "−", "+", "="]:
                shade = (1, 0.58, 0, 1)

            elif key in ["AC", "⌫", "%"]:
                shade = (0.35, 0.35, 0.35, 1)

            else:
                shade = (0.16, 0.16, 0.16, 1)

            button = RoundButton(
                shade=shade,
                text=key,
                font_size=sp(28)
            )

            button.bind(on_press=self.click)
            grid.add_widget(button)

        layout.add_widget(grid)
        return layout

    def show(self, number):
        self.screen.text = format(number, ".12g")

    def calculate(self, a, b):
        if self.operation == "+":
            return a + b
        elif self.operation == "−":
            return a - b
        elif self.operation == "×":
            return a * b
        elif self.operation == "÷":
            return a / b

    def click(self, button):
        key = button.text

        try:
            if key == "AC":
                self.screen.text = "0"
                self.first = None
                self.operation = None
                self.fresh = True

            elif key == "⌫":
                text = self.screen.text[:-1]
                self.screen.text = text if text not in ("", "-") else "0"

            elif key == "%":
                self.show(float(self.screen.text) / 100)

            elif key == "±":
                self.show(-float(self.screen.text))

            elif key in ["+", "−", "×", "÷"]:
                value = float(self.screen.text)

                if self.operation and not self.fresh:
                    value = self.calculate(self.first, value)
                    self.show(value)

                self.first = value
                self.operation = key
                self.fresh = True

            elif key == "=":
                if self.operation is not None:
                    result = self.calculate(
                        self.first,
                        float(self.screen.text)
                    )
                    self.show(result)
                    self.operation = None
                    self.first = None
                    self.fresh = True

            else:
                if self.fresh or self.screen.text == "Error":
                    self.screen.text = "0"
                    self.fresh = False

                if key == ".":
                    if "." not in self.screen.text:
                        self.screen.text += "."
                elif self.screen.text == "0":
                    self.screen.text = key
                else:
                    self.screen.text += key

        except (ValueError, ZeroDivisionError, OverflowError):
            self.screen.text = "Error"
            self.first = None
            self.operation = None
            self.fresh = True


Calculator().run()
