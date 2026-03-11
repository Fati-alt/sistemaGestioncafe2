from models import *

#productobase
print("Producto Base")
# Bebidas
b1 = Bebida(1, "Café Latte", 45.0, "grande", Temperatura.CALIENTE)
b2 = Bebida(2, "Cappuccino", 40.0, "mediano", Temperatura.CALIENTE)
b3 = Bebida(3, "Americano", 30.0, "grande", Temperatura.CALIENTE)
b4 = Bebida(4, "Mocha", 48.0, "grande", Temperatura.CALIENTE)
b5 = Bebida(5, "Frappe Moka", 50.0, "grande", Temperatura.FRIA)
# Postres
p1 = Postre(6, "Tarta", 30.0, True, False)
p2 = Postre(7, "Cheesecake", 35.0, True, False)
p3 = Postre(8, "Brownie", 25.0, True, False)
p4 = Postre(9, "Galleta", 15.0, False, False)
p5 = Postre(10, "Pastel de chocolate", 40.0, True, False)

print(b1.mostrarInfo())
print(b1.calcularPrecioFinal())
print(b1.agregarExtra("canela"))
print(b2.mostrarInfo())
print(b2.calcularPrecioFinal())
print(b2.agregarExtra("chocolate"))
print(b3.mostrarInfo())
print(b3.calcularPrecioFinal())
print(b3.agregarExtra("leche"))
print(b4.mostrarInfo())
print(b4.calcularPrecioFinal())
print(b4.agregarExtra("crema"))
print(b5.mostrarInfo())
print(b5.calcularPrecioFinal())
print(b5.agregarExtra("caramelo"))
print(p1.mostrarInfo())
print(p2.mostrarInfo())
print(p3.mostrarInfo())
print(p4.mostrarInfo())
print(p5.mostrarInfo())

#Inventario
print("Inventarios")
inv1=Inventario({"leche":20, "cafe":15, "azucar":3})
inv2=Inventario({"chocolate":2, "vainilla":8, "canela": 1})
inv3=Inventario({"leche":10, "cafe":12, "azucar":5})
inv4=Inventario({"chocolate":6, "vainilla":4, "canela":3})
inv5=Inventario({"leche":25, "cafe":10, "azucar":8})
inv6=Inventario({"chocolate":5, "vainilla":7, "canela":2})
inv7=Inventario({"leche":18, "cafe":9, "azucar":6})
inv8=Inventario({"chocolate":3, "vainilla":9, "canela":4})
inv9=Inventario({"leche":14, "cafe":11, "azucar":7})
inv10=Inventario({"chocolate":8, "vainilla":5, "canela":2})

print(inv1.reducirStock("leche", 5))
print(inv1.notificarFaltante())
print(inv2.reducirStock("vainilla", 2))
print(inv2.notificarFaltante())
print(inv3.reducirStock("azucar", 1))
print(inv3.notificarFaltante())
print(inv4.reducirStock("chocolate", 3))
print(inv4.notificarFaltante())
print(inv5.reducirStock("leche", 10))
print(inv5.notificarFaltante())
print(inv6.reducirStock("vainilla", 4))
print(inv6.notificarFaltante())
print(inv7.reducirStock("cafe", 2))
print(inv7.notificarFaltante())
print(inv8.reducirStock("canela", 1))
print(inv8.notificarFaltante())
print(inv9.reducirStock("leche", 3))
print(inv9.notificarFaltante())
print(inv10.reducirStock("chocolate", 2))
print(inv10.notificarFaltante())

#pedidos 
print("Pedidos")
ped1=Pedido(1)
ped2 = Pedido(2)
ped3 = Pedido(3)
ped4 = Pedido(4)
ped5 = Pedido(5)
ped6 = Pedido(6)
ped7 = Pedido(7)
ped8 = Pedido(8)
ped9 = Pedido(9)
ped10 = Pedido(10)

ped1.productos.append(b1)
ped1.productos.append(p1)
ped2.productos.append(b2)
ped2.productos.append(p2)
ped3.productos.append(b3)
ped3.productos.append(p3)
ped4.productos.append(b4)
ped4.productos.append(p4)
ped5.productos.append(b5)
ped5.productos.append(p5)
ped6.productos.append(b1)
ped6.productos.append(p2)
ped7.productos.append(b2)
ped7.productos.append(p3)
ped8.productos.append(b3)
ped8.productos.append(p4)
ped9.productos.append(b4)
ped9.productos.append(p5)
ped10.productos.append(b5)
ped10.productos.append(p1)

print(ped1.calcularTotal())
print(ped1.validarStock(inv1))
print(ped2.calcularTotal())
print(ped2.validarStock(inv2))
print(ped3.calcularTotal())
print(ped3.validarStock(inv3))
print(ped4.calcularTotal())
print(ped4.validarStock(inv4))
print(ped5.calcularTotal())
print(ped5.validarStock(inv5))
print(ped6.calcularTotal())
print(ped6.validarStock(inv6))
print(ped7.calcularTotal())
print(ped7.validarStock(inv7))
print(ped8.calcularTotal())
print(ped8.validarStock(inv8))
print(ped9.calcularTotal())
print(ped9.validarStock(inv9))
print(ped10.calcularTotal())
print(ped10.validarStock(inv10))


# personas
print("Personas")
per1=Persona(1, "Juan Perez", "juanP123@gmail.com")
per2 = Persona(2, "Maria Lopez", "maria.lopez@gmail.com")
per3 = Persona(3, "Carlos Ramirez", "carlos.ramirez@gmail.com")
per4 = Persona(4, "Ana Torres", "ana.torres@gmail.com")

print(per1.login())
print(per1.actualizarPerfil("juannuevo@gmail.com"))
print(per2.login())
print(per2.actualizarPerfil("marianuevo@gmail.com"))
print(per3.login())
print(per3.actualizarPerfil("carlosnuevo@gmail.com"))
print(per4.login())
print(per4.actualizarPerfil("ananuevo@gmail.com"))

#Clientes
print("Clientes")
c1 = Cliente(5, "Luis Hernandez", "luis.hernandez@gmail.com", 100)
c2 = Cliente(6, "Sofia Martinez", "sofia.martinez@gmail.com", 50)
c3 = Cliente(7, "Diego Sanchez", "diego.sanchez@gmail.com", 45)

print(c1.login())
print(c1.realizarPedido(ped1))
print(c1.consultarHistorial())
print(c1.canjearPuntos(51))
print(c2.login())
print(c2.realizarPedido(ped2))
print(c2.consultarHistorial())
print(c2.canjearPuntos(15))
print(c3.login())
print(c3.realizarPedido(ped3))
print(c3.consultarHistorial())
print(c3.canjearPuntos(10))

print("Empleados")
em1 = Empleado(8, "Valeria Cruz", "valeria.cruz@gmail.com", "E001", RolEmpleado.BARISTA)
em2 = Empleado(9, "Andres Morales", "andres.morales@gmail.com", "E002", RolEmpleado.MESERO)
em3 = Empleado(10, "Fernanda Castillo", "fernanda.castillo@gmail.com", "E003", RolEmpleado.GERENTE)

print(em1.login())
print(em1.actualizarInventario(inv1, "leche", 3))
print(em1.cambiarEstadoPedido(ped1, EstadoPedido.PREPARANDO))
print(em2.login())
print(em2.actualizarInventario(inv2, "vainilla", 1))
print(em2.cambiarEstadoPedido(ped2, EstadoPedido.PENDIENTE))
print(em3.login())
print(em3.actualizarInventario(inv4, "chocolate", 2))
print(em3.cambiarEstadoPedido(ped3, EstadoPedido.ENTREGADO))

#Menu 

def ver_productos():
    print("\n Bebidas y Postres")
    print(b1.mostrarInfo())
    print(b2.mostrarInfo())
    print(b3.mostrarInfo())
    print(b4.mostrarInfo())
    print(b5.mostrarInfo())
    print(p1.mostrarInfo())
    print(p2.mostrarInfo())
    print(p3.mostrarInfo())
    print(p4.mostrarInfo())
    print(p5.mostrarInfo())
def ver_inventario():
    print("\n Inventario")
    print(inv1.notificarFaltante())

def realizar_Pedido():
    print("\nRealizando pedido :)")
    #Cliente inicia sesion
    print(c1.login())

    #Mostrar productos disponibles
    print(b1.mostrarInfo())
    print(p1.mostrarInfo())

    #Agregar productos al pedido
    ped1.productos.append(b5)

   #Stock
    print(ped1.validarStock(inv5))

    #Calcular total
    print(ped1.calcularTotal())

    #El empleado prepara el pedido
    print(em1.cambiarEstadoPedido(ped1, EstadoPedido.PREPARANDO))

    #El empleado entrega el pedido
    print(em1.cambiarEstadoPedido(ped1, EstadoPedido.ENTREGADO))

def menu():
    while True:
        print("\n Menu cafeteria")
        print("1. Ver bebidas y postres")
        print("2. Ver inventario")
        print("3. Realizar pedido")
        print("4. Salir")
        opcion= input("Selecciona una opcion :)")
        if opcion=="1":
            ver_productos()
        elif opcion=="2":
            ver_inventario()
        elif opcion=="3":
            realizar_Pedido()
        elif opcion=="4":
            print("Hasta luego, agradecemos tu preferencia")
            break
        else:
            print("Lo sentimos, esa opcion no es valida :(")
menu()


