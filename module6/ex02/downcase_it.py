#!/usr/bin/env python3

import sys

if len(sys.argv) == 2:
	param = sys.argv[1]
	small = param.lower()
	print(small)
else:
	print("none")
