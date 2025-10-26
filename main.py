from PIL import Image
import numpy as np
import os

# Input and output paths
input_image_path = "input.jpg"
output_folder = "output"
output_image_path = os.path.join(output_folder, "cloud_mask.png")

# Create output folder if not exists
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Load image
image = Image.open(input_image_path).convert("RGB")
image_np = np.array(image)

# Convert RGB to HSV
def rgb_to_hsv(r, g, b):
    r, g, b = r/255.0, g/255.0, b/255.0
    mx = max(r, g, b)
    mn = min(r, g, b)
    diff = mx - mn
    
    # Hue
    if diff == 0:
        h = 0
    elif mx == r:
        h = (60 * ((g-b)/diff) + 360) % 360
    elif mx == g:
        h = (60 * ((b-r)/diff) + 120) % 360
    else:
        h = (60 * ((r-g)/diff) + 240) % 360
    
    # Saturation
    s = 0 if mx == 0 else diff/mx
    
    # Value
    v = mx
    return h, s, v

# Vectorized conversion
hsv_np = np.zeros_like(image_np, dtype=float)
for i in range(image_np.shape[0]):
    for j in range(image_np.shape[1]):
        r, g, b = image_np[i, j]
        h, s, v = rgb_to_hsv(r, g, b)
        hsv_np[i, j] = [h, s, v]

# Threshold for clouds (low saturation + high brightness)
s_thresh = 0.3     # lower saturation (mostly white/gray)
v_thresh = 0.7     # high brightness
mask = (hsv_np[:,:,1] < s_thresh) & (hsv_np[:,:,2] > v_thresh)

# Convert mask to image
mask_img = (mask * 255).astype(np.uint8)
mask_pil = Image.fromarray(mask_img)
mask_pil.save(output_image_path)

print(f"Mask saved at: {output_image_path}")
