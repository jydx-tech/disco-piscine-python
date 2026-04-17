#!/usr/bin/env python

nb = input("Enter a number less than 25\n")
nb = int(nb)

if nb > 25:
	print("Error")

while nb <= 25:
	print("Inside the loop, my variable is", nb)
	nb += 1

