import math
import random
import pygame

SCREEN_WIDTH=800
SCREEN_HEIGHT=500
PLAYER_START_X=370
PLAYER_START_Y=380
ENEMY_START_Y_MIN=50
ENEMY_START_Y_MAX=150
ENEMY_SPEED_X=4
ENEMY_SPEED_Y=40
BULLET_SPEED_Y=10
COLLISION_DISTANCE=27

pygame.init()
clock=pygame.time.Clock()

screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

backround=pygame.image.load("space_background.jpg")
background=pygame.transform.scale(background,(SCREEN_WIDTH,SCREEN_HEIGHT))

pygame.display.set_caption("space invader")
pygame.display.set_icon(pygame.image.load("ufo pic-Photoroom.png"))

playerImg=oygame.image.load('rocket pic-Photoroom.png')
playerImg=pygame.transform.scale(playerImg, (64, 64))
playerX=PLAYER_START_X
playerY=PLAYER_START_Y
playerX_change=0
num_of_enemies=6

enemyImg, enemyX, enemyY, enemyX_change,enemyY_change = [], [], [], [], []

ENEMY_SIZE=50 

for i in range(num_of_enemies):
    enemyImg.append(pygame.transform.scale(pygame.image.load("enemy.png"), (ENEMY_SIZE,ENEMY_SIZE)))