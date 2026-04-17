#!/usr/bin/env python

nb1 = input("Enter the first number: ")
nb2 = input("Enter the second number: ")
res = int(nb1) * int(nb2)
print(nb1 + ' ' + 'x' + ' '  + nb2 + ' ' + '=' + ' ' + str(res))
if res > 0:
	print("The result is positive.")
elif res < 0:
	print("The result is negative.")
elif res == 0:
	print("The result is positive and negative.")
	
