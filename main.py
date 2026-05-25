import cv2
import numpy as np

def apply_color_filtering(image, filtertype):
    
    filtered_image = image.copy()
    if filtertype == "red_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 0] = 0
    elif filtertype == "blue_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 2] = 0
    elif filtertype == "green_tint":
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = 0
    elif filtertype == "increase_red":
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)
    elif filtertype == "decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)
    return filtered_image

image = cv2.imread("image.jpg")
cv2.namedWindow('Filtered_image', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Filtered_image', (800, 600))

if image is None:
    print("Error! Image not found")
else:
    filtertype = "original"
    print("Press the following keys to apply filters to the image.")
    print("r - red_tint")
    print("b - blue_tint")
    print("g - green_tint")
    print("i - increase_red_intensity")
    print("d - decrease_blue_intensity")
    print("q - quit")
    
    while True:
        filtered_image = apply_color_filtering(image, filtertype)
        cv2.imshow("Filtered_image", filtered_image)
        key = cv2.waitKey(0) & 0xFF
        
        if key == ord('r'):
            filtertype = "red_tint"
        elif key == ord('b'):
            filtertype = "blue_tint"
        elif key == ord('g'):
            filtertype = "green_tint"
        elif key == ord('i'):
            filtertype = "increase_red"
        elif key == ord('d'):
            filtertype = "decrease_blue"
        elif key == ord('q'):
            print("Exiting...")
            break
        else:
            print("Invalid key; press r, b, g, i, d or q")
            
cv2.destroyAllWindows()