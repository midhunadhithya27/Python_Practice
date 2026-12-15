def translate(text2):
    l = ["a","e","i","o","u"]
    w = ["yt", "xr"]
    text1 = text2.split()
    result = []
    for text in text1:
        print("Current word:", text)
        if text[0] in l or text[:2].lower() in w: 
            if text[:2].lower() in w:
                result.append(text + "ay")
                print("Appended:", result)
                continue
            elif text[:2].lower() == "qu":
                result.append(text[2:]+"qu"+"ay")
                continue
            else:
                result.append(text + "ay")
                continue
        else:
            s = ""
            for i in range(len(text)):
                if text[i].lower() == "y":
                    if i == 0:
                        result.append(text[1:]+"yay")
                        break
                    result.append(text[i:]+text[:i]+"ay")
                    break
                elif text[i].lower()=="q" and text[i+1].lower()=="u":
                    result.append(text[i+2:]+text[:i+2]+"ay")
                    break
                else:
                    if text[i].lower() not in l:
                        s += text[i]
                    elif text[i].lower() in l:
                        result.append(text[i:]+s+"ay")
                        break
    return " ".join(result)
        

                
            
