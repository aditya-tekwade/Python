# What is the difference between:
# a = 10
# b = 10

# & 

# a = [10]
# b = [10]


a = 10
b = 10
 
c = [10]
d = [10]

print(id(a))
print(id(b))
print(id(c))
print(id(d))




# Output:-
# for a and b both are same int so id also same and c & d is list to store different

# 140711797560880
# 140711797560880
# 2476915227840
# 2476917949440
