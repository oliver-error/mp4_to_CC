
local drives = { peripheral.find("drive") }
local numberOfDrives = #drives
local emptyIndexDrive = 0
local fileName = "data.CCimg"
local emptyDrive = nil
local iterations = 1
io.input(fileName)
local data = io.read("*a")
local width, height = data:match("^(%d+), (%d+)")


print("number of drives: " .. numberOfDrives)

for i = 1, numberOfDrives, 1 do 
    local driveName = peripheral.getName(drives[i])
    if disk.hasData(driveName) and not fs.exists(disk.getMountPath(driveName) .. "/size.txt") then
        emptyIndexDrive = i
        break
    end
end

emptyDrive = peripheral.getName(drives[emptyIndexDrive])
print("free drive: " .. emptyDrive)

local discPath = disk.getMountPath(emptyDrive) .. "/size.txt"
local fileWrite = fs.open(discPath, "w")
if fileWrite then
    fileWrite.writeLine(width .. height)
end

for frameData in data:gmatch("%[(.-)%]") do
    discPath = disk.getMountPath(emptyDrive) .. "/frame" .. iterations .. ".CCimg"
    fileWrite = fs.open(discPath, "w")
    if fileWrite then
        fileWrite.writeLine(frameData)
    end
    iterations = iterations + 1
end
print("wrote sucuessfully!")
sleep(20)
shell.run("delete " .. fileName)
shell.run("exit")