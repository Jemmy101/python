# Project Idea: Word Analyzer
# 📌 Features
# Input a list of words from the user
# Find:
# Longest word
# Shortest word
# Total number of characters
# Average word length
# Count of words starting with a vowel
# Count of words starting with a consonant
# Use functions and loops

def word_analyzer(words):
    longest_word = words[0]
    shortest_word = words[0]
    vowel_count = 0
    vowel = "aeiouAEIOU"
    const_count= 0
    total =0

    for word in words:
        if(len(word)> len(longest_word)):
            longest_word= word
        elif(len(word)<len(shortest_word)):
            shortest_word = word
        
        total = total + len(word)

        if word[0] in vowel:
            vowel_count = vowel_count +1
        else:
            const_count = const_count +1
    average = total/len(words)
    

    return longest_word,shortest_word,total,vowel_count,const_count,average

user_input = input("Enter the words")
words = list((user_input.split()))
longest_word,shortest_word,total,vowel_count,const_count,average = word_analyzer(words)

print("\nWord Analyzer")
print("Words:", words)
print("Longest Word:", longest_word)
print("Shortest Word:", shortest_word)
print("Total:", total)
print("Average:", average)
print("Vowel count:", vowel_count)
print("Const count:", const_count)

