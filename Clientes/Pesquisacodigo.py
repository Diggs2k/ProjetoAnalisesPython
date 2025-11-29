# Pesquisa código
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Pesquisacodigo():
	print('Pesquisar por Codigo')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

	cod = input('IDCliente?')
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
	f = 0
	for i in range(len(dados["Clientes"])):
		x = dados["Clientes"][i]
		if x["IDCliente"] == cod:
			f = 1
			pos = i
			print(x)

