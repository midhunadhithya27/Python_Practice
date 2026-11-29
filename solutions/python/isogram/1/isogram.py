def is_isogram(phrase):
    phrase = phrase.lower()
    l = len(phrase)
    for i in range(l):
        if phrase[i] in ['-',' ']:
                continue

        
        for j in range(i+1,l):
            if (phrase[i] == phrase[j]):
                return False
    return True
"""
if (len(set(phrase)) != len(phrase)):
    return False
else:
    return True
"""            
            
