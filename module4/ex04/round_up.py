#!/usr/bin/env python

nb = float(input("Give me a number: "))

if nb % 1 != 0:
	print(int(nb + 1))	
else:
	print(int(nb))
