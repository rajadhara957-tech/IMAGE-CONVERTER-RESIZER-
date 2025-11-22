import os
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image

# ------------------ MAIN FUNCTIONS ------------------

def resize_image(img, width, height):
    return img.resize((width, height))

def compress_image(img, quality):
    # Convert to RGB to avoid issues with PNG transparency
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    return img, quality

def process_single_image(input_path, width, height, quality):
    img = Image.open(input_path)

    # Resize
    img = resize_image(img, width, height)

    # Compress
    img, q = compress_image(img, quality)

    # Save output
    file_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = f"{file_name}_output.jpg"
    img.save(output_path, quality=q)

    return output_path

def process_bulk(folder_path, width, height, quality):
    supported = (".jpg", ".jpeg", ".png", ".webp", ".bmp")
    files = [f for f in os.listdir(folder_path) if f.lower().endswith(supported)]

    output_files = []

    for f in files:
        full_path = os.path.join(folder_path, f)
        img = Image.open(full_path)

        # Resize
        img = resize_image(img, width, height)

        # Compress
        img, q = compress_image(img, quality)

        # Save
        name = os.path.splitext(f)[0]
        out_path = os.path.join(folder_path, f"{name}_output.jpg")
        img.save(out_path, quality=q)

        output_files.append(out_path)

    return output_files

# ------------------ GUI FUNCTIONS ------------------

def select_single_image():
    global single_image_path
    single_image_path = filedialog.askopenfilename()
    single_file_label.config(text=single_image_path)

def select_folder():
    global folder_path
    folder_path = filedialog.askdirectory()
    folder_label.config(text=folder_path)

def convert_single():
    try:
        width = int(width_entry.get())
        height = int(height_entry.get())
        quality = int(quality_entry.get())

        output = process_single_image(single_image_path, width, height, quality)
        messagebox.showinfo("Success", f"Image processed:\n{output}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def convert_bulk():
    try:
        width = int(width_entry.get())
        height = int(height_entry.get())
        quality = int(quality_entry.get())

        outputs = process_bulk(folder_path, width, height, quality)
        messagebox.showinfo("Success", f"{len(outputs)} images processed!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ------------------ GUI ------------------

root = Tk()
root.title("Image Resizer & Compressor")
root.geometry("500x450")
root.config(bg="#1e1e1e")

# Folder selection
Label(root, text="Select Image:", fg="white", bg="#1e1e1e").pack(pady=5)
Button(root, text="Choose Image", command=select_single_image).pack()
single_file_label = Label(root, text="No file selected", fg="lightgray", bg="#1e1e1e")
single_file_label.pack()

Label(root, text="Select Folder for Bulk Processing:", fg="white", bg="#1e1e1e").pack(pady=5)
Button(root, text="Choose Folder", command=select_folder).pack()
folder_label = Label(root, text="No folder selected", fg="lightgray", bg="#1e1e1e")
folder_label.pack()

# Width and height input
Label(root, text="Width:", fg="white", bg="#1e1e1e").pack(pady=5)
width_entry = Entry(root)
width_entry.insert(0, "800")
width_entry.pack()

Label(root, text="Height:", fg="white", bg="#1e1e1e").pack(pady=5)
height_entry = Entry(root)
height_entry.insert(0, "600")
height_entry.pack()

# quality
Label(root, text="Quality (1–100):", fg="white", bg="#1e1e1e").pack(pady=5)
quality_entry = Entry(root)
quality_entry.insert(0, "80")
quality_entry.pack()

# Buttons
Button(root, text="Process Single Image", command=convert_single, bg="green", fg="white", width=20).pack(pady=10)
Button(root, text="Process Bulk Images", command=convert_bulk, bg="blue", fg="white", width=20).pack(pady=10)

root.mainloop()
