print("Welcome to the FLAMES Game! This game will determine the relationship between you and your crush, based on your names.")
print("Please enter your name and your crush's name to find out the relationship.")

name1 = input("Enter your name: ").strip().lower()

while not name1.isalpha():
    print("Thats not a name, try again.")
    name1 = input("Enter your name: ").strip().lower()
    continue

name2 = input("Enter your crush's name: ").strip().lower()

while not name2.isalpha():
    print("Thats not a name, try again.")
    name2 = input("Enter your crush's name: ").strip().lower()
    continue

if name1 == name2:
    print("You cannot enter the same name for both fields. Please try again.")

for letter in name1:
    if letter in name2:
        name1 = name1.replace(letter, "")
        name2 = name2.replace(letter, "")

n = len(name1) + len(name2)

flames = ["F", "L", "A", "M", "E", "S"]

# Delete a letter every count of n
counter = 0

while len(flames) > 1:
    counter = (counter + n - 1) % len(flames)
    flames.pop(counter)

resultat = flames[0]

relations = {
    "F": "Friends",
    "L": "Lovers",
    "A": "Affection",
    "M": "Marriage",
    "E": "Enemies",
    "S": "Siblings"
}

print(f"Résultat : Relationship status- {relations[resultat]}")