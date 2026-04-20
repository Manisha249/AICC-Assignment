import cv2
import os

# 👉 Put your full image path here (safest method)
image_path = "C:/Users/user/Desktop/Internship/April Assignment/image.jpg"

# Check if file exists
if not os.path.exists(image_path):
    print("❌ File not found. Check path or filename.")
else:
    # Load image
    image = cv2.imread(image_path)

    if image is None:
        print("❌ Image not loaded (unsupported format or corrupted file)")
    else:
        print("✅ Image loaded successfully!\n")

        # Print shape
        print("Image Shape (Height, Width, Channels):", image.shape)

        # Print number of channels
        print("Number of Channels:", image.shape[2])

        # Print pixel values
        print("\nSample Pixel Values:")
        print("Top-left pixel:", image[0, 0])
        print("Center pixel:", image[image.shape[0]//2, image.shape[1]//2])

        # Show image
        cv2.imshow("Image", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()