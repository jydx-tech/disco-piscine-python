#!/usr/bin/env python3

import sys

if (len(sys.argv) == 3) and (int(sys.argv[1]) < int(sys.argv[2])):
#	i = int(sys.argv[1])
#	res = []
#	while i <= int(sys.argv[2]):
#		res.append(i)
#		i += 1
	res = list(range(int(sys.argv[1]), int(sys.argv[2]) + 1))
	print(res)

else:
	print("none")
	
