from operaciones import menu,validar_no_vacio
#                 
peliculas = [   ### lista con dicionario asi deberia de quedar 
    {
      "nombre":"titanic",
      "año":"1998",
      "categoria":"drama",
      "reparto": ["kate winslet","leonardo dicaprio","billy zane"]

    },
    {
      "nombre":"rocky",
      "año":"1976",
      "categoria":"romance",
      "reparto": ["sylveter","talia shire","carl weathers","burgess"]

      
    },
    {
      "nombre":"alien 2",
      "año":"1986",
      "categoria":"terror",
       "reparto": ["sigourney","aana maria","el pepe","el don pepe"]
      
    },
]

salir = False
while salir == False:
    menu();
    try:
        opcion = int(input("ingrese una opcion: "))
    
    except ValueError:
        print("solo se permiten numeros enteros positivos para continuar!!")
    else:
        #guardar pelicula
        if opcion == 1:
            nombre_pelcula_a_guardar = validar_no_vacio("ingrese el nombre de la pelicula "," nombre")
        
            año_pelicula_a_ingresar = validar_no_vacio("ingrese el año de la pelicula ","años")
        
            categoria_a_ingresar = validar_no_vacio("ingrese la categoria de la pelicula ","categoria")


            pelicula = {
                "nombre": nombre_pelcula_a_guardar,
                "año": año_pelicula_a_ingresar,
                "categoria": categoria_a_ingresar
            }
            peliculas.append(pelicula)
            print("pelicula guardada con exito!!!")

               


       # mostrar peliculaaaa
        elif opcion ==2:
            for posicion,pelicula in enumerate(peliculas):
                print(f"{posicion +1}- {pelicula["nombre"].title()} - {pelicula["año"].title()} - {pelicula["categoria"].title()} - {pelicula["reparto"]}")  
                
        elif opcion == 3:
           print("buscar pelicula")
        elif opcion == 4:
           salir = True
        else:
           print("opcion no valida, intente nuevamente")
    finally:
       print("ejecutando...")
         
        

     

