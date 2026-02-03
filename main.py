import pandas
with open("nato_phonetic_alphabet.csv", "r") as file:
    data = pandas.read_csv(file)
my_dict = {}

for(index, row) in data.iterrows():
    my_dict[row.letter] = row.code

user_name = input("Enter your name: ")
nlist = [letter.upper() for letter in user_name]

for values in nlist:
    print(my_dict[values])
