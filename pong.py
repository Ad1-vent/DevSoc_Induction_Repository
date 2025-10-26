import pygame
import sys
import random

pygame.init() #initiating the pygame library


def reset_ball():

    global ball_speed_x, ball_speed_y


    ball.x = screen_width/2 
    ball.y = screen_height/2
    ball_speed_x *= random.choice([1,-1])
    ball_speed_y *= random.choice([1,-1])


def point_won(win):

    global cpu_points, player_points

    if win == "CPU":
        cpu_points+=1
    if win == "Player":
        player_points+=1

    reset_ball()



def animate_ball():

    global ball_speed_x, ball_speed_y

    if ball.bottom >=screen_height or ball.top<=0:
        ball_speed_y*=-1

    if ball.right >=screen_width or ball.left<=0:
        ball_speed_x*=-1

    if ball.left <=0:
        point_won("Player")

    if ball.right >= screen_width:
        point_won("CPU")


    if ball.colliderect(player_paddle) or ball.colliderect(cpu_paddle):
        ball_speed_x*=-1




        #change pos of ball

    ball.x+=ball_speed_x
    ball.y+=ball_speed_y





def animate_player():

    global player_speed

    player_paddle.y += player_speed

    if player_paddle.top <= 0:
        player_paddle.top = 0

    if player_paddle.bottom >= screen_height:
        player_paddle.bottom = screen_height




def animate_cpu():

    global cpu_speed

    
    if cpu_paddle.centery < ball.centery - 4:
        cpu_paddle.y += 6

    elif cpu_paddle.centery > ball.centery + 4:
        cpu_paddle.y -= 6

    if cpu_paddle.top <= 0:
        cpu_paddle.top = 0

    if cpu_paddle.bottom >= screen_height:
        cpu_paddle.bottom = screen_height

    cpu_paddle.y += cpu_speed

    



#setting up screen width and height

screen_width=1280
screen_height=800

#setting up the actual screen 

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Pong!") #title
clock = pygame.time.Clock() #controls the framerate (how fast the game runs)


#Defining the in-game objects like the ball and the paddles

ball=pygame.Rect(0,0,20,20)
ball.center=(screen_width/2, screen_height/2)

cpu_paddle=pygame.Rect(0,0,15,100)
cpu_paddle.center=(0, screen_height/2)

player_paddle=pygame.Rect(0,0,15,100)
player_paddle.center=(screen_width, screen_height/2)

ball_speed_x=6
ball_speed_y=6

player_speed = 0
cpu_speed = 0

cpu_points = 0
player_points = 0

score_font = pygame.font.Font(None, 100)

#main loop


while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                player_speed=-6
            
            if event.key == pygame.K_DOWN:
                player_speed=6

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                player_speed=0
            
            if event.key == pygame.K_DOWN:
                player_speed=0

    
    animate_ball()
    animate_player()
    animate_cpu()




    #drawing all objects on screen

    screen.fill('Black')

    cpu_score_surface = score_font.render(str(cpu_points), True, 'white')
    player_score_surface = score_font.render(str(player_points), True, 'white')
    screen.blit(cpu_score_surface, (screen_width/4 , 20))
    screen.blit(player_score_surface, (3*screen_width/4 , 20))

    pygame.draw.aaline(screen, 'yellow',(screen_width/2,0), (screen_width/2, screen_height))
    pygame.draw.rect(screen, 'white', cpu_paddle)
    pygame.draw.rect(screen, 'white', player_paddle)
    pygame.draw.ellipse(screen, 'white', ball)

    #updating the screen

    pygame.display.update()
    clock.tick(60)


