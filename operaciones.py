

def menu():
    print("###Menu principal###")
    print("1.Guardar pelicula")
    print("2,mostrar pelicula")
    print("3,buscar pelicula")
    print("4.salir")

def validar_no_vacio(mensaje,valor_validado): #return
    while True:
        dato = input(mensaje).strip().lower()
        if dato == "":
            print(f"no se permite espacios vacios ({valor_validado}), intente nuevamente")
        else:
            return dato.lower()
        
       

    