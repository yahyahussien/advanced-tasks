           # 6. Normalize List of Numbers  


nums = [2, 4, 6, 8, 10] 
min_num, max_num = min(nums), max(nums) 
normalized = list(map(lambda x: (x - min_num) / (max_num - min_num), nums)) 
print(normalized)