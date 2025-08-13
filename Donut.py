import pygame
import os
import math

r, g, b = 255, 100, 50  # starting color
BLACK = (0, 0, 0)

os.environ['SDL_VIDEO_CENTERED'] = '1'
RES = WIDTH , HEIGHT = 1200 , 800
FPS = 60

pixel_width = 2
pixel_height = 2

R1 = 80  # Radius of tube
R2 = 160  # Distance from center of hole to center of tube
K1 = 500  # Scaling factor

theta_step = 0.07
phi_step   = 0.03

# rotation
A = 0  # rotation around y-axis
B = 0  # rotation around x-axis
C = 0  # rotation around z-axis

frame = 0


pygame.init()
screen = pygame.display.set_mode(RES)
clock = pygame.time.Clock()
pygame.display.set_caption("Donut")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)
    A += 0.03  # speed of rotation around y-axis
    B += 0.0001  # speed of rotation around x-axis
    C += 0.02  # speed of rotation around z-axis

    r = int(127 * math.sin(frame * 0.02) + 128)  # smooth red wave
    g = int(127 * math.sin(frame * 0.02 + 2) + 128)  # phase-shifted green
    b = int(127 * math.sin(frame * 0.02 + 4) + 128)  # phase-shifted blue

    frame+=1



    for theta in range(0,628,10):   # it adds 10 in each step to 10
        for phi in range(0,628,10):
            t = theta / 100
            p = phi / 100

            # 1️⃣ Donut parametric equation (3D coordinates)
            x = (R2 + R1 * math.cos(t)) * math.cos(p)
            y = (R2 + R1 * math.cos(t)) * math.sin(p)
            z = R1 * math.sin(t)

            # Rotate around X-axis (B)
            x1 = x
            y1 = y * math.cos(B) - z * math.sin(B)
            z1 = y * math.sin(B) + z * math.cos(B)

            # Rotate around Y-axis (A)
            x2 = x1 * math.cos(A) + z1 * math.sin(A)
            y2 = y1
            z2 = -x1 * math.sin(A) + z1 * math.cos(A)

            # Rotate around Z-axis (C)
            x3 = x2 * math.cos(C) - y2 * math.sin(C)
            y3 = x2 * math.sin(C) + y2 * math.cos(C)
            z3 = z2

            # 3️⃣ Projection to 2D
            ooz = 1 / (z3 + 500)
            xp = int(WIDTH / 2 + K1 * ooz * x3)
            yp = int(HEIGHT / 2 - K1 * ooz * y3)

            # Draw pixel
            pygame.draw.rect(screen, (r, g, b), (xp, yp, pixel_width, pixel_height))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
