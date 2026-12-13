# To criscross uppercase and lower case 
word=input("enter a word : ")
for i in range(0,len(word)+1):
    if word[i:i+1]==(word[i:i+1]).lower():
        print(word[i:i+1].upper())
    else:
        print(word[i:i+1].lower())
        