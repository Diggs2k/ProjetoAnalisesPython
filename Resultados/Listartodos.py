# Listar todos
from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Listartodos():
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	print ( f"{'CódResultado'} {'CodPedido'} {'Parametros'}")
	for x in dados ["Resultados"]:
		print( f"{x['CódigoResultado']:^10} {x['CódigoPedido']:^10} {x['Parametros']}")

