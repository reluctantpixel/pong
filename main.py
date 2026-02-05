# Pong

import simplegui
import random

# initialize globals - pos and vel encode vertical info for paddles
WIDTH = 600
HEIGHT = 400       
BALL_RADIUS = 20
PAD_WIDTH = 8
PAD_HEIGHT = 80
HALF_PAD_WIDTH = PAD_WIDTH / 2
HALF_PAD_HEIGHT = PAD_HEIGHT / 2
LEFT = False
RIGHT = True
ball_vel = [-40.0/60.0, 5.0/60.0]
ball_pos = [WIDTH / 2, HEIGHT / 2]
score1 = 0
score2 = 0
paddle1_pos = [PAD_WIDTH/2, HEIGHT / 2]
paddle2_pos = [(WIDTH - (PAD_WIDTH/2)), HEIGHT / 2]
paddle1_vel = [0,0]
paddle2_vel = [0,0]

# initialize ball_pos and ball_vel for new bal in middle of table
# if direction is RIGHT, the ball's velocity is upper right, else upper left
def spawn_ball(direction):
    global ball_pos, ball_vel # these are vectors stored as lists
    ball_pos = [WIDTH / 2, HEIGHT / 2]
    if direction == 1: #left
        ball_vel = [-(random.randrange(120, 240)/60.0), -(random.randrange(60, 180)/60.0)]
    elif direction == 2: # right
        ball_vel = [(random.randrange(120, 240)/60.0), -(random.randrange(60, 180)/60.0)]

  
    
# define event handlers
def new_game():
    global paddle1_pos, paddle2_pos, paddle1_vel, paddle2_vel  # these are numbers
    global score1, score2  # these are ints
    score1 = 0
    score2 = 0
    spawn_ball (random.choice ([1,2]))
    
    
def draw(c):
    global score1, score2, paddle1_pos, paddle2_pos, ball_pos, ball_vel, paddle1_vel, paddle2_vel
    ball_pos[0] += ball_vel[0]
    ball_pos[1] += ball_vel[1]
    

    
    
#    #code to bounce off left and right gutter for testing
#    if ball_pos[0] >= (WIDTH -PAD_WIDTH -1) - BALL_RADIUS or ball_pos[0] <= (PAD_WIDTH +1) + BALL_RADIUS:
#        ball_vel[0] = -(ball_vel[0])
     

  #bounce off paddle1 and score player 2

    if ball_pos[0] <= PAD_WIDTH + BALL_RADIUS +1 and ball_pos[1] < (paddle1_pos[1] + HALF_PAD_HEIGHT) and ball_pos[1] > (paddle1_pos[1] - HALF_PAD_HEIGHT):
        ball_vel[0] = -(ball_vel[0] *1.10)
    elif ball_pos[0] <= PAD_WIDTH + BALL_RADIUS +1:
        score2 = score2 + 1
        spawn_ball (2)
        
     #bounce off paddle2 and score player 1
    if ball_pos[0] >= WIDTH - PAD_WIDTH - BALL_RADIUS - 1 and ball_pos[1] < (paddle2_pos[1] + HALF_PAD_HEIGHT) and ball_pos[1] > (paddle2_pos[1] - HALF_PAD_HEIGHT):
        ball_vel[0] = -(ball_vel[0] *1.10)
    elif ball_pos[0] >= WIDTH - PAD_WIDTH - BALL_RADIUS - 1:
        score1 = score1 + 1
        spawn_ball (1)


    
    #bounce of top and bottom walls
    if ball_pos[1] <= BALL_RADIUS or ball_pos[1] >= (HEIGHT - 1) - BALL_RADIUS:
        ball_vel[1] = - ball_vel[1]

        
    
        
    # draw mid line and gutters
    c.draw_line([WIDTH / 2, 0],[WIDTH / 2, HEIGHT], 1, "White")
    c.draw_line([PAD_WIDTH, 0],[PAD_WIDTH, HEIGHT], 1, "White")
    c.draw_line([WIDTH - PAD_WIDTH, 0],[WIDTH - PAD_WIDTH, HEIGHT], 1, "White")
        
    # draw ball
    c.draw_circle(ball_pos, BALL_RADIUS, 1, "White", "White")
    
    # update paddle's vertical position, keep paddle on the screen
    paddle1_pos[1] = paddle1_pos[1] + paddle1_vel[1]
    paddle2_pos[1] = paddle2_pos[1] + paddle2_vel[1]
    
    if paddle1_pos[1] <= 0 + HALF_PAD_HEIGHT or paddle1_pos[1] + HALF_PAD_HEIGHT >= 400:
            paddle1_vel[1] = 0
    if paddle2_pos[1] <= 0 + HALF_PAD_HEIGHT or paddle2_pos[1] + HALF_PAD_HEIGHT >= 400:
            paddle2_vel[1] = 0
    
    # draw paddles
    c.draw_polygon([[0, paddle1_pos[1] - HALF_PAD_HEIGHT], [0, paddle1_pos[1] + HALF_PAD_HEIGHT],[PAD_WIDTH, paddle1_pos[1] + HALF_PAD_HEIGHT] , [PAD_WIDTH, paddle1_pos[1] - HALF_PAD_HEIGHT] ], 1, "White", "White")
    c.draw_polygon([[WIDTH - PAD_WIDTH, paddle2_pos[1] - HALF_PAD_HEIGHT], [WIDTH - PAD_WIDTH, paddle2_pos[1] + HALF_PAD_HEIGHT],[592 + PAD_WIDTH, paddle2_pos[1] + HALF_PAD_HEIGHT] , [592 + PAD_WIDTH, paddle2_pos[1] - HALF_PAD_HEIGHT] ], 1, "White", "White")
    
    # draw scores
    c.draw_text(str(score1), [WIDTH/4, 50], 37, "Gray")  
    c.draw_text(str(score2), [WIDTH - (WIDTH/4), 50], 37, "Gray") 
    
def keydown(key):
    global paddle1_vel, paddle2_vel
    acc = 4
    if key == simplegui.KEY_MAP ["w"]:
        paddle1_vel[1] -= acc
    elif key == simplegui.KEY_MAP ["s"]:
        paddle1_vel[1] += acc
        
    
    if key == simplegui.KEY_MAP ["up"]:
        paddle2_vel[1] -= acc
    elif key == simplegui.KEY_MAP ["down"]:
        paddle2_vel[1] += acc
       
   
def keyup(key):
    global paddle1_vel, paddle2_vel
        
    if key == simplegui.KEY_MAP ["w"]:
        paddle1_vel[1] = 0
    elif key == simplegui.KEY_MAP ["s"]:
        paddle1_vel[1] = 0
        
    
    if key == simplegui.KEY_MAP ["up"]:
        paddle2_vel[1] = 0
    elif key == simplegui.KEY_MAP ["down"]:
        paddle2_vel[1] = 0
        


# create frame
frame = simplegui.create_frame("Pong", WIDTH, HEIGHT)
frame.set_draw_handler(draw)
frame.set_keydown_handler(keydown)
frame.set_keyup_handler(keyup)
frame.add_button('New Game', new_game)

# start frame
new_game()
frame.start()
