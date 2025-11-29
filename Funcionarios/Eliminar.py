# Eliminar
import Menus.Menus

import LerGravarDados.LerGravarDados as ld
import Configuration.Configuracao as c

def Eliminar():
	op = 'N'

	print('Eliminar Funcionarios')
	dados = ld.LerJoson(c.nomeFicheiroTipoJSON)
	while True:
		cod = input('Nome?')
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
		f = 0
		for i in range(len(dados["Funcionarios"])):
			x = dados["Funcionarios"][i]
			if x ["Nome"] == cod:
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

		dados["Funcionarios"].pop(pos)

		ld.GravarJSON(c.nomeFicheiroTipoJSON, dados)


