# Pesquisa nome
import Menus.Menus
from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Pesquisanome():

	print('Pesquisar por nome')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

	nome = input('Nome?')
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
	f = 0
	for i in range(len(dados["Utilizadores"])):
		x = dados["Utilizadores"][i]
		if x ["Nome"] == nome:
			f = 1
			pos = i
			print(x)
