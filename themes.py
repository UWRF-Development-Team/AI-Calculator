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
            "Blue",
            "#151B2B",  # Background
            "#E6EAF2",  # Foreground
            "#F8F9FA",  # Canvas
            "#4169A1",  # Accent
            "#34415A"   # Border
        )

class GreenTheme(Theme):
    def __init__(self):
        super().__init__(
            "Green",
            "#17251D",  # Background
            "#E3EFE5",  # Foreground
            "#F8F9FA",  # Canvas
            "#3D8054",  # Accent
            "#405B47"   # Border
        )

# Global collection of themes
THEMES = {
    "Light": LightTheme(),
    "Dark": DarkTheme(),
    "Blue": BlueTheme(),
    "Green": GreenTheme()
}
