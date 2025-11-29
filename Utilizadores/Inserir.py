# Inserir
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *

def Inserir():
	print('Inserir utilizador')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	nome = LerNomePessoa("Nome Utilizador?:")
	dados["Utilizadores"].append({'Nome': nome})
	GravarJSON(Configuracao.nomeFicheiroTipoJSON, dados)
