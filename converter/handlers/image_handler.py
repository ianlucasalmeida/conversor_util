from __future__ import annotations
from pathlib import Path
from PIL import Image
from ..core.result import Ok, Err, Result
from .base import Handler

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
    _HEIF_OK = True
except Exception:
    _HEIF_OK = False

_PIL_FORMAT = {
    "jpg": "JPEG", "jpeg": "JPEG", "png": "PNG",
    "webp": "WEBP", "bmp": "BMP", "tiff": "TIFF",
}

class ImageHandler(Handler):
    name = "Imagem"
    _S = frozenset({"jpg","jpeg","png","heic","heif","bmp","gif","tif","tiff","webp"})
    _T = frozenset({"jpg","jpeg","png","webp","bmp","tiff"})

    def source_exts(self): return self._S
    def target_exts(self): return self._T

    def convert(self, source: Path, target_ext: str, output_dir: Path) -> Result[Path]:
        if target_ext == "heic" and not _HEIF_OK:
            return Err(f"{source.name}: suporte a HEIC ausente (pip install pillow-heif)")
        try:
            img = Image.open(source)
            if target_ext in ("jpg", "jpeg") and img.mode not in ("RGB", "L"):
                img = img.convert("RGB")
            out = output_dir / f"{source.stem}.{target_ext}"
            img.save(out, format=_PIL_FORMAT.get(target_ext, target_ext.upper()))
            return Ok(out)
        except Exception as e:
            return Err(f"{source.name}: {e}")