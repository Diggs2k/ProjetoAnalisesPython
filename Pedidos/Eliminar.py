# Eliminar
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao


def Eliminar():
    op = 'N'

    print('Eliminar Pedido de Analise')
    dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
    while True:
        cod = int(input('CódigoPedido?'))
        f = 0
        for i in range(len(dados["Pedidos"])):
            x = dados["Pedidos"][i]
            if x ["CódigoPedido"] == cod:
                f = 1
                pos = i
                print(x)
                op = input("Desejas Eliminar: (S/N/C)")
                if op == 'S':
                    break
                elif op == 'C' or op == 'N':
                    return

        if f == 0:
            print("Não encontrado!")
        else:
            break
    if op == 'S':
        dados["Pedidos"].pop(pos)

        GravarJSON(Configuracao.nomeFicheiroTipoJSON, dados)

    Menus.Menus.Pausa('Eliminar')
