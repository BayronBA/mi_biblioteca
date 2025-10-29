"""
PASO 1: CREAR UNA LISTA
Aqui creamos una lista vaciar 'libros' por que el enunciado asi lo dice!!!! hagan caso al enunciado

una lista es como una cajita que podemos guardar varias elementos !!!!

en este caso, es que cada elemento sera un diccionario con las claves : "titulo", "autor" y "year" *para evitar la Ñ

"""
def mostrar_lista():
    for i, libro in enumerate(libros, start=1):
     print(f"{i}. {libro['titulo']} - {libro['autor']} -  {libro['year']} ")
#funcion para mostrar la lista

libros = [] # Los corchetes, indican que es una listaaaa vacia

libros.append({"titulo": "El Principito", "autor": "Antoine de saint-Exupéry", "year": 1943})
libros.append({"titulo": "Cien Años de Soledad", "autor": "Gabriel García Márquez", "year": 1967})
libros.append({"titulo": "1984", "autor": "George Orwell", "year": 1949})
"""
PASO 2: MOSTRAR LOS LIBROS EN PANTALLA

Primero mostramos por pantalla el titulo del enunciado 

Luego definimos que bucle utilizar, nosotros decimos usar 'for' para recorre la lista de libros
"""

print("=== Mi Biblioteca ===")



"""
La funcion enumerate() es muy util para solucionarnos la vida y darnos alegria:

- Nos da valores en cada itaracion : el indice (i) y ele elemento 'libro' es decir nuestra lista!!
- start=1 hace que la enumeracion inicie en 1 en lugar de 0
- esto nos permitira mostrar: 1, 2, 3...... en lugar de 0, 1, 2, 3...

en cada iteracion:
- 'i' sera el numero de libro ( 1, 2, 3......... al infinito y mas ..........Allaaa)
- 'libro' es el diccionario completo de ese libro " datos "
- libro['titulo'] accede al valor asociado a la clave 'titulo'
- el f-string (f"..........")nos permite insertar variables dentro del texto usando {mi_variable}
"""

mostrar_lista()

"""
PASO 3: CREAR LA TUPLA CON CATEGORIAS
Una tupla es como una lista, pero INMUTABLE( no se puede modificar).
Se crea con parentesis () en lugar de corchetes []
Es perfecta para datos que no pueden cambiar, como categorias fijas.
"""

categorias = ('Ficcion', 'Historia', 'Ciencia')
print("\nTipos de contacto:", categorias)

"""
PASO 4: AGREGAR NUEVOS LIBROS

input()  muestra un mensaje y espera que el usuario escriba o ingrese algo.....
.lower() convierte la respuesta en minuscula. "S", "s" o "SI"
se convierte todo lo que ingrese el usuario a minuscula, evitamos errores 
"""

i=1
while i == 1:
    opcion = input("\n ¿Quieres agregar un nuevo libro? (s/n)").lower()
    if opcion == "s":
        ' Solicitamos los datos de cada libro al usuario'
        try: #dentro de un try except para validacion de datos
            titulo = input("Titulo: ")
            autor = input("Autor: ")
            year = int(input("Año: "))
        
            ' Creamos un diccionarios con los datos ingresados'
            nuevo_libro= {
                "titulo": titulo,
                "autor": autor,
                "year": year
            }
            
            'Una vez que creamos el diccionario, agremos el nuevo libro a la lista existe append()'
            
            libros.append(nuevo_libro)
            mostrar_lista()
            'Confirmos al usuario con un mensajito hermoso, que todos salio bien'
            print("\n Libro agregado con éxito! 🆗")
        except ValueError:
            print("ERROR: Por favor ingrese un numero valido.")
        
    elif opcion == "n":
        print("\n Gracias por usar Mi Biblioteca, hasta la proxima!")
        i=0
    else:
        print("El caracter ingresado no es valido, por favor vuelve a intentarlo.")
"""
PASO 5: MOSTRAR LA NUEVA LISTA  se movió al final de la seccion agregar usuarios
"""

 
 
"""
SUPER PASOOO:

1- Validacion de datos de usuario, con un while y try/except 👌
2- Mensaje de Adios, cuando no quiera ingresar otros contactos 👌
3- Mostrar lista de libros en una funcionar para invocar 👌
"""