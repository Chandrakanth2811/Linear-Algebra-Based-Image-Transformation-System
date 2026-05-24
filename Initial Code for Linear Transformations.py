# Interactive Image Transformation System Using Linear Algebra in Python

## Overview



# Step 1 — Install Required Libraries

import tkinter as tk
from tkinter import filedialog, ttk
from PIL import Image, ImageTk
import cv2
import numpy as np
import math

class ImageTransformer:

    def __init__(self, root):

        self.root = root
        self.root.title("Interactive Image Transformation System")
        self.root.geometry("1400x800")
        self.root.configure(bg="#f5f5f5")

        self.original_image = None
        self.transformed_image = None

        self.setup_ui()

    def setup_ui(self):

        title = tk.Label(
            self.root,
            text="Linear Algebra Based Image Transformation System",
            font=("Arial", 20, "bold"),
            bg="#f5f5f5"
        )
        title.pack(pady=10)

        # Buttons frame
        button_frame = tk.Frame(self.root, bg="#f5f5f5")
        button_frame.pack(pady=10)

        upload_btn = tk.Button(
            button_frame,
            text="Upload Image",
            command=self.upload_image,
            width=20,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12)
        )
        upload_btn.grid(row=0, column=0, padx=10)

        # Transformation Selection
        self.transform_var = tk.StringVar()

        transform_dropdown = ttk.Combobox(
            button_frame,
            textvariable=self.transform_var,
            values=[
                "Rotation",
                "Scaling",
                "Reflection X-axis",
                "Reflection Y-axis",
                "Shear"
            ],
            width=25,
            state="readonly"
        )

        transform_dropdown.grid(row=0, column=1, padx=10)
        transform_dropdown.current(0)

        # Parameter input
        self.parameter_entry = tk.Entry(button_frame, width=10, font=("Arial", 12))
        self.parameter_entry.grid(row=0, column=2, padx=10)
        self.parameter_entry.insert(0, "45")

        param_label = tk.Label(
            button_frame,
            text="Angle/Scale/Shear",
            bg="#f5f5f5",
            font=("Arial", 10)
        )
        param_label.grid(row=1, column=2)

        apply_btn = tk.Button(
            button_frame,
            text="Apply Transformation",
            command=self.apply_transformation,
            width=20,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12)
        )
        apply_btn.grid(row=0, column=3, padx=10)

        # Matrix Display
        self.matrix_label = tk.Label(
            self.root,
            text="Transformation Matrix Will Appear Here",
            font=("Courier", 14),
            bg="#f5f5f5",
            fg="blue"
        )

        self.matrix_label.pack(pady=10)

        # Image display frame
        image_frame = tk.Frame(self.root, bg="#f5f5f5")
        image_frame.pack(pady=20)

        # Original image panel
        self.original_panel = tk.Label(image_frame, bg="white")
        self.original_panel.grid(row=0, column=0, padx=20)

        # Transformed image panel
        self.transformed_panel = tk.Label(image_frame, bg="white")
        self.transformed_panel.grid(row=0, column=1, padx=20)

        # Labels
        original_text = tk.Label(
            image_frame,
            text="Original Image",
            font=("Arial", 14, "bold"),
            bg="#f5f5f5"
        )

        original_text.grid(row=1, column=0, pady=10)

        transformed_text = tk.Label(
            image_frame,
            text="Transformed Image",
            font=("Arial", 14, "bold"),
            bg="#f5f5f5"
        )

        transformed_text.grid(row=1, column=1, pady=10)

    def upload_image(self):

        file_path = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp")
            ]
        )

        if file_path:

            self.original_image = cv2.imread(file_path)

            self.display_image(
                self.original_image,
                self.original_panel
            )

    def display_image(self, image, panel):

        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        image_pil = Image.fromarray(image_rgb)

        image_pil.thumbnail((500, 500))

        image_tk = ImageTk.PhotoImage(image_pil)

        panel.configure(image=image_tk)
        panel.image = image_tk

    def apply_transformation(self):

        if self.original_image is None:
            return

        transformation = self.transform_var.get()

        try:
            value = float(self.parameter_entry.get())
        except:
            value = 1

        image = self.original_image.copy()

        h, w = image.shape[:2]

        center = (w // 2, h // 2)

        # ROTATION
        if transformation == "Rotation":

            angle = value

            radians = math.radians(angle)

            matrix = np.array([
                [math.cos(radians), -math.sin(radians)],
                [math.sin(radians), math.cos(radians)]
            ])

            self.matrix_label.config(
                text=f"Rotation Matrix:\n{matrix}"
            )

            M = cv2.getRotationMatrix2D(center, angle, 1.0)

            transformed = cv2.warpAffine(image, M, (w, h))

        # SCALING
        elif transformation == "Scaling":

            scale = value

            matrix = np.array([
                [scale, 0],
                [0, scale]
            ])

            self.matrix_label.config(
                text=f"Scaling Matrix:\n{matrix}"
            )

            transformed = cv2.resize(
                image,
                None,
                fx=scale,
                fy=scale
            )

        # REFLECTION X
        elif transformation == "Reflection X-axis":

            matrix = np.array([
                [1, 0],
                [0, -1]
            ])

            self.matrix_label.config(
                text=f"Reflection Matrix (X-axis):\n{matrix}"
            )

            transformed = cv2.flip(image, 0)

        # REFLECTION Y
        elif transformation == "Reflection Y-axis":

            matrix = np.array([
                [-1, 0],
                [0, 1]
            ])

            self.matrix_label.config(
                text=f"Reflection Matrix (Y-axis):\n{matrix}"
            )

            transformed = cv2.flip(image, 1)

        # SHEAR
        elif transformation == "Shear":

            shear = value

            matrix = np.array([
                [1, shear],
                [0, 1]
            ])

            self.matrix_label.config(
                text=f"Shear Matrix:\n{matrix}"
            )

            M = np.float32([
                [1, shear, 0],
                [0, 1, 0]
            ])

            new_width = int(w + abs(shear * h))

            transformed = cv2.warpAffine(
                image,
                M,
                (new_width, h)
            )

        self.transformed_image = transformed

        self.display_image(
            self.transformed_image,
            self.transformed_panel)


# Main Program
root = tk.Tk()
app = ImageTransformer(root)
root.mainloop()


