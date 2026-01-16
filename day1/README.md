# Day 1 - Image Loading & Pixel Coordinates

This folder contains code written while studying the **basic representation of images in computer vision**.

The focus of Day 1 is to understand that an image is not a picture, but a **NumPy array**, and that all image operations are based on **pixel coordinates**.

---

## What I Studied

- How to load images using OpenCV  
- Image shape and array structure '(H, W, C)'  
- Pixel access using '(row, col) = (y, x)'  
- Differences between BGR (OpenCV) and RGB (matplotlib)  
- Basic image cropping using array slicing  

---

## Files 

### 'load_image.py'  
- Load an image from disk  
- Inspect image type and shape  
- Visualize images using matplotlib  
- Access and modify individual pixel values  
- Perform basic cropping  

### `assignment1.py`
- Visualize pixel coordinates using circles  
- Practice coordinate-based image manipulation  
- Crop specific regions from an image  

---

## Key Takeaways

- Images are NumPy arrays, not special data types  
- Pixel indexing uses `(y, x)` order  
- Color space differences must be handled explicitly  
- Cropping is simple array slicing: `img[y1:y2, x1:x2]`  