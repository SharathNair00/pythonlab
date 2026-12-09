import calendar as c
year=int(input("Enter a Year"))
if c.isleap(year):
	print("Leap Year")
else:
	print("Not a Leap Year")
