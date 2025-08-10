word = input("Enter a phrase: ")
ch = input("Enter a character: ")
if len(ch) == 1:
    for letter in word:
        if ch == letter:
            print(ch,"is in the phrase: ", word)
            break
    else:
        print(ch,"is not in the phrase: ", word)
else:
    print("Invalid input")