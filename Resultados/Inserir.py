from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *

def Inserir():
    print('Resultados das Analises')
    dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
    while True:
        cod = LerNumeroInteiro1( "Codigo de Resultado da Analise?", 1, 999)

        i = 0
        for x in dados["Resultados"]:
            if x ["CódigoResultado"] == cod:
                print(f"O Codigo de Resultado da Analise {cod} ja existe.")
                i = 1
        if i == 0:
            break


    codigo_pedido = LerNumeroInteiro1(  "Codigo pedido?", 1,999)

    nome_parametro= LerNome("Parametro?")
    val= LerNumero( "Valor?", 0, 10000, "inteiro")
    dic = {nome_parametro: val}

    dados["Resultados"].append({
        "CódigoResultado": cod,
        "CódigoPedido": codigo_pedido,
        "Parametros": dic
    })
    GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)
