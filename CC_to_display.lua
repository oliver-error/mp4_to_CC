local monitor = peripheral.wrap("top")
local path = "data_0.CCimg"

local CCcolorsRGB = {
    colors.white, colors.orange, colors.magenta, colors.lightBlue, colors.yellow,
    colors.lime, colors.pink, colors.grey, colors.lightGray, colors.cyan,
    colors.purple, colors.blue, colors.brown, colors.green, colors.red
}
local width, height = monitor.getSize()
local file = assert(fs.open(path, "rb"))

while true do
    local chunk = file.read(3)

    if not chunk then break end -- end of file

    local colorByte, color1Count, color2Count = string.byte(chunk, 1, 3)

    local color1 = bit32.rshift(colorByte, 4)
    local color2  = bit32.band(colorByte, 0x0F)

    print(color1, color2, color1Count, color2Count)
end

file.close()
