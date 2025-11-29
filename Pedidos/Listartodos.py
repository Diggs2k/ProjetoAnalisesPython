# Listar todos
from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Listartodos():
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	print ( f"{'CodPedido'} {'CodCliente'} {'CodAnalises'} {'Data'} {'Prevista'} {'Resultados'} {'Parametros'}")
	for x in dados ["Pedidos"]:
		print( f"{x['Código']:^10} {x['CódigoCliente']:^10} {x['CódigoTipoAnalise']:^10} {x['Data']:^10} {x['DataPrevistaResultados']:^10} {x['DataResultados']:^10} {x['Parametros']}")

