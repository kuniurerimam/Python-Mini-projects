from turtle import Turtle,Screen
import random

# The class to create the various components of the game and their individual functionallity 
class tiles():

    # define the attributes of each object
    def __init__(self, **kwargs):
        self.turtle= Turtle()
        self.color= kwargs["color"]
        self.shape= kwargs["shape"]
        self.pos= kwargs["pos"]

        # Assign the attributes to the objects
        self.turtle.color(self.color)
        self.turtle.shape(self.shape)


    # Position each object depending on their self.shape
    def position(self):
        if self.shape=="rectangle":
            self.turtle.teleport(x=self.pos[1], y=self.pos[0])
            
        else:
            self.turtle.teleport(x=self.pos[0], y=self.pos[1])
            
    # Logic for hoe each object reacts in the game
    def reaction(self):
        pass






# Function to generate a randon (r,g,b) bright color and it returns the corresponding turple
def random_color():
    r= random.randint(150,230)
    g= random.randint(150,230)
    b= random.randint(150,230)

    color_tuple= (r,g,b)

    return color_tuple

# A function to generate a random position for the blocks
# within the -300 to 300 on the x-axis and 63 to 183 on the y-axis  
def random_position():
    x= random.randint(-300,300)
    y= random.randint(63,183)

    coordinates= [x,y]

    return coordinates

# Initialize variables
SCREENWIDTH= 640
SCREENHEIGHT = 500
filled_positions=[]

# configure the screen 
screen= Screen()
screen.title("Beakout")
screen.setup(width=SCREENWIDTH, height=SCREENHEIGHT)
screen.bgcolor((0,0,0))
screen.colormode(255)
screen.register_shape("rectangle", ((0,10),(0,-10),(5,-10),(5,10)))
screen.register_shape("block",((0,15),(0,-15),(10,-15),(10,15)))


# Create the block tiles and place them within the -300 to 300 on the x-axis and 63 to 183 on the y-axis
# ensuring none overlap
for i in range(20):
    # Get the return from the random position
    position= random_position()

    # Get the range of the space inwhich the block fills
    farthest_left=position[0]-15
    farthest_right= position[0]+15
    farthest_top=position[1]+5
    farthest_buttom= position[1]-5
    space_range= (farthest_top, farthest_buttom, farthest_left, farthest_right)


    # Check for overlapping coordinates
    for x in range(farthest_left-1,farthest_right+1):
        for y in range(farthest_buttom-1,farthest_top+1):
            print()

    while position in filled_positions:
        position=random_position()
    
    tile= tiles(shape="block", color= random_color(), pos= position )
    tile.position()
    filled_positions.append(position)


# Create the ball


# Create a paddle to bounce the ball on
paddle= tiles(shape="rectangle", color= "white", pos=[-200,0])
paddle.position()



screen.exitonclick()