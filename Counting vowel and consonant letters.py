word=input("Enter a word : ").lower()
count=0
consonant=0
for char  in  word:
    if char in "aeiou":
        count=count+1
    else:
        consonant=consonant + 1    
print(f"""The number of vowel letters in the word is : {count}  
         The number of the consonant letter on the is : {consonant} """)        
        
    
