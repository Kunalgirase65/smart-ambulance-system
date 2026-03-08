import tkinter as tk
from PIL import Image, ImageTk  # Install pillow: pip install Pillow

def main():
    # Set window dimensions similar to a web viewport.
    win_width, win_height = 800, 600

    root = tk.Tk()
    root.geometry(f"{win_width}x{win_height}")
    root.title("Tkinter CSS-Like Styling")

    # Load and resize the background image.
    # (Assumes 'rr.jpg' is in the same folder as this script)
    bg_image = Image.open("rr.jpg")
    bg_image = bg_image.resize((win_width, win_height), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)

    # Create a Canvas that fills the window.
    canvas = tk.Canvas(root, width=win_width, height=win_height)
    canvas.pack(fill="both", expand=True)

    # Place the background image on the Canvas.
    canvas.create_image(0, 0, image=bg_photo, anchor="nw")

    # Define container dimensions and positioning.
    # CSS: width: 30% of viewport width, margin-top: 20vh (20% of viewport height)
    container_width = int(win_width * 0.30)
    container_height = 200  # Arbitrary height (adjust as needed)
    container_y = int(win_height * 0.20)
    # Center horizontally: calculate left margin
    container_x = (win_width - container_width) // 2

    # Simulate the box-shadow.
    # CSS shadow: offset (-1px, 4px) — here we use a similar offset.
    shadow_offset_x = -1
    shadow_offset_y = 4
    shadow_color = "#000000"  # Solid black; Tkinter does not support alpha here.
    canvas.create_rectangle(
        container_x + shadow_offset_x,
        container_y + shadow_offset_y,
        container_x + container_width + shadow_offset_x,
        container_y + container_height + shadow_offset_y,
        fill=shadow_color,
        outline=""
    )

    # Create the front container frame.
    # We mimic CSS padding: 30px top/bottom and 40px left/right by using inner padding in a Label.
    container_frame = tk.Frame(root, bg="white")
    content_label = tk.Label(
        container_frame,
        text="This is the container content",
        bg="white",
        fg="black",
        font=("Arial", 12)
    )
    # Add padding inside the container (40px left/right, 30px top/bottom)
    content_label.pack(padx=40, pady=30)

    # Add the container frame to the canvas at the specified coordinates.
    canvas.create_window(container_x, container_y, anchor="nw",
                         window=container_frame, width=container_width, height=container_height)

    root.mainloop()

if __name__ == "__main__":
    main()
