from tkinter import Tk, ttk
import tkinter
from PIL import Image, ImageDraw
import os  



def add_watermark():
    # Get the image name and watermark text from the entry fields
    imageName = imageNameValue.get().strip()
    watermarkText = watermarkValue.get()

    # Check if both the image name and watermark text are provided
    if not imageName or not watermarkText:
        statusLabel.config(text="Please enter both an image name and watermark text.", fg="red")
        return

    # Get the script directory and construct the full path to the image
    CurrentDirectory = os.path.dirname(os.path.abspath(__file__))
    imagePath = os.path.join(CurrentDirectory, imageName)

    

    try:
      
        # Use the Pillow library to open the image and add a watermark to it
        with Image.open(imagePath) as userImage:
            # Convert the image to RGBA mode to support transparency
            userImage = userImage.convert("RGBA") 

            # Create a new image to put the watermark on
            watermarkImage= Image.new("RGBA", userImage.size, (255, 255, 255, 0))

            # Create a drawing context for the watermark image
            watermarkDraw = ImageDraw.Draw(watermarkImage)

            # Add the watermark text to the watermark image at position (30, 30) with a semi-transparent black color
            watermarkDraw.text((30, 30), watermarkText, fill=(0, 0, 0, 128))

            # Combine the user image and the watermark image using alpha compositing 
            watermarkedImage=Image.alpha_composite(userImage, watermarkImage)

            # Save the watermarked image as a PNG file with a modified name in the same directory as the script
            baseName, _ = os.path.splitext(imageName)
            output_path = os.path.join(CurrentDirectory, f"{baseName}_watermarked.png")
            watermarkedImage.save(output_path, format="PNG")
            watermarkedImage.show()

            # Update the status label to indicate that the image has been saved successfully
            statusLabel.config(text=f"Saved as {baseName}_watermarked.png!", fg="green")

    except FileNotFoundError:
        statusLabel.config(text="Image not found in the script directory.", fg="red")
    except Exception as e:
        statusLabel.config(text=f"Error: {e}", fg="red")




# The root window of the GUI application is created using the Tk class from the tkinter module.
root = Tk()
root.title("Watermarker")
root.minsize(width=700, height=400)
root.maxsize(width=700, height=400)
root.config(padx=100, pady=100)



# The label at the first cell(1,1) of the grid
uploadLabel= tkinter.Label(text="Image name:")
uploadLabel.grid(row=1, column=1)
uploadLabel.config(font=("Arial", 12, "bold"), padx=10, pady=10)

# The entry at cell(1,2) of the grid
imageNameValue=tkinter.StringVar()
imageNameInput=tkinter.Entry(width=20, textvariable=imageNameValue)
imageNameInput.grid(row=1, column=2)


# The label at the second cell(2,1) of the grid
watermarkLabel= tkinter.Label(text="Watermark text:")
watermarkLabel.grid(row=2, column=1)
watermarkLabel.config(font=("Arial", 11, "bold"), padx=10, pady=10)

# The entry at the second cell(2,2) of the grid
watermarkValue=tkinter.StringVar()
watermarkInput=tkinter.Entry(width=20, textvariable=watermarkValue)
watermarkInput.grid(row=2, column=2)

# The button at the third cell(3,2) of the grid
watermarkBtn= tkinter.Button()
watermarkBtn.grid(row=3, column=1, columnspan=2)
watermarkBtn.config(text="Add Watermark", command=add_watermark, width=20, height=2,padx=10, pady=15)

# The label at the fourth cell(4,2) of the grid
statusLabel= tkinter.Label(text="**Please ensure the image is in the same directory as this script**", fg="red", wraplength=560,)
statusLabel.grid(row=4, column=1, columnspan=2)
statusLabel.config(font=("Arial", 11, "bold"), padx=10, pady=10)

root.mainloop()