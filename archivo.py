from __future__ import annotations

from dataclasses import dataclass

from componente import CatalogoItem


@dataclass(frozen=True)
class Producto(CatalogoItem):
    nombre: str
    detalle: str
    costo: float

    def descripcion(self) -> str:
        return f"{self.nombre} - {self.detalle}"

    def tipo(self) -> str:
        return "Componente"

    def precio(self) -> float:
        return float(self.costo)

    def imprimir(self, indent: int = 0, prefix: str = "", is_last: bool = True) -> None:
        del indent
        rama = "└─" if is_last else "├─"
        precio_txt = f"${self.precio():,.2f}"
        print(f"{prefix}{rama} {self.descripcion():<50} {precio_txt:>12}")
