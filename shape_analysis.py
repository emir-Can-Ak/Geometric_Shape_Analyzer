import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

font = cv.FONT_HERSHEY_SIMPLEX
img = cv.imread("red_square.jpg")

# if requested all images may set in same size
# img_copy = img.copy()
# h, w = img.shape[:2]
# area_img = h * w

# if area_img > 50000:
#     img = cv.resize(img, (500, 500))

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

_, thresh = cv.threshold(gray, 127, 255, cv.THRESH_BINARY_INV) # Reverse

contours, _ = cv.findContours(thresh, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

thresh = cv.cvtColor(thresh, cv.COLOR_BGR2RGB)



for cnt in contours:
    
    area = cv.contourArea(cnt) # Area

    x, y, w, h = cv.boundingRect(cnt)


    perimeter = cv.arcLength(cnt, True) # Perimeter
    epsilon = 0.015*perimeter
    approx = cv.approxPolyDP(cnt, epsilon, True)


    M = cv.moments(cnt)  # Weight center
    if M["m00"] != 0:
        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])


    if len(approx) == 3: # Define
        cv.putText(thresh, "Triangle", (x, y + 20), font, 1, (0,100,255), 2)
    elif len(approx) == 4:
        cv.putText(thresh, "Square", (x, y + 20), font, 1, (0,100,255), 2)
    elif len(approx) == 5:
        cv.putText(thresh, "Pentagon", (x, y + 20), font, 1, (0,100,255), 2)
    elif 6 <= len(approx) < 8:
        cv.putText(thresh, "Polyglon", (x, y + 0), font, 1, (0,100,255), 2)
    else:
        cv.putText(thresh, "Circle", (x, y + 20), font, 1, (0,100,255), 2)
        approx = []
    

    cv.circle(thresh, (cx, cy), 50, (0, 255, 0), -1)
    text = f"({cx}, {cy})"
    cv.putText(
        thresh,
        text,
        (cx - 45, cy),
        font,
        0.5,
        (0, 0, 0),
        1
    )

plt.subplot(2,2,1),plt.imshow(cv.cvtColor(img, cv.COLOR_BGR2RGB)),plt.title("Original")
plt.subplot(2,2,2),plt.imshow(thresh, "gray"),plt.title("Reversed&Modified")
plt.subplot(2,2,3),plt.bar(["Area", "Perimeter"], [area, perimeter], color = "black"),plt.title("Area & Perimeter")
plt.subplot(2,2,4),plt.bar(["Corner Count"], [len(approx)], color = "black"),plt.title("Approx (Corner Count)")


plt.tight_layout()
plt.show()

cv.waitKey(0)

