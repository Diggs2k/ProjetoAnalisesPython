# Pesquisa código
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Pesquisacodigo():
	print('Pesquisar por ID Departamento')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

	cod = int(input('ID Departamento?'))
		# existe ?
		# X = {'Código': '1', 'Nome': 'Empresa'}
	f = 0
	for i in range(len(dados["Funcionarios"])):
		x = dados["Funcionarios"][i]
		if x["IDDepartamento"] == cod:
			f = 1
			pos = i
			print(x)

