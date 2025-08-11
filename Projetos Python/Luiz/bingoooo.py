from os import system
from random import choice
from time import sleep
import pygame

pygame.init()

pygame.mixer.music.set_volume(1)
musica_de_fundo = pygame.mixer.music.load('milhao_recortado.wav')
pygame.mixer.music.play(1)

som = pygame.mixer.Sound('smw_coin.wav')
cabou = pygame.mixer.Sound('ricasso.wav')


system('cls')
numeros = []
n_sorteados = []
x = 0
while x <= 79:
    x += 1
    numeros.append(x)

sleep(1)
print(f'Estudios ZABO apresentam: \033[32mBingo da Família Farias!!!\033[m')
sleep(1)

input('Tecle \033[32m"Enter"\033[m para iniciar!!!')
som.play()
pygame.mixer.music.set_volume(0.15)
system('cls')
ciclos = 0
menu = 1
while menu != 0:
    sorteados = choice(numeros)
    ciclos += 1  
    numeros.remove(sorteados)
    n_sorteados.append(sorteados)
    menu = int(input((f'''\033[32mO {ciclos}º número sorteado foi: {sorteados}\033[m         
\033[33mNúmeros sorteados até o momento: {n_sorteados}\033[m       
\033[35mAperte 1 para sortear o próximo número
0 para encerrar o jogo
2 para ver os itens sorteados organizados de forma crescente: \033[m''')))  
    system('cls')
    if menu == 2:
        print(sorted(n_sorteados))
        menu = int(input(f'''\033[32mO {ciclos}º (último) número sorteado foi: {sorteados}\033[m
\033[35mAperte 1 para sortear o próximo número 
0 para encerrar o jogo: \033[m'''))    
    system('cls')
    som.play()
    
cabou.play()
print(f'Foram sorteadas {ciclos} pedras')
print(n_sorteados)
pygame.mixer.music.set_volume(0)
sleep(15)