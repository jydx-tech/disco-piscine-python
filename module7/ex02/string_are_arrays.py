#!/usr/bin/env python3

import sys

res = ""
if len(sys.argv) == 2:
	for i in sys.argv[1]:
		if i == "z":
			res = res + "z"
	if not res:
		print("none")
	else:
		print(res)
			
else:
	print("none")
	
