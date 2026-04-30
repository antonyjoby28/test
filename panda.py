import pandas
mydataset = {
    'cars': ["BMW","VOLVE","FORD"],
    'passings' : [3,7,2]
}
myvar = pandas.DataFrame(mydataset)
print(myvar)