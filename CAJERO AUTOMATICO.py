

# EJERCICIO 9: SIMULADOR DE CAJERO AUTOMATICO
# Y DESGLOSE DE BILLETES

print("       CAJERO AUTOMATICO")



saldo = 1000000

# 2. Mostrar el saldo disponible
print("Saldo disponible: $", saldo)

retiro = int(input("\nIngrese el monto que desea retirar: $"))


if retiro <= 0:

    print("Error: El monto debe ser mayor que cero.")

elif retiro > saldo:

    print("Error: Saldo insuficiente.")

elif retiro % 10000 != 0:

    print("Error: El retiro debe ser multiplo de $10.000.")

else:


    billetes_100000 = retiro // 100000
    resto = retiro % 100000

    billetes_50000 = resto // 50000
    resto = resto % 50000

    billetes_20000 = resto // 20000
    resto = resto % 20000

    billetes_10000 = resto // 10000

    saldo = saldo - retiro

    print("\n RETIRO EXITOSO ")

    print("Monto retirado: $", retiro)

    print("\nDESGLOSE DE BILLETES:")

    print("Billetes de $100.000:", billetes_100000)
    print("Billetes de $50.000:", billetes_50000)
    print("Billetes de $20.000:", billetes_20000)
    print("Billetes de $10.000:", billetes_10000)

    print("\nTotal de billetes entregados:",
          billetes_100000 + billetes_50000 +
          billetes_20000 + billetes_10000)

    print("\nSaldo restante: $", saldo)



print("\nProceso finalizado.")
