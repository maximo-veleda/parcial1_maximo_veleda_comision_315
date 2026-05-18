precio_del_producto=[]
nombre_del_producto=[]
codigo_del_producto=[]
cantidad_del_producto=[]

def cargar_producto():
    nombre = input("ingrese el nombre del producto: " )
    nombre_del_producto.append(nombre)

    precio= float(input("ingrese el precio del producto: " ))
    if precio > 0:
        precio_del_producto.append(precio)
    else:
        int(input("ingreese un valor superior a 0"))


    codigo= input("ingrese el codigo del producto: " )
    codigo_del_producto.append(codigo)

    cantidad= int(input("ingrese la cantidad del producto: " ))
    if cantidad > 0:
        cantidad_del_producto.append(precio)
    else:
        int(input("ingreese un valor superior a 0"))
    cantidad_del_producto.append(cantidad)

    continuar=input("desea continuar agregando productos: s/n " )
    if continuar != "s":
        pass
    else:
        cargar_producto()


def mostrar_producto():
    cargar_producto()
    print(nombre_del_producto)
    print(precio_del_producto)
    print(codigo_del_producto)
    print(cantidad_del_producto)

    return print(mostrar_producto())


def buscar_por_codigo():
    cargar_producto()
    buscar=int(input("que codigo desea buscar: " ))
    for i in codigo_del_producto:
        if i == buscar :
            print(i)
        else:
            print("el codigo que busca no existe ") 



def ordenar_precios():
    cargar_producto()
    minimo=len(precio_del_producto)
    for i in len(minimo):
            for j in minimo-1:
                if precio_del_producto[j]< precio_del_producto[i]:
                    precio_del_producto[i],precio_del_producto[j] = precio_del_producto[j], precio_del_producto[i]
    return precio_del_producto

def menor_stock ():
    ms= len(cantidad_del_producto)
    for i in len(ms):
        for j in ms-1:
            if cantidad_del_producto[j]< cantidad_del_producto[i]:
                cantidad_del_producto[i] , cantidad_del_producto[j] = cantidad_del_producto[j], cantidad_del_producto[i]
        print(cantidad_del_producto[0])
    return cantidad_del_producto


def calcular_valor_del_inventario():
    cargar_producto()
    valor_del_inventario=0
    for i in precio_del_producto:
        for j in cantidad_del_producto:
            valor_del_producto += precio_del_producto[i]  * cantidad_del_producto[j]


    return valor_del_inventario

   

elegir_opcion= int(input("ingrese que quiere saber : 1 cargar producto\ 2 mostrar los productos\ 3 buscar producto por codigo\
        4 ver los precios ordenados de menor a mayor \ 5 menor stock de los productos\ 6 valor total del inventario\ 7 salir"))

match elegir_opcion :
    case 1:
        cargar_producto()
    case 2:
        mostrar_producto()
    case 3:
        buscar_por_codigo()
    case 4:
        ordenar_precios()
    case 5:
        menor_stock()
    case 6:
        calcular_valor_del_inventario()
    case 7:
        exit