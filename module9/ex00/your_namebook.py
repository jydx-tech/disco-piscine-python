#!/usr/bin/env python3

def array_of_names(pers):
	res = []
	for first, second in pers.items():
		first_name = first.capitalize()
		last_name = second.capitalize()
		res.append(first_name + " " + last_name)
	return res

persons = {"jean": "valjean", "grace": "hopper", "xavier": "niel", "fifi": "brindacier"}

print(array_of_names(persons))
