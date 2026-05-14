def calcular_descuento(precio, porcentaje):
    descuento = precio * (porcentaje / 100)
    precio_final = precio - descuento
    return precio_final


if __name__ == "__main__":
    precio = float(input("Ingresa el precio original: "))
    porcentaje = float(input("Ingresa el porcentaje de descuento: "))
    resultado = calcular_descuento(precio, porcentaje)
    print(f"Precio con descuento: {resultado:.2f}")
