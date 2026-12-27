import platform
import psutil

print("Processer :", platform.processor())
print("Actature :", platform.machine())
print("Physical Cores :", psutil.cpu_count(logical = False))
print("Logical Cores :", psutil.cpu_count(logical = True))


