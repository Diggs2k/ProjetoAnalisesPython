# Alterar
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Alterar():
	print('Alterar analises')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		cod = int(input('Código?'))
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
		f = 0
		for i in range(len(dados["Analises"])):
			x = dados["Analises"][i]
			if x ["IDAnalise"] == cod:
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
		nome = input("Analise?")

		i = 0
		for x in dados["Analises"]:
			if x["Analise"] == nome and x != dados["Analises"][pos]:
				print(f"A Analise {nome} já existe.")
				i = 1
				nome = input("Analise?")

		preco = input("Preco?")
		if i == 0:
			break

	dados["Analises"][pos]["Analise"] = nome
	dados["Analises"][pos]["Preco"] = preco
	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)

	Menus.Menus.Pausa('Alterar')

