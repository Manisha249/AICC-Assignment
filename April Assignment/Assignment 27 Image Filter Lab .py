import cv2
import os
print(os.listdir("C:/Users/user/Desktop/Internship/April Assignment"))


image_path = "C:/Users/user/Desktop/Internship/April Assignment/image.jpg"


image = cv2.imread(image_path)

if image is None:
    print("❌ Image not loaded. Check path or filename.")
else:
    print("✅ Image loaded successfully!")

    # 1. Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Blur
    blur = cv2.GaussianBlur(image, (7, 7), 0)

    # 3. Edge Detection
    edges = cv2.Canny(image, 100, 200)

    # Show images in separate windows
    cv2.imshow("Original Image", image)
    cv2.imshow("Grayscale Image", gray)
    cv2.imshow("Blurred Image", blur)
    cv2.imshow("Edge Detection", edges)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()