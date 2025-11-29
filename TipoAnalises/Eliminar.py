# Eliminar

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
def Eliminar():
	op = 'N'

	print('Eliminar tipo analises')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		cod = input('Nome?')
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
		f = 0
		for i in range(len(dados["TipoAnalises"])):
			x = dados["TipoAnalises"][i]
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

		dados["TipoAnalises"].pop(pos)

		GravarJSON(Configuracao.nomeFicheiroTipoJSON, dados)
