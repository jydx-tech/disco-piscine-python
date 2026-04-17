#!/usr/bin/env python3

import sys

if len(sys.argv) == 2:
	param = sys.argv[1]
	big = param.upper()
	print(big)
else:
	print("none")
