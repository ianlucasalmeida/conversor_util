from __future__ import annotations
from pathlib import Path
from .result import Ok, Err, Result
from ..handlers.base import Handler
from ..handlers.image_handler import ImageHandler
from ..handlers.ffmpeg_handler import AudioHandler, VideoHandler

class Engine:
    """Só depende da abstração Handler — princípio de substituição respeitado."""

    def __init__(self) -> None:
        self._handlers: list[Handler] = [ImageHandler(), AudioHandler(), VideoHandler()]

    def handler_for(self, source: Path) -> Handler | None:
        ext = source.suffix.lower().lstrip(".")
        for h in self._handlers:
            if h.accepts(ext):
                return h
        return None

    def targets_for(self, sources: list[Path]) -> list[str]:
        """União de formatos válidos para o conjunto de arquivos."""
        tgts: set[str] = set()
        for s in sources:
            h = self.handler_for(s)
            if h:
                tgts |= h.target_exts()
        return sorted(tgts)

    def convert(self, source: Path, target_ext: str, output_dir: Path) -> Result[Path]:
        target_ext = target_ext.lower().lstrip(".")
        h = self.handler_for(source)
        if h is None:
            return Err(f"{source.name}: formato não suportado")
        if target_ext not in h.target_exts():
            return Err(f"{source.name}: conversão para .{target_ext} não suportada para {h.name}")
        return h.convert(source, target_ext, output_dir)