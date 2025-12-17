                 #   5. Nested Map Transformation 
marks = [[45, 80, 70], [90, 60, 100], [88, 76, 92]] 
increased_marks = list(map(lambda row: list(map(lambda x: round(x * 1.05), row)), 
marks)) 
print(increased_marks)