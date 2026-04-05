countrycapital=[["India","Delhi"],["Australia","Melbourne"],["Canada","Vancover"],["USA","Newyour"]]


Country_dictionary=dict(countrycapital)

print(Country_dictionary)

for one,two in Country_dictionary.items():
    print(one,two)

    for c in two:
        print(c)

