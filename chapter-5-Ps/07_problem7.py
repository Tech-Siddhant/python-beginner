s = {}

name = input ("enter the friend name ")
lang = input ("enter the lang name ")

s.update ({name : lang})

name = input ("enter the friend name ")
lang = input ("enter the lang name ")

s.update ({name : lang})

name = input ("enter the friend name ")
lang = input ("enter the lang name ")

s.update ({name : lang})

name = input ("enter the friend name ")
lang = input ("enter the lang name ")

s.update ({name : lang})

print (s)

# if the name are same then updated will be written in list

"""
0utput - 
enter the friend name siddhant
enter the lang name python
enter the friend name yash 
enter the lang name cpp 
enter the friend name yash
enter the lang name java
enter the friend name siddhant
enter the lang name c
{'siddhant': 'c', 'yash': 'java'}
"""

# however if the lang are same but name are different still then it will print the lang repeatedly  

"""
output-
enter the friend name siddhant
enter the lang name python
enter the friend name yash
enter the lang name python
enter the friend name groot
enter the lang name c
enter the friend name dube
enter the lang name cpp
{'siddhant': 'python', 'yash': 'python', 'groot': 'c', 'dube': 'cpp'}
"""