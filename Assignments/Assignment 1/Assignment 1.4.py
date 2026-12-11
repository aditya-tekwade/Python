# 4. What is the purpose of getsizeof()?
#    Why is memory size different for different data types?

import sys

a = 100
b = "Aditya Tekwade"
c = 9.36
d = 0
e = True
i = None


print(sys.getsizeof(a))
print(sys.getsizeof(b))
print(sys.getsizeof(c))
print(sys.getsizeof(d))
print(sys.getsizeof(e))
print(sys.getsizeof(i))


# output
# 28
# 55
# 24
# 28
# 28
# 16

