word=input("Please enter a word: ")
for i in word:
    if i=="a" or i=="A":
        print("A is found")
        break
    else:
        print("A not found")