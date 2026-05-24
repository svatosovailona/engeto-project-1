TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

username = input("username: ")
password = input("password: ")

print("----------------------------------------")
if username in users and users[username] == password:
    print("----------------------------------------")
    print(f"Welcome to the app, {username}\nWe have {len(TEXTS)} texts to be analyzed.")

else:
    print("unregistered user, terminating the program...")
    exit()

print("----------------------------------------")

cislo_textu = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

if not cislo_textu.isdigit():
    print("Neplatný vstup, musí to být číslo.")
    exit()

cislo_textu = int(cislo_textu)

if cislo_textu < 1 or cislo_textu > len(TEXTS):
    print("Požadovaný text neexistuje.")
    exit()

text = TEXTS[cislo_textu - 1]
text = text.replace(".", "").replace(",", "").replace("\n", " ")

print("----------------------------------------")

slova = text.split()

pocet_slov = len(slova)
pocet_titlecase = 0
pocet_uppercase = 0
pocet_lowercase = 0
pocet_cisel = 0
soucet_cisel = 0

delky_slov = {}

for slovo in slova:
    if not slovo:
         continue
         
    if slovo.istitle() and not slovo.isdigit():
        pocet_titlecase += 1
        
    elif slovo.isupper() and slovo.isalpha():
        pocet_uppercase += 1
        
    elif slovo.islower() and slovo.isalpha():
        pocet_lowercase += 1
        
    if slovo.isdigit():
        pocet_cisel += 1
        soucet_cisel += int(slovo)
        
    delka = len(slovo)
    if delka in delky_slov:
        delky_slov[delka] += 1
    else:
        delky_slov[delka] = 1

print(f"There are {pocet_slov} words in the selected text.")
print(f"There are {pocet_titlecase} titlecase words.")
print(f"There are {pocet_uppercase} uppercase words.")
print(f"There are {pocet_lowercase} lowercase words.")
print(f"There are {pocet_cisel} numeric strings.")
print(f"The sum of all the numbers {soucet_cisel}")

print("----------------------------------------")
print(f"{'LEN':>3}|{'OCCURENCES':^15}|{'NR.'}")
print("----------------------------------------")

for delka in sorted(delky_slov.keys()):
    pocet = delky_slov[delka]
    hvezdicky = "*" * pocet
    print(f"{delka:>3}|{hvezdicky:<15}|{pocet}")