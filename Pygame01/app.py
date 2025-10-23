import pygame
from pygame.locals import *
from sys import exit

# Inicialização do Pygame
pygame.init()

# Define a largura e a altura da janela
largura = 600
altura = 400

# Cria as dimensões 
janelinha = pygame.display.set_mode((largura, altura))

# Define o título . 
pygame.display.set_caption('Meu jogo em pygame')

# Loop principal do jogo
while True:

    # Captura os eventos do jogo
    for event in pygame.event.get():

        # (clique no botão 'X' da janela)
        if event.type == QUIT:

            # Encerra o jogo
            pygame.quit()

            # Sai do jogo
            exit()
    pygame.draw.rect(janelinha,(255,0,0,(200,300,40,20)))
    pygame.draw.rect(janelinha,(0,255,0,(100,200,40,20)))


    # Atualiza a tela a cada iteração do loop
    pygame.display.update()
