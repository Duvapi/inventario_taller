import csv, os

ARCHIVO = "inventario.csv"
CAMPOS = ["id", "nombre", "categoria", "cantidad", "ubicacion", "minimo", "costo_unit"]

def cargar():
    if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=CAMPOS).writeheader()
        return []
    with open(ARCHIVO, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def guardar(datos):
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(datos)

def nuevo_id(datos):
    return str(max([int(d["id"]) for d in datos], default=0) + 1)

def agregar(datos):
    print("\nAgregar item:")
    nombre = input("Nombre: ")
    categoria = input("Categoría [repuesto/herramienta]: ")
    cantidad = input("Cantidad: ")
    ubicacion = input("Ubicación: ")
    minimo = input("Cantidad mínima antes de reordenar: ")
    costo = input("Costo unitario: ")

    datos.append({
        "id": nuevo_id(datos),
        "nombre": nombre,
        "categoria": categoria,
        "cantidad": cantidad,
        "ubicacion": ubicacion,
        "minimo": minimo,
        "costo_unit": costo
    })
    guardar(datos)
    print("✓ Agregado.")

def listar(datos):
    print("\nInventario:")
    for d in datos:
        print(f"{d['id']}. {d['nombre']} ({d['categoria']}) - Cant: {d['cantidad']} en {d['ubicacion']}")

def buscar(datos):
    q = input("\nTexto a buscar: ").lower()
    r = [d for d in datos if q in d["nombre"].lower() or q in d["categoria"].lower()]
    for d in r:
        print(f"- {d['id']} {d['nombre']} ({d['categoria']}) cant={d['cantidad']}")

def menu():
    datos = cargar()
    while True:
        print("\n=== Inventario Taller ===")
        print("1. Listar\n2. Buscar\n3. Agregar\n0. Salir")
        op = input("Opción: ")
        if op == "1": listar(datos)
        elif op == "2": buscar(datos)
        elif op == "3": agregar(datos)
        elif op == "0": break
        else: print("Opción inválida")

if __name__ == "__main__":
    menu()
