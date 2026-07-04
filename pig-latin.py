
vowels = 'aeiou'



def traslate(word):
    if word[0] in vowels:
        word = word + 'way'
        return word
    elif word[0] not in vowels and word[1] not in vowels:
        return word[2:] + word[0:2] + 'ay'

    elif word[0] not in vowels:
        return word[1:] + word[0] + 'ay'









print(traslate('apple'))
print(traslate('hello'))
print(traslate('child'))
