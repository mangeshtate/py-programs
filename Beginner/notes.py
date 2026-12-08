amount=int(input("Enter Amount of Rupees:"))
fivehundred=twohundred=hundred=fifty=0

fivehundred=amount/500 #2350/500=4.7
amount=amount%500 #2350%500=350
print("Given Amount Contains",int(fivehundred),"Notes of fivehundred")

twohundred=amount/200 #350/200=1.75
amount=amount%200 #350%200=150
print("Given Amount Contains",int(twohundred),"Notes of twohundred")

hundred=amount/100 #150/100=1.5
amount=amount%100 #150%100=50
print("Given Amount Contains",int(hundred),"Notes of hundred")

fifty=amount/50 #50/50=1 )
print("Given Amount Contains",int(fifty),"Notes of Fifty")

