def convertir_cm_a_m(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Error: ingresa un valor numérico válido.")
    else:
        metros = cm / 100
        print(metros)

convertir_cm_a_m("250")
convertir_cm_a_m("dos")