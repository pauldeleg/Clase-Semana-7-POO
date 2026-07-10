Restaurante App
Información del estudiante
Nombre completo: [Jonnathan Paul Deleg Condo]

Descripción del sistema
Restaurante App es una aplicación desarrollada en Python utilizando Programación Orientada a Objetos (POO). Su propósito es gestionar de forma básica la información de un restaurante, permitiendo registrar, listar y buscar productos y clientes mediante un menú interactivo ejecutado desde la consola.

El sistema está organizado de forma modular para facilitar la comprensión del código y su mantenimiento. Además, implementa conceptos como constructores, propiedades, validaciones, clases de datos y separación de responsabilidades mediante carpetas.

Estructura del proyecto
El proyecto está organizado de la siguiente manera:

restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
Descripción de cada archivo
modelos/producto.py: contiene la clase Producto, donde se definen los atributos del producto y sus validaciones.
modelos/cliente.py: contiene la clase Cliente, implementada utilizando el decorador @dataclass.
servicios/restaurante.py: administra las listas de productos y clientes, además de los métodos para registrar, listar y buscar información.
main.py: es el archivo principal desde donde se ejecuta el programa y se muestra el menú interactivo al usuario.
init.py: permite que las carpetas modelos y servicios sean reconocidas como paquetes de Python.
Uso del constructor en la clase Producto
La clase Producto utiliza el constructor tradicional __init__() para crear nuevos objetos. Cada vez que el usuario registra un producto desde el menú, el constructor recibe los datos ingresados (nombre, categoría, precio y disponibilidad) y los asigna al nuevo objeto.

Esto permite crear diferentes productos de forma dinámica durante la ejecución del programa.

Uso de @property y @setter
En la clase Producto se utilizan los decoradores @property y @setter para controlar el acceso y la modificación de los atributos.

Gracias a estas propiedades se realizan validaciones antes de guardar la información, por ejemplo:

El nombre no puede estar vacío.
La categoría no puede estar vacía.
El precio debe ser mayor que cero.
Estas validaciones ayudan a mantener la integridad de los datos registrados en el sistema.

Uso de @dataclass en la clase Cliente
La clase Cliente fue implementada utilizando el decorador @dataclass, el cual simplifica la creación de clases que almacenan datos.

Con este decorador no es necesario escribir manualmente el constructor ni otros métodos básicos, haciendo el código más limpio, corto y fácil de mantener.

Los datos almacenados para cada cliente son:

ID del cliente
Nombre
Correo electrónico
Descripción del menú interactivo
El sistema funciona mediante un menú ejecutado desde la consola que permite seleccionar diferentes opciones.

Las opciones disponibles son:

Registrar producto.
Listar productos.
Buscar producto.
Registrar cliente.
Listar clientes.
Buscar cliente.
Salir del sistema.
El usuario ingresa la opción deseada y posteriormente proporciona los datos necesarios mediante la función input(). El sistema procesa la información y muestra el resultado correspondiente.

Reflexión
Desarrollar este proyecto permitió comprender la importancia de crear objetos a partir de datos ingresados por el usuario, ya que hace que la aplicación sea más dinámica y útil. En lugar de trabajar con información escrita directamente en el código, el sistema puede adaptarse a diferentes situaciones según los datos que el usuario proporcione. Además, el uso de Programación Orientada a Objetos, junto con herramientas como @property, @setter y @dataclass, contribuye a organizar mejor el código, validar la información y facilitar el mantenimiento del programa.

Tecnologías utilizadas
Python 3
Programación Orientada a Objetos (POO)
Decoradores @property y @setter
@dataclass
Arquitectura modular
Menú interactivo por consola