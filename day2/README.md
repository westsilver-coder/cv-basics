# Day 2 – Lines, Bounding Boxes, and Automatic Cropping

This folder contains code written while studying **coordinate-based visualization** and the concept of **bounding boxes** in computer vision.

The main goal of Day 2 is to clearly distinguish between:  
- **data (bounding box coordinates)** and  
- **visualization (drawing shapes on images)**.

---

## What I Studied

- Drawing lines, rectangles, and points using OpenCV  
- Understanding rectangles as visual representations  
- Understanding bounding boxes as coordinate data  
- Computing center points of bounding boxes  
- Handling multiple bounding boxes using loops  
- Automatic image cropping based on bounding box coordinates

---

## Files

### `assignment2.py`
- Draw lines and rectangles on images  
- Visualize bounding boxes  
- Compute and draw center points  
- Practice coordinate calculations

### `draw.py`
- Handle multiple bounding boxes using a list structure  
- Draw multiple bounding boxes using loops  
- Automatically crop image regions based on bounding box coordinates  
- Visualize cropped results

---

## Key Takeaways

- Bounding boxes are **data**, rectangles are **visualization**  
- All drawing operations are based on coordinates  
- Center point calculation requires careful coordinate handling  
- Automatic cropping is a fundamental step in many CV pipelines   
- Data processing and visualization should be conceptually separated
