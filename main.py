import random
import string

st = input("Enter your message : ")
word = st.split(" ")
code = input("Enter 1 for encryption and 0 for decryption : ")
code = True if (code == "1") else False
nword = []
newst = []
if (code):
  for words in word:
    if (len(words) >= 3):
      random_string1 = ''.join(random.choices(string.ascii_lowercase, k=3))
      random_string2 = ''.join(random.choices(string.ascii_lowercase, k=3))
      nword = random_string1 + words[1:] + words[0] + random_string2
      newst.append(nword)

    else:
      nword = words[::-1]
      newst.append(nword)

  print(" ".join(newst))

else:
  
  for words in word:
    if (len(words) >= 3):
     
      nword =  words[3:-3]
      nword= nword[-1] + nword[:-1]
      newst.append(nword)

    else:
      nword = words[::-1]
      newst.append(nword)

  print(" ".join(newst))





