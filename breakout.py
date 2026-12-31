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
            self.turtle.teleport(x=self.pos[0], y=self.pos[1])
            
        elif self.shape=="block":
            self.turtle.teleport(x=self.pos[0], y=self.pos[1])

        # else:
        #     self.turtle.shapesize(0.5,0.5,1)
        #     self.turtle.teleport(x=self.pos[0], y=self.pos[1])
            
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
screen.register_shape("rectangle", ((0,20),(0,-20),(7,-20),(7,20)))
screen.register_shape("block",((0,20),(0,-20),(16,-20),(16,20)))


# Create the block tiles and place them within the -300 to 300 on the x-axis and 63 to 183 on the y-axis
# ensuring none overlap
for i in range(300):
    # Get the return from the random position
    position= random_position()

    # reset overlapped for the new block
    overlapped= False

    # Get the range of the space inwhich the block fills
    farthest_left=position[0]-20
    farthest_right= position[0]+20
    farthest_top=position[1]+8
    farthest_buttom= position[1]-8
    space_range= (farthest_buttom, farthest_top,  farthest_left, farthest_right)


    # Check for overlapping coordinates
    for x in range(farthest_left,farthest_right+1): # Gets the range from the left to the right of the block
        for y in range(farthest_buttom,farthest_top+1): # Gets the range from the buttom to the top of the block
            for i in filled_positions:# Gets each block that has been created
                if x in range(i[2],i[3]+1) and y in range(i[0],i[1]+1):# Check if the (x,y) coordinate is in any filled positions
                    overlapped=True
                    break
            if overlapped:
                break
        if overlapped:
            break

    # If this block overlapped then get coordinate for another block 
    if overlapped:
        continue

    tile= tiles(shape="block", color= random_color(), pos= position )
    tile.position()
    filled_positions.append(space_range)


# Create the ball
# ball= tiles(shape="circle", color="white", pos= [0,0] )
# ball.position()

# Create a paddle to bounce the ball on
paddle= tiles(shape="rectangle", color= "white", pos=[0,-200])
paddle.position()



screen.exitonclick()