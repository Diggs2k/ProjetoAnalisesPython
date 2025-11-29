# Resultados

import Menus.Menus
import  Configuration.Configuracao
import LerGravarDados.LerGravarDados as ld
import ValidationData.ValidacaoDados as vd
import ValidationData.validators_pt as vd2
from Resultados.Inserir import *
from Resultados.Alterar import *
from Resultados.Eliminar import *
from Resultados.Listartodos import *
from Resultados.PesquisaCodigoResultado import *
from Resultados.PesquisaCodigoPedido import *

def Menu():
	while True:
		op = Menus.Menus.Menu("Resultados",['Inserir','Alterar','Eliminar','Listartodos','Pesquisanome','Pesquisacódigo'], 6)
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
			PesquisaCodigoPedido()
		elif op == 6:
			PesquisaCodigoResultado()

