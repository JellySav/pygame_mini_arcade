import pygame
import sys

# Importamos las funciones de cada minijuego desde la carpeta /games
from games.cat_space import run_cat_space
# Si creaste los otros archivos, descoméntalos:
# from games.snake_apple_space import run_snake_apple_space
# from games.dog_search import run_dog_search

# Configuración Inicial
WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores Estilo Neon Arcade
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (200, 200, 220)
COLOR_SELECTED = (0, 255, 200)
COLOR_TITLE = (255, 90, 150)

class ArcadeLauncher:
    def __init__(self):
        pygame.init()
        pygame.font.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("🎮 PyGame Space Arcade")
        self.clock = pygame.time.Clock()

        # Fuentes
        self.title_font = pygame.font.SysFont("arial", 48, bold=True)
        self.option_font = pygame.font.SysFont("arial", 32)

        # Opciones del menú: (Nombre visible, Función que ejecuta el juego)
        self.options = [
            ("🐱 PyGame CatSpace", self.start_cat_space),
            ("🐍 PyGame SnakeAppleSpace", self.start_snake_space),
            ("🐶 PyGame DogSearch", self.start_dog_search),
            ("❌ Salir", self.exit_app)
        ]
        self.selected_index = 0

    # --- Funciones Módulo ---
    def start_cat_space(self):
        return run_cat_space(self.screen, self.clock)

    def start_snake_space(self):
        print("Cargando SnakeAppleSpace...")
        # Devuelve 'MENU' temporalmente hasta implementar el archivo real
        return "MENU" 

    def start_dog_search(self):
        print("Cargando DogSearch...")
        return "MENU"

    def exit_app(self):
        return "EXIT"

    # --- Dibujado del Menú ---
    def draw_menu(self):
        self.screen.fill(COLOR_BG)

        # Título Principal
        title_text = self.title_font.render("SPACE MINI-ARCADE", True, COLOR_TITLE)
        self.screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 80))

        subtitle_font = pygame.font.SysFont("arial", 18)
        sub_text = subtitle_font.render("Selecciona un juego con ↑ ↓ y presiona ENTER", True, COLOR_TEXT)
        self.screen.blit(sub_text, (WIDTH // 2 - sub_text.get_width() // 2, 140))

        # Opciones del menú
        start_y = 240
        spacing = 60

        for i, (label, _) in enumerate(self.options):
            if i == self.selected_index:
                color = COLOR_SELECTED
                display_text = f"> {label} <"
            else:
                color = COLOR_TEXT
                display_text = label

            option_surface = self.option_font.render(display_text, True, color)
            x_pos = WIDTH // 2 - option_surface.get_width() // 2
            y_pos = start_y + (i * spacing)
            self.screen.blit(option_surface, (x_pos, y_pos))

        pygame.display.flip()

    # --- Bucle del Menú ---
    def run(self):
        in_menu = True
        while in_menu:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    in_menu = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selected_index = (self.selected_index - 1) % len(self.options)
                    elif event.key == pygame.K_DOWN:
                        self.selected_index = (self.selected_index + 1) % len(self.options)
                    elif event.key == pygame.K_RETURN:
                        # Ejecutar la opción seleccionada
                        _, action = self.options[self.selected_index]
                        result = action()

                        if result == "EXIT":
                            in_menu = False

            self.draw_menu()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    launcher = ArcadeLauncher()
    launcher.run()