import tkinter as tk
from tkinter import filedialog
import cv2

# Initialize GUI
root = tk.Tk()
root.title("3D Mapping GUI")
root.geometry("600x500")
root.configure(bg='#F9D6C1')

# Initialize image processing parameters
blur_kernel_size = 5
canny_thresh1 = 100
canny_thresh2 = 200

# Functions for image processing
def process_image():
    # Read image
    image_path = filedialog.askopenfilename()
    image = cv2.imread(image_path)

    # Process image
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (blur_kernel_size, blur_kernel_size), 0)
    edges = cv2.Canny(blur, canny_thresh1, canny_thresh2)

    # Display processed image
    global img
    img = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
    img = cv2.resize(img, (400, 400))
    img = cv2.putText(img, "Processed Image", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2, cv2.LINE_AA)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.imwrite("processed_image.jpg", img)
    img = cv2.imread("processed_image.jpg")
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    image_panel.configure(image=img)
    image_panel.image = img

def save_image():
    # Save image
    file_path = filedialog.asksaveasfilename(defaultextension=".jpg")
    cv2.imwrite(file_path, img)

# Create GUI elements
title_label = tk.Label(root, text="3D Mapping GUI", font=("Arial", 20), bg='#F9D6C1', fg='#7A3E48')
title_label.grid(row=0, column=0, columnspan=2, pady=20)

process_button = tk.Button(root, text="Process Image", command=process_image, bg='#7A3E48', fg='#F9D6C1', font=("Arial", 14), relief="groove")
process_button.grid(row=1, column=0, padx=10, pady=10)

save_button = tk.Button(root, text="Save Image", command=save_image, bg='#7A3E48', fg='#F9D6C1', font=("Arial", 14), relief="groove")
save_button.grid(row=1, column=1, padx=10, pady=10)

image_panel = tk.Label(root)
image_panel.grid(row=2, column=0, columnspan=2, padx=10, pady=20)

root.mainloop()
