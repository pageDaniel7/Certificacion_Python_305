def costo_boleto(cantidad):
    if cantidad <=0:
        raise ValueError("La cantidad debe de ser positiva")
    return cantidad*60
try:
    print(costo_boleto(0))
except ValueError as error:
    print(error)
    costo_boleto(-3)
    costo_boleto(0)
    costo_boleto(8)