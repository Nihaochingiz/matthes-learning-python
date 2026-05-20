names = ["Tony", "Sirico", "Paulie", "Silvio", "Christopher"]

names.insert(1, "Bobby Bacala")
names.append("Johnny Sack")
del names[-1]
names.remove("Paulie")
popped_names = names.pop(0)
print(f'Popped name: {popped_names}')
# for name in names:
#     print(f'This is person from Soprano family: {name}')
