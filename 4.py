"""
Multiprocessing with image processing


Instructions:
1 Install Pillow if needed: pip install pillow
2 This script should apply a heavy blur filter to the images
3 Complete and run the script and measure execution time.

(BONUS)
4 Try converting it to a threading version and compare.

"""

from multiprocessing import Process
from PIL import Image, ImageFilter
import time
import os

INPUT_IMAGES = [f'image{i+1}.jpg' for i in range(4)]

def process_image(filename):
    print(f'Processing {filename}')
    img = Image.open(filename)

    # Apply heavy blur multiple times (CPU work)
    for i in range(10):
        img = img.filter(ImageFilter.BLUR)

    output_name = f'processed_{filename}'
    img.save(output_name)
    print(f'Saved {output_name}')
