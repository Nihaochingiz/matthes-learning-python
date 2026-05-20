guests = ['Alice', 'Bob', 'Charlie', 'Andrew',  'David']

for guest in guests:
    print(f"Hello {guest}, you are invited to the dinner party.")

print(f"\nCharlie can't make it to the dinner party.")

guests[2] = 'Eve'

print(f"\nUpdated guest list:")
for guest in guests:
    print(f"Hello {guest}, you are invited to the dinner party.")

print(f"\nWe can have more guests:")

guests.insert(0, 'Frank')
guests.insert(len(guests) // 2, 'Grace')
guests.append('Heidi')

print(f"\n And Updated guest list:")
for guest in guests:
    print(f"Hello {guest}, you are invited to the dinner party.")


print(f"\nUnfortunately, we can only invite two guests for dinner.")

while len(guests) > 2:
    removed_guest = guests.pop()
    print(f"Sorry {removed_guest}, we can't invite you to dinner.")