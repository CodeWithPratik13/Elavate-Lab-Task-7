import os
from PIL import Image

# Input & Output folders
input_folder = "images"
output_folder = "resized_images"

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Resize dimensions
new_size = (300, 300)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        try:
            img_path = os.path.join(input_folder, filename)
            img = Image.open(img_path)

            # Resize
            resized_img = img.resize(new_size)

            # Save as JPG in output folder
            save_path = os.path.join(output_folder, f"{os.path.splitext(filename)[0]}.jpg")
            resized_img.save(save_path, "JPEG")

            print(f"✅ {filename} resized and saved as {save_path}")

        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")
