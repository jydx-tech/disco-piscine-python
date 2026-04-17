#!/usr/bin/env python3

nb = input("Enter a number\n")
nb = int(nb)
i = 0

while i < 10:
	res = nb * i
	print(str(i) + ' x ' + str(nb) + ' = ' + str(res))
	i = i + 1

