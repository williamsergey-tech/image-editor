# Persiapan File dan Aset-aset
from pygame import* 
from random import randint
import time as t
window = display.set_mode((700, 500)) 
display.set_caption("Shooter")
bg = transform.scale(image.load ("ocean.webp"), (700, 500))

current = 'gameplay'

#Musik
mixer.init() 
mixer.music.load('space.ogg') 
mixer.music.play()
mixer.music.set_volume(0.25)
fire_sound=mixer.Sound('fire.ogg')
healt=3
#Kelas GameSprite
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed= player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys [K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys [K_RIGHT] and self.rect.x < 700 - 65:
            self.rect.x += self.speed
    def fire(self):
        bullet=Bullet('bullet.png', self.rect.centerx, self.rect.top,15, 28, 15)
        bullets.add(bullet)

lost=0

class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y=0
            self.rect.x=randint(0, 700 - 80)
            lost = lost+1
class Asteroid (GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = 0
            self.rect.x = randint(0, 700 - 80)
#Membuat asteroid
asteroidl=Asteroid('asteroid.png', randint(0, 620), 48, 30, 50, randint(1, 5))
asteroid2 =Asteroid('asteroid.png' , randint(0, 620), 40, 80, 50, randint(1, 5))
asteroid3 =Asteroid('asteroid.png', randint(0, 620), 40, 80, 50, randint(1, 5))

#Membuat group asteroid
asteroids=sprite.Group()
asteroids.add(asteroidl)
asteroids.add(asteroid2)
asteroids.add(asteroid3)
class Bullet (GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

#Membuat Grup Bullet
bullets = sprite.Group()

#Membuat monsters menentukan kecepatan ufo
monster1 = Enemy('ufo.png', randint(0, 620), -40, 80, 50, randint(1, 3))
monster2 = Enemy('ufo.png', randint(0, 620), -40, 80, 50, randint(1, 3))
monster3 = Enemy('ufo.png', randint(0, 620), -40, 80, 50, randint(1, 3))
monster4 = Enemy('ufo.png', randint(0, 620), -40, 80, 50, randint(1, 3))
monster5 = Enemy('ufo.png', randint(0,620), -40, 80, 50, randint(1, 3))#Membuat group Monster

monsters = sprite.Group()
monsters.add(monster1)
monsters.add(monster2)
monsters.add(monster3)
monsters.add(monster4)
monsters.add(monster5)

ship=Player('rocket.png', 5, 400, 80, 100, 25)

#Inisiasi font

font.init()
font2=font. Font (None, 36)
score = 0 #jumlah musuh yang ditembak
clock=time.Clock()
FPS = 40
finish=False

# Peluru
ammo = 5
reloading = False
reload_time = 0

# Loop Game
run = True
while run:
    clock.tick(FPS)
    #Mendeteksi Event
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:               
                if ammo > 0 and reloading != True:
                    ship.fire()
                    fire_sound.play()
                    ammo -= 1
    if current == 'menu':
        window.blit(bg, (0,0))
    if current == 'gameplay':
        if not finish:
            #deteksi reloading
            if ammo == 0 and reloading == False:
                reloading = True
                start = t.time()
            if reloading:
                reload_time = t.time()- start
            if reload_time > 1:
                reloading = False
                reload_time = 0
                ammo = 5

            collides = sprite.groupcollide(monsters, bullets, True, True)
            if collides:
                monster=Enemy('ufo.png', randint(0, 620), 40, 80, 50, randint(1, 5))
                monsters.add(monster)
                score += 1
            #Membuat text jumlah yang miss
            window.blit(bg, (0,0))
            text_miss=font2.render("Missed: " + str(lost), 1, (255, 255, 25))
            text_score = font2.render("Score: " + str(score), 1, (255, 255, 2))
            #Deteksi kemenangan
            if score==5:
                finish=True
                text_win=font2.render("Kamu Menang!", 1, (255, 255, 255))
                window.blit(text_win, (200, 200))
            if sprite.spritecollide (ship, monsters, False):
                healt -=1
            if sprite.spritecollide (ship, asteroids, False):
                healt -=1
            if lost >5:
                finish =True
                text_lose=font2.render("Kamu Kalah!", 1, (255, 255, 255))
                window.blit(text_lose, (200, 200))
            if healt < 0:
                finish = True
                text_win = font2.render("Game over", 1, (255, 255, 255))
                window.blit(text_win, (200,200))
            ship.reset()
            ship.update()
            monsters.draw(window)
            monsters.update()
            asteroids.draw(window)
            asteroids.update()
            window.blit(text_miss, (10, 50)) #Menampilkan jumlah miss
            window.blit(text_score, (10, 20)) #Menampilkan jumlah score
            bullets.draw(window)
            bullets.update()
    display.update()