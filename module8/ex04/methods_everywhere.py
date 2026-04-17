#!/usr/bin/env python3

import sys

def shrink(string):
	return string[0:8]

def enlarge(string):
	while len(string) < 8:
		string += "z"
	return string

if len(sys.argv) > 1:
	for i in sys.argv[1:]:
		if len(i) > 8:
			res = shrink(i)
		else:
			res = enlarge(i)
		print(res)
else:
	print("none")
