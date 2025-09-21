# Write Python code to:
# 1. Remove duplicates
# 2. Sort the numbers in descending order

nums = [2, 4, 6, 8, 10, 2, 4, 8]
nums = sorted(set(nums), reverse=True) 
print (nums)