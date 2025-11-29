# Inserir
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *

def Inserir():
	print('Inserir cliente')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	idClient = LerNumeroInteiro1("Id Cliente:", 1, 99999)
	nome = LerNomePessoa("Nome Cliente?:")
	email = LerEMail("Email:")
	tel = LerNumeroTelemovel("Telemovel:")
	dados["Clientes"].append({'IDCliente': idClient, 'Nome': nome, 'Email': email, 'Telemovel': tel})
	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)
