#!/usr/bin/env python3

def array_of_names(pers):
	res = [f"{fst.capitalize()} {last.capitalize()}" for fst, last in pers.items()]
	return res

persons = {"jean": "valjean", "grace": "hopper", "xavier": "niel", "fifi": "brindacier"}

print(array_of_names(persons))
