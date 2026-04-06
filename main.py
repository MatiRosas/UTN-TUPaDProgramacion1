# TP INTEGRADOR REPETITIVAS - CONDICIONALES - Y SECUENCIALES
# EJERCICIO 1

#  BLOQUE 1: DATOS INICIALES 
nombre = input("Ingresá tu nombre: ")
while not nombre.isalpha():
    print("Error, tu nombre debe tener letras y no debe estar vacío.")
    nombre = input("Ingresalo nuevamente: ")

cant_str = input("¿Cuántos productos tienes?: ")
while not cant_str.isdigit() or cant_str == "0":
    print("Error: Ingrese un número mayor a 0")
    cant_str = input("Ingresalo nuevamente: ")

cantidad_productos = int(cant_str)

#  BLOQUE 2: VARIABLES ACUMULADORAS 
total_sin_desc = 0
total_con_desc = 0

#  BLOQUE 3: EL BUCLE DE COMPRA 
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_productos}")

for i in range(cantidad_productos):
    print(f"\nProducto {i+1}:") # Sigo el orden
    
    # Validar Precio
    p_str = input("Precio: ")
    while not p_str.isdigit() or p_str == "0":
        print("Error: El precio debe ser un número mayor a 0.")
        p_str = input("Precio: ")
    precio = int(p_str)
    
    # Validar Descuento
    desc_resp = input("Descuento (S/N): ").lower()
    while desc_resp != "s" and desc_resp != "n":
        print("Error: Ingrese S o N.")
        desc_resp = input("Descuento (S/N): ").lower()
    
    # Cálculos por producto
    total_sin_desc += precio # Sumo al total bruto
    
    if desc_resp == "s":
        precio_final = precio * 0.90 # Aplico el 10%
    else:
        precio_final = precio
        
    total_con_desc += precio_final # Sumo al total con descuentos

#  BLOQUE 4: RESULTADOS FINALES 
ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad_productos

print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

# EJERCICIO 2

# Defino las credenciales fijas
usuario_profe = "alumno"
clave_profe = "python123"

# Variables de control
intentos = 1
acceso = False

# PARTE 1: LOGIN CON 3 INTENTOS 
while intentos <= 3 and acceso == False:
    print(f"\nIntento {intentos}/3")
    user_ingresado = input("Usuario: ")
    pass_ingresado = input("Clave: ")

    if user_ingresado == usuario_profe and pass_ingresado == clave_profe:
        print("Acceso concedido.")
        acceso = True # Cambio la bandera para salir del bucle y entrar al menú
    else:
        print("Error: credenciales inválidas.")
        intentos += 1 # Sumo un intento fallido

# Acceso bloqueado post 3 intentos
if acceso == False:
    print("\nCuenta bloqueada. Contacte a soporte.")
else:
# PARTE 2: EL MENÚ 
    opcion = ""
    while opcion != "4":
        print("\n MENÚ DE CAMPUS")
        print("1) Ver estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mensaje motivacional")
        print("4) Salir")
        
        opcion = input("Opción: ")

        # VALIDACIÓN DEL MENÚ
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
        else:
            # ACCIONES DEL MENÚ
            if opcion == "1":
                print("Estado: Inscripto")
            
            elif opcion == "2":
                # Lógica de cambio de clave
                nueva_cl = input("Nueva clave (mínimo 6 caracteres): ")
                if len(nueva_cl) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirma = input("Confirme su nueva clave: ")
                    if nueva_cl == confirma:
                        clave_profe = nueva_cl # Actualizo la clave
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: Las claves no coinciden.")
            
            elif opcion == "3":
                print("Frase del día: '¡Qué lindo es programar en la UTN!'.")
            
            elif opcion == "4":
                print("Cerrando sesión... ¡Adiós!")

# EJERCICIO 3

#  INICIALIZACIÓN DE VARIABLES  
# Lunes tiene 4 cupos
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

# Martes tiene 3 cupos
martes1 = ""
martes2 = ""
martes3 = ""

# VALIDACIÓN DEL OPERADOR 
operador = input("Nombre del operador: ")
while not operador.isalpha():
    print("Error: El nombre solo debe contener letras.")
    operador = input("Nombre del operador: ")

# MENÚ PRINCIPAL 
opcion = ""
while opcion != "5":
    print(f"\n--- SISTEMA DE TURNOS | Operador: {operador} ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: Ingrese un número.")
        continue

    # OPCIÓN 1: RESERVAR 
    if opcion == "1":
        dia = input("Elegir día (1 = Lunes, 2 = Martes): ")
        if dia == "1":
            nombre_p = input("Nombre del paciente: ")
            if not nombre_p.isalpha():
                print("Error: Nombre inválido.")
            # Verifico si ya está repetido
            elif nombre_p == lunes1 or nombre_p == lunes2 or nombre_p == lunes3 or nombre_p == lunes4:
                print("Error: El paciente ya tiene un turno este día.")
            # Busco el primer lugar libre
            elif lunes1 == "": lunes1 = nombre_p; print("Turno 1 reservado.")
            elif lunes2 == "": lunes2 = nombre_p; print("Turno 2 reservado.")
            elif lunes3 == "": lunes3 = nombre_p; print("Turno 3 reservado.")
            elif lunes4 == "": lunes4 = nombre_p; print("Turno 4 reservado.")
            else: print("Día Lunes completo.")
        
        elif dia == "2":
            nombre_p = input("Nombre del paciente: ")
            if not nombre_p.isalpha():
                print("Error: Nombre inválido.")
            elif nombre_p == martes1 or nombre_p == martes2 or nombre_p == martes3:
                print("Error: El paciente ya tiene un turno este día.")
            elif martes1 == "": martes1 = nombre_p; print("Turno 1 reservado.")
            elif martes2 == "": martes2 = nombre_p; print("Turno 2 reservado.")
            elif martes3 == "": martes3 = nombre_p; print("Turno 3 reservado.")
            else: print("Día Martes completo.")

    # OPCIÓN 2: CANCELAR 
    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        nombre_c = input("Nombre del paciente a cancelar: ")
        if dia == "1":
            if nombre_c == lunes1: lunes1 = ""; print("Turno cancelado.")
            elif nombre_c == lunes2: lunes2 = ""; print("Turno cancelado.")
            elif nombre_c == lunes3: lunes3 = ""; print("Turno cancelado.")
            elif nombre_c == lunes4: lunes4 = ""; print("Turno cancelado.")
            else: print("Paciente no encontrado.")
        elif dia == "2":
            if nombre_c == martes1: martes1 = ""; print("Turno cancelado.")
            elif nombre_c == martes2: martes2 = ""; print("Turno cancelado.")
            elif nombre_c == martes3: martes3 = ""; print("Turno cancelado.")
            else: print("Paciente no encontrado.")

    # OPCIÓN 3: VER AGENDA 
    elif opcion == "3":
        dia = input("Ver agenda de (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"1. {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"2. {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"3. {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"4. {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"1. {martes1 if martes1 != '' else '(libre)'}")
            print(f"2. {martes2 if martes2 != '' else '(libre)'}")
            print(f"3. {martes3 if martes3 != '' else '(libre)'}")

    # OPCIÓN 4: RESUMEN GENERAL 
    elif opcion == "4":
        # Cuento ocupados de Lunes
        ocu_l = 0
        if lunes1 != "": ocu_l += 1
        if lunes2 != "": ocu_l += 1
        if lunes3 != "": ocu_l += 1
        if lunes4 != "": ocu_l += 1
        
        # Cuento ocupados de Martes
        ocu_m = 0
        if martes1 != "": ocu_m += 1
        if martes2 != "": ocu_m += 1
        if martes3 != "": ocu_m += 1
        
        print(f"Lunes: {ocu_l} ocupados, {4 - ocu_l} libres.")
        print(f"Martes: {ocu_m} ocupados, {3 - ocu_m} libres.")
        
        if ocu_l > ocu_m: print("Día con más turnos: Lunes")
        elif ocu_m > ocu_l: print("Día con más turnos: Martes")
        else: print("Empate en cantidad de turnos.")

print("Sistema cerrado correctamente.")

# EJERCICIO 4

# CONFIGURACIÓN INICIAL 
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidos = 0  # Contador para la regla anti-spam

# VALIDACIÓN DEL AGENTE 
agente = input("Nombre del Agente: ")
while not agente.isalpha() or agente == "":
    print("Error: Nombre inválido (solo letras).")
    agente = input("Nombre del Agente: ")

# BUCLE PRINCIPAL DEL JUEGO 
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
# REGLA DE BLOQUEO POR ALARMA
    if alarma and tiempo <= 3:
        print("\n¡SISTEMA BLOQUEADO! La alarma notificó a la policía.")
        break

    print(f"\n>>> ESTADO DE LA MISIÓN: {agente}")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    print(f"Alarma: {'ACTIVA' if alarma else 'Apagada'} | Código: [{codigo_parcial}]")
    
    print("1. Forzar cerradura (-20 E, -2 T)")
    print("2. Hackear panel (-10 E, -3 T)")
    print("3. Descansar (+15 E, -1 T)")
    
    opcion = input("Elegí tu acción: ")
    
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        print("Error: Elegí 1, 2 o 3.")
        opcion = input("Elegí tu acción: ")

# LÓGICA DE LAS OPCIONES 
    
    if opcion == "1":
        # Aplico costos
        energia -= 20
        tiempo -= 2
        forzar_seguidos += 1 # Aumenta la racha de forzado
        
# REGLA ANTI-SPAM
        if forzar_seguidos >= 3:
            print("¡MALAS NOTICIAS! La cerradura se trabó por insistir demasiado.")
            alarma = True
        else:
            # Riesgo por baja energía
            if energia < 40:
                print("¡CUIDADO! Tenés poca energía, podrías activar la alarma.")
                n_str = input("Elegí un número del 1 al 3: ")
                while not n_str.isdigit() or n_str not in ["1", "2", "3"]:
                    n_str = input("Error. Elegí 1, 2 o 3: ")
                if n_str == "3":
                    alarma = True
                    print("¡ALERTA! Activaste un sensor de movimiento.")
            
# Abro Cerradura
            if not alarma:
                cerraduras_abiertas += 1
                print("¡Cerradura abierta con éxito!")

    elif opcion == "2":
        forzar_seguidos = 0 # Corta la racha de la opción 1
        energia -= 10
        tiempo -= 3
        
        print("Hackeando...")
        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso: Step {i+1}/4 - Código actual: {codigo_parcial}")
        
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("¡El código completado abrió una cerradura!")
            codigo_parcial = "" 

    elif opcion == "3":
        forzar_seguidos = 0 # Corta la racha
        tiempo -= 1
        
        recuperacion = 15
        if alarma:
            recuperacion -= 10 # Penalización por alarma
            print("El ruido de la alarma no te deja descansar bien...")
            
        energia += recuperacion
        if energia > 100: energia = 100 # Límite máximo
        print(f"Descansaste. Energía actual: {energia}")

# CONDICIONES DE FIN DE PARTIDA 
print("\n" + "="*30)
if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! El agente {agente} ha abierto la bóveda.")
elif energia <= 0:
    print("DERROTA: Te desmayaste por falta de energía.")
elif tiempo <= 0:
    print("DERROTA: Se acabó el tiempo y llegó la patrulla.")
else:
    print("MISIÓN FALLIDA.")

# PASO 1 Y 2: CONFIGURACIÓN E INICIALIZACIÓN 
print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha() or nombre == "":
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# Estadísticas iniciales
vida_gladiador = 100    
vida_enemigo = 100      
pociones = 3            
ataque_pesado_base = 15 
daño_enemigo = 12       
juego_activo = True     

print("\n=== INICIO DEL COMBATE ===")

# PASO 3: EL CICLO DE COMBATE 
while vida_gladiador > 0 and vida_enemigo > 0:
    print("-" * 30)
    print(f"{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    
# MENÚ DE ACCIONES
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    opcion = input("Opción: ")
    
# Validación estricta del menú
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        print("Error: Ingrese un número válido (1, 2 o 3).")
        opcion = input("Opción: ")
    
# LÓGICA DE LAS ACCIONES DEL JUGADOR
    if opcion == "1":
        # Acción A: Ataque Pesado con posibilidad de Crítico
        danio_final = float(ataque_pesado_base)
        
        if vida_enemigo < 20:
            danio_final = ataque_pesado_base * 1.5 # Uso de Float
            print("¡GOLPE CRÍTICO!")
        
        vida_enemigo -= int(danio_final)
        print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

    elif opcion == "2":
        # Acción B: Ráfaga Veloz 
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print(f" > Golpe conectado por 5 de daño")

    elif opcion == "3":
        # Acción C: Curar
        if pociones > 0:
            vida_gladiador += 30
            if vida_gladiador > 100: vida_gladiador = 100 # No exceder el máximo
            pociones -= 1
            print(f"¡Te has curado! Vida actual: {vida_gladiador}")
        else:
            print("¡No quedan pociones! Pierdes el turno intentando buscar una.")

# TURNO DEL ENEMIGO 
    if vida_enemigo > 0:
        vida_gladiador -= daño_enemigo
        print(f">> ¡El enemigo te atacó por {daño_enemigo} puntos de daño!")
    else:
        print(">> El enemigo está demasiado herido para contraatacar.")

# PASO 4: FIN DEL JUEGO 
print("\n" + "===" * 10)
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
print("===" * 10)