local monitor = peripheral.wrap("top")
local path = "data.CCimg"

local CCcolorsRGB = {
    colors.white, colors.orange, colors.magenta, colors.lightBlue, colors.yellow,
    colors.lime, colors.pink, colors.gray, colors.lightGray, colors.cyan,
    colors.purple, colors.blue, colors.brown, colors.green, colors.red, colors.black
}
local width, height = monitor.getSize()
local file = fs.open(path, "rb")
local size = fs.getSize(path)

if file then
    for i = 1, size, 3 do
        file:seek("set", i) -- read first byte
        local byte1 = string.byte(file:read(1))
        file:seek("set", i + 1) -- read second byte
        local byte2 = string.byte(file:read(1))
        file:seek("set", i + 2) -- read third byte
        local byte3 = string.byte(file:read(1))

        -- Extract the upper 4 bits (e.g., 11010010 -> 00001101)
        local highNybble = bit32.rshift(byte1, 4)
        
        -- Extract the lower 4 bits (e.g., 11010010 -> 00000010)
        local lowNybble = bit32.band(byte1, 0x0F) -- 0x0F is 15 in decimal

        local firstColor = highNybble
        local secondColor = lowNybble

        local firstColorCount = tonumber(byte2, 2)
        local secondColorCount = tonumber(byte3, 2)

        if firstColor == 0 then
            monitor.setCursorPos(monitor.getCursorPos()[1] + 1, monitor.getCursorPos()[2])
        else
            monitor.setTextColor(CCcolorsRGB[firstColor + 1])
            for i = 1, firstColorCount do
                monitor.write("O")
            end
        end

        if secondColor == 0 then
            monitor.setCursorPos(monitor.getCursorPos()[1] + 1, monitor.getCursorPos()[2])
        else
            monitor.setTextColor(CCcolorsRGB[secondColor + 1])
            for i = 1, secondColorCount do
                monitor.write("O")
            end
        end

        if i % width * height then
            monitor.setCursorPos(1, 1)
            sleep(0.5)
        end
end
file.close()