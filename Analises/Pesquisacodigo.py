# Pesquisa código
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Pesquisacodigo():
	print('Pesquisar por Codigo')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

	cod = input('IDAnalise?')
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
	f = 0
	for i in range(len(dados["Analises"])):
		x = dados["Analises"][i]
		if x["IDAnalise"] == cod:
			f = 1
			pos = i
			print(x)

