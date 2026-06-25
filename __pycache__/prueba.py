
tickets = [] ## se almacena una lista

salir = False
while salir == False:
    def menu():## menu principaal
        print("\n###menu principal####")
        print("1.agregar ticket")
        print("2.buscar ticket")
        print("3.eliminar tickets")
        print("4.actualizar tickets")
        print("5,mostrar todos los tickets")
        print("6,salir")

    def leer_opcion():
        while True:
            try:
                opcion = int(input("ingrese una opcion del (1 al 6): "))
                if opcion >= 1 and opcion <= 6: ## si esto estaa bien 
                    return opcion # me devuelve la funcion // esto hace el return hace que se baje basicamente
                else:
                    print("error: dede de elegir una de estas opciones!!")
            except ValueError:
                print("debe de ingresar un entero positivo para continuar y que sea del 1 al 6!!")

    ##parte 2/ validaciones


    def validar_no_vacio (texto): ## esta funcio es para que no tengan espacios 
            if texto.strip == "":## el strip elimina los espacios 
                return False ## devuelve "falso", indicando que no es válido


            
    def validar_impacto(impacto):
            try:
                num = int(impacto) ## convertimos el impacto a número entero como pide el ejercicio
                if num >= 1 and num <= 10: ## debe de ser un numero entero entre el 1 al 10
                     return True # si se cumple esa condicion va a ser verdadero y si no sera falso
                else:
                    return False # si esta mal seria falso y devuelve el error
            except ValueError:
                 return False ## para que vuelva a pedir el numero entero
            
    def validar_horas(horas):
            try:
                num_horas = float(horas) ### similar al primero pero pasa a horas por esto mismo el float que convierte el numero a número decimal
                if num_horas > 0: # Las horas deben ser mayores que cero
                   return True
                else:
                   return False
            
            except ValueError:
                 return False
    ## =====================esto es lo principal para los ejercicios de la prueba esto es parte de aprender si o si ===============================================0==




    # parte 3// agregar tickets

    def agregar_ticket(tickets):
         print("\n---Agregar nuevo ticket---")
#  Validar y pedir asunto
    while True:
        asunto= input("asunto del ticket: ") # validar_asunto llama a la funcion de la validacion 
        break # si es valido el break sale del bucle, sino muestra error
    
    # Validar y pedir impacto
    while True:
        impacto = input(("impacto (1-10): "))
        if validar_impacto(impacto):
             impacto = int(impacto) # Si es válido, lo convertimos a entero y salimos
             break
        else:
             print("el impacto debe de ser un numero entre 1 y 10")


    #Validar y pedir horas
    while True:
        horas = input("horas estimidas mayor a 0") # Mismo patrón, pero para horas
        if validar_horas(horas):
            break
        else:
            print("las horas deben de ser un numero mayor a cero")

    #/// crear el ticket # Paso 3: La función para agregar tickets
 # # Creamos el ticket como un diccionario
    ticket = {
        "asunto": asunto,
        "impacto": impacto,
        "horas_estimadas": horas,
        "escalado": False # Por defecto está en False
    } 

    tickets.append(ticket) # Agregamos el ticket a la lista
    
    actualizar_estado(tickets) # Actualizamos el estado de escalado para todos los tickets
    print("ticket agregado correctamente")
    
# Paso 4: Función para actualizar el estado
    def actualizar_estado(tickets):   # Esta función revisa todos los tickets y actualiza el campo 'escalado'
   
     for ticket in tickets:    
                                         
        if ticket["impacto"] >= 7:  #según el impacto: si impacto >= 7, escalado = True
            ticket["escalado"] = True
        else:
            ticket["escalado"] = False


    def buscar_ticket(tickets):
        if not tickets:
            print("No hay tickets registrados.")
        return
    
    print("\n--- BUSCAR TICKET ---")
    busqueda = input("Ingresa el asunto a buscar (coincidencia exacta): ")
    


    # Paso 5: Función para buscar tickets
    # Buscamos coincidencia exacta
    encontrado = False
    for i, ticket in enumerate(tickets):
        if ticket["asunto"].lower() == busqueda.lower():  # Comparamos sin importar mayúsculas
            encontrado = True
            print(f"\nTicket encontrado en posición {i+1}:")
            mostrar_ticket(ticket)
    
    if not encontrado:
        print("No se encontró ningún ticket con ese asunto.")


    #Paso 6: Función para eliminar tickets
    def eliminar_ticket(tickets):
        if not tickets:
         print(" No hay tickets registrados.")
        return
    
    print("\n--- ELIMINAR TICKET ---")
    busqueda = input("Ingresa el asunto del ticket a eliminar: ")
   
    # Buscamos el ticket para eliminarlo
    encontrado = False

    for i, ticket in enumerate(tickets):
        if ticket["asunto"].lower() == busqueda.lower():
            tickets.pop(i)  # Eliminamos el ticket en la posición i
            print("¡Ticket eliminado exitosamente!")
            encontrado = True
            break  # Rompe el bucle porque ya lo encontramos

    if not encontrado:
        print("No se encontró ningún ticket con ese asunto.")
    
    # Paso 7: Función para mostrar un ticket individual
    def mostrar_ticket(ticket):
        estado = "ESCALADO" if ticket["escalado"] else "NORMAL"
        print(f"Asunto: {ticket['asunto']}")
        print(f"Impacto: {ticket['impacto']}")
        print(f"Horas estimadas: {ticket['horas_estimadas']}")
        print(f"Estado: {estado}")
        print("-" * 30)
    

    def mostrar_todos(tickets):
        if not tickets:
            print("\nNo hay tickets registrados.")
            return
        
        print("\n--- LISTA DE TICKETS ---")
        for i, ticket in enumerate(tickets):
            print(f"\nTicket #{i+1}")
            mostrar_ticket(ticket)
        
        print(f"\nTotal de tickets: {len(tickets)}")
        






            
            

            


                 
              
              


            



           
            

        
        

            


                
               
        



       
        

    