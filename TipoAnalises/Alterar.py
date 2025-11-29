# Alterar
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Alterar():
	print('Alterar tipo analise')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		cod = int(input('Código?'))
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
		f = 0
		for i in range(len(dados["TipoAnalises"])):
			x = dados["TipoAnalises"][i]
			if x ["Código"] == cod:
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
		nome = input("Tipo Analise?")

		i = 0
		for x in dados["TipoAnalises"]:
			if x["Nome"] == nome and x != dados["Nome"][pos]:
				print(f"O Tipo Analise {nome} já existe.")
				i = 1
				nome = input("Tipo Analise?")

		preco = input("Preco?")
		if i == 0:
			break

	dados["TipoAnalises"][pos]["Nome"] = nome
	dados["TipoAnalises"][pos]["Preço"] = preco
	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)

	Menus.Menus.Pausa('Alterar')
