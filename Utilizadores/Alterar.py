# Alterar
import Menus.Menus

from LerGravarDados.LerGravarDados import *

from Configuration import Configuracao
def Alterar():
	print('Alterar utilizador')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		id = input('Nome?')

		f = 0
		for i in range(len(dados["Utilizadores"])):
			x = dados["Utilizadores"][i]
			if x ["Nome"] == id:
				f = 1
				pos = i
				print(x)
				op = input("Desejas alterar: (S/N)")
				if op == 'S' or 's':
					break
				else:
					return

		if f == 0:
			print("Não encontrado!")
		else:
			break

	while True:
		nome = input("Nome?")

		i = 0
		for x in dados["Utilizadores"]:
			if x["Nome"] == nome and x != dados["Utilizadores"][pos]:
				print(f"O nome {nome} já existe.")
				i = 1
				nome = input("Nome?")

		if i == 0:
			break

	dados["Utilizadores"][pos]["Nome"] = nome

	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)
