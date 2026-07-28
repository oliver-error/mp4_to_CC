local drives = { peripheral.find("drive") }
local numberOfDrives = #drives
local loops = 1

for i = 1, numberOfDrives, 1 do
    local drive = peripheral.getName(drives[i])
    if disk.hasData(drive) and fs.exists(disk.getMountPath(drive) .. "/size.txt") then
        shell.run("delete " .. disk.getMountPath(drive) .. "/size.txt")
        while true do
            if fs.exists(disk.getMountPath(drive) .. "/frame" .. loops .. ".CCimg") then
                shell.run("delete " .. disk.getMountPath(drive) .. "/frame" .. loops .. ".CCimg")
            else
                break
            end
            loops = loops + 1
        end
    end
end