import math
import cv2
from PIL import Image
from frame import Frame
from bitstring import BitArray

videoPath = r"video/data.mp4"
output_path = r"video/data.ccimg"
CCcolorsRGB = [
    (240, 240, 240), (242, 178, 51), (229, 127, 216), (153, 178, 242), (222, 222, 108), 
    (127, 204, 25), (242, 178, 204), (153, 153, 153), (76, 76, 76), (76, 153, 178), 
    (178, 102, 229), (51, 102, 204), (127, 102, 76), (87, 166, 78), (204, 76, 76)
]
file = []
width, height = 164, 81
FPS = 15

iterations = 0

lastFrame = None
cap = cv2.VideoCapture(videoPath)
framesInVideo = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
compressedFile = BitArray()
files = []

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

for frame_number in range(math.floor(framesInVideo / FPS)):
    file = Frame()
    frame = mp4FrameToBmp(frame_number * FPS, width, height)

    lastColor = None
    count = 1
    for x in range(width):
        for y in range(height):
            iterations += 1
            color = CCcolorsRGB.index(min(CCcolorsRGB, key=lambda c: math.dist(c, frame.getpixel((x, y))))) + 1
            if not lastColor:
                lastColor = color
            elif color != lastColor or count == 255:
                if lastFrame:
                    lastFrameColor = CCcolorsRGB.index(min(CCcolorsRGB, key=lambda c: math.dist(c, lastFrame.getpixel((x, y))))) + 1
                    if lastFrameColor == color:
                        lastColor = 0
                file.addPair(lastColor, count)
                count = 1
                lastColor = color
            else:
                count += 1
                
    if lastFrame:
        lastFrameColor = CCcolorsRGB.index(min(CCcolorsRGB, key=lambda c: math.dist(c, lastFrame.getpixel((x, y))))) + 1
        if lastFrameColor == color:
            color = 0
    file.addPair(color, count)
    # turn our data into bits
    for pair in file.getData():
        if (len(pair[0]) == 1):
            compressedFile.append(intToBits(pair[0][0], 4))
            compressedFile.append(intToBits(0, 4))
            compressedFile.append(intToBits(pair[1][0], 8))
            compressedFile.append(intToBits(0, 8))
        else:
            compressedFile.append(intToBits(pair[0][0], 4))
            compressedFile.append(intToBits(pair[0][1], 4))
            compressedFile.append(intToBits(pair[1][0], 8))
            compressedFile.append(intToBits(pair[1][1], 8))

    if (len(compressedFile) >= 4_000_000):
        files.append(compressedFile)
        compressedFile = BitArray()

    lastFrame = frame.copy()
    print("\033[F\033[K", end="") # remove last line
    print(f"{round(frame_number * FPS / framesInVideo * 100)}%")

print("\033[F\033[K", end="")
print("100%")

files.append(compressedFile)

# Open the file and write the contents
for index, file in enumerate(files):
    with open(f"video/data_{index}.ccimg", "wb") as f:
        f.write(file.tobytes())

cap.release()