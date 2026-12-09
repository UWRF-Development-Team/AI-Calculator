# Base Theme Class
class Theme:
    def __init__(self, name, background, foreground, canvas, accent, border, stroke):
        self.name = name
        self.background = background
        self.foreground = foreground
        self.canvas = canvas
        self.accent = accent
        self.border = border
        self.stroke = stroke


# Light Theme
class LightTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Light",
            background="#E1E2E4",
            foreground="#000000",
            canvas="#F8F9FA",
            accent="#AD1233",
            border="#696E71",
            stroke="#000000"
        )


# Dark Theme
class DarkTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Dark",
            background="#202124",
            foreground="#FFFFFF",
            canvas="#303134",
            accent="#AD1233",
            border="#696E71",
            stroke="#FFFFFF"
        )

class BlueTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Blue",
            background="#151B2B",
            foreground="#E6EAF2",
            canvas="#222D42",
            accent="#4169A1",
            border="#34415A",
            stroke="#FFFFFF"
        )

class GreenTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Green",
            background="#17251D",
            foreground="#E3EFE5",
            canvas="#24392B",
            accent="#3D8054",
            border="#405B47",
            stroke="#FFFFFF"
        )

# Global collection of themes
THEMES = {
    "Light": LightTheme(),
    "Dark": DarkTheme(),
    "Blue": BlueTheme(),
    "Green": GreenTheme()
}
