
"""4. A file contains a word “Donkey” multiple times. You need to write a program
which replace this word with ##### by updating the same file. """

word = "donkey"

with open ("donkey.txt") as f:
    content = f.read()
    
contentnew = content.replace(word, "####")

with open ("donkey.txt", "w") as f :
    content = f.write(contentnew)