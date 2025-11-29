# Pesquisa código
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Pesquisacodigo():
	
	print('Pesquisar por Codigo')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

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

