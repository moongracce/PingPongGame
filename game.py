from pygame import *

class GameSprite(sprite.Sprite):
  def __init__(self, player_image, player_x, player_y, player_speed, weight, height):
    super().__init__()
    self.image = transform.scale(image.load(player_image), (weight, height))
    self.speed = player_speed
    self.rect = self.image.get_rect()
    self.rect.x = player_x
    self.rect.y = player_y

  def reset(self):
    window.blit(self.image, (self.rect.x, self.rect.y))

#window game scene
back = (228, 238, 234) #warna background
win_width = 600
win_height = 500
window = display.set_mode((win_width, win_height))
window.fill(back)

#flags for game state
game = True
finish = False
clock = time.Clock()
FPS = 60

#create ball and paddles
ball = GameSprite('tennis_ball.png', 200, 200, 4, 50, 50)
racket1 = GameSprite('racket.png', 30, 200, 4, 50, 150)
racket2 = GameSprite('racket.png', 520, 200, 4, 50, 150)

font.init()
font = font.Font(None, 35)
lose1 = font.render('PLAYER 1 LOSE!', True, (18, 59, 54))
lose2 = font.render('PLAYER 2 LOSE!', True, (18, 59, 54))







