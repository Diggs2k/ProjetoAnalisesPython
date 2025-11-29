# Listar todos
import Menus.Menus
from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao

def Listartodos():
    dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
    print ( f"{'Código':>6} {'Nome'} {'Preço'}")
    for x in dados ["TipoAnalises"]:
        print(x)
