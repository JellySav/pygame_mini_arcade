import pygame
import math
import random

# --- Constantes y Configuración ---
WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores Espaciales
COLOR_SPACE = (12, 18, 30)
COLOR_SERPIENTE = (0, 255, 180)  # Verde Neón
COLOR_CABEZA = (100, 255, 220)
COLOR_MANZANA = (255, 60, 90)    # Rojo Neón
COLOR_TEXTO = (220, 220, 240)

class SnakeAppleSpaceGame:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.running = True
        self.game_over = False
        self.score = 0

        # --- Física de la Cabeza ---
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.angle = 0.0          # Ángulo en grados (0 = mirando a la derecha)
        self.vx = 0.0             # Velocidad en X
        self.vy = 0.0             # Velocidad en Y
        
        # Parámetros de Inercia
        self.thrust = 0.25        # Aceleración al presionar propulsor
        self.turn_speed = 4.5     # Velocidad de rotación
        self.friction = 0.985     # Fricción espacial (resistencia progresiva)
        self.max_speed = 8.0      # Límite de velocidad
        self.head_radius = 12

        # --- Historial de Posiciones (para el cuerpo) ---
        # Guardamos (x, y) de la cabeza en cada frame
        self.history = []
        self.body_length = 5      # Número de segmentos iniciales
        self.segment_spacing = 10 # Distancia en frames entre cada segmento del cuerpo

        # --- Manzana Espacial ---
        self.apple_radius = 10
        self.apple_pos = [0, 0]
        self.spawn_apple()

    def spawn_apple(self):
        """Genera una manzana espacial en una posición aleatoria dentro del mapa."""
        padding = 40
        self.apple_pos = [
            random.randint(padding, WIDTH - padding),
            random.randint(padding, HEIGHT - padding)
        ]

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "EXIT"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                if event.key == pygame.K_r and self.game_over:
                    # Reiniciar el juego
                    self.__init__(self.screen, self.clock)

        return None

    def update(self):
        if self.game_over:
            return

        # 1. Controles de Movimiento y Rotación
        keys = pygame.key.get_pressed()

        # Rotación
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.angle -= self.turn_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.angle += self.turn_speed

        # Aceleración / Propulsión
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            rad = math.radians(self.angle)
            self.vx += math.cos(rad) * self.thrust
            self.vy += math.sin(rad) * self.thrust

        # 2. Aplicar Fricción Espacial
        self.vx *= self.friction
        self.vy *= self.friction

        # Limitar Velocidad Máxima
        speed = math.hypot(self.vx, self.vy)
        if speed > self.max_speed:
            self.vx = (self.vx / speed) * self.max_speed
            self.vy = (self.vy / speed) * self.max_speed

        # 3. Actualizar Posición de la Cabeza
        self.x += self.vx
        self.y += self.vy

        # Guardar en el historial de posiciones
        self.history.insert(0, (self.x, self.y))
        
        # Mantener el historial acotado al tamaño del cuerpo necesario
        max_history_needed = self.body_length * self.segment_spacing + 10
        if len(self.history) > max_history_needed:
            self.history.pop()

        # 4. Colisión con Bordes (Límites Espaciales)
        if (self.x - self.head_radius < 0 or self.x + self.head_radius > WIDTH or
            self.y - self.head_radius < 0 or self.y + self.head_radius > HEIGHT):
            self.game_over = True

        # 5. Colisión con la Manzana
        dist_to_apple = math.hypot(self.x - self.apple_pos[0], self.y - self.apple_pos[1])
        if dist_to_apple < self.head_radius + self.apple_radius:
            self.score += 10
            self.body_length += 2 # Crece el cuerpo
            self.spawn_apple()

        # 6. Colisión con el propio cuerpo (Autocolisión)
        # Ignoramos los primeros segmentos cercanos a la cabeza para evitar falsos positivos
        for i in range(3, self.body_length):
            idx = i * self.segment_spacing
            if idx < len(self.history):
                seg_x, seg_y = self.history[idx]
                dist_to_seg = math.hypot(self.x - seg_x, self.y - seg_y)
                if dist_to_seg < self.head_radius * 0.8:
                    self.game_over = True
                    break

    def draw(self):
        self.screen.fill(COLOR_SPACE)

        # 1. Dibujar Manzana Espacial (con brillo interno)
        pygame.draw.circle(self.screen, COLOR_MANZANA, self.apple_pos, self.apple_radius)
        pygame.draw.circle(self.screen, (255, 200, 200), (self.apple_pos[0] - 3, self.apple_pos[1] - 3), 3)

        # 2. Dibujar Cuerpo de la Serpiente (usando el historial de posiciones)
        for i in range(self.body_length - 1, 0, -1):
            idx = i * self.segment_spacing
            if idx < len(self.history):
                pos = self.history[idx]
                radius = max(4, self.head_radius - (i * 0.3)) # Se vuelve ligeramente más delgado al final
                pygame.draw.circle(self.screen, COLOR_SERPIENTE, (int(pos[0]), int(pos[1])), int(radius))

        # 3. Dibujar Cabeza con Indicador de Dirección
        head_pos = (int(self.x), int(self.y))
        pygame.draw.circle(self.screen, COLOR_CABEZA, head_pos, self.head_radius)

        # Pequeño visor/ojo que indica hacia dónde apunta la cabeza
        rad = math.radians(self.angle)
        eye_x = int(self.x + math.cos(rad) * (self.head_radius - 3))
        eye_y = int(self.y + math.sin(rad) * (self.head_radius - 3))
        pygame.draw.circle(self.screen, (20, 20, 40), (eye_x, eye_y), 3)

        # 4. Dibujar Interfaz de Usuario (Puntaje)
        font = pygame.font.SysFont("arial", 22, bold=True)
        score_surface = font.render(f"MANZANAS: {self.score}", True, COLOR_TEXTO)
        self.screen.blit(score_surface, (20, 20))

        # Indicador de controles
        ctrl_font = pygame.font.SysFont("arial", 14)
        ctrl_surface = ctrl_font.render("Controles: [A/D] Giro | [W] Propulsor | [ESC] Menú", True, (150, 150, 180))
        self.screen.blit(ctrl_surface, (WIDTH - ctrl_surface.get_width() - 20, 20))

        # 5. Overlay de Game Over
        if self.game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(150)
            overlay.fill((0, 0, 0))
            self.screen.blit(overlay, (0, 0))

            font_go = pygame.font.SysFont("arial", 56, bold=True)
            text_go = font_go.render("GAME OVER", True, (255, 70, 70))
            self.screen.blit(text_go, (WIDTH // 2 - text_go.get_width() // 2, HEIGHT // 2 - 60))

            font_sub = pygame.font.SysFont("arial", 24)
            text_sub = font_sub.render(f"Puntaje Final: {self.score}", True, COLOR_TEXTO)
            self.screen.blit(text_sub, (WIDTH // 2 - text_sub.get_width() // 2, HEIGHT // 2 + 10))

            text_retry = font_sub.render("Presiona 'R' para reiniciar o 'ESC' para salir al menú", True, (180, 180, 200))
            self.screen.blit(text_retry, (WIDTH // 2 - text_retry.get_width() // 2, HEIGHT // 2 + 50))

        pygame.display.flip()

    def run(self):
        while self.running:
            action = self.handle_events()
            if action == "EXIT":
                return "EXIT"

            self.update()
            self.draw()
            self.clock.tick(FPS)

        return "MENU"


def run_snake_apple_space(screen, clock):
    """Función de entrada llamada por el launcher principal."""
    game = SnakeAppleSpaceGame(screen, clock)
    return game.run()


if __name__ == "__main__":
    # Permite probar este juego de forma independiente
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("🐍 PyGame: SnakeAppleSpace")
    clock = pygame.time.Clock()
    run_snake_apple_space(screen, clock)
    pygame.quit()
