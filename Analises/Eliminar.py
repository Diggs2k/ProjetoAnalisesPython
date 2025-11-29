# Eliminar
import Menus.Menus

import LerGravarDados.LerGravarDados as ld
import Configuration.Configuracao as c

from LerGravarDados.LerGravarDados import *

from Configuration import Configuracao

def Eliminar():
	op = 'N'

	print('Eliminar analises')
	dados = ld.LerJoson(c.nomeFicheiroTipoJSON)
	while True:
		cod =int(input('Código?'))
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
		f = 0
		for i in range(len(dados["Analises"])):
			x = dados["Analises"][i]
			if x ["IDAnalise"] == cod:
				f = 1
				pos = i
				print(x)
				op = input("Desejas Eliminar: (S/N/C)")
				if op == 'S':
					break
				elif op == 'C' or op == 'N':
					return

		if f == 0:
			print("Não encontrado!")
		else:
			break
	if op == 'S':

		dados["Analises"].pop(pos)

		ld.GravarJSON(c.nomeFicheiroTipoJSON, dados)

	Menus.Menus.Pausa('Eliminar')

