from modelos.cliente import Cliente
from modelos.producto import Producto

class Restaurante:
    
    def __init__(self):
        self.productos = []
        self.clientes = []
        
    def registar_producto(self, producto):
        self.productos.append(producto)
        
        
    def listar_productos(self):
        if not self.productos:
            print("\nNo existe productos registrados.")
            return
        
        for producto in self.productos:
            producto.mostrar_informacion()
            
            
    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None
    
    #---------------CLIENTES----------------
    
    def registar_cliente(self, cliente):
        self.clientes.append(cliente)
        
    def listar_clientes(self):
        if not self.clientes:
            print("\nNo existe clientes registrados.")
            return
        
        for cliente in self.clientes:
            print(cliente)
            
            
    def buscar_cliente(self, id_cliente):
        for cliente in self.clientes:
            if cliente.id_cliente == id_cliente:
                return cliente
            return None        