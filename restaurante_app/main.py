from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

restaurante = Restaurante()

while True:
    
    print("\n=====RESTAURANTE=====")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar productos")
    print("4. Registar cliente")
    print("5. Listar clientes")
    print("6. Buscar clientes")
    print("7. Salir")
    
    opcion = input("Seleccione una opcion: ")
    
    if opcion == "1":
        
        try:
            nombre = input("Nombre: ")
            categoria = input("Categoria: ")
            precio = float(input("Precio: "))
            disponible = input("Disponible (Si/No): ")
            
            producto = Producto(nombre, categoria, precio, disponible)
            restaurante.registar_producto(producto)
            
            print("Producto registrado correctamente.")
            
        except ValueError as error:
            print(error)
            
                
    elif opcion == "2":
        restaurante.listar_productos()
        
    elif opcion == "3":
        
        nombre = input("Ingrese el nombre del producto: ")
        producto = restaurante.buscar_producto(nombre)
        
        if producto:
            producto.mostrar_informacion()
        else:
            print("Producto no encontrado. ")
            
    elif opcion == "4":
        id_cliente = input("ID del cliente: ")
        nombre = input("Nombre: ")
        correo = input("Correo: ")
        
       
        cliente = Cliente(id_cliente, nombre, correo)
        
        restaurante.registar_cliente(cliente)
        print("Cliente registrado correctamente.")
        
    elif opcion == "5":
        
        restaurante.listar_clientes()
    elif opcion == "6":
        id_cliente = input("Ingrese el ID del cliente: ")
        cliente = restaurante.buscar_cliente(id_cliente)
        
        if cliente:
            print(cliente)
        else:
            print("Cliente no encontrado.")
            
    elif opcion == "7":
        print("Programa finalizado. ")
        break
    else:
        print("Opcion invalida. ")                            
                            