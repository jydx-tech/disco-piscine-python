#!/usr/bin/env python3

def find_the_redheads(family):
	#res = []
	res = {name for name, color in family.items() if color == "red"}
	#for name, color in family.items():
		#if color == "red":
			#res.append(name)
	return res


dupont_family = {"florian": "red", "marie": "blond", "virginie": "brunette", "david": "red", "franck": "red"}

print(find_the_redheads(dupont_family))
