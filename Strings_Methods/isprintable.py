#isprintable() method returns True if all the values within the given string are printable,if not,then return False
str1="We wish you a Merry Christmas"
print(str1.isprintable())#True
str2="Hello!, \nMy name is Mangesh"
print(str2.isprintable())#False

#string.isprintable checks if all the characters are printable in the string(non printable characters e.g \n)