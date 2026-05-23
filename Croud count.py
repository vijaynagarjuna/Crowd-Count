import os
import scipy.io
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import cv2

# =====================================
# FOLDER PATHS
# =====================================

image_folder = "/Users/trun/Desktop/new project/data base:/ShanghaiTech_Crowd_Counting_Dataset/part_A_final/test_data/images"

mat_folder = "/Users/trun/Desktop/new project/data base:/ShanghaiTech_Crowd_Counting_Dataset/part_A_final/test_data/ground_truth"

# =====================================
# GET ALL IMAGE FILES
# =====================================

image_files = os.listdir(image_folder)

# remove hidden mac files
image_files = [f for f in image_files if f.endswith(".jpg")]

print("Total images found:", len(image_files))

# =====================================
# LOOP THROUGH IMAGES
# =====================================

for image_name in image_files:

    print("\nProcessing:", image_name)

    # image path
    img_path = os.path.join(image_folder, image_name)

    # create matching mat filename
    mat_name = "GT_" + image_name.replace(".jpg", ".mat")

    # mat path
    mat_path = os.path.join(mat_folder, mat_name)

    # check mat exists
    if not os.path.exists(mat_path):
        print("MAT file missing:", mat_name)
        continue

    # =====================================
    # LOAD IMAGE
    # =====================================

    img = Image.open(img_path).convert("RGB")
    img = np.array(img)

    # =====================================
    # LOAD MAT FILE
    # =====================================

    mat = scipy.io.loadmat(mat_path)

    # extract points
    points = mat['image_info'][0][0][0][0][0]

    print("People count:", len(points))

    # =====================================
    # DRAW HEAD POINTS
    # =====================================

    for point in points:

        x = int(point[0])
        y = int(point[1])

        cv2.circle(
            img,
            (x, y),
            4,
            (255, 0, 0),
            -1
        )

    # =====================================
    # SHOW IMAGE
    # =====================================

    plt.figure(figsize=(10, 7))

    plt.imshow(img)

    plt.title(f"{image_name} | Count: {len(points)}")

    plt.axis("off")

    plt.show()