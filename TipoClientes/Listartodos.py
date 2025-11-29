# Listar todos
import Menus.Menus
from LerGravarDados.LerGravarDados import *

from Configuration import Configuracao


def Listartodos():
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	print ( f"{'Código':>6} {'Nome'}")
	for x in dados ["TipoClientes"]:
		print( f"{x['Código']:^6} {x['Nome']} ")

