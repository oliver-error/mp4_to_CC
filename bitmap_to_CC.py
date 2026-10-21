import math
import cv2
from PIL import Image
from bitstring import BitArray

videoPath = r"C:\Users\tyler\Downloads\data.mp4"
CCcolorsRGB = [
    (240, 240, 240), (242, 178, 51), (229, 127, 216), (153, 178, 242), (222, 222, 108), 
    (127, 204, 25), (242, 178, 204), (76, 76, 76), (153, 153, 153), (76, 153, 178), 
    (178, 102, 229), (51, 102, 204), (127, 102, 76), (87, 166, 78), (204, 76, 76)
]
file = []
width, height = 164, 81
lastFrame = None
cap = cv2.VideoCapture(videoPath)
framesInVideo = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
compressedFile = BitArray()

def mp4FrameToBmp(frame_number, width, height):
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
    success, image_array = cap.read()

    if not success:
        print(f"Error: Could not read frame {frame_number}")
        return None

    image_rgb = cv2.cvtColor(image_array, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(image_rgb)
    pil_img = pil_img.resize(
        (width, height),
        Image.Resampling.NEAREST
    )

    return pil_img

def intToBits(number: int, length: int) -> str:
    return f"0b{number:0{length}b}" 


print("Total frames:", framesInVideo)
print() # last print will be removed

if not cap.isOpened():
    print(f"Error: Could not open video file {videoPath}")

for frame_number in range(math.floor(framesInVideo / 15)):
    file = []
    frame = mp4FrameToBmp(frame_number * 15, width, height)

    repeatCounter = 0
    lastColorIndex = 0
    for x in range(width):
        for y in range(height):
            r, g, b = frame.getpixel((x, y))
            if lastFrame is not None:
                lastR, lastG, lastB = lastFrame.getpixel((x, y))
                last_frame_color_index = min( range(len(CCcolorsRGB)), key=lambda i: (CCcolorsRGB[i][0] - lastR) ** 2 + (CCcolorsRGB[i][1] - lastG) ** 2 + (CCcolorsRGB[i][2] - lastB) ** 2)
                last_frame_color_index += 1
                if closest_color_index == last_frame_color_index:
                    closest_color_index = 0
            closest_color_index = min(range(len(CCcolorsRGB)), key=lambda i: (CCcolorsRGB[i][0] - r) ** 2 + (CCcolorsRGB[i][1] - g) ** 2 + (CCcolorsRGB[i][2] - b) ** 2)
            closest_color_index += 1

            if closest_color_index == lastColorIndex and repeatCounter != 255:
                repeatCounter += 1
            else:
                file.append((lastColorIndex, repeatCounter))
                lastColorIndex = closest_color_index
                repeatCounter = 1

    if lastColorIndex != 0:
        file.append((lastColorIndex, repeatCounter))

    temp = []
    for i in range(math.floor(len(file) / 2)):
        temp.append(((file[i * 2][0], file[(i * 2) - 1][0]), (file[i * 2][1], file[(i * 2) - 1][1])))

    file = temp.copy()

    # turn our data into bits
    for pair in file:
        compressedFile.append(intToBits(pair[0][0], 4))
        compressedFile.append(intToBits(pair[0][1], 4))
        compressedFile.append(intToBits(pair[1][0], 8))
        compressedFile.append(intToBits(pair[1][1], 8))

    lastFrame = frame.copy()
    print("\033[F\033[K", end="") # remove last line
    print(f"{round(frame_number * 15 / framesInVideo * 100)}%")

output_path = r"C:\Users\tyler\Downloads\data.CCimg"

print("\033[F\033[K", end="")
print("100%") 

# Open the file and write the contents
with open(output_path, "wb") as f:
    f.write(compressedFile.tobytes())

cap.release()