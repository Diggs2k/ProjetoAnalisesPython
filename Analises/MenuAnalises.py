# Analises

import Menus.Menus
import  Configuration.Configuracao
import LerGravarDados.LerGravarDados as ld
import ValidationData.ValidacaoDados as vd
import ValidationData.validators_pt as vd2
from Analises.Inserir import *
from Analises.Alterar import *
from Analises.Eliminar import *
from Analises.Listartodos import *
from Analises.Pesquisanome import *
from Analises.Pesquisacodigo import *

def Menu():
	while True:
		op = Menus.Menus.Menu("Analises",['Inserir','Alterar','Eliminar','Listartodos','Pesquisanome','Pesquisacódigo'], 6)
		if op == 0:
			break
		elif op == 1:
			Inserir()
		elif op == 2:
			Alterar()
		elif op == 3:
			Eliminar()
		elif op == 4:
			Listartodos()
		elif op == 5:
			Pesquisanome()
		elif op == 6:
			Pesquisacodigo()

