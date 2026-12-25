from tkinter import Tk
import tkinter
import random
import math

# constants for the GUI
MILK = "#E1DCC9"
BLACK = "#000000"
ASH = "#1B1F1A"

# logic for the timer

# Initilaize variables and constants
count=0
timer_id=None
WORD_COUNT= random.randint(30,50)



# Create a function to generate a random sentence(Not meaningful) that will be displayed for the uset to type 
def generate_words():
    # Make the sample_words variable a gloal variable
    global sample_words

    # Create a container for the words that will be used
    WORDS= [
    "about", "across", "after", "again", "almost", "always", "anchor", "animal", "answer", "apple",
    "back", "balance", "before", "behind", "better", "beyond", "breeze", "bridge", "bright", "build",
    "camera", "candle", "canvas", "center", "change", "circle", "clever", "cloud", "code", "color",
    "daily", "dance", "decide", "desert", "design", "detail", "dinner", "double", "dragon", "dream",
    "each", "early", "earth", "easy", "editor", "energy", "engine", "enough", "escape", "every",
    "fabric", "family", "fast", "field", "filter", "finger", "flight", "flower", "follow", "forest",
    "garden", "gentle", "global", "golden", "green", "guitar", "harbor", "health", "hidden", "home",
    "idea", "image", "impact", "island", "jacket", "journey", "jump", "just", "keep", "kitchen",
    "ladder", "large", "later", "launch", "leader", "learn", "lesson", "letter", "light", "local",
    "magnet", "make", "marble", "market", "memory", "method", "mirror", "modern", "moment", "music",
    "name", "nature", "near", "network", "night", "number", "object", "ocean", "often", "orange",
    "packet", "paper", "pattern", "pencil", "place", "planet", "plant", "puzzle", "quick", "quiet",
    "rabbit", "random", "reach", "read", "reason", "record", "remote", "right", "river", "round",
    "safe", "sample", "school", "screen", "script", "season", "shadow", "signal", "simple", "spring",
    "table", "target", "think", "travel", "unique", "valley", "water", "window", "wonder", "yellow",
]

    # Use a random sample of words to form a random sentence liek string
    sample_words= random.sample(WORDS, WORD_COUNT)
    sample_sentence= " ".join(sample_words)

    # Change the text in the word_label widget to display the random sentence
    word_label.config(text= sample_sentence)


# Create a function to calculate the words per minute(wpm)
def calculate_units(time_count):
    global sample_words

    # Get the input the user typed in the text box and split it by spaces to get an array of each word typed by the user then get the lenght of that array
    text_input= text_box.get("1.0", "end-1c").replace("\n","")
    each_word= text_input.split(" ")
    text_input_count= len(each_word)

    # Initialize the needed variables
    mistakes=[]
    mistake_count=0
    added_words= 0 
    missed_words=0

    # Check for if the user missed or added any invalid words
    if text_input_count < WORD_COUNT:
        missed_words= WORD_COUNT - text_input_count
    else:
        added_words= text_input_count- WORD_COUNT

    # Check if each word in the user input is in the sample wors and manipulate the appropriate variables
    for i in range(text_input_count):
        if each_word[i] in sample_words:
            continue

        mistakes.append(each_word[i])
        mistake_count+=1

    # Calculate the words per minute
    time_min= time_count/60
    try:
        wpm= math.floor(WORD_COUNT / time_min)
    except ZeroDivisionError:
        wpm=0

    return [wpm, missed_words,mistake_count, added_words, mistakes]


# create a function to start the tiimer, generate the text to type, change focus to the text_box and unbind the space bar from the start button
def start_typing():
    global timer_id

    # Check that there is a no scheduled function call, if there is return nothing if there is not continue to run the function
    if timer_id is not None:
        return

    # unbind the space keyboard kety from the root window
    root.unbind("<space>")

    # Set the focus on the textbox
    text_box.focus_set()

    # Call the generate words function
    generate_words()

    # update the identifier to a scheduled call of the counter function
    timer_id=root.after(1000, counter)

    # Disable the start button and keep the stop button normal
    start_button.config(state="disabled")
    stop_button.config(state= "normal")



# Create a function to stop the timer, calls the calculate wpm function and resets the initialized variables
def stop_typing():
    global timer_id, count

    # check that a scheduled function call exists and then cancel it
    if timer_id is not None:
        root.after_cancel(timer_id) 

        # get the necessary units
        units=calculate_units(count) 

        # change the text in the word label to show the units
        word_label.config(text= f"Your speed is {units[0]} words per minute. \n You missed {units[1]} words and made {units[2]} mistakes")
        
        # reset the interface for restart i.e clear the textbox,change focus and bind space back to the root
        text_box.delete("1.0", tkinter.END)
        root.focus_set()
        root.bind("<space>", lambda event: start_typing())

        # reactivate the start button
        start_button.config(state= "normal")

        # reset the initialized variables 
        timer_id=None
        count=0
        


# Create a function to handle the timer count
def counter():
    global count, timer_id
    count +=1
    timer_id=root.after(1000, counter)
    


# The logic for the words shown in the label

# Create the root window
root=Tk()
root.title("Typing Speed Tool")
root.minsize(width=1000, height=600)
root.maxsize(width=1000, height=600)
root.config(padx=50, pady=50, bg=ASH)
root.bind("<space>", lambda event: start_typing())
root.bind("<Return>", lambda event: stop_typing())


# Create a label
heading_label = tkinter.Label(root, text="Typing Speed Test", font=("Arial", 24), bg=ASH, fg=MILK)
heading_label.grid(row=1, column=2)


# Create a canvas
typing_canvas = tkinter.Canvas(root, width=600, height=500, bg=BLACK, relief="raised", bd=5)
typing_canvas.grid(row=3, column=2, pady=20)

# The label that will contain the words the user will type
word_label = tkinter.Label(typing_canvas, width=70, height=8, text="Click the start button and start typing the generated words....", font=("Arial", 14), fg=BLACK, wraplength= 500)
word_label.grid(row=0, column=0, padx=10, pady=10)

# The textbox where the user will type in
text_box = tkinter.Text(typing_canvas, width=70, height=3, font=("Arial", 14), wrap="word")
text_box.grid(row=1, column=0, padx=10, pady=10)


# Create a start button
start_button = tkinter.Button(root, text="Start", font=("Arial", 14), command= start_typing)
start_button.grid(row=4, column=1, pady=20)


# Create an instruction label to guide the user
instruction_label = tkinter.Label(root, text="**Click start to begin or the space bar on your keyboard. **Click stop to end or enter on your keyboard", font=("Arial", 14), bg= ASH, fg= MILK, wraplength=500)
instruction_label.grid(row=4, column=2, pady=20)

# Create a stop button
stop_button = tkinter.Button(root, text="Stop", font=("Arial", 14), command= stop_typing)
stop_button.grid(row=4, column=3, pady=20)



if __name__ == "__main__":
    root.mainloop()