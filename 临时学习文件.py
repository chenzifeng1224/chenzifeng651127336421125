import re 

def function(string):
	pattern = r'\d+'
	numbers = re.findall(pattern, string)
	return numbers

string = 'hello 123 world 456'
numbers =function(string)
print(numbers)