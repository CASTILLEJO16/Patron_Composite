from __future__ import annotations

from typing import Protocol


class CatalogoItem(Protocol):
    def descripcion(self) -> str:
        ...

    def tipo(self) -> str:
        ...

    def precio(self) -> float:
        ...

    def imprimir(self, indent: int = 0, prefix: str = "", is_last: bool = True) -> None:
        ...
