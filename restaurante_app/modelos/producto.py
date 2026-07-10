class Producto:
    
    def __init__(self,nombre, categoria, precio, disponible):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible
        
    @property
    def nombre(self):
        return self.__nombre    
    
    @nombre.setter
    def nombre(self, valor):
        if valor.strip() == "":
            raise ValueError("El nombre no puede estar vacio.")
        self.__nombre = valor
        
        
    @property
    def categoria(self):
        return self.__categoria
    
    @categoria.setter
    def categoria(self, valor):
        if valor.strip() == "":
            raise ValueError("La categoria no puede estar vacio.")
        self.__categoria = valor
        
        
    @property
    def precio(self):
        return self.__precio
    
    @precio.setter
    def precio(self, valor):
        if valor <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self.__precio = valor
        
        
    @property
    def disponible(self):
        return self.__disponible
    
    @disponible.setter
    def disponible(self, valor):
        self.__disponible = valor 
        
        
        
    def mostrar_informacion(self):
        print(f"""
              Nombre: {self.nombre}
              Categoria: {self.categoria}
              Precio: ${self.precio: .2f}
              Disponible: {self.disponible}
              """)                    