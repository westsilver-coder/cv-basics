# Study Notes – Computer Vision Basics

This file contains personal study notes summarizing what I learned,
what confused me, and what patterns I want to remember.
This is not a tutorial, but a compressed record of understanding.

---

## Day 1 – Image & Coordinates

### Core Ideas
- An image is a NumPy array with shape (H, W, C)
- Pixel access uses (row, col) = (y, x)
- OpenCV uses BGR, matplotlib uses RGB
- Cropping is array slicing, not a special CV operation

### Things I Got Confused About
- I initially mixed up (x, y) and (y, x)
- I expected pixels to be visually noticeable, but single-pixel changes are hard to see

### Patterns to Remember
- Pixel access: img[y, x]
- Crop: img[y1:y2, x1:x2]
- Visualization needs color conversion

---

## Day 2 – Bounding Boxes & Visualization

### Core Ideas
- Bounding box is data: (x_min, y_min, x_max, y_max)
- Rectangle is just a way to visualize a bounding box
- Lines, rectangles, and points are all coordinate-based drawings
- Center point = (min + max) / 2

### Things I Got Confused About
- Center point was shifted due to operator precedence
- Cropping after drawing caused visual artifacts inside cropped images

### Patterns to Remember
- Always use parentheses for coordinate calculations
- Separate original image (data) from drawn image (visualization)
- Automatic cropping uses bounding box coordinates

---

