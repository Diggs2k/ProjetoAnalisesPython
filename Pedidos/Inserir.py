from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao
from ValidationData.ValidacaoDados import *

def Inserir():
    print('Inserir Pedido de Analise')
    dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
    while True:
        cod = LerNumeroInteiro1( "Codigo de Pedido da Analise?", 1, 999)

        i = 0
        for x in dados["Pedidos"]:
            if x ["CódigoPedido"] == cod:
                print(f"O Código de Pedido da Analise {cod} já existe.")
                i = 1
        if i == 0:
            break


    cod2 = LerNumeroInteiro1(  "Codigo Cliente?", 1,999)
    cod3 = LerNumeroInteiro1(  "Codigo Tipo Analise?", 1,999)
    cod4 = LerData("Data?", 1, 10000)
    cod5 = LerData("Data Prevista de Resultados", 1, 10000)
    cod6 = LerData("Data dos Resultados", 1, 10000)

    nome_parametro= LerNome("Parametro?")
    val= LerNumero( "Valor?", 0, 10000, "inteiro")
    dic = {nome_parametro: val}

    dados["Pedidos"].append({
        "CódigoPedidos": cod,
        "CódigoCliente": cod2,
        "CódigoTipoAnalise": cod3,
        "Data": cod4,
        "DataPrevistaResultados": cod5,
        "DataResultados": cod6,
        "Parametros": dic
    })
    GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)
