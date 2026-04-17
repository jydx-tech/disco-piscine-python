#!/usr/bin/env python3
def dates(name):
	res = name['date_of_birth']
	return res
	
def famous_births(lst):
	sort_lst = sorted(lst.values(), key=dates)
	for names in sort_lst:
		pers = names['name']
		date = names['date_of_birth']
		print(f"{pers} is a great scientist born in {date}")

women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}
famous_births(women_scientists)
