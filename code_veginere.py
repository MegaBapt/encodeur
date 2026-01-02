entre = str(input()).lower()
cle = str(input()).lower()
indice = 0
resultat = ""
while indice != len(entre):
	resultat += chr((ord(entre[indice])-97)+(ord(cle[indice%len(cle)])-97)+97)
	indice+=1
print(resultat)