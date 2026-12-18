word=input("enter a word : ")
is_palindrome=True
for i in range(((len(word)//2)+1)):
    l=word[i]
    m=word[-i-1]
    is_palindrome=False
    if is_palindrome:
        print("the word is palindrome")
    else:
      print("The word is not palindrome")
     