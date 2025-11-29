# Pesquisa Código Resultado
from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao


def Pesquisacodigo():
    print('Pesquisar por Codigo do Resultado')
    dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)

    cod = int(input('Código do Resultado?'))
    f = 0
    for i in range(len(dados["Resultados"])):
        x = dados["Resultados"][i]
        if x["CódigoResultado"] == cod:
            f = 1
            pos = i
            print(f"Código de Resultado {x['CódigoPedido']:^5}")
            print(f"Código do Pedido {x['CódigoPedido']:^5}")
            print(f"Parametros {x['Parametros']}")

            return

    print("Não existe")

