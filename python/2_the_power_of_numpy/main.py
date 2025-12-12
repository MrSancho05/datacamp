nums_list = list(range(5))

print(nums_list)


import numpy as np

nums_np = np.array(range(5))

print(nums_np)

print(nums_np.dtype)

nums_np_floats = np.array([1, 2.5, 3])

print(nums_np_floats)
print(nums_np_floats.dtype)

# NumPy broadcasting
nums = [-2, -1, 0, 1, 2]

# nums ** 2 # not suported in pytho

sqrd_nums = []
for i in nums:
    sqrd_nums.append(i ** 2)

print(sqrd_nums)

# list comprehension (better but not best)

sqrd_nums = [i ** 2 for i in nums]

print(sqrd_nums)


# simple 1-D array
nums_np = np.array([-2,-1,0,1,2])

nums_np = nums_np ** 2

print(nums_np)

print(nums_np[2])
print(nums_np[0])
print(nums_np[1:4])


# 2-D list

nums2 = [ [1,2,3],
          [4,5,6] ]

print(nums2[0][1])
print(nums2)
print([row[0] for row in nums2])

# numpy version
nums2_np = np.array(nums2)

print(nums2_np[0,1])
print(nums2_np[:,0])

# simple list boolean indexing
nums = [-2,-1,0,1,2]
pos = []

for i in nums:
    if i > 0:
        pos.append(i)

print(pos)

pos = [i for i in nums if i > 0]
print(pos)


# numpy array boolen indexing
nums_np = np.array([-2,-1,0,1,2])

print(nums_np > 0)

print(nums_np[nums_np > 0])



# A numpy array contains homogeneous data types (which reduces memory consumption) and provides the ability to apply operations on all elements through broadcasting.
# Print second row of nums
nums = np.array([
[ 1, 2, 3, 4, 5],
[ 6, 7, 8, 9,10]
 ])

# Print second row of nums
print(nums[1, :])

# Print all elements of nums that are greater than six
print(nums[nums > 6])

# Double every element of nums
nums_dbl = nums * 2
print(nums_dbl)

# Replace the third column of nums
nums[:, 2] = nums[:, 2] + 1
print(nums)


# Create a list of arrival times
arrival_times = [*range(10, 51, 10)]

print(arrival_times)