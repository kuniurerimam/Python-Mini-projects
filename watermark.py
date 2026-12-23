from tkinter import Tk
import tkinter
from PIL import Image, ImageDraw, ImageFont
import os  



def add_watermark():
    # Get the image name and watermark text from the entry fields
    image_name = image_name_value.get().strip()
    watermark_text = watermark_value.get()

    # Check if the image name is provided
    # if not set focus to the empty entry field and display an error message in the status label
    if not image_name:
        status_label.config(text="Please enter both an image name.", fg="red")
        image_name_input.focus_set()  
        return

    # Check if the watermark text is provided
    # if not set focus to the empty entry field and display an error message in the status label
    if not watermark_text:
        status_label.config(text="Please enter a watermark text.", fg="red")
        watermark_input.focus_set()
        return
        

    # Get the script directory and construct the full path to the image
    current_directory = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(current_directory, image_name)

    

    try:
      
        # Use the Pillow library to open the image and add a watermark to it
        with Image.open(image_path) as user_image:
            # Convert the image to RGBA mode to support transparency
            user_image = user_image.convert("RGBA") 

            # Create a new image to put the watermark on
            watermark_image= Image.new("RGBA", user_image.size, (255, 255, 255, 0))

            # Create a drawing context for the watermark image
            watermark_draw = ImageDraw.Draw(watermark_image)

            # Load a font for the watermark text and adjust font size based on image width
            font_size = max(24, int(user_image.width * 0.10))  
            try:
                font = ImageFont.truetype("arial.ttf", font_size)
            except OSError:
                font = ImageFont.load_default()

            # Add the watermark text to the watermark image at the center with a semi-transparent black color
            watermark_draw.text((user_image.width//2, user_image.height//2), watermark_text, fill=(0, 0, 0, 128), font=font, anchor="mm")


            # rotate the watermark image by 45 degrees to create a diagonal watermark effect
            watermark_image = watermark_image.rotate(45, resample=Image.Resampling.BICUBIC)

            # Combine the user image and the watermark image using alpha compositing 
            watermarked_image=Image.alpha_composite(user_image, watermark_image)

            # Save the watermarked image as a PNG file with a modified name in the same directory as the script
            base_name, _ = os.path.splitext(image_name)
            output_path = os.path.join(current_directory, f"{base_name}_watermarked.png")
            watermarked_image.save(output_path, format="PNG")
            watermarked_image.show()

            # Update the status label to indicate that the image has been saved successfully
            status_label.config(text=f"Saved as {base_name}_watermarked.png!", fg="green")

    except FileNotFoundError:
        status_label.config(text="Image not found in the script directory.", fg="red")
    except Exception as e:
        status_label.config(text=f"Error: {e}", fg="red")





# The root window of the GUI application is created using the Tk class from the tkinter module.
root = Tk()
root.title("Watermarker")
root.minsize(width=700, height=400)
root.maxsize(width=700, height=400)
root.config(padx=100, pady=100)


# Row 1

# The label at the first cell(1,1) of the grid
upload_label= tkinter.Label(text="Image name:")
upload_label.grid(row=1, column=1)
upload_label.config(font=("Arial", 12, "bold"), padx=10, pady=10)

# The entry at cell(1,2) of the grid
image_name_value=tkinter.StringVar()
image_name_input=tkinter.Entry(width=20, textvariable=image_name_value)
image_name_input.grid(row=1, column=2)
image_name_input.focus_set()  # Set focus to the image name entry field when the application starts
image_name_input.bind("<Return>", lambda event: watermark_input.focus_set())  # Bind the Enter key to move focus to the watermark entry field


# Row 2

# The label at the cell(2,1) of the grid
watermark_label= tkinter.Label(text="Watermark text:")
watermark_label.config(font=("Arial", 11, "bold"), padx=10, pady=10)
watermark_label.grid(row=2, column=1)

# The entry at the cell(2,2) of the grid
watermark_value=tkinter.StringVar()
watermark_input=tkinter.Entry(width=20, textvariable=watermark_value)
watermark_input.grid(row=2, column=2)
watermark_input.bind("<Return>", lambda event: add_watermark())  # Bind the Enter key to trigger the add_watermark function when pressed in the watermark entry field


# Row 3

# The button at the cell(3,1) of the grid
watermark_btn= tkinter.Button()
watermark_btn.config(text="Add Watermark", command=add_watermark, width=20, height=2,padx=10, pady=15)
watermark_btn.grid(row=3, column=1, columnspan=2)


# Row 4

# The label at the cell(4,1) of the grid
status_label= tkinter.Label(text="**Please ensure the image is in the same directory as this script**", fg="red", wraplength=560,)
status_label.config(font=("Arial", 11, "bold"), padx=10, pady=10)
status_label.grid(row=4, column=1, columnspan=2)


if __name__ == "__main__":
    root.mainloop()