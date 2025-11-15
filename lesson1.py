from pygame import *

win_width = 700
win_height = 500
display.set_caption('Maze')
window = display.set_mode((win_width, win_height))
back = (209, 219, 255)


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed,player_y_speed):
        GameSprite.__init__(self, player_image, player_x, player_y,size_x, size_y)
        self.x_speed = player_x_speed
        self.y_speed = player_y_speed
    
    def update(self):
        self.rect.x += self.x_speed
        self.rect.y += self.y_speed



# sprite
w1 = GameSprite('platform2.png', win_width / 2 - win_width / 3, win_height / 2, 300, 50)
w2 = GameSprite('platform2_v.png',370, 100, 50, 400)
pacman = Player('hero.png', 5, win_height - 80, 80, 80, 0, 0)    


run = True
while run:
    time.delay(50)
    window.fill(back)
    for e in event.get():
        if e.type == QUIT:
            run = False
        
        # tombol ditekan ke bawah
        elif e.type == KEYDOWN:
            if e.key == K_LEFT:
                print('kiri ditekan')
                pacman.x_speed = -5
            
            elif e.key == K_RIGHT:
                pacman.x_speed =+5

            elif e.key == K_UP:
                pacman.y_speed = -5
            
            elif e.key == K_DOWN:
                pacman.y_speed = +5

        # tombol / keyboard dilepas
        elif e.type == KEYUP:
            if e.key == K_LEFT:
                print('kiri dilepas')
                pacman.x_speed = 0
            elif e.key == K_RIGHT:
                pacman.x_speed = 0
            elif e.key == K_UP:
                pacman.y_speed =0
            elif e.key == K_DOWN:
                pacman.y_speed = 0

    w1.draw()
    w2.draw()
    pacman.draw()
    pacman.update()
    display.update()

