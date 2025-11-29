# Alterar
import Menus.Menus

from LerGravarDados.LerGravarDados import *

from Configuration import Configuracao
def Alterar():
	print('Alterar Funcionario')
	dados = LerJoson(Configuracao.nomeFicheiroTipoJSON)
	while True:
		id = input('Nome?')

		f = 0
		for i in range(len(dados["Funcionarios"])):
			x = dados["Funcionarios"][i]
			if x ["Nome"] == id:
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
		for x in dados["Funcionarios"]:
			if x["Nome"] == nome and x != dados["Funcionarios"][pos]:
				print(f"O nome {nome} já existe.")
				i = 1
				nome = input("Nome?")

		idDepartamento = int(input("ID Departamento?"))
		i = 0
		for x in dados["Funcionarios"]:
			if x["IDDepartamento"] == idDepartamento and x != dados["Funcionarios"][pos]:
				print(f"O ID Departamento {idDepartamento} já existe.")
				i = 1
				idDepartamento = input("ID Deparatamento?")

		if i == 0:
			break

	dados["Funcionarios"][pos]["Nome"] = nome
	dados["Funcionarios"][pos]["IDDepartamento"] = idDepartamento


	GravarJSON(Configuracao.nomeFicheiroTipoJSON,dados)
