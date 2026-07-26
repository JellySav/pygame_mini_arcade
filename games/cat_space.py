import pygame
import random
import sys

# --- Constantes y Configuración de CatSpace ---
WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores Espaciales/Gatunos
COLOR_SPACE = (10, 10, 25)
COLOR_FELINO = (255, 180, 200) # Rosa pastel
COLOR_OVILLO = (0, 255, 150)   # Verde Neón
COLOR_RATON = (150, 150, 160)  # Gris

# --- Clases de Objetos (Sprites) ---

class GatoJugador(pygame.sprite.Sprite):
    """La nave principal controlada por el usuario."""
    def __init__(self):
        super().__init__()
        # Placeholder visual: Un cuadrado rosa
        self.image = pygame.Surface((50, 40))
        self.image.fill(COLOR_FELINO)
        # Puedes añadirle "orejas" dibujando rectángulos más pequeños
        pygame.draw.rect(self.image, (255, 100, 150), (5, 0, 10, 10)) # Oreja izq
        pygame.draw.rect(self.image, (255, 100, 150), (35, 0, 10, 10)) # Oreja der
        
        self.rect = self.image.get_rect()
        # Posición inicial: centro inferior
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 20
        self.speed = 8

    def update(self):
        """Maneja el movimiento con teclado."""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

class OvilloDisparo(pygame.sprite.Sprite):
    """Proyectil lanzado por el gato."""
    def __init__(self, x, y):
        super().__init__()
        # Placeholder visual: Un círculo verde
        self.image = pygame.Surface((10, 10), pygame.SRCALPHA)
        pygame.draw.circle(self.image, COLOR_OVILLO, (5, 5), 5)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = -10 # Sube

    def update(self):
        """El disparo sube y se elimina si sale de pantalla."""
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill() # Elimina de todos los grupos de sprites

class RatonEnemigo(pygame.sprite.Sprite):
    """Obstáculo que baja."""
    def __init__(self):
        super().__init__()
        # Placeholder visual: Rectángulo gris
        size = random.randint(30, 60)
        self.image = pygame.Surface((size, size))
        self.image.fill(COLOR_RATON)
        self.rect = self.image.get_rect()
        # Aparece en una X aleatoria arriba
        self.rect.x = random.randrange(0, WIDTH - self.rect.width)
        self.rect.y = random.randrange(-150, -100)
        self.speed_y = random.randint(3, 7)

    def update(self):
        """Baja y reaparece arriba si llega al final."""
        self.rect.y += self.speed_y
        if self.rect.top > HEIGHT:
            # En lugar de kill(), lo reubicamos para ahorrar memoria
            self.rect.x = random.randrange(0, WIDTH - self.rect.width)
            self.rect.y = random.randrange(-150, -100)
            self.speed_y = random.randint(3, 7)

# --- Funciones Auxiliares del Bucle ---

def draw_text(screen, text, size, x, y, color=(255, 255, 255)):
    """Dibuja texto centrado en la pantalla."""
    font = pygame.font.SysFont("arial", size, bold=True)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    screen.blit(text_surface, text_rect)

# --- FUNCIÓN PRINCIPAL (Llamada desde el Launcher) ---

def run_cat_space(screen, clock):
    """Bucle principal de CatSpace."""
    
    # 1. Creación de Grupos de Sprites
    all_sprites = pygame.sprite.Group()
    enemigos = pygame.sprite.Group()
    disparos = pygame.sprite.Group()

    # Creación del Jugador
    gato = GatoJugador()
    all_sprites.add(gato)

    # Creación inicial de enemigos (ratones)
    for i in range(10):
        raton = RatonEnemigo()
        all_sprites.add(raton)
        enemigos.add(raton)

    # Variables de estado del juego
    running = True
    game_over = False
    score = 0

    # 2. Bucle del Juego
    while running:
        # --- A. Manejo de Eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "EXIT" # Cierra toda la app
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False # Vuelve al menú
                
                # MECÁNICA DE DISPARO (Barra Espaciadora)
                if event.key == pygame.K_SPACE and not game_over:
                    ovillo = OvilloDisparo(gato.rect.centerx, gato.rect.top)
                    all_sprites.add(ovillo)
                    disparos.add(ovillo)
                
                # Reiniciar juego si es Game Over
                if event.key == pygame.K_r and game_over:
                    return run_cat_space(screen, clock) # Llamada recursiva para reiniciar

        # --- B. Actualización de Lógica si NO es Game Over ---
        if not game_over:
            all_sprites.update()

            # --- MECÁNICA DE COLISIONES ---

            # 1. Colisión: Disparo toca Enemigo (True, True = elimina ambos)
            hits = pygame.sprite.groupcollide(enemigos, disparos, True, True)
            for hit in hits:
                score += 10 + (hit.rect.width // 10) # Puntos por tamaño
                # Reaparecer un enemigo nuevo
                r = RatonEnemigo()
                all_sprites.add(r)
                enemigos.add(r)

            # 2. Colisión: Enemigo toca Jugador (False = jugador no desaparece aún)
            hits = pygame.sprite.spritecollide(gato, enemigos, False)
            if hits:
                game_over = True # Activar estado Game Over

        # --- C. Dibujado de la Escena ---
        screen.fill(COLOR_SPACE)
        all_sprites.draw(screen)

        # UI: Dibujar Puntaje
        draw_text(screen, f"PECES: {score}", 24, WIDTH // 2, 20, COLOR_FELINO)

        # UI: Pantalla de Game Over
        if game_over:
            # Fondo semi-transparente
            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(128)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            
            draw_text(screen, "GAME OVER", 64, WIDTH // 2, HEIGHT // 2 - 50, (255, 50, 50))
            draw_text(screen, f"Puntaje Final: {score}", 32, WIDTH // 2, HEIGHT // 2 + 20)
            draw_text(screen, "Presiona 'R' para reiniciar o 'ESC' para menú", 20, WIDTH // 2, HEIGHT // 2 + 70, (200, 200, 200))

        pygame.display.flip()
        clock.tick(FPS)

    # Si sale del bucle (running=False) por ESC
    return "MENU"

if __name__ == "__main__":
    # Si ejecutas este archivo solo, funciona independiente del launcher
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("CatSpace Independiente")
    clock = pygame.time.Clock()
    run_cat_space(screen, clock)
    pygame.quit()