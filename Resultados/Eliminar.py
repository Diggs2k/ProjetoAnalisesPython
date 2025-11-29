# Eliminar
import Menus.Menus

from LerGravarDados.LerGravarDados import *
from Configuration import Configuracao


def Eliminar():
    op = 'N'

    print('Eliminar Resultado de Analise')
    dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
    while True:
        cod = int(input('CódigoResultado?'))
        f = 0
        for i in range(len(dados["Resultados"])):
            x = dados["Resultados"][i]
            if x ["CódigoResultado"] == cod:
                f = 1
                pos = i
                print(f"Código {x['CódigoResultado']}")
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
        dados["Resultados"].pop(pos)

        GravarJSON(Configuracao.nomeFicheiroTipoJSON, dados)

    Menus.Menus.Pausa('Eliminar')
