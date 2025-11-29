# Inserir
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *

def Inserir():
	print('Inserir Funcionario')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	nome = LerNomePessoa("Nome Funcionario?:")
	idDepartamento = LerNumeroInteiro1("ID Departamento?",1,1000)
	dados["Funcionarios"].append({'IDDepartamento': idDepartamento, 'Nome': nome})
	GravarJSON(Configuracao.nomeFicheiroTipoJSON, dados)
