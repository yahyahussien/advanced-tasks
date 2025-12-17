             # 7. Extract Word Lengths from Sentences

sentences = ["Python is fun", "Map and lambda are useful"] 
word_lengths = list(map(lambda s: list(map(len, s.split())), sentences)) 
print(word_lengths) 