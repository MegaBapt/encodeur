import sys
décalage = 0
résultat = ""
variable = 1
if __name__ == "__main__":
	if (len(sys.argv) <= 1):
		print("Vous devez taper votre texte après le 'py codeur_césar.py'.")
		print("Exemple : py codeur_césar.py texte texte")
		quit()
	else:
		décalage = int(input("combien de décalage : "))
		while variable != len(sys.argv):
			for lettre in sys.argv[variable]:
				variable1 = 0
				résultat1 = ord(lettre)
				if ord(lettre) + décalage <= 122:
					résultat += chr(ord(lettre) + décalage)
				else:
					while variable1 != décalage:
						if résultat1 == 122:
							résultat1 = 96
						résultat1 += 1
						variable1 += 1
					résultat += chr(résultat1)
			résultat += " "
			variable += 1
		print(résultat)
