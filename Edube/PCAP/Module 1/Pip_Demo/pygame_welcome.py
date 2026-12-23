"""pygame_welcome.py - Simple pygame test program (Edube PE2 Module 1).

If pygame is not installed yet, install it with:
    pip install pygame
"""

import pygame

run = True
width = 400
height = 100

pygame.init()
screen = pygame.display.set_mode((width, height))

# Default system font, size 48, anti-aliased (True), white RGB (255, 255, 255)
font = pygame.font.SysFont(None, 48)
text = font.render("Welcome to pygame", True, (255, 255, 255))

# Center the text on the hidden screen buffer, then flip it to make it visible
x = (width - text.get_width()) // 2
y = (height - text.get_height()) // 2
screen.blit(text, (x, y))
pygame.display.flip()

# Main event loop: keep the window open until quit, mouse click, or key press
while run:
    for event in pygame.event.get():
        if (
            event.type == pygame.QUIT
            or event.type == pygame.MOUSEBUTTONUP
            or event.type == pygame.KEYUP
        ):
            run = False

pygame.quit()
