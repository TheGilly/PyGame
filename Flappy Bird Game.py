import pygame as py
py.init()

Screen = py.display.set_mode((800, 800))
py.display.set_caption("Flappy Bird Game")


Bird = py.image.load("Flappy-Bird-PNG-Image.png")
Pipe = py.image.load("Flappy-bird-pipe-png-transparent-background-removebg-preview (1).png")
Bird = py.transform.scale(Bird, (40, 40))
Pipe = py.transform.scale(Pipe, (100, 330))
Pipe2 = py.transform.rotate(Pipe, 180)

P1X = 200
P2X = 200
P3X = 550
P4X = 550

BY = 400

BirdSprite = Bird.get_rect()
BirdSprite.center = (20, BY)

P1Sprite = Pipe.get_rect()
P1Sprite.center = (P1X, 600) 

P2Sprite = Pipe2.get_rect()
P2Sprite.center = (P2X, 100)

P3Sprite = Pipe.get_rect()
P3Sprite.center = (P3X, 600)

P4Sprite = Pipe2.get_rect()
P4Sprite.center = (P4X, 0)

Velocity = 0.5

Score = 0
font1 = py.font.SysFont("Arial", 20)

Running = True

Gravity = 0.8


while Running:

    BY = BY + Gravity

    P1X = P1X - Velocity
    P2X = P2X - Velocity
    P3X = P3X - Velocity
    P4X = P4X - Velocity

    if P1X < 0:
        P1X = 800
        Score = Score + 1
    if P2X < 0:
        P2X = 800
    if P3X < 0:
        P3X = 800
        Score = Score + 1
    if P4X < 0:
        P4X = 800

    for event in py.event.get():
        if event.type == py.QUIT:
            Running = False


    

       

    keys = py.key.get_pressed()
    if keys [py.K_SPACE]:
        BY = BY - 8

    if BirdSprite.colliderect(P1Sprite) or BirdSprite.colliderect(P2Sprite) or BirdSprite.colliderect(P3Sprite) or BirdSprite.colliderect(P4Sprite):
        text2 = font1.render("Game Over", "black", True)
        Velocity = 0
        Gravity = 0


        
   


    Screen.fill("blue")
    text1 = font1.render("Score: " + str(Score), "black", True)
    Screen.blit(text1, (350,350))
    #Screen.blit(text2, (450,350))
    Screen.blit(Bird, BirdSprite)
    BirdSprite.center = (100, BY)
    P1Sprite.center = (P1X, 600)
    Screen.blit(Pipe, P1Sprite)
    
    P2Sprite.center = (P2X, 100)
    Screen.blit(Pipe2, P2Sprite)
    P3Sprite.center = (P3X, 600)
    Screen.blit(Pipe, P3Sprite)
    P4Sprite.center = (P4X, 0)
       
    Screen.blit(Pipe2, P4Sprite)
    py.display.update()






































py.quit()