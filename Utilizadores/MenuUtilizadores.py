# Clientes

import Menus.Menus
import  Configuration.Configuracao
import LerGravarDados.LerGravarDados as ld
import ValidationData.ValidacaoDados as vd
import ValidationData.validators_pt as vd2
from Utilizadores.Inserir import *
from Utilizadores.Alterar import *
from Utilizadores.Eliminar import *
from Utilizadores.Listartodos import *
from Utilizadores.Pesquisanome import *
def Menu():
	while True:
		op = Menus.Menus.Menu("Utilizadores",['Inserir','Alterar','Eliminar','Listartodos','Pesquisanome'], 5)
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

