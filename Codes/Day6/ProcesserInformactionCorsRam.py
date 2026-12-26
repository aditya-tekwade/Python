import platform

import psutil

print("Processer :", platform.processor())
print("Actature :", platform.machine())
print("Physical Cores :", psutil.cpu_count(logical = False))
print("Logical Cores :", psutil.cpu_count(logical = True))


RAM = psutil.virtual_memory()

print ("total Ram", RAM.total / (1024 ** 3 ),"GB Total RAM")

HDD = psutil.disk_usage('/')
print ("total Disk Size", HDD.total / (1024 ** 3 ),"GB Total Disk Size")
print ("Used Disk Size", HDD.used / (1024 ** 3 ),"GB Used Disk Size")
print ("Free Disk Size", HDD.free / (1024 ** 3 ),"GB Free Disk Size")
