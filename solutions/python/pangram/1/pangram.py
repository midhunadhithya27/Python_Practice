def is_pangram(sentence):
    c = 0
    S = "abcdefghijklmnopqrstuvwxyz"
    for i in S:
        if i in sentence.lower():
            c=1
        else:
            c=0
            break
    if c == 0:
        return False
    else:
        return True
"""def is_pangram(sentence):
    return all(i in sentence.lower() for i in "abcdefghijklmnopqrstuvwxyz")"""