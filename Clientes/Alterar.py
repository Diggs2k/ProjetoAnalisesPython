# Alterar
import Menus.Menus

from LerGravarDados.LerGravarDados import *

from Configuration import Configuracao
def Alterar():
	print('Alterar cliente')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		id = int(input('ID Cliente?'))

		f = 0
		for i in range(len(dados["Clientes"])):
			x = dados["Clientes"][i]
			if x ["IDCliente"] == id:
				f = 1
				pos = i
				print(x)
				op = input("Desejas alterar: (S/N)")
				if op == 'S' or 's':
					break
				else:
					return

		if f == 0:
			print("Não encontrado!")
		else:
			break

	while True:
		nome = input("Nome?")

		i = 0
		for x in dados["Clientes"]:
			if x["Nome"] == nome and x != dados["Clientes"][pos]:
				print(f"O nome {nome} já existe.")
				i = 1
				nome = input("Nome?")

		mail = input("Email?")
		i = 0
		for x in dados["Clientes"]:
			if x["Email"] == mail and x != dados["Clientes"][pos]:
				print(f"O email {mail} já existe.")
				i = 1
				mail = input("Email?")

		tel = input("Telemovel?")
		i = 0
		for x in dados["Clientes"]:
			if x["Telemovel"] == tel and x != dados["Clientes"][pos]:
				print(f"O Telemovel {tel} já existe.")
				i = 1
				tel = input("Telemovel?")
		if i == 0:
			break

	dados["Clientes"][pos]["Nome"] = nome
	dados["Clientes"][pos]["Email"] = mail
	dados["Clientes"][pos]["Telemovel"] = tel

	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)
