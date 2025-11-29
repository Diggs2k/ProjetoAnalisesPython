# Pesquisa código Pedido
from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *



def Pesquisadata():
    print('Pesquisar por Codigo de Pedido')
    dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

    cod = LerData("Data?", 1, 10000)
    f = 0
    for i in range(len(dados["Pedidos"])):
        x = dados["Pedidos"][i]
        if x["Data"] == cod:
            f = 1
            pos = i
            print(f"Código do Pedido {x['CódigoPedidos']:^5}")
            print(f"Código do Cliente {x['CódigoCliente']:^5}")
            print(f"Código do Tipo de Analise {x['CódigoTipoAnalise']:^5}")
            print(f"Data {x['Data']:^5}")
            print(f"Data Prevista dos Resultados {x['DataPrevistaResultados']:^5}")
            print(f"Data dos Resultados {x['DataResultados']:^5}")
            print(f"Parametros {x['Parametros']}")

            return

    print("Não existe")

