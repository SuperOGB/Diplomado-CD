#calificacion = 80
calificacion = input("Dame tu calificacion")
calificacion = int(calificacion)
if (calificacion >=0) and (calificacion <=100):
    if calificacion >= 90:
        print("Excelente")
    elif calificacion >= 70:
        print("Aprobado")
    else:
        print("No aprobado")
else:
    print("la calificacion debe estar entre 0 y 100")
