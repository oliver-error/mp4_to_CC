
local CCcolorsRGB = {
    colors.white, colors.orange, colors.magenta, colors.lightBlue, colors.yellow,
    colors.lime, colors.pink, colors.gray, colors.lightGray, colors.cyan,
    colors.purple, colors.blue, colors.brown, colors.green, colors.red, colors.black
}
io.input("data.CCimg")
local screenWidth, screenHeight = nil, nil
local data = io.read("*a")
local width, height = data:match("^(%d+), (%d+)")
width = tonumber(width)
height = tonumber(height)
local screen = peripheral.wrap("top")
local result = {}
local drives = { peripheral.find("drive") }
local temporary = {""}
local driveNames = nil
local numberOfDrives = #drives

local function frameToImg(frameData)
    local result = {}

    -- Decompress RLE data
    for value, count in frameData:gmatch("(%-?%d+):(%d+)") do
        value = tonumber(value)
        count = tonumber(count)

        for i = 1, count do
            result[#result + 1] = value
        end
    end
    -- Sanity check
    if #result ~= width * height then
        print("Frame size mismatch!")
        print("Expected:", width * height)
        print("Loaded:", #result)
        return nil
    end

    -- Draw frame
    for x = 1, width do
        for y = 1, height do
            -- Matches the compressor:
            -- for x in range(width):
            --     for y in range(height):
            local pixel = result[(x - 1) * height + y]

            -- -1 means unchanged pixel
            if pixel ~= -1 then
                screen.setCursorPos(x, y)
                screen.setTextColor(CCcolorsRGB[pixel + 1])
                screen.write("O")
            end
        end
    end

    -- Adjust to desired frame rate
    sleep(0.25)
end

screen.clear()
screen.setCursorPos(1, 1)
screen.setTextScale(0.5)
screenWidth, screenHeight = screen.getSize()

for i = 1, numberOfDrives, 1 do
    table.insert(temporary, peripheral.getName(drives[i]))
end

driveNames = temporary
table.sort(driveNames)

if tonumber(width) == screenWidth and tonumber(height) == screenHeight then
    print("Dimensions match, proceeding to load image.")
else
    print("Warning: Dimensions do not match. Image may not display correctly.")
    print("your monitors size: " .. screenWidth .. "x" .. screenHeight)
    print("image size: " .. width .. "x" .. height)
end

print("width =", width)
print("height =", height)
print("expected width =", screenWidth)
print("expected height =", screenHeight)

for i = 1, numberOfDrives, 1 do
    if disk.hasData(driveNames[i]) and fs.exists(disk.getMountPath(drives[i]) .. "/size.txt") then
        while true do
            print("test")
            if fs.exists(disk.getMountPath(drives[i]) .. "/frame" .. loops .. ".CCimg") then
                io.input(disk.getMountPath(drives[i]) .. "/frame" .. loops .. ".CCimg")
                print("loading " .. disk.getMountPath(drives[i]) .. "/frame" .. loops .. ".CCimg")
                data = io.read("*a")
                frameToImg(data)
            else
                break
            end
            loops = loops + 1
        end
    else
        print("done!")
        sleep(1000)
    end
end
