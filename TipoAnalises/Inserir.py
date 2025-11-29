# Inserir
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *

def Inserir():
	print('Inserir tipo analises')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		cod = LerNumeroInteiro1('Código?',1,1000)
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
		i = 0
		for x in dados["TipoAnalises"]:
			if x ["Código"] == cod:
				print(f"O Código {cod} ja existe um nome {x['Nome']}")
				i = 1
		if i == 0:
			break

	while True:
		nome = input("Tipo analise?")

		if nome == "":
			op = input("Desejas Sair? (S/N)")
			if op == "S":
				return
			else:
				continue

		i = 0
		for x in dados["TipoAnalises"]:
			if x["Nome"] == nome:
				print(f"O nome {nome} já existe como código {x['Código']}")
				i = 1

		preco = input("Preço?")

		if i == 0:
			break

	dados["TipoAnalises"].append({"Código":cod,"Nome":nome,"Preço":preco})
	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)
