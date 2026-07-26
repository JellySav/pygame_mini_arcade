import pygame

def run_dog_search(screen, clock):
    """
    Ejecuta el bucle principal de CatSpace usando la misma ventana y reloj del launcher.
    """
    WIDTH, HEIGHT = screen.get_size()
    
    # Variables del juego
    running = True
    player_pos = [WIDTH // 2, HEIGHT - 100]
    speed = 7

    while running:
        # 1. Manejo de Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "EXIT"  # Si cierra la ventana, indicamos cerrar toda la app
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "MENU"  # Volver al menú principal

        # Controles
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_pos[0] > 0:
            player_pos[0] -= speed
        if keys[pygame.K_RIGHT] and player_pos[0] < WIDTH - 50:
            player_pos[0] += speed

        # 2. Dibujado
        screen.fill((20, 15, 35))  # Fondo púrpura espacial
        
        # Título provisorio del juego
        font = pygame.font.SysFont("arial", 28, bold=True)
        text = font.render("🐶 DOG SEARCH - Presiona ESC para salir", True, (255, 255, 255))
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 30))

        # Jugador (Perro - Placeholder rosa)
        pygame.draw.rect(screen, (255, 150, 200), (player_pos[0], player_pos[1], 50, 50))

        pygame.display.flip()
        clock.tick(60)

    return "MENU"