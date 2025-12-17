                 # 4. Extract First and Last Characters 
words = ["python", "lambda", "programming", "map", "function"] 
first_last = list(map(lambda w: (w[0], w[-1]), words)) 
print(first_last)   