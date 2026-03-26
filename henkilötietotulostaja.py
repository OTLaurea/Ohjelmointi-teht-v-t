print("SYÖTÄ HENKILÖTIEDOT")
print("-------------------")
print("\n")

enimi = input("Anna etunimet: ")
snimi = input("Anna sukunimi: ")
puhnro = input("Anna puhelinnumero: ")
email = input("Anna sähköpostiosoite: ")
byear = int(input("Anna syntymävuosi: "))

print("\n")
print("KIITOS!")
print("\n")

print("HENKILÖN TIEDOT")
print("\n")

print("NIMI:")
print("\t" + snimi + " " + enimi)
print("PUH:")
print("\t" + puhnro)
print("E-MAIL:")
print("\t" + email)
print(f"Ikä: {2025-byear}")