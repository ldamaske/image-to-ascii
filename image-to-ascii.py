import math, sys
import numpy as np
from PIL import Image, ImageOps

try:
    file = sys.argv[1]
    chars = " .:-=+*#%@"
    ascii_art = ""

    raw_image = Image.open(file)
    gray = ImageOps.grayscale(raw_image)
    image = np.asarray(gray)

    for line in image:
        for column in line:
            # Remapeamento linear
            ascii_art += chars[math.ceil(column / 255 * 9)]
        ascii_art += "\n"

    with open("ascii.txt", "w") as ascii_file:
        ascii_file.write(ascii_art)

    print("Done")

except OSError:
    print("File reading or writing error")

