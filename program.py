from __future__ import annotations

from archivo import Producto
from directorio import Computadora, Paquete


def construir_catalogo() -> Paquete:
    catalogo = Paquete("CATÁLOGO DE COMPUTADORAS", "Menú")

    lujo = Paquete("Computadoras de Lujo (Gama Alta)", "Categoría")
    media = Paquete("Computadoras Regulares (Gama Media)", "Categoría")
    economica = Paquete("Computadoras Económicas", "Categoría")

    # Gama alta 
    pc_gamer_extrema = Computadora("Gamer Extrema", costo_armado=120.00, margen=0.25)
    pc_gamer_extrema.agregar(Producto("CPU", "Intel Core i9 (tope de gama)", 650.00))
    pc_gamer_extrema.agregar(Producto("GPU", "NVIDIA RTX 4090", 1899.00))
    pc_gamer_extrema.agregar(Producto("RAM", "64GB DDR5", 220.00))
    pc_gamer_extrema.agregar(Producto("SSD", "2TB NVMe Gen4", 180.00))
    pc_gamer_extrema.agregar(Producto("Motherboard", "Z790 premium", 320.00))
    pc_gamer_extrema.agregar(Producto("PSU", "1000W 80+ Gold", 180.00))
    pc_gamer_extrema.agregar(Producto("Enfriamiento", "AIO 360mm", 170.00))
    pc_gamer_extrema.agregar(Producto("Gabinete", "Full Tower con flujo de aire", 160.00))
    pc_gamer_extrema.agregar(Producto("HDD", "Seagate BarraCuda 4TB 5400rpm", 85.00))
    pc_gamer_extrema.agregar(Producto("Ventiladores", "Corsair iCUE SP120 (x3)", 75.00))
    pc_gamer_extrema.agregar(Producto("Monitor", "ASUS ROG Swift 27\" 1440p 240Hz", 649.00))
    pc_gamer_extrema.agregar(Producto("Teclado", "Corsair K95 RGB Platinum", 179.00))
    pc_gamer_extrema.agregar(Producto("Mouse", "Logitech G Pro X Superlight", 149.00))
    pc_gamer_extrema.agregar(Producto("Audífonos", "SteelSeries Arctis Nova 7", 179.00))

    pc_creador_pro = Computadora("Creador Pro", costo_armado=110.00, margen=0.22)
    pc_creador_pro.agregar(Producto("CPU", "AMD Ryzen 9", 520.00))
    pc_creador_pro.agregar(Producto("GPU", "NVIDIA RTX 4080", 1199.00))
    pc_creador_pro.agregar(Producto("RAM", "64GB DDR5", 220.00))
    pc_creador_pro.agregar(Producto("SSD", "1TB NVMe + 2TB SSD", 220.00))
    pc_creador_pro.agregar(Producto("Motherboard", "X670", 280.00))
    pc_creador_pro.agregar(Producto("PSU", "850W 80+ Gold", 150.00))
    pc_creador_pro.agregar(Producto("Gabinete", "Mid Tower silencioso", 140.00))
    pc_creador_pro.agregar(Producto("HDD", "Western Digital Blue 4TB", 89.00))
    pc_creador_pro.agregar(Producto("Monitor", "Dell UltraSharp 27\" 4K (U2720Q)", 529.00))
    pc_creador_pro.agregar(Producto("Teclado", "Keychron K2 (mecánico)", 89.00))
    pc_creador_pro.agregar(Producto("Mouse", "Logitech MX Master 3S", 99.00))
    pc_creador_pro.agregar(Producto("Micrófono", "Blue Yeti", 99.00))

    pc_empresa_premium = Computadora("Empresarial Premium", costo_armado=90.00, margen=0.18)
    pc_empresa_premium.agregar(Producto("CPU", "Intel Core i7", 340.00))
    pc_empresa_premium.agregar(Producto("GPU", "NVIDIA RTX 4060", 299.00))
    pc_empresa_premium.agregar(Producto("RAM", "32GB DDR5", 120.00))
    pc_empresa_premium.agregar(Producto("SSD", "1TB NVMe", 95.00))
    pc_empresa_premium.agregar(Producto("WiFi", "Wi‑Fi 6E", 35.00))
    pc_empresa_premium.agregar(Producto("PSU", "650W 80+ Bronze", 75.00))
    pc_empresa_premium.agregar(Producto("Gabinete", "Compacto", 70.00))
    pc_empresa_premium.agregar(Producto("Monitor", "LG 24\" IPS 1080p", 129.00))
    pc_empresa_premium.agregar(Producto("Teclado", "Logitech K120", 14.00))
    pc_empresa_premium.agregar(Producto("Mouse", "Logitech M185", 12.00))

    lujo.agregar(pc_gamer_extrema)
    lujo.agregar(pc_creador_pro)
    lujo.agregar(pc_empresa_premium)

    # Gama media 
    pc_gamer_media = Computadora("Gamer Balanceada", costo_armado=75.00, margen=0.18)
    pc_gamer_media.agregar(Producto("CPU", "AMD Ryzen 5", 170.00))
    pc_gamer_media.agregar(Producto("GPU", "NVIDIA RTX 4060", 299.00))
    pc_gamer_media.agregar(Producto("RAM", "32GB DDR4", 75.00))
    pc_gamer_media.agregar(Producto("SSD", "1TB NVMe", 95.00))
    pc_gamer_media.agregar(Producto("PSU", "650W 80+ Bronze", 75.00))
    pc_gamer_media.agregar(Producto("Gabinete", "Mid Tower", 65.00))
    pc_gamer_media.agregar(Producto("Monitor", "AOC 24G2 24\" 1080p 144Hz", 169.00))
    pc_gamer_media.agregar(Producto("Teclado", "Redragon K552 Kumara", 39.00))
    pc_gamer_media.agregar(Producto("Mouse", "Logitech G203 Lightsync", 24.00))
    pc_gamer_media.agregar(Producto("Audífonos", "HyperX Cloud Stinger", 39.00))

    pc_estudio = Computadora("Estudio/Oficina", costo_armado=55.00, margen=0.15)
    pc_estudio.agregar(Producto("CPU", "Intel Core i5", 190.00))
    pc_estudio.agregar(Producto("GPU", "Gráficos integrados", 0.00))
    pc_estudio.agregar(Producto("RAM", "16GB DDR4", 40.00))
    pc_estudio.agregar(Producto("SSD", "512GB NVMe", 45.00))
    pc_estudio.agregar(Producto("PSU", "500W", 45.00))
    pc_estudio.agregar(Producto("Gabinete", "Micro ATX", 55.00))
    pc_estudio.agregar(Producto("Monitor", "Samsung 24\" IPS 1080p", 119.00))
    pc_estudio.agregar(Producto("Teclado", "Logitech MK270 (combo)", 24.00))
    pc_estudio.agregar(Producto("Mouse", "Incluido en combo", 0.00))

    pc_streaming = Computadora("Streaming Ligero", costo_armado=70.00, margen=0.16)
    pc_streaming.agregar(Producto("CPU", "AMD Ryzen 7", 260.00))
    pc_streaming.agregar(Producto("GPU", "NVIDIA RTX 3060", 240.00))
    pc_streaming.agregar(Producto("RAM", "32GB DDR4", 75.00))
    pc_streaming.agregar(Producto("SSD", "1TB NVMe", 95.00))
    pc_streaming.agregar(Producto("Capturadora", "1080p", 90.00))
    pc_streaming.agregar(Producto("Micrófono", "HyperX SoloCast", 49.00))
    pc_streaming.agregar(Producto("Stream Deck", "Elgato Stream Deck Mini", 79.00))
    pc_streaming.agregar(Producto("Monitor", "MSI 27\" 1080p 165Hz", 189.00))

    media.agregar(pc_gamer_media)
    media.agregar(pc_estudio)
    media.agregar(pc_streaming)

    # Económica 
    pc_basica = Computadora("Básica", costo_armado=35.00, margen=0.12)
    pc_basica.agregar(Producto("CPU", "Intel Core i3", 115.00))
    pc_basica.agregar(Producto("GPU", "Gráficos integrados", 0.00))
    pc_basica.agregar(Producto("RAM", "8GB DDR4", 22.00))
    pc_basica.agregar(Producto("SSD", "256GB", 25.00))
    pc_basica.agregar(Producto("PSU", "450W", 35.00))
    pc_basica.agregar(Producto("Gabinete", "Mini", 40.00))
    pc_basica.agregar(Producto("Monitor", "HP 21.5\" 1080p", 79.00))
    pc_basica.agregar(Producto("Teclado", "Genius SlimStar", 10.00))
    pc_basica.agregar(Producto("Mouse", "Genius DX-110", 7.00))

    pc_familiar = Computadora("Familiar", costo_armado=40.00, margen=0.12)
    pc_familiar.agregar(Producto("CPU", "AMD Ryzen 3", 105.00))
    pc_familiar.agregar(Producto("GPU", "Gráficos integrados", 0.00))
    pc_familiar.agregar(Producto("RAM", "16GB DDR4", 40.00))
    pc_familiar.agregar(Producto("SSD", "512GB", 45.00))
    pc_familiar.agregar(Producto("WiFi", "Wi‑Fi 5", 18.00))
    pc_familiar.agregar(Producto("Monitor", "Acer 23.8\" 1080p", 89.00))
    pc_familiar.agregar(Producto("Teclado", "Logitech K400 Plus", 24.00))
    pc_familiar.agregar(Producto("Mouse", "Logitech M190", 14.00))
    pc_familiar.agregar(Producto("Bocinas", "Creative Pebble 2.0", 19.00))

    pc_escuela = Computadora("Escolar", costo_armado=30.00, margen=0.10)
    pc_escuela.agregar(Producto("CPU", "Intel Pentium", 75.00))
    pc_escuela.agregar(Producto("GPU", "Gráficos integrados", 0.00))
    pc_escuela.agregar(Producto("RAM", "8GB DDR4", 22.00))
    pc_escuela.agregar(Producto("SSD", "256GB", 25.00))
    pc_escuela.agregar(Producto("Monitor", '22" 1080p', 80.00))
    pc_escuela.agregar(Producto("Teclado", "Microsoft Wired Keyboard 600", 12.00))
    pc_escuela.agregar(Producto("Mouse", "Microsoft Basic Optical Mouse", 9.00))
    pc_escuela.agregar(Producto("Audífonos", "Sony MDR-ZX110", 14.00))

    economica.agregar(pc_basica)
    economica.agregar(pc_familiar)
    economica.agregar(pc_escuela)

    catalogo.agregar(lujo)
    catalogo.agregar(media)
    catalogo.agregar(economica)

    return catalogo


def _leer_opcion(prompt: str, minimo: int, maximo: int) -> int:
    while True:
        valor = input(prompt).strip()
        try:
            n = int(valor)
        except ValueError:
            print("Opción inválida. Escribe un número.")
            continue
        if n < minimo or n > maximo:
            print(f"Opción fuera de rango. Elige entre {minimo} y {maximo}.")
            continue
        return n


def _seleccionar_categoria(catalogo: Paquete) -> Paquete:
    categorias = [h for h in catalogo._hijos if isinstance(h, Paquete)]

    print("\nCATEGORÍAS")
    for i, c in enumerate(categorias, start=1):
        print(f"{i}) {c.descripcion()}  (desde ${c.precio():,.2f})")
    print("0) Regresar")

    op = _leer_opcion("Selecciona una categoría: ", 0, len(categorias))
    if op == 0:
        raise KeyboardInterrupt
    return categorias[op - 1]


def _seleccionar_computadora(categoria: Paquete) -> Computadora:
    computadoras = [h for h in categoria._hijos if isinstance(h, Computadora)]

    print(f"\nCOMPUTADORAS EN: {categoria.descripcion()}")
    for i, pc in enumerate(computadoras, start=1):
        print(f"{i}) {pc.descripcion()}  (${pc.precio():,.2f})")
    print("0) Regresar")

    op = _leer_opcion("Selecciona una computadora: ", 0, len(computadoras))
    if op == 0:
        raise KeyboardInterrupt
    return computadoras[op - 1]


def _configurar_computadora(categoria: Paquete) -> Computadora:
    computadoras = [h for h in categoria._hijos if isinstance(h, Computadora)]
    if not computadoras:
        raise KeyboardInterrupt

    catalogo_componentes: dict[str, list[Producto]] = {}
    presencia: dict[str, int] = {}

    for pc in computadoras:
        vistos_en_pc: set[str] = set()
        for h in pc._hijos:
            if not isinstance(h, Producto):
                continue
            catalogo_componentes.setdefault(h.nombre, [])
            if all(p.descripcion() != h.descripcion() or p.precio() != h.precio() for p in catalogo_componentes[h.nombre]):
                catalogo_componentes[h.nombre].append(h)
            if h.nombre not in vistos_en_pc:
                presencia[h.nombre] = presencia.get(h.nombre, 0) + 1
                vistos_en_pc.add(h.nombre)

    costo_armado = sum(pc.costo_armado for pc in computadoras) / len(computadoras)
    margen = sum(pc.margen for pc in computadoras) / len(computadoras)
    pc_personalizada = Computadora(
        f"Personalizada ({categoria.descripcion()})",
        costo_armado=costo_armado,
        margen=margen,
    )

    print(f"\nCONFIGURAR PC EN: {categoria.descripcion()}")
    nombres_componentes = sorted(catalogo_componentes.keys(), key=lambda s: s.lower())
    for nombre in nombres_componentes:
        opciones = sorted(catalogo_componentes[nombre], key=lambda p: p.precio())
        es_opcional = presencia.get(nombre, 0) < len(computadoras)

        print(f"\n{nombre}")
        if es_opcional:
            print("0) No incluir")
        for i, p in enumerate(opciones, start=1):
            print(f"{i}) {p.detalle}  (${p.precio():,.2f})")

        minimo = 0 if es_opcional else 1
        op = _leer_opcion("Elige una opción: ", minimo, len(opciones))
        if op == 0:
            continue
        pc_personalizada.agregar(opciones[op - 1])

    return pc_personalizada


def modo_interactivo(catalogo: Paquete) -> None:
    while True:
        print("\n=== MENÚ DE COMPRA ===")
        print("1) Ver catálogo completo")
        print("2) Elegir una computadora")
        print("3) Configurar una computadora")
        print("0) Salir")
        op = _leer_opcion("Opción: ", 0, 3)

        if op == 0:
            return

        if op == 1:
            print("\nCATÁLOGO")
            catalogo.imprimir(prefix="", is_last=True)
            continue

        if op in (2, 3):
            try:
                categoria = _seleccionar_categoria(catalogo)
                if op == 2:
                    pc = _seleccionar_computadora(categoria)
                else:
                    pc = _configurar_computadora(categoria)
            except KeyboardInterrupt:
                continue

            print("\nDETALLE DE LA COMPUTADORA")
            pc.imprimir(prefix="", is_last=True)

            print("\n1) Confirmar compra")
            print("0) Cancelar")
            confirmar = _leer_opcion("Opción: ", 0, 1)
            if confirmar == 1:
                print(f"\nCompra registrada: {pc.descripcion()} | Total a pagar: ${pc.precio():,.2f}")


def main() -> None:
    catalogo = construir_catalogo()
    modo_interactivo(catalogo)


if __name__ == "__main__":
    main()
