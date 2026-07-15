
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


def  cupos_genero(genero,peliculas,cartelera):
    for x in peliculas.values():
        if x==genero:
            if x in cartelera :
                return cartelera[x]
        return False
    
    
    


def buscar_codigo(codigo,peliculas,cartelera):
    if codigo in peliculas:
        pass

    for x in peliculas.keys():

        if x==codigo:
            return True
        return False
    
def  actualizar_precio(codigo, nuevo_precio,cartelera):
    while True:
        buscar_codigo(codigo,peliculas,cartelera)
        cartelera[0]=nuevo_precio
        return True

def eliminar_pelicula(codigo_eliminar,cartelera,peliculas):
    if buscar_codigo(codigo_eliminar,cartelera,peliculas):
        peliculas.pop(codigo_eliminar)
        cartelera.pop(codigo_eliminar)
        return True
    else:
        return False
    
    
        
         

"""""revisar"""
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
    clasificación
    if clasificacion=="A" or clasificacion=="B" or clasificacion=="C":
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
        if precio>0 :
            return True
        return False
def validar_cupos(cupos):
        if cupos>0:
            return True
        return False
    




def agregar_pelicula(codigo,titulo, genero, duracion, clasificación, idioma, es_3d, precio,cupones,peliculas,cartelera):
    peliculas={ 
        codigo : [titulo , genero , duracion , clasificación ,idioma , es_3d] 
        }
    cartelera={ codigo : [ precio , cupones]
    }



def busqueda_precio(precio_minimo,precio_maximo,cartelera,peliculas):
    pass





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
        genero=input("ingrese el nombre del género que quiere buscar").upper()
        cupos_genero(genero,peliculas,cartelera)
        print(cupos_genero)

    elif opcion==2:
        while True:
            try:
                while True:
                    precio_minimo=int(input("ingrese el precio minimo que quiere buscar"))
                    if precio_minimo>0:
                        break
                    else:
                        print("Debe ingresar valores enteros")
                while True:    
                    precio_maximo=int(input("ingrese el precio maximo que quiere buscar"))
                    if precio_maximo>=precio_minimo:
                        break
                    else:
                        print("Debe ingresar valores enteros")
                
                busqueda_precio(precio_minimo,precio_maximo)

            except:
                print("ingrese numeros enteros")

    elif opcion==3:
        while True:
            codigo=input("ingrese el codigo de la pelicula que quiere actualizar").strip().upper()
            if buscar_codigo(codigo,peliculas,cartelera):
                print("si existe")
            else:
                print("no existe")
                break

            nuevo_precio=int(input("ingrese el nuevo precio"))
            if actualizar_precio(codigo,nuevo_precio,cartelera):
                print("Precio actualizado")
                break
            else:
                print("El código no existe")

        
    elif opcion==4:
        while True:
            codigo=input("ingrese el codigo")
            if validar_código(codigo,peliculas):
                print(codigo)
                break
            else:
                print("ERROR. codigo no valido")
        while True:
            titulo=input("ingrese el titulo de la pelicula a agregar")
            if validar_título(titulo):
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
            clasificación=input("ingrese clasificación ( A , B , C )").upper()
            if validar_clasificación(clasificación):
                break
            print("ERROR .  ingrese 1 de las 3 clasificaciones") 
        while True:
            idioma=input("ingrese el idioma de la pelicula a agregar")
            if validar_idioma(idioma):
                break
            else:
                print("ERROR ")
        while True:
            es_3d=input("ingrese (S) si es 3d o (N) si no lo es").upper()
            if validar_es_3d(es_3d):
                break
            else:
                print("error")
        while True:
            try:
                precio=int(input("ingrese el precio"))
                validar_precio(precio)
                if validar_precio(precio):
                    break
                else:
                    print("Error")
            except:
                print("ERROR . ingrese el un numero entero")
        while True:
            try:
                cupones=int(input("ingrese los cupones"))
                if validar_cupos(cupones):
                    break
                else:
                    print("error, ingrese numeros numero enteros mayores a 0")
            except:
                print("ERROR , ingrese 1 numero entero")

        if agregar_pelicula(codigo,titulo, genero, duracion, clasificación, idioma, es_3d, precio,cupones,peliculas,cartelera):
            print("pelicula agregada ")
            break
    elif opcion==5:
        codigo_eliminar=input("ingrese el codigo a eliminar").upper()
        if eliminar_pelicula(codigo_eliminar,cartelera,peliculas):
            print("Película eliminada")
        else:
            print("El código no existe")

    elif opcion==6:
        print("Programa finalizado.")
        break

