# Pesquisa código
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Pesquisapreco():
	print('Pesquisar por preço')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

	cod = input('Preço?')
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
	f = 0
	for i in range(len(dados["TipoAnalises"])):
		x = dados["TipoAnalises"][i]
		if x["Preço"] == cod:
			f = 1
			pos = i
			print(x)
