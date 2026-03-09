def saludo(nombre):
    print(f"¡Hola, {nombre}!")

saludo("Alanis")


def suma(a, b):
    return a + b


resultado = suma(3, 4)
print(resultado)  # Imprime 7


#diferencias entre print y la funcion
#print:
print("Hola, Juan, ¡que tengas un buen día!")
print("Hola, Maria, ¡que tengas un buen día!")
print("Hola, Luis, ¡que tengas un buen día!")

#función:
def saludar(nombre):
    print(f"Hola, {nombre}, ¡que tengas un buen día!")

# Ahora solo la usas
saludar("Juan")
saludar("Maria")
saludar("Luis")

#Funciones anónimas /lamnda / desechables


#Funciones locales vs globales
def calcular_media(*numeros): #cantidad de argumentos variable, almacenar en tupla
    suma = sum(numeros)
    cantidad = len(numeros)
    media = suma/cantidad
    return media

print("Media:", calcular_media(10,20,30,40))

def sumar_3(x):
    return x + 3

sumar = lambda x: x+3
print("Sumarle 3 a un número:", sumar (5))


#Docstrings
def area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.

    Args:
        base(float): La base del rectángulo.
        altura(float): La altura del rectángulo.

    Returns:
        float: El área del rectángulo.
    """
    return base * altura
area_rectangulo(10,5)
resultado_rec= area_rectangulo(10,5)
print(resultado_rec)



