import pygame
pygame.init()
screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("MATCH UP GAME :)")
screen.fill("pink")
pygame.display.update()
lu=pygame.image.load("l8-matching game/ludo.png")
cc=pygame.image.load("l8-matching game/candycrush.jpg")
ss=pygame.image.load("l8-matching game/subwaysurfer.png")
tr=pygame.image.load("l8-matching game/temple run.png")
screen.blit(lu,(130,100))
screen.blit(cc,(130,200))
screen.blit(ss,(130,300))
screen.blit(tr,(130,400))
font=pygame.font.SysFont("Serif",40)
text=font.render("subway surfer",True,"black")
texttwo=font.render("temple run",True,"black")
textthree=font.render("candy crush",True,"black")
textfour=font.render("ludo",True,"black")
screen.blit(text,(300,100))
screen.blit(texttwo,(300,200))
screen.blit(textthree,(300,300))
screen.blit(textfour,(300,400))
pygame.display.update()





while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            exit()
        if i.type==pygame.MOUSEBUTTONDOWN:
            pos=pygame.mouse.get_pos()
            pygame.draw.circle(screen,"black",(pos),10,0)
            pygame.display.update()
        if i.type==pygame.MOUSEBUTTONUP:
            postwo=pygame.mouse.get_pos()   
            pygame.draw.line(screen,"black",(pos),(postwo),5)
            pygame.draw.circle(screen,"black",(postwo),10,0)
            pygame.display.update()
            
