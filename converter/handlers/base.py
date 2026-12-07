"""Handler = 'abstract tagged type'. Só o contrato aqui."""
from __future__ import annotations
from abc import ABC, abstractmethod
from pathlib import Path
from ..core.result import Result

class Handler(ABC):
    name: str = "?"

    @abstractmethod
    def source_exts(self) -> frozenset[str]: ...
    @abstractmethod
    def target_exts(self) -> frozenset[str]: ...
    @abstractmethod
    def convert(self, source: Path, target_ext: str, output_dir: Path) -> Result[Path]: ...

    def accepts(self, ext: str) -> bool:
        return ext.lower().lstrip(".") in self.source_exts()