import os
import numpy as np
from PIL import Image


def image_screening():
    file_name = input("Please enter file name: ")

    if not os.path.exists(file_name):
        print(f"Error: File '{file_name}' not found. Exiting scanning pipeline.")
        return 0

    # Load and force image to single-channel grayscale
    img = Image.open(file_name).convert('L')
    img_array = np.array(img)

    scan_mode = input("Are you screening for (1) CT SCAN OR (2) MRI SCAN Answer as 1 or 2: ")
    mode = input("Are you screening for (1) Early stage OR (2) Late stage? Answer as 1 or 2: ")

    # Normalize image to 0.0 - 1.0 range
    single_channel = img_array / 255.0

    # --- UPGRADED COMPUTER VISION PREPROCESSING ---
    # Isolate brain tissue by removing pure black backgrounds and blinding white skulls
    tissue_mask = (single_channel > 0.15) & (single_channel < 0.80)
    brain_pixels = single_channel[tissue_mask]

    if brain_pixels.size > 0:
        # Dynamically calculate the baseline brightness of the internal brain matter
        p5, p95 = np.percentile(brain_pixels, [5, 95])
        # Rescale the internal gray values to expand across a wider dynamic contrast map
        if p95 > p5:
            single_channel = np.clip((single_channel - p5) / (p95 - p5), 0, 1)
            print("[Preprocessing] Tissue layer rescaled successfully for analysis.")

    print("Scanning rows...")
    height, width = single_channel.shape
    cancerous_boxes_found = 0

    # Operational tuning parameters optimized for contrast-stretched structures
    if scan_mode == "1":  # CT SCAN
        min_brightness = 0.62  # Targeted threshold to catch hyperdense patches
        max_brightness = 0.98
        box_size = 12
        stride = 4
        density_trigger = 0.35  # Require 35% of the sliding box to hit target density
    else:  # MRI SCAN
        min_brightness = 0.65
        max_brightness = 0.98
        box_size = 12
        stride = 4
        density_trigger = 0.40

    # Sliding window framework
    for y in range(0, height - box_size, stride):
        for x in range(0, width - box_size, stride):
            local_window = single_channel[y: y + box_size, x: x + box_size]

            # Count pixels matching our target density signatures
            dense_pixels = np.sum((local_window >= min_brightness) & (local_window <= max_brightness))
            total_pixels = local_window.size
            density_ratio = dense_pixels / total_pixels

            if density_ratio > density_trigger:
                cancerous_boxes_found += 1
                print(f"WARNING SUSPECTED REGION FOUND AT X({x} to {x + box_size}), Y({y} to {y + box_size})")

    if cancerous_boxes_found:
        print(f'\n[ALERT] SCAN COMPLETE. Found {cancerous_boxes_found} abnormal dense regions.')
        if cancerous_boxes_found >= 15:
            print("Classification indicator: Extensive/Advanced presentation risk.")
        elif cancerous_boxes_found >= 5:
            print("Classification indicator: Moderate presentation risk.")
        else:
            print("Classification indicator: Early/Localized presentation risk.")
    else:
        print(f"\n[ALERT] SCAN COMPLETE. Found no abnormal dense regions.")

    # Delete the scan file safely
    if os.path.exists(file_name):
        os.remove(file_name)
        print(f"\n[CLEANUP] Automatically removed temporary file: {file_name}")

    return cancerous_boxes_found


if __name__ == "__main__":
    image_screening()
