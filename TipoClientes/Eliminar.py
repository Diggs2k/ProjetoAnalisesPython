# Eliminar
import Menus.Menus

import LerGravarDados.LerGravarDados as ld
import Configuration.Configuracao as c

from LerGravarDados.LerGravarDados import *

from Configuration import Configuracao

def Eliminar():
	op = 'N'

	print('Eliminar tipo clientes')
	dados = ld.LerJoson(c.nomeFicheiroTipoJSON)
	while True:
		cod = input('Código?')
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
		f = 0
		for i in range(len(dados["TipoClientes"])):
			x = dados["TipoClientes"][i]
			if x ["Código"] == cod:
				f = 1
				pos = i
				print(f"nome {x['Nome']}")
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

		dados["TipoClientes"].pop(pos)

		ld.GravarJSON(c.nomeFicheiroTipoJSON, dados)

	Menus.Menus.Pausa('Eliminar')

