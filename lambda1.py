

my_func = lambda x,y:x**y
print(my_func(2,3))

words = ["This", "is", "a", "boy"]
print(sorted(words, key=str.lower))

sorted(words, key=lambda words: words.lower())