from pygame import *
from time import sleep

#виджеты
window = display.set_mode((1000,700))
display.set_caption('Labirint')
#создание виджетов
#transform.smoothscale - для больших
background = transform.scale(image.load('background.jpg'),(1000,700))
cyborg = transform.scale(image.load('cyborg.png'),(100,100))
#надпись
font.init()
lab = font.Font(None,80)
w_lab = lab.render('You win!',True,(0,255,0))
l_lab = lab.render('You lose!',True,(255,0,0))
#музыка
mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.set_volume(0.4)
mixer.music.play()
kick = mixer.Sound('kick.ogg')
monei = mixer.Sound('money.ogg')
#GameSprite
class GameSprite(sprite.Sprite):
    def __init__(self,photo_png,x,y,speed):
        super().__init__()
        self.speed = speed
        self.image = transform.scale(image.load(photo_png),(100,100))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        #draw.rect(self.image, (0,200,0), self.rect)
        window.blit(self.image,(self.rect.x,self.rect.y))
class Player(GameSprite):
    def __init__(self,photo_png,x,y,speed):
        super().__init__(photo_png,x,y,speed)
        self.speed = speed
        self.image = transform.scale(image.load(photo_png),(70,70))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def update(self):
        keys_pressed = key.get_pressed()  
        if keys_pressed[K_w] and self.rect.y >= 0:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y <= 600:
            self.rect.y += self.speed
        if keys_pressed[K_d] and self.rect.x <= 900:
            self.rect.x += self.speed
        if keys_pressed[K_a] and self.rect.x >= 0:  
            self.rect.x -= self.speed 
        #draw.rect(window, (0,100,0), self.rect)
class Enemy(GameSprite):
    def __init__(self,photo_png,x,y,speed,direction):
        super().__init__(photo_png,x,y,speed)
        self.speed = speed
        self.image = transform.scale(image.load(photo_png),(100,100))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.direction = direction
    def update(self):
        if self.rect.x < 430:
            self.direction = 'right'
        elif self.rect.x == 900 :
            self.direction = 'left'
        if self.direction == 'left':
            self.rect.x -= self.speed
        if self.direction == 'right':
            self.rect.x += self.speed
class Wall(sprite.Sprite):
    def __init__(self,photo_png,x,y):
        super().__init__()
        self.image = transform.scale(image.load(photo_png),(200,30))
        self.rect = self.image.get_rect(center=(100,15))
        self.rect.x = x
        self.rect.y = y
        self.rect = self.image.get_rect(center=(self.rect.x,self.rect.y))
    def reset(self):
        window.blit(self.image,self.rect)
        #draw.rect(window, (200,0,0), self.rect)
    def rotate_img(self):
        self.image = transform.rotate(self.image,90)
        self.rect = self.image.get_rect(center=self.rect.center)
        #self.color = color
        #self.image = Surface((100,20))
        #self.image.fill(self.color
class Clad(sprite.Sprite):
    def __init__(self,photo_png,x,y):
        super().__init__()
        self.image = transform.scale(image.load(photo_png),(100,100))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
class Cactus(sprite.Sprite):
    def __init__(self,photo_png,x,y):
        super().__init__()
        self.image = transform.scale(image.load(photo_png),(40,40))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
#создание GameSprite
hero = Player('hero.png',50,50,10)
enemy1 = Enemy('cyborg.png',900,410,2,'left')
enemy2 = Enemy('cyborg.png',430,500,5,'right')
money = Clad('treasure.png',650,600)

#часть 1
wall1 = Wall('palma.jpg.jpg',170,100)
wall1.rotate_img()
wall2 = Wall('palma.jpg.jpg',170,300)
wall2.rotate_img()
wall3 = Wall('palma.jpg.jpg',170,470)
wall3.rotate_img()
wall4 = Wall('palma.jpg.jpg',400,200)
wall4.rotate_img()
wall5 = Wall('palma.jpg.jpg',400,400)
wall5.rotate_img()
wall6 = Wall('palma.jpg.jpg',400,600)
wall6.rotate_img()
# часть 2
wall7 = Wall('palma.jpg.jpg',485,100)
wall8 = Wall('palma.jpg.jpg',885,100)
wall82 = Wall('palma.jpg.jpg',910,100)
wall9 = Wall('palma.jpg.jpg',570,310)
wall9.rotate_img()
wall10 = Wall('palma.jpg.jpg',800,310)
wall10.rotate_img()
clock = time.Clock()

FPS = 60
finish = False
game = True
while game:
    if finish != True:
        #отрисовка виджетов
        window.blit(background,(0,0))
        money.reset()
        hero.reset()
        enemy1.reset()
        enemy2.reset()
        wall1.reset()
        wall2.reset()
        wall3.reset()
        wall4.reset()
        wall5.reset()
        wall6.reset()
        wall7.reset()
        wall8.reset()
        wall82.reset()
        wall9.reset()
        wall10.reset()
        #движение виджетов
        hero.update()
        enemy1.update()
        enemy2.update()
        #победа
        if sprite.collide_rect(hero, money):
            finish = True
            monei.play()
            window.blit(w_lab,(400,300))
        #проигрыш
        elif sprite.collide_rect(hero, enemy1) or sprite.collide_rect(hero, enemy2):
            finish = True
            kick.play()
            window.blit(l_lab,(400,300))
        elif sprite.collide_rect(hero, wall1) or sprite.collide_rect(hero, wall2) or sprite.collide_rect(hero, wall3) or sprite.collide_rect(hero, wall4) or sprite.collide_rect(hero, wall5) or sprite.collide_rect(hero, wall6) or sprite.collide_rect(hero, wall7) or sprite.collide_rect(hero, wall8) or sprite.collide_rect(hero, wall9) or sprite.collide_rect(hero, wall10) or sprite.collide_rect(hero, wall2):
            finish = True
            kick.play()
            window.blit(l_lab,(400,300))
    for e in event.get():
        if e.type == QUIT:
            game = False
    #FPS
    clock.tick(FPS)
    display.update()