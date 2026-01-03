# Shape Analysis with OpenCV

This project performs geometric shape analysis on a binary image using OpenCV.
It detects contours and extracts meaningful geometric features such as area,
perimeter, centroid, and polygon corner count.

The results are visualized using Matplotlib for clearer interpretation.

---

## Features

- Converts input image to grayscale and binary format
- Detects external contours
- Computes:
  - Area
  - Perimeter
  - Centroid (using image moments)
  - Polygon approximation (corner count)
- Classifies shapes based on the number of corners
- Visualizes:
  - Original image
  - Processed binary image
  - Area & perimeter comparison
  - Polygon corner count

---

## Shape Classification Logic

| Corner Count | Shape      |
|-------------|------------|
| 3           | Triangle   |
| 4           | Square     |
| 5           | Pentagon   |
| 6+          | Polygon / Circle-like |

Polygon detection is performed using contour approximation
(`cv.approxPolyDP`) where the epsilon parameter is derived from the contour
perimeter.

---

## Requirements

```bash
pip install opencv-python numpy matplotlib