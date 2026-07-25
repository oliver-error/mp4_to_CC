import os
import math
import cv2
from PIL import Image

videoPath = r"C:\Users\tyler\Downloads\data.mp4"

def mp4FrameToBmp(videoPath, frame_number, output_bmp_path):
    # Open the MP4 video file
    vidcap = cv2.VideoCapture(videoPath)
    
    # Set the video position to the exact frame number
    vidcap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
    
    success, image_array = vidcap.read()
    vidcap.release()
    
    if success:
        # OpenCV uses BGR color format, so we convert it to RGB for Pillow
        image_rgb = cv2.cvtColor(image_array, cv2.COLOR_BGR2RGB)
        
        # Convert the NumPy array to a Pillow Image
        pil_img = Image.fromarray(image_rgb)
        
        # Save the image as a BMP file
        pil_img.save(output_bmp_path, format="BMP")
        print(f"Frame {frame_number} successfully saved to {output_bmp_path}")
    else:
        print(f"Error: Could not read frame {frame_number}")

# Open the video file
cap = cv2.VideoCapture(videoPath)

if not cap.isOpened():
    print(f"Error: Could not open video file {videoPath}")

# Get the total frame count from metadata
# CAP_PROP_FRAME_COUNT returns a float, so we cast it to an int
framesInVideo = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print("Total frames:", framesInVideo)

# Release the file resource
cap.release()
    
CCcolorsRGB = [
    (240, 240, 240), (242, 178, 51), (229, 127, 216), (153, 178, 242), (222, 222, 108), 
    (127, 204, 25), (242, 178, 204), (76, 76, 76), (153, 153, 153), (76, 153, 178), 
    (178, 102, 229), (51, 102, 204), (127, 102, 76), (87, 166, 78), (204, 76, 76), (17, 17, 17)
]
file = ""
framePath = r"C:\Users\tyler\Downloads\data.bmp"
videoPath = r"C:\Users\tyler\Downloads\data.mp4"

width, height = 164, 81
frame = Image.open(framePath)
frame = frame.convert("RGB")
frame = frame.resize((width, height), Image.Resampling.NEAREST)
lastFrame = None
file += str(width) + ", " + str(height) + "\n"

for frame_number in range(math.floor(framesInVideo / 15)):
    mp4FrameToBmp(videoPath, frame_number * 15, framePath)
    width, height = 164, 81
    frame = Image.open(framePath)
    frame = frame.convert("RGB")
    frame = frame.resize((width, height), Image.Resampling.NEAREST)
    file += "["


    repeatCounter = 0
    lastColorIndex = -1
    for x in range(frame.width):
        for y in range(frame.height):
            r, g, b = frame.getpixel((x, y))
            if lastFrame is not None:
                lastR, lastG, lastB = lastFrame.getpixel((x, y))
                last_frame_color_index = min( range(len(CCcolorsRGB)), key=lambda i: (CCcolorsRGB[i][0] - lastR) ** 2 + (CCcolorsRGB[i][1] - lastG) ** 2 + (CCcolorsRGB[i][2] - lastB) ** 2)
                if closest_color_index == last_frame_color_index:
                    closest_color_index = -1
            closest_color_index = min(range(len(CCcolorsRGB)), key=lambda i: (CCcolorsRGB[i][0] - r) ** 2 + (CCcolorsRGB[i][1] - g) ** 2 + (CCcolorsRGB[i][2] - b) ** 2)

            if closest_color_index == lastColorIndex:
                repeatCounter += 1
            else:
                if lastColorIndex != -1:
                    file += str(lastColorIndex) + ":" + str(repeatCounter) + ", "
                else:
                    file += "-1:" + str(repeatCounter) + ", "

                lastColorIndex = closest_color_index
                repeatCounter = 1

    if lastColorIndex != -1:
        file += str(lastColorIndex) + ":" + str(repeatCounter)

    file += "], "

    lastFrame = frame.copy()

output_path = r"C:\Users\tyler\Downloads\data.CCimg"

# Open the file and write the contents
with open(output_path, "w", encoding="utf-8") as f:
    f.write(file)