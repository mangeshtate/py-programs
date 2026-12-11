#rstrip() method removes the trailing characters(not the leading characters) only given endcharacter
str3="Hello !!!"
print(str3.rstrip("!"))#Removes all ! character 

str4="!!! Hello !!!"
print(str4.rstrip("!")) #Removes only trailing char not the leading 


'''
output:
Hello
!!! Hello
'''