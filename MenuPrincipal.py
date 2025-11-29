import Menus.Menus
import TipoClientes.MenuTipoClientes
import Clientes.MenuClientes
import TipoAnalises.MenuTipoAnalises
import Analises.MenuAnalises
import Pedidos.MenuPedidos
import Resultados.MenuResultados
import Funcionarios.MenuFuncionarios
import Utilizadores.MenuUtilizadores

while True:
	op = Menus.Menus.Menu("Gestão do laboratório de monitorização e investigação ambiental",['Tipo Clientes','Clientes','Tipo Analises','Analises','Pedidos','Resultados','Funcionarios','Utilizadores'], 8)
	if op == 0:
		break
	elif op == 1:
		TipoClientes.MenuTipoClientes.Menu()
	elif op == 2:
		Clientes.MenuClientes.Menu()
	elif op == 3:
		TipoAnalises.MenuTipoAnalises.Menu()
	elif op == 4:
		Analises.MenuAnalises.Menu()
	elif op == 5:
		Pedidos.MenuPedidos.Menu()
	elif op == 6:
		Resultados.MenuResultados.Menu()
	elif op == 7:
		Funcionarios.MenuFuncionarios.Menu()
	elif op == 8:
		Utilizadores.MenuUtilizadores.Menu()

