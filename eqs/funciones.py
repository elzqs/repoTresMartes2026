def registrar_grupo(nombre_grupo, numero_integrantes):
    integrantes = []
    print(f"Grupo creado: (nombre_grupo)")
    for _ in range(numero_integrantes):
        integrante = (
            "nombre": input("Ingrese el nombre: "),
            "correo": input("Ingrese el correo: "),
            "contraseña": input("Ingrese la contraseña: ")
        )
        integrantes.append(integrante)
    return integrantes

#Funcion para evaluar un grupo 
def evaluar_grupo(integrantes,notas_eficiencia,notas_estabilidad,notas_modelo):
    promedio_eficiencia = sum(notas_eficiencia) / len(notas_eficiencia)
    promedio_estabilidad = sum(notas_estabilidad) / len(notas_estabilidad)
    promedio_modelo = sum(notas_modelo) / len(notas_modelo)
    nota_final = 0.8*promedio_estabilidad + 0.1*promedio_eficiencia + 0.1*promedio_modelo
    return nota_final