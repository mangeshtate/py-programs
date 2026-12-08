a=ord(input("Enter a Char/Symbol:"))#Taking Symbol from user and printing its ascii value
print("Ascii value of given symbol is",a)


letter=ord(input("Enter small letter(a-z):"))#Converting Small to Capital Letter
cap=letter-32
print("Capital form of given letter is",chr(cap))
print("Ascii value of capital letter is",cap)

Letter=ord(input("Enter Capital letter(A-Z):"))#Converting Capital to Small Letter
s=Letter+32
print("Small form of given letter is",chr(s))
print("Ascii value of small Letter is",s)