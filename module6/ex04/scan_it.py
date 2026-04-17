#!/usr/bin/env python3

import sys
import re

if len(sys.argv) == 3:
	match = re.findall(sys.argv[1], sys.argv[2])
	count = len(match)
	if count > 0:
		print(count)
	else:
		print("none")
else:
	print("none")
