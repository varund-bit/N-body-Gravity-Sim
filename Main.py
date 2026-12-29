import pygame
from dataclasses import dataclass
import math

@dataclass
class Bodies:
    x: float
    y: float
    radius: float
    mass: float
    vx: float
    vy: float
    ax: float
    ay: float

def dist(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

pygame.init()

# Dimensions
gameWidth = 2000
gameHeight = 2000

G = 6.67430e-11

earthX = 100
earthY = 500
sunX = 800
sunY = 500

earth = Bodies(
    x=1.496e11, y=0, radius=10,
    mass=5.9722e24, vx=0, vy=29780, ax=0, ay=0
)

sun = Bodies(
    x=0, y=0, radius=100,
    mass=1.9885e30, vx=0, vy=0, ax=0, ay=0
)

mass = float(input("how many times earth gravity: "))
earth.mass *= mass

r = dist(sun.x, sun.y, earth.x, earth.y)
mPerpixel = r / abs(sunX - earthX)

dt = 3600

screen = pygame.display.set_mode(
    (gameWidth, gameHeight), pygame.RESIZABLE
)

clock = pygame.time.Clock()

# Camera coordinates (meters)
cameraX = 0
cameraY = 0

running = True
tmp = 1

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Physics
    r = dist(sun.x, sun.y, earth.x, earth.y)
    f = G * ((earth.mass * sun.mass) / r ** 2)

    dx = earth.x - sun.x
    dy = earth.y - sun.y

    sun.ax = f / sun.mass * (dx / r)
    earth.ax = -(f / earth.mass) * (dx / r)

    sun.ay = f / sun.mass * (dy / r)
    earth.ay = -(f / earth.mass) * (dy / r)

    sun.vx += sun.ax * dt
    earth.vx += earth.ax * dt

    sun.vy += sun.ay * dt
    earth.vy += earth.ay * dt

    sun.x += sun.vx * dt
    earth.x += earth.vx * dt

    sun.y += sun.vy * dt
    earth.y += earth.vy * dt

    totalMass = sun.mass + earth.mass
    cameraX = (sun.x * sun.mass + earth.x * earth.mass) / totalMass
    cameraY = (sun.y * sun.mass + earth.y * earth.mass) / totalMass

    # Get current window dimensions
    gameWidth, gameHeight = screen.get_size()

    # Convert world coordinates to screen coordinates
    sunX = (sun.x - cameraX) / mPerpixel + gameWidth / 2
    earthX = (earth.x - cameraX) / mPerpixel + gameWidth / 2

    sunY = gameHeight / 2 - (sun.y - cameraY) / mPerpixel
    earthY = gameHeight / 2 - (earth.y - cameraY) / mPerpixel

    print("Sun x:", sunX, tmp, "hour")
    print("Earth x:", earthX, tmp, "hour")
    tmp += 1

    # Drawing
    screen.fill((0, 0, 0))

    pygame.draw.circle(
        screen, (255, 165, 0),
        (int(sunX), int(sunY)), sun.radius
    )

    pygame.draw.circle(
        screen, (40, 122, 184),
        (int(earthX), int(earthY)), earth.radius
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()