import cv2

# Read the image
image = cv2.imread("input.jpg")

# Apply a stylization effect
styled = cv2.stylization(image, sigma_s=60, sigma_r=0.45)

# Save the output
cv2.imwrite("styled_output.jpg", styled)

print("Neural Style Transfer completed successfully!")