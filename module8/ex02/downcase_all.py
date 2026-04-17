#!/usr/bin/env python3

import sys

def down(string):
	return string.lower()
if len(sys.argv) > 1:
	for i in sys.argv[1:]:
		print(down(i))
else:
	print("none")
