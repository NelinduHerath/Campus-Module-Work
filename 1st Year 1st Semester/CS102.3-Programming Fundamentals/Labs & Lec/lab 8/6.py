
words = ["Python", "Programming", "Computer", "Algorithm", "Data"]


for word in words:
    print(f"\nWord: {word}")
    
  
    print(f"a) First 3 characters: {word[:3]}")
    
    print(f"b) Last 2 characters: {word[-2:]}")
    
    
    print(f"c) Reverse order: {word[::-1]}")
    
    
    print(f"d) Every second character: {word[::2]}")


longest_word = max(words, key=len)
print(f"\nThe longest word in the list is: '{longest_word}' (length: {len(longest_word)} characters)")