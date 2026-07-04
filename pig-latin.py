import nltk
from nltk.corpus import words
nltk.download('words')




vowels = 'aeiou'

# Retrieve  all valid English word from nltk library
valid_english_word = set(words.words('en'))

# Save all the valid english words in txt file
with open('words.txt', 'w') as file:
     for word in valid_english_word:
         file.writelines(word + '\n')

# Global List
list_of_words = []

# Read the txt file and append the elements to list_of_words
with open('words.txt', 'r') as file:
    for line in file.readlines():
        list_of_words.append(line.strip('\n'))



def translate(word):
    if word.strip().lower() in list_of_words and len(word) > 1 :

                if word[0] in vowels:
                    output1 = word + 'way'
                    return output1
                elif word[0] not in vowels and word[1] not in vowels:
                    output2 =word[2:] + word[0:2] + 'ay'
                    return output2
                elif word[0] not in vowels:
                    output3= word[1:] + word[0] + 'ay'
                    return output3
    else:
        return f'({word}) is Not a valid English word !'



# Prompt user to enter a valid english word or type exit to end the program
user_input = input('Enter your valid English word or type EXIT to End the program: ')

print(translate('at'))

while True:
    if user_input.lower() != 'exit':
       print(translate(user_input))
       user_input = input('Enter your valid English word or type EXIT to End the program: ')
    else:
        print('Thank you for using this program. Goodbye!')
        break
