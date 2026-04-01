# Name: Masooma Fatima

import turtle

# Setup
screen = turtle.Screen()
screen.title("Balance Scale")
screen.setup(width=700, height=500)
screen.tracer(0)

CANVAS_W = 700
CANVAS_H = 500

# Scale
PIVOT_Y = 20
POST_BOTTOM_Y = -160

LEFT_PAN_X = -160
RIGHT_PAN_X = 160
PAN_Y = -110
PAN_WIDTH = 90

ROPE_OFFSET = 30

# Balls
BALL_INFO = {
    1: {"color": "red", "radius": 18},
    2: {"color": "green", "radius": 26},
    3: {"color": "blue", "radius": 34}
}

ball_positions = {
    1: [-185, PAN_Y + BALL_INFO[1] ["radius"]],
    2: [-155, PAN_Y + BALL_INFO[2] ["radius"]],
    3: [-120, PAN_Y + BALL_INFO[3] ["radius"]],
}

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()

def draw_line(x1, y1, x2, y2, color="black", size=2):
    pen.pensize(size)
    pen.pencolor(color)
    pen.penup()
    pen.goto(x1, y1)
    pen.pendown()
    pen.goto(x2, y2)
    pen.penup()
    
def draw_filled_circle(cx, cy, radius, fill_color):
    """Draw a filled circle with its center at (cx, cy)."""
    pen.penup()
    pen.goto(cx, cy - radius)
    pen.pendown()
    pen.fillcolor(fill_color)
    pen.pencolor("black")
    pen.pensize(1)
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()
    
def get_pan_weights():
    """Return (left_kg, right_kg) depending on which side each ball is on."""
    left_total = 0
    right_total = 0
    for weight, (bx, _) in ball_positions.items():
        if bx < 0:
            left_total += weight
        else:
            right_total += weight
    return left_total, right_total


def draw_scale():
   left_w, right_w = get_pan_weights()
   tilt = (right_w - left_w) * 7
   draw_line(0, PIVOT_Y, 0, POST_BOTTOM_Y, size=3)
   
   draw_line(-70, POST_BOTTOM_Y, 0, POST_BOTTOM_Y, size=3)
   draw_line(0, POST_BOTTOM_Y, 70, POST_BOTTOM_Y, size=3)
   
   left_beam_y = PIVOT_Y - tilt
   right_beam_y = PIVOT_Y + tilt
   draw_line(LEFT_PAN_X, left_beam_y, 0, PIVOT_Y, size=3)
   draw_line(0, PIVOT_Y, RIGHT_PAN_X, right_beam_y, size=3)
   
   for pan_x, beam_y in [(LEFT_PAN_X, left_beam_y), (RIGHT_PAN_X, right_beam_y)]:
       pan_surface_y = beam_y - 80
       
       draw_line(pan_x, beam_y,
                 pan_x - ROPE_OFFSET, pan_surface_y, size=1)
       draw_line(pan_x, beam_y,
                 pan_x + ROPE_OFFSET, pan_surface_y, size=1)
       
       draw_line(pan_x - PAN_WIDTH // 2, pan_surface_y,
                 pan_x + PAN_WIDTH // 2, pan_surface_y, size=4)
   return left_beam_y, right_beam_y

def draw_balls(left_beam_y, right_beam_y):
    left_w, right_w = get_pan_weights()
    
    for weight, (bx, _) in ball_positions.items():
        info = BALL_INFO[weight]
        r = info["radius"]
        
        if bx < 0:
            pan_surface_y = left_beam_y - 80
        else:
            pan_surface_y = right_beam_y - 80
            
        by = pan_surface_y + r
        
        draw_filled_circle(bx, by, r, info["color"])
        
        pen.goto(bx, by - r * 0.4)
        pen.color("white")
        pen.write(f"{weight}kg", align="center", font=("Garamond", 14, "bold"))
        pen.color("black")
        
def draw_label():
    left_w, right_w = get_pan_weights()
    
    pen.penup()
    pen.color("black")
    
    pen.goto(LEFT_PAN_X, PIVOT_Y + 45)
    pen.write(f"{left_w} kg", align="center", font=("Garamond", 16, "bold"))
    
    pen.goto(RIGHT_PAN_X, PIVOT_Y + 45)
    pen.write(f"{right_w} kg", align="center", font=("Garamond", 16, "bold"))
    
    if left_w == right_w:
        pen.goto(0, POST_BOTTOM_Y - 40)
        pen.color("darkgreen")
        pen.write("The scales are balanced!!!", align="center",
                  font=("Garamond", 20, "bold"))
        pen.color("black")
        
def draw_instructions():
    pen.penup()
    pen.goto(0, -225)
    pen.color("grey")
    pen.write("Press 1 / 2 / 3 to move that ball to the mouse | R to reset",
              align="center", font=("Garamond", 12, "bold"))
    pen.color("black")
    
def redraw():
    pen.clear()
    left_beam_y, right_beam_y = draw_scale()
    draw_balls(left_beam_y, right_beam_y)
    draw_label()
    draw_instructions()
    screen.update()
    
def move_ball(weight):
    """Move a ball to the current mouse X position, snapped to whichever pan it lands on."""
    canvas = screen.getcanvas()
    mx = canvas.winfo_pointerx() - canvas.winfo_rootx()
    tx = mx - CANVAS_W / 2
    ball_positions[weight][0] = tx
    redraw()
    
def move_ball_1(): move_ball(1)   
def move_ball_2(): move_ball(2)       
def move_ball_3(): move_ball(3)

def reset_balls():
    ball_positions[1] = [-185, PAN_Y + BALL_INFO[1]["radius"]]
    ball_positions[2] = [-155, PAN_Y + BALL_INFO[2]["radius"]]
    ball_positions[3] = [-120, PAN_Y + BALL_INFO[3]["radius"]]
    redraw()
    
screen.listen()
screen.onkey(move_ball_1, "1")
screen.onkey(move_ball_2, "2")
screen.onkey(move_ball_3, "3")
screen.onkey(reset_balls, "r")
screen.onkey(reset_balls, "R")

redraw()
turtle.done()

    