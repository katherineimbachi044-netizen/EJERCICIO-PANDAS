import pandas as pd 

Estudiante = pd.read_csv("Estudiante.csv")

#Mostrar los 10 primeros registros

registros= pd.read_csv("Estudiante.csv")

print(registros.head(10))

#Datos estudiantes promedio > 4.2

promedioMayor4 = Estudiante[Estudiante['promedio']>4.2]

print(promedioMayor4)

#edad superior a 21 años 

EdadSup21 = Estudiante[(Estudiante['sexo']== "Femenino") & (Estudiante["edad"]> 21)]

print(EdadSup21)

#Promedio de sexo femenino

EstFem = Estudiante[Estudiante['sexo']== "Femenino"]

print(f"Promedio de estudiantes femeninas: {EstFem['promedio'].mean()}")

#Datos de studiante de mayor de edad 

mayorEdad = Estudiante.max()

print(mayorEdad)

#datos estudiante edad = 20 y promedio > 4.5

Edad20 = Estudiante[(Estudiante['promedio']> 4.5) & (Estudiante["edad"]== 21)]

print(Edad20)


#Nuevo archivo alto_rendimiento

cantidad = Estudiante[Estudiante['promedio']>4.0]

cantidad.to_csv("EstudianteMayorNota4.csv", index=False)

#Menú

while True:
    print("_____MENÜ_____")
    print("1. Mostrar los 10 primeros estudiantes")
    print("2. Muestre todos los datos de los estudiantes con promedio superior a 4.2.")
    print("3. Muestre todos los datos de los estudiantes de determinado sexo cuya edad sea superior a 21 años")
    print("4. Muestre el promedio del promedio de los estudiantes de determinado sexo")
    print("5. Muestre todos los datos del estudiante de mayor edad")
    print("6. Muestre todos los datos del estudiante cuya edad sea igual a 20 o su promedio sea mayor a 4.5")
    print("7. Genere un nuevo archivo llamado alto_rendimiento.csv.")
    print("8. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registros= pd.read_csv("Estudiante.csv")
        print(registros.head(10))

    elif opcion == "2":
        promedioMayor4 = Estudiante[Estudiante['promedio']>4.2]
        print(promedioMayor4)

    elif opcion == "3":
        EdadSup21 = Estudiante[(Estudiante['sexo']== "Femenino") & (Estudiante["edad"]> 21)]
        print(Edad20)

    elif opcion == "4":
        EstFem = Estudiante[Estudiante['sexo']== "Femenino"]
        print(f"Promedio de estudiantes femeninas: {EstFem['promedio'].mean()}")

    elif opcion == "5":
        mayorEdad = Estudiante.max()
        print(mayorEdad)

    elif opcion == "6":
        Edad20 = Estudiante[(Estudiante['promedio']> 4.5) & (Estudiante["edad"]== 21)]
        print(Edad20)
        
    elif opcion == "7":
        cantidad = Estudiante[Estudiante['promedio']>4.0]
        cantidad.to_csv("EstudianteMayorNota4.csv", index=False)

    elif opcion == "8":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no valida")

        
    