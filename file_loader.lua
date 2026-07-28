
local drives = { peripheral.find("drive") }
local temporary = {""}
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
    table.insert(temporary, peripheral.getName(drives[i]))
end

drives = temporary
table.sort(drives)

for i = 1, numberOfDrives, 1 do
    local driveName = drives[i]
    if disk.hasData(driveName) and not fs.exists(disk.getMountPath(driveName) .. "/size.txt") then
        print(fs.exists(disk.getMountPath(driveName) .. "/size.txt"))
        emptyIndexDrive = i
        break
    end
end

emptyDrive = drives[emptyIndexDrive]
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