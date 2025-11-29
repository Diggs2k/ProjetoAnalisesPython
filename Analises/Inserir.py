import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *

def Inserir():
    
	print('Inserir analises')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		cod = LerNumeroInteiro1("IdAnalise?",1,999)

		i = 0
		for x in dados["Analises"]:
			if x ["IDAnalise"] == cod:
				print(f"O ID Analise {cod} ja existe.")
				i = 1
		if i == 0:
			break

	
	nome = LerNome("Analise?")
	preco = LerNumero("Preco?", 0, 10000, "real")

	dados["Analises"].append({
        "IDAnalise": cod,
        "Analise": nome,
        "Preco": preco
    })
	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)

