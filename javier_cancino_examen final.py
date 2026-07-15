
def menu_cineMax():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion=int(input("ingrese opción (1-6)"))
            if opcion>=1 and opcion<=6:
                return opcion
            else:
                print("ERROR.   el numero tiene que ser (1 - 6 )")
        except:
            print(" ERROR , tiene que ingresar un numero entrero (1 - 6)")


def  cupos_genero(genero,peliculas):
    for x in peliculas.values():

        if x==genero:
            pass 

""""" revisar esta mal"""
def validar_código(codigo,peliculas):
    if " " not in codigo:
        if codigo in peliculas:
            
            return False
        
        return True
    return False

def validar_título(titulo):    
    if " " not in titulo:
        return True
    return False

def validar_género(genero):

    if " " not in genero:
        return True
    return False

def validar_duración(duracion):
    if duracion>0:
        return True
    return False
    

def validar_clasificación(clasificacion):
    if clasificacion== "A" or clasificacion== "B" or clasificacion== "c":
        return True
    return False  

def validar_idioma(idioma):
    
    if " " not in idioma:
        return True
    return False

def validar_es_3d(es_3d):
    
    if es_3d=="S":
        return True
    elif es_3d=="N":
        return False
    return False
def validar_precio(precio):
    if precio==int:
        if precio>0:
            return True
        return False
    return False
def validar_cupos(cupos):
    if cupos==int:
        if cupos>0:
            return True
        return False
    return False










while True:
    peliculas={
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',
False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',
False] 
}
    cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}
    menu_cineMax()
    opcion=leer_opcion()
    if opcion==1:
        genero=input("ingrese el nombre del género que quiere buscar").upper
        cupos_genero(genero)

    elif opcion==2:
        pass
    elif opcion==3:
        pass
    elif opcion==4:
        while True:
            codigo=input("ingrese el codigo")
            if validar_código(codigo,peliculas):
                print(codigo)
                break
            else:
                print("ERROR. codigo no valido")
        while True:
            pelicula=input("ingrese el titulo de la pelicula a agregar")
            if validar_título(pelicula):
                break
            else:
                print("ERROR ")
        while True:
            genero=input("ingrese el genero")
            if validar_género(genero):
                break
            else:
                print(" Error")
        while True:
            try:
                duracion=int(input("ingrese la duracion de la pelicula"))
                if validar_duración(duracion):
                    break
                else:
                    print("error")
            except:
                print("ERROR , tiene que ingresar un numeo entero ")
        while True:
            clasificación=input("ingrese clasificación ( A , B , C )").upper
            if validar_clasificación(clasificación):
                break
            else:
                print("ERROR .  ingrese 1 de las 3 clasificaciones") 
        while True:
            idioma=input("ingrese el titulo de la pelicula a agregar")
            if validar_idioma(idioma):
                break
            else:
                print("ERROR ")
        while True:
            es_3d=input("ingrese (S) si es 3d o (N) si no lo es")
            if validar_es_3d(es_3d):
                break
            else:
                print("error")
        while True:
            precio=input("ingrese el precio")
            validar_precio(precio)
        while True:
            pass

    elif opcion==5:
        pass
    elif opcion==6:
        print("Programa finalizado.")
        break

