import math

# Diccionario con los enunciados de los ejercicios
enunciados = {
    1: "Calcula el salario de un trabajador dadas las horas y tarifa, con 50% extra si supera las 40 horas.",
    2: "Calcula el descuento y sueldo neto basado en tramos: hasta 1000 (10%), hasta 2000 (5% adicional), más de 2000 (3% adicional).",
    3: "Calcula descuento: 10% si la cantidad es > 100, de lo contrario 2%.",
    4: "Calcula los segundos restantes para completar un minuto.",
    5: "Convierte minutos dados a días, horas y minutos.",
    6: "Calcula salario básico (horas * tarifa) e imprime factura simple.",
    7: "Emite factura con IVA (15%) y aplica 5% de descuento si el neto supera los $50.",
    8: "Clasifica a una persona según su edad (Niño, Púber, Adolescente, Joven, Adulto, Anciano).",
    9: "Muestra la programación de TV según la hora ingresada (10-23 hrs).",
    10: "Determina si 3 longitudes forman un triángulo y de qué tipo (Equilátero, Isósceles, Escaleno).",
    11: "Calcula comisión de ventas: 15% si > 10,000; 5% si entre 5,000 y 10,000; 0 si < 5,000.",
    12: "Control de acceso mediante 5 claves específicas.",
    13: "Calcula las raíces reales de una ecuación cuadrática (Ax^2 + By + C = 0).",
    14: "Aplica ofertas de 'Tiendas Patito' (10%, 20% o 30% según el monto).",
    15: "Clasifica números en: < 15, > 50, o entre 25 y 50 (Termina con número negativo).",
    16: "Suma los primeros N números naturales.",
    17: "AUTOMATIZADO: Suma los salarios de 200 trabajadores generando horas aleatorias.",
    18: "Calcula estadísticas de N notas (aprobadas, desaprobadas y promedios).",
    19: "Calcula la suma de los dígitos de un número entero.",
    20: "Clasifica 50 números en pares, impares, positivos y negativos.",
    21: "Calcula el factorial de un número dado.",
    22: "Calcula la media aritmética de 100 números ingresados.",
    23: "Calcula la suma y el producto de los números pares entre 20 y 400.",
    24: "Lee caracteres uno a la vez y se detiene al encontrar una vocal.",
    25: "Encuentra el saldo mayor y menor entre 2500 cuentas bancarias.",
    26: "Calcula jornal mensual por turnos con validación de horas mínimas (15 hrs).",
    27: "Cuenta cuántos trabajadores ganan $500 o más según su tarifa y horas.",
    28: "AUTOMATIZADO: Clasifica 50 personas por edad/sexo y calcula porcentajes.",
    29: "Ordena una lista de números y cuenta pares/impares (Termina con 0)."
}

def menu():
    while True:
        print("\n" + "="*40)
        print("     MENÚ DE EJERCICIOS DE PYTHON")
        print("="*40)
        print("1-29. Ejecutar ejercicio correspondiente")
        print("0. Salir")
        
        opcion = int(input("\nSeleccione el número de ejercicio que desea ejecutar:  "))
        print(f"\n--- EJERCICIO {opcion} ---")
        print(f"ENUNCIADO: {enunciados[opcion]}\n")

        if opcion == 0:
            print("Saliendo del programa...")
            break
        # --- BLOQUE DE EJERCICIOS (1 al 10) ---
        if opcion == 1:
            horas = int(input("ingrese la cantidad de horas trabajadas: "))
            pagoPorHora = 1
            if horas > 40: 
                horasBase = 40
                horasExtra = horas - 40
                pagoExtra = 1.5
                pagoTiempoExtra = pagoExtra * horasExtra
                pagoTotal = (horasBase * pagoPorHora) + pagoTiempoExtra
                print (f"El empleado trabajo {horasExtra} horas extra")
            else:
                pagoTotal = horas * pagoPorHora
                print("El empleado no trabajo horas extra")

            print(f"El pago total del empleado es {pagoTotal}")

        elif opcion == 2:
            sueldo = int(input("Inserte el sueldo del empleado: "))
            if sueldo <= 1000:
                descuento = sueldo * 0.1
                sueldoFinal = sueldo - descuento
            elif sueldo <= 2000:
                descuento = sueldo * 0.05
                sueldoFinal = sueldo - descuento
            else:
                descuento = sueldo * 0.03
                sueldoFinal= sueldo - descuento
            print(f"El descuento es  de {descuento}")
            print(f"El sueldo final es {sueldoFinal}")

        elif opcion == 3:
            cantidad = int(input("Ingresa una cantidad: "))
            if cantidad >= 100:
                porcentaje = 0.1

            else:
                porcentaje = 0.02
                
            descuento = cantidad * porcentaje
            cantidadFinal = cantidad - descuento
            print (f"El porcentaje de descuento es de {porcentaje * 100}")
            print (f"El descuento final es de {descuento}")
            print (f"La cantidad final es {cantidadFinal}")
        
        elif opcion == 4:
            segundos = int(input("insertal el tiempo en segundos: "))
            minutos = int(segundos/60)
            segundosRestantes = segundos % 60
            if segundosRestantes > 0:
                segundosFaltantes = 60 - segundosRestantes
            print(f"El tiempo dado tiene {minutos} minutos, {segundosRestantes} segundos y le restan {segundosFaltantes} para un nuevo minuto")  
        
        elif opcion == 5:
            tiempo = int(input("ingresa el tiempo en minutos: "))
            hora = int(tiempo/60)
            minutos = tiempo % 60
            dias = int (hora/24)
            horas = hora % 24
            print(f"el tiempo ingresado es de {dias} dias, {horas} horas y {minutos} minutos")
        
        elif opcion == 6:
            horas = float(input("Ingrese la cantidad de horas trabajadas: "))
            tarifa = float(input("Ingrese la tarifa de pago por hora: "))

            salario = horas * tarifa

            print(f"Horas trabajadas: {horas}")
            print(f"Tarifa por hora: ${tarifa:.2f}")
            print(f"El salario total es: ${salario:.2f}")
        
        elif opcion == 7:
            articulo = input("Nombre del artículo: ")
            cantidad = int(input(f"Cantidad de unidades de {articulo}: "))
            precioUnitario = float(input("Precio unitario: "))

            subtotalBase = cantidad * precioUnitario
            iva = subtotalBase * 0.15
            precioNeto = subtotalBase + iva

            descuento = 0.0
            if precioNeto > 50.00:
                descuento = precioNeto * 0.05

            totalFinal = precioNeto - descuento

            print("-" * 30)
            print("       FACTURA DE VENTA")
            print("-" * 30)
            print(f"Artículo:    {articulo}")
            print(f"Cantidad:    {cantidad}")
            print(f"Subtotal:    ${subtotalBase:.2f}")
            print(f"IVA (15%):   ${iva:.2f}")
            print(f"Precio Neto: ${precioNeto:.2f}")
            print(f"Descuento:  -${descuento:.2f}")
            print("-" * 30)
            print(f"TOTAL A PAGAR: ${totalFinal:.2f}")
            print("-" * 30)

        elif opcion == 8:
            edad = int(input("Ingresa la edad de la persona"))

            if edad <= 10:
                etapa = "Niño"

            elif edad < 15:
                etapa = "Puberto"

            elif edad <= 18:
                etapa = "Adolecente"

            elif edad <= 25:
                etapa = "Joven"

            elif edad <= 65:
                etapa = "Adulto"

            else:
                etapa = "Anciano"

            print (f"La edad ingresada es {edad} y corresponde a un {etapa}")

        elif opcion == 9:
            hora =int(input("Ingrese la hora actual en formato de 24 hrs:"))
            if 10 <= hora <= 12:
                programacion = ("Dibujos animados")

            elif 13 <= hora <= 15:
                programacion = ("Tele serie")

            elif 16 <= hora <= 17:
                programacion = ("Novelas Repetidas")

            elif 17 <= hora <= 21:
                programacion = ("Dibujos Animados")

            elif 22 <= hora <= 23:
                programacion = ("Noticiero")
            else:
                programacion = ("programación fuera de horario")

            print(f"La hora ingresada es {hora} y la programación es {programacion}")

        elif opcion == 10:
            a = int(input("Ingrese la primer longitud"))
            b = int(input("Ingrese la segunda longitud"))
            c = int(input("Ingrese la tercer longitud"))

            if a + b > c and b + c > a and c + a > b:
                if a == b and b == c:
                    print ("Las longitudes pertenecen a un triangulo equilatero")
                elif a == b or b == c or c == a:
                    print ("Las longitudes pertenecen a un triangulo isoseles")
                else:
                    print ("Las longitudes pertenecen a un triangulo escaleno")

            else:
                print("No pertenecen a ningun triangulo")        
        # --- BLOQUE DE EJERCICIOS (11 al 20) ---
        elif opcion == 11:
            totalVenta = int(input("Ingrese el total de la venta"))
            if totalVenta >= 10000:
                Comision = totalVenta * 0.10
            elif totalVenta >= 5000:
                Comision = totalVenta * 0.05
            else:
                Comision = 0
                print("la venta no tiene comisión")

            print(f"El total de la venta es de {totalVenta} y tiene una comision de {Comision}")
        
        elif opcion == 12:
            c1 = input("Ingrese clave 1: ")
            c2 = input("Ingrese clave 2: ")
            c3 = input("Ingrese clave 3: ")
            c4 = input("Ingrese clave 4: ")
            c5 = input("Ingrese clave 5: ")

            if c1 == "TIENES" and c2 == "QUE SER" and c3 == "INVITADO" and c4 == "PARA" and c5 == "INGRESAR":
                print("BIENVENIDO A LA FIESTA")
            else:
                print("TE EQUIVOCASTE DE FIESTA")
        
        elif opcion == 13:
            import math

            a = float(input("Ingrese coeficiente A: "))
            b = float(input("Ingrese coeficiente B: "))
            c = float(input("Ingrese coeficiente C: "))

            discriminante = (b**2) - (4 * a * c)

            if discriminante < 0:
                print("Existen dos raíces imaginarias")
            else:
                x1 = (-b + math.sqrt(discriminante)) / (2 * a)
                x2 = (-b - math.sqrt(discriminante)) / (2 * a)
                print(f"Las raíces reales son: x1 = {x1}, x2 = {x2}")
        
        elif opcion == 14:
            monto = float(input("Ingrese el monto total de la compra: "))

            if monto >= 500:
                descuento = monto * 0.30
            elif monto >= 200:
                descuento = monto * 0.20
            elif monto >= 100:
                descuento = monto * 0.10
            else:
                descuento = 0

            totalPagar = monto - descuento
            print(f"Descuento: ${descuento:.2f}")
            print(f"Total a pagar: ${totalPagar:.2f}")

        elif opcion == 15:
            print("Ingrese números naturales (número negativo para finalizar):")
            menores_15 = []
            mayores_50 = []
            entre_25_50 = []

            while True:
                numero = int(input("Ingrese un número: "))
                if numero < 0:
                    break
                if numero < 15:
                    menores_15.append(numero)
                if numero > 50:
                    mayores_50.append(numero)
                if 25 <= numero <= 50:
                    entre_25_50.append(numero)

            print(f"Números menores que 15: {menores_15}")
            print(f"Números mayores que 50: {mayores_50}")
            print(f"Números entre 25 y 50: {entre_25_50}")
        
        elif opcion == 16:
            n = int(input("¿Cuántos números desea sumar? "))
            suma = 0

            for i in range(1, n + 1):
                suma += i

            print(f"La suma de los primeros {n} números naturales es: {suma}")  

        elif opcion == 17:
            sumaTotalSalarios = 0

            for i in range(1, 201):
                print(f"--- Datos del trabajador {i} ---")
                
                horas = int(input("ingrese la cantidad de horas trabajadas: "))
                pagoPorHora = 1 
                
                if horas > 40: 
                    horasBase = 40
                    horasExtra = horas - 40
                    pagoExtra = 1.5 
                    pagoTiempoExtra = pagoExtra * horasExtra
                    pagoTotal = (horasBase * pagoPorHora) + pagoTiempoExtra
                    print(f"El empleado trabajó {horasExtra} horas extra")
                else:
                    pagoTotal = horas * pagoPorHora
                    print("El empleado no trabajó horas extra")

                print(f"El pago de este empleado es {pagoTotal}")
                
                sumaTotalSalarios += pagoTotal
                print("-" * 30)

            print(f"La suma total de los salarios de los 200 trabajadores es: {sumaTotalSalarios}")        

        elif opcion == 18:
            n = int(input("¿Cuántas notas desea ingresar?: "))
            aprobadas = 0
            desaprobadas = 0
            suma_aprobadas = 0
            suma_desaprobadas = 0

            for i in range(1, n + 1):
                nota = float(input(f"Ingrese la nota {i}: "))
                
                if nota >= 7: # Considerando 7 como nota mínima para aprobar
                    aprobadas += 1
                    suma_aprobadas += nota
                else:
                    desaprobadas += 1
                    suma_desaprobadas += nota

            promedio_general = (suma_aprobadas + suma_desaprobadas) / n

            print(f"a) Notas desaprobadas: {desaprobadas}")
            print(f"b) Notas aprobadas: {aprobadas}")
            print(f"c) Promedio general: {promedio_general:.2f}")

            if aprobadas > 0:
                print(f"d) Promedio de aprobadas: {suma_aprobadas / aprobadas:.2f}")
            if desaprobadas > 0:
                print(f"d) Promedio de desaprobadas: {suma_desaprobadas / desaprobadas:.2f}")

        elif opcion == 19:
            n = int(input("Ingrese un número entero (n): "))
            suma = 0
            numero_original = abs(n) # Usamos valor absoluto para manejar negativos

            while numero_original > 0:
                digito = numero_original % 10
                suma += digito
                numero_original //= 10

            print(f"La suma de los dígitos de {n} es: {suma}")
         
        # --- BLOQUE DE EJERCICIOS (21 al 29) ---
        elif opcion == 20:
            pares = 0
            impares = 0
            positivos = 0
            negativos = 0

            for i in range(1, 51):
                num = int(input(f"({i}/50) Ingrese un número natural: "))
                
                # Determinar si es par o impar
                if num % 2 == 0:
                    pares += 1
                else:
                    impares += 1
                    
                # Determinar si es positivo o negativo
                if num > 0:
                    positivos += 1
                elif num < 0:
                    negativos += 1

            print(f"Cantidad de números pares: {pares}")
            print(f"Cantidad de números impares: {impares}")
            print(f"Cantidad de números positivos: {positivos}")
            print(f"Cantidad de números negativos: {negativos}")

        elif opcion == 21:
            numero = int(input("Ingrese un número para calcular su factorial: "))
            factorial = 1

            if numero < 0:
                print("El factorial no está definido para números negativos.")
            elif numero == 0:
                print("El factorial de 0 es 1")
            else:
                # Ciclo para multiplicar desde 1 hasta el número dado
                for i in range(1, numero + 1):
                    factorial = factorial * i
                
                print(f"El factorial de {numero} es {factorial}")
 
        elif opcion == 22:
            suma = 0

            # El ciclo se repite exactamente 100 veces
            for i in range(1, 101):
                valor = float(input(f"({i}/100) Ingrese un número: "))
                suma = suma + valor

            # Cálculo de la media
            media = suma / 100

            print(f"La suma total es: {suma}")
            print(f"La media de los 100 números ingresados es: {media}")

        elif opcion == 23:
            suma = 0
            producto = 1

            for i in range(20, 401, 2):
                suma += i
                producto *= i

            print(f"La suma de los pares es: {suma}")
            print(f"El producto es: {producto}")

        elif opcion == 24:
            caracter = input("Ingrese un caracter: ")

            while caracter not in "aeiouAEIOU":
                caracter = input("Ingrese otro caracter: ")

            print("Se ingresó la vocal:", caracter)

        elif opcion == 25:
            import random

            mayor = 0
            menor = 1000000

            for i in range(2500):
                saldo = random.randint(0, 100000)  # saldo aleatorio
                print("Cuenta", i + 1, "saldo:", saldo)

                if saldo > mayor:
                    mayor = saldo
                if saldo < menor:
                    menor = saldo

            print("La cuenta con mayor cantidad tiene:", mayor)
            print("La cuenta con menor cantidad tiene:", menor)

        elif opcion == 26:
            while True:
                horas = int(input("Ingrese las horas trabajadas (Ingrese 0 para terminar): "))
                
                if horas == 0:
                    print("Saliendo del programa...")
                    break
                    
                if horas < 15:
                    print("TRABAJADOR DESPEDIDO: Las horas trabajadas son menores a 15.")
                else:
                    print("Seleccione el turno:")
                    print("1. Diurno")
                    print("2. Nocturno")
                    turno = int(input("Ingrese su opción: "))
                    
                    if turno == 1:
                        jornal = horas * 10
                        print(f"Turno: Diurno - El jornal mensual es de: ${jornal}")
                    elif turno == 2:
                        jornal = horas * 20
                        print(f"Turno: Nocturno - El jornal mensual es de: ${jornal}")
                    else:
                        print("Opción de turno no válida.")
                
                print("-" * 30)
        
        elif opcion == 27:
            # Inicializamos el contador de trabajadores que cumplen la condición
            contador_salario_alto = 0

            # Preguntamos cuántos trabajadores se van a procesar
            n_trabajadores = int(input("¿Cuántos trabajadores desea evaluar?: "))

            for i in range(1, n_trabajadores + 1):
                print(f"\n--- Trabajador {i} ---")
                
                # Se solicita la tarifa y las horas trabajadas 
                tarifa = float(input("Ingrese la tarifa de pago por hora: "))
                horas = float(input("Ingrese las horas trabajadas: "))
                
                # Cálculo del salario básico
                salario = tarifa * horas
                print(f"El salario calculado es: ${salario:.2f}")
                
                # Determinar cuántos recibirán un salario mayor o igual a 500 
                if salario >= 500:
                    contador_salario_alto += 1

            # Resultado final del conteo 
            print("\n" + "="*40)
            print(f"Total de trabajadores con salario >= 500: {contador_salario_alto}")
            print("="*40)

        elif opcion == 28:
            masculinos_mayores = 0
            femeninas_menores = 0
            total_mayores = 0
            total_menores = 0

            print("Registro automatizado de datos para 50 personas")

            # [cite_start]El ciclo procesa a las 50 personas automáticamente [cite: 206]
            for i in range(1, 51):
                # AUTOMATIZACIÓN: Genera una edad entre 0 y 90 años
                edad = random.randint(0, 90)
                # AUTOMATIZACIÓN: Elige aleatoriamente entre Masculino (M) o Femenino (F)
                sexo = random.choice(["M", "F"])
                
                # Mostramos los datos generados para ver el proceso
                print(f"Persona {i:02d}: Edad: {edad:02d} | Sexo: {sexo}")
                
                if edad >= 18:
                    total_mayores += 1
                    if sexo == "M":
                        masculinos_mayores += 1
                else:
                    total_menores += 1
                    if sexo == "F":
                        femeninas_menores += 1

            # [cite_start]Cálculos de porcentajes basados en el total de 50 personas [cite: 206]
            porcentaje_mayores = (total_mayores / 50) * 100
            porcentaje_menores = (total_menores / 50) * 100

            print("\n" + "="*30)
            print("   RESULTADOS FINALES")
            print("="*30)
            print(f"Masculinos mayores de edad: {masculinos_mayores}")
            print(f"Femeninas menores de edad: {femeninas_menores}")
            print(f"Cantidad total de personas mayores: {total_mayores}")
            print(f"Cantidad total de personas menores: {total_menores}")
            print(f"Porcentaje de mayores: {porcentaje_mayores}%")
            print(f"Porcentaje de menores: {porcentaje_menores}%")
            print("="*30)

        elif opcion == 29:
            pares = 0
            impares = 0
            lista_numeros = []

            print("Ingrese números (ingrese 0 para finalizar):")

            while True:
                numero = int(input("Número: "))
                
                if numero == 0:
                    break
                
                lista_numeros.append(numero)
                
                if numero % 2 == 0:
                    pares += 1
                else:
                    impares += 1

            # Ordenar la lista de menor a mayor
            lista_numeros.sort()

            print("\n--- RESULTADOS ---")
            print(f"Lista ordenada de números: {lista_numeros}")
            print(f"Cantidad de números pares: {pares}")
            print(f"Cantidad de números impares: {impares}")
# Ejecutar el programa
menu()