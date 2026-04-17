#!/usr/bin/env python3

import sys

if len(sys.argv) > 2:
	size = len(sys.argv) - 1
	while size >= 0:
		print(sys.argv[size])
		size -= 1
else:
	print("none")
