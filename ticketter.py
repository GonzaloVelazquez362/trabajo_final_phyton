import random


def pregunta_si_no(pregunta: str) -> bool:
    while True:
        answer = input(pregunta + " [s/n]: ").strip().lower()
        if answer in {"s", "si", "sí"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Por favor ingrese 's' o 'n'.")


def mostrar_ticket(ticket_numero: int, ticket: dict) -> None:
    print("\n--- TICKET REGISTRADO ---")
    print(f"Número de ticket: {ticket_numero}")
    print(f"Nombre: {ticket['nombre']}")
    print(f"Sector: {ticket['sector']}")
    print(f"Asunto: {ticket['asunto']}")
    print(f"Problema: {ticket['problema']}")
    print("Recuerde este número de ticket para buscarlo después.")
    print("--------------------------\n")


def alta_ticket(tickets: dict) -> None:
    while True:
        print("\n--- ALTA DE TICKET ---")
        nombre = input("Nombre: ").strip()
        sector = input("Sector: ").strip()
        asunto = input("Asunto: ").strip()
        problema = input("Problema: ").strip()

        ticket_numero = random.randint(1000, 9999)
        while ticket_numero in tickets:
            ticket_numero = random.randint(1000, 9999)

        tickets[ticket_numero] = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "problema": problema,
        }

        mostrar_ticket(ticket_numero, tickets[ticket_numero])

        if not pregunta_si_no("¿Desea crear otro ticket?"):
            break


def leer_ticket(tickets: dict) -> None:
    while True:
        print("\n--- LECTURA DE TICKET ---")
        numero_str = input("Número de ticket: ").strip()
        if not numero_str.isdigit():
            print("Debe ingresar un número de ticket válido.")
        else:
            numero = int(numero_str)
            ticket = tickets.get(numero)
            if ticket is None:
                print(f"No se encontró ningún ticket con el número {numero}.")
            else:
                print("\n--- TICKET ENCONTRADO ---")
                print(f"Número de ticket: {numero}")
                print(f"Nombre: {ticket['nombre']}")
                print(f"Sector: {ticket['sector']}")
                print(f"Asunto: {ticket['asunto']}")
                print(f"Problema: {ticket['problema']}")
                print("¿Desea leer otro ticket?")

        if not pregunta_si_no("¿Desea leer otro ticket?"):
            break


def confirmar_salida() -> bool:
    print("\nHa seleccionado salir.")
    return pregunta_si_no("¿Confirma que desea finalizar el programa?")


def mostrar_menu() -> None:
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Alta ticket")
    print("2. Leer ticket")
    print("3. Salir")


def main() -> None:
    tickets = {}
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1, 2 o 3): ").strip()
        if opcion == "1":
            alta_ticket(tickets)
        elif opcion == "2":
            if not tickets:
                print("No hay tickets registrados. Primero debe dar de alta un ticket.")
            else:
                leer_ticket(tickets)
        elif opcion == "3":
            if confirmar_salida():
                print("Programa finalizado.")
                break
        else:
            print("Opción inválida. Por favor elija 1, 2 o 3.")


if __name__ == "__main__":
    main()
