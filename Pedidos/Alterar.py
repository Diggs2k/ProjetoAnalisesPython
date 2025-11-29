# Alterar
import Menus.Menus
from LerGravarDados.LerGravarDados import *

from Configuration import Configuracao

def Alterar():
	global pos
	print('Alterar Pedido das Análises')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		cod = int(input('Código do Pedido da Analise?'))

		f = 0
		for i in range(len(dados["Pedidos"])):
			x = dados["Pedidos"][i]
			if x ["CódigoPedido"] == cod:
				f = 1
				pos = i
				print(f"Analise de {x['Parametros']}")
				op = input("Desejas alterar: (S/N)")
				if op == 'S' or 's':
					break
				else:
					return

		if f == 0:
			print("Não foi encontrada nenhuma analise com esse código!")
		else:
			break

	while True:
		cod = int(input("Código do Pedido de Analise"))

		i = 0
		for x in dados["Resultados"]:
			if x["CódigoPedido"] == cod:
				print(f"O código {cod} já existe")
				i = 1
		if i == 0:
			break

	dados["Resultados"][pos]["CódigoPedido"] = cod

	while True:
		cod2 = int(input("Código do Resultado da Analise"))

		j = 0
		for x in dados["Resultados"]:
			if x["CódigoResultado"] == cod2:
				print(f"O nome {cod2} já existe")
				j = 1
		if j == 0:
			break

	dados["Resultados"][pos]["CódigoResultado"] = cod2

	while True:
		cod3 = input("Novo Parametro")

		k = 0
		for x in dados["Resultados"]:
			if x["Parametros"] == cod3:
				print(f"O Parametro {cod3} já existe")
				k = 1
		if k == 0:
			break

	dados["Resultados"][pos]["Parametros"] = cod3
	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)


	Menus.Menus.Pausa('Alterar')
