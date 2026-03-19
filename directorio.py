from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from componente import CatalogoItem


@dataclass
class Paquete(CatalogoItem):
    nombre: str
    clase: str
    _hijos: List[CatalogoItem] = field(default_factory=list)

    def agregar(self, item: CatalogoItem) -> None:
        self._hijos.append(item)

    def descripcion(self) -> str:
        return self.nombre

    def tipo(self) -> str:
        return self.clase

    def precio(self) -> float:
        return sum(h.precio() for h in self._hijos)

    def imprimir(self, indent: int = 0, prefix: str = "", is_last: bool = True) -> None:
        del indent
        rama = "└─" if is_last else "├─"
        total_txt = f"${self.precio():,.2f}"
        etiqueta = f"[{self.tipo()}] {self.descripcion()}"
        print(f"{prefix}{rama} {etiqueta:<50} {total_txt:>12}")

        nuevo_prefijo = f"{prefix}{'   ' if is_last else '│  '}"
        for i, h in enumerate(self._hijos):
            h.imprimir(prefix=nuevo_prefijo, is_last=(i == len(self._hijos) - 1))


@dataclass
class Computadora(Paquete):
    costo_armado: float = 0.0
    margen: float = 0.0

    def __init__(self, nombre: str, costo_armado: float, margen: float) -> None:
        super().__init__(nombre=nombre, clase="Computadora")
        self.costo_armado = float(costo_armado)
        self.margen = float(margen)

    def subtotal_componentes(self) -> float:
        return sum(h.precio() for h in self._hijos)

    def precio(self) -> float:
        subtotal = self.subtotal_componentes() + self.costo_armado
        return subtotal * (1.0 + self.margen)

    def imprimir(self, indent: int = 0, prefix: str = "", is_last: bool = True) -> None:
        del indent
        rama = "└─" if is_last else "├─"
        subtotal_componentes = self.subtotal_componentes()
        subtotal_con_armado = subtotal_componentes + self.costo_armado
        final = subtotal_con_armado * (1.0 + self.margen)

        precio_txt = f"${final:,.2f}"
        detalle = (
            f"[{self.tipo()}] {self.descripcion()} "
            f"(comp ${subtotal_componentes:,.2f}, armado ${self.costo_armado:,.2f}, margen {self.margen * 100:.0f}%)"
        )
        print(f"{prefix}{rama} {detalle:<50} {precio_txt:>12}")

        nuevo_prefijo = f"{prefix}{'   ' if is_last else '│  '}"
        for i, h in enumerate(self._hijos):
            h.imprimir(prefix=nuevo_prefijo, is_last=(i == len(self._hijos) - 1))
