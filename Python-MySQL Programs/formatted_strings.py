#Formatted String
name = "Sanju Samson"
country = "India"
str1 = "%s is from %s"%(name, country)
print(str1)
str2 = "%s is from %s"%(country, name)
print(str2)

superhero = "Iron Man"
realname = "Tony Stark"
str3 = "The real name of {} is {}".format(superhero, realname)
print(str3)
str4 = "The real name of {a} is {b}".format(a = superhero, b = realname)
print(str4)
str5 = "The real name of {0} is {1}".format(superhero, realname)
print(str5)
