from enum import Enum

class RolEmpleado(Enum):
    BARISTA = "Barista"
    MESERO = "Mesero"
    GERENTE = "Gerente"

class Temperatura(Enum):
    FRIA = "Fría"
    CALIENTE = "Caliente"

class EstadoPedido(Enum):
    PENDIENTE = "Pendiente"
    PREPARANDO = "Preparando"
    ENTREGADO = "Entregado"

class Persona:
    def __init__(self, idPersona, nombre,email):
        self.idPersona = idPersona
        self.nombre = nombre
        self.email= email

    def login(self):
        return f"El usuario:{self.nombre} ha iniciado sesion"
    def actualizarPerfil(self, nuevoEmail):
        self.email= nuevoEmail
        return f"El perfil de {self.nombre} ha sido actualizado. Nuevo email:{self.email}" 
    
class Cliente(Persona):
    def __init__(self, idPersona, nombre,email, puntosFidelidad):
        super().__init__(idPersona, nombre,email)
        self.puntosFidelidad = puntosFidelidad
        self.historialPedidos = []
    
    def realizarPedido(self, pedido):
        self.historialPedidos.append(pedido)
        return f"El cliente {self.nombre} ha realizado un pedido: {pedido}"
    def consultarHistorial(self):
        return f"{self.nombre} tiene: {self.historialPedidos} pedidos"
    def canjearPuntos(self, puntos):
        if self.puntosFidelidad >= puntos:
            self.puntosFidelidad -= puntos
            return f"{self.nombre} ha canjeado {puntos} puntos. Puntos restantes: {self.puntosFidelidad}"
        return f"{self.nombre} no tiene suficientes puntos para canjear."
    
class Empleado(Persona):
    def __init__(self, idPersona, nombre,email, idEmpleado, rolEmpleado):
        super().__init__(idPersona, nombre,email)
        self.idEmpleado = idEmpleado
        self.rol = rolEmpleado
    def actualizarInventario(self, inventario, ingrediente, cantidad):
        inventario.reducirStock(ingrediente, cantidad)
        return f"El empleado {self.nombre} ha actualizado el inventario: {ingrediente} reducido en {cantidad}. Stock actual: {inventario.ingredientes[ingrediente]}"
    def cambiarEstadoPedido(self, pedido, nuevoEstado):
        pedido.estado = nuevoEstado
        return f"El empleado {self.nombre} ha cambiado el estado del pedido a {nuevoEstado.value}"
    
class ProductoBase:
    def __init__(self, idProducto, nombre, precioBase):
        self.idProducto=idProducto
        self.nombre=nombre
        self.precioBase = precioBase
    def mostrarInfo(self):
        return f"Producto: {self.nombre}, ID: {self.idProducto}, precio: {self.precioBase} "
    
class Bebida(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, tamano, temperatura):
        super().__init__(idProducto, nombre, precioBase)
        self.tamano = tamano
        self.temperatura = temperatura
        self.modificadores = []
    def agregarExtra(self, extra):
        self.modificadores.append(extra)
        return f"Se ha agregado el extra {extra} a la bebida {self.nombre}."
    def calcularPrecioFinal(self):
        cargo=0
        if self.tamano == "grande":
            cargo=10
        elif self.tamano == "mediano": 
            cargo=5
        precioFinal= self.precioBase+cargo
        return f"El precio final de {self.nombre} es : ${precioFinal}"
class Postre (ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, esVegano, sinGluten):
        super().__init__(idProducto, nombre, precioBase)
        self.esVegano = esVegano
        self.sinGluten = sinGluten
    def mostrarInfo(self):
       return f"Postre: {self.nombre}, Vegano: {self.esVegano}, Sin gluten: {self.sinGluten}"
class Pedido:
    def __init__(self, idPedido):
        self.idPedido = idPedido
        self.productos = []
        self.estado = EstadoPedido.PENDIENTE
        self.total = 0.0
    def calcularTotal(self):
        total = sum(producto.precioBase for producto in self.productos)
        return f"El total del pedido {self.idPedido} es: ${total}"  
    def validarStock(self, inventario):
        for producto in self.productos:
            if isinstance(producto, Bebida):
                for extra in producto.modificadores:
                    if inventario.ingredientes.get(extra, 0) <= 0:
                        return f"No hay suficiente stock del extra {extra}"
            if inventario.ingredientes.get(producto.nombre, 0) <= 0:
                return f"No hay suficiente stock del producto {producto.nombre} para el pedido {self.idPedido}"
        return f"Todos los productos están disponibles"  
class Inventario:
    def __init__(self, ingredientes):
        self.ingredientes= ingredientes
    def reducirStock(self, ingrediente, cantidad):
        if ingrediente in self.ingredientes:
            if self.ingredientes[ingrediente] >=cantidad:
                self.ingredientes[ingrediente]-=cantidad
                return f"Stock de {ingrediente} reducido..."
            else:
                return f"No hay suficiente {ingrediente}"
        else:
            return f"{ingrediente} No existe en inventario"
    def notificarFaltante(self):
        faltantes=[]
        for ingrediente, cantidad in self.ingredientes.items():
            if cantidad < 5:
                faltantes.append(ingrediente)
        return f"Ingredientes faltantes {faltantes}"