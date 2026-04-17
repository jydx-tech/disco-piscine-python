#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
	for i in sys.argv[1:]:
		if i.find("ism", (len(i) - 3)) == -1:
			print(i + "ism")
else:
	print("none")
