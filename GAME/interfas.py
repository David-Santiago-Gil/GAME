import pygame
import sys

# Inicializar pygame
pygame.init()

# Configuración de pantalla
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Vikingo con 2 slots de armas")

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
ROJO = (200, 0, 0)
AZUL = (0, 0, 200)
MARRON = (139, 69, 19)
GRIS = (180, 180, 180)
AMARILLO = (255, 255, 0)

# Fuente
fuente = pygame.font.SysFont("Arial", 28)

# Armas disponibles
armas = {
    1: "Espada",
    2: "Hacha"
}

arma_actual = 1  # Por defecto el slot 1

# Bucle principal
clock = pygame.time.Clock()

def dibujar_vikingo(arma):
    # Posiciones base
    centro_x, centro_y = ANCHO // 2, ALTO // 2

    # Cabeza
    pygame.draw.circle(pantalla, MARRON, (centro_x, centro_y - 60), 30)
    # Casco
    pygame.draw.rect(pantalla, GRIS, (centro_x - 32, centro_y - 90, 64, 25))
    # Cuernos
    pygame.draw.arc(pantalla, AMARILLO, (centro_x - 50, centro_y - 100, 30, 40), 3.14, 4.7, 4)
    pygame.draw.arc(pantalla, AMARILLO, (centro_x + 20, centro_y - 100, 30, 40), 4.7, 6.28, 4)
    # Cuerpo
    pygame.draw.rect(pantalla, ROJO, (centro_x - 20, centro_y - 30, 40, 80))
    # Brazos
    pygame.draw.line(pantalla, MARRON, (centro_x - 20, centro_y), (centro_x - 60, centro_y + 40), 12)
    pygame.draw.line(pantalla, MARRON, (centro_x + 20, centro_y), (centro_x + 60, centro_y + 40), 12)
    # Piernas
    pygame.draw.line(pantalla, MARRON, (centro_x - 10, centro_y + 50), (centro_x - 10, centro_y + 100), 12)
    pygame.draw.line(pantalla, MARRON, (centro_x + 10, centro_y + 50), (centro_x + 10, centro_y + 100), 12)


    # Arma en la mano derecha
    if arma == 1:
        # Espada
        pygame.draw.polygon(
            pantalla, GRIS,
            [
                (centro_x + 60, centro_y - 70),  # Punta arriba
                (centro_x + 50, centro_y - 30),  # Base izquierda
                (centro_x + 70, centro_y - 30)   # Base derecha
            ]
        )
        
                # Mango pequeño, debajo del mango grande y tocando la mano
        pygame.draw.rect(
            pantalla, ROJO,
            (centro_x + 57, centro_y - 10, 6, 60)  # x, y, ancho, alto
        )
        
        # Mango grande, alineado con la base del triángulo
        pygame.draw.rect(
            pantalla, GRIS,
            (centro_x + 50, centro_y - 30, 20, 50)  # x, y, ancho, alto
        )

        # Detalle en la empuñadura
        pygame.draw.rect(
            pantalla, AMARILLO,
            (centro_x + 54, centro_y + 18 , 12, 6)  # x, y, ancho, alto
        )
        
        
    else:
        # Hacha
        
        punto1 = (centro_x + 105, centro_y - 10)
        punto2 = (centro_x + 105, centro_y + 20)
        punto3 = (centro_x + 75, centro_y - 10)
        
        pygame.draw.polygon(pantalla, GRIS, [punto1, punto2, punto3])
        pygame.draw.rect(pantalla, ROJO, (centro_x + 60, centro_y - 10, 10, 75))
        pygame.draw.rect(pantalla, GRIS,(centro_x + 54, centro_y - 10 , 45, 12))
     
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                arma_actual = 1
            elif event.key == pygame.K_2:
                arma_actual = 2

    # Dibujar fondo
    pantalla.fill(BLANCO)
    
    # Dibujar Vikingo
    dibujar_vikingo(arma_actual)
    

    # Mostrar arma equipada
    texto = fuente.render(f"Arma equipada: {armas[arma_actual]}", True, NEGRO)
    pantalla.blit(texto, (20, 20))

    # Dibujar slots de armas
    slot1 = fuente.render("Slot 1: Espada", True, NEGRO if arma_actual != 1 else AZUL)
    slot2 = fuente.render("Slot 2: Hacha", True, NEGRO if arma_actual != 2 else AZUL)
    pantalla.blit(slot1, (20, 60))
    pantalla.blit(slot2, (20, 100))

    pygame.display.flip()
    clock.tick(60)