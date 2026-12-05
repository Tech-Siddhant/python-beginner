"""5. Repeat program 4 for a list of such words to be censored."""

words = ["donkey", "bad","ganda"]

with open ("donkey.txt") as f:
    content = f.read()
for word in words:   
    content = content.replace(word, "#"* len(word))

with open ("donkey.txt", "w") as f :
    content = f.write(content)