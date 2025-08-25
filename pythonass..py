def menu():
    print("\nChoose an operation:")
    print("1. Reverse the sentence")
    print("2. Count vowels")
    print("3. Check if palindrome")
    print("4. Find and replace a word")
    print("5. Format (title case)")
    print("6. Split into words")
    print("7. Word frequency counter")
    print("8. Swap case")
    print("9. Exit")

while True:
    menu()
    choice = input("Enter your choice: ")
    sentence = input("Enter your sentence: ")

    if choice == "1":
        reverseSentence = sentence[::-1]
        print("The reversed sentence is:", reverseSentence)

    elif choice == "2":
        vowels = "aeiouAEIOU"
        count = sum(sentence.count(v) for v in vowels)
        print("The number of vowels is:", count)

    elif choice == "3":
        sent = sentence[::-1]
        if sent == sentence:
            print("It is palindrome")
        else:
            print("It is not palindrome")

    elif choice == "4":
        old = input("Enter the word you want to replace: ")
        new = input("Enter replacement word: ")
        replacement = sentence.replace(old, new)
        print("The replacement word is:", replacement)

    elif choice == "5":
        print("Format:", sentence.title())

    elif choice == "6":
        print("Split:", sentence.split())

    elif choice == "7":
        wordcount = input("Enter the word to count: ")
        wordFrequency = sentence.count(wordcount)
        print(f'The word "{wordcount}" count is:', wordFrequency)

    elif choice == "8":
        print("Swapped case:", sentence.swapcase())

    elif choice == "9":
        print("Exit")
        break

    else:
        print("Invalid choice, try again.")

