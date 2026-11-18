# Base Theme Class
class Theme:
    def __init__(self, name, background, foreground, canvas, accent, border):
        self.name = name
        self.background = background
        self.foreground = foreground
        self.canvas = canvas
        self.accent = accent
        self.border = border


# Light Theme
class LightTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Light",
            background="#E1E2E4",
            foreground="#000000",
            canvas="#F8F9FA",
            accent="#AD1233",
            border="#696E71"
        )


# Dark Theme
class DarkTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Dark",
            background="#202124",
            foreground="#FFFFFF",
            canvas="#F8F9FA",
            accent="#AD1233",
            border="#696E71"
        )

class BlueTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Blue",
            background="#151B2B",
            foreground="#E6EAF2",
            canvas="#F8F9FA",
            accent="#4169A1",
            border="#34415A"
        )

class GreenTheme(Theme):
    def __init__(self):
        super().__init__(
            name="Green",
            background="#17251D",
            foreground="#E3EFE5",
            canvas="#F8F9FA",
            accent="#3D8054",
            border="#405B47"
        )

# Global collection of themes
THEMES = {
    "Light": LightTheme(),
    "Dark": DarkTheme(),
    "Blue": BlueTheme(),
    "Green": GreenTheme()
}
