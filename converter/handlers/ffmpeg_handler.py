from __future__ import annotations
import shutil, subprocess
from pathlib import Path
from ..core.result import Ok, Err, Result
from .base import Handler

def _ffmpeg_available() -> bool:
    return shutil.which("ffmpeg") is not None

class _FFmpegBase(Handler):
    def _run(self, source: Path, target_ext: str, output_dir: Path) -> Result[Path]:
        if not _ffmpeg_available():
            return Err("ffmpeg não encontrado no PATH — instale em https://ffmpeg.org")
        out = output_dir / f"{source.stem}.{target_ext}"
        proc = subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
             "-i", str(source), str(out)],
            capture_output=True, text=True,
        )
        if proc.returncode != 0:
            return Err(f"{source.name}: {proc.stderr.strip()[:300]}")
        return Ok(out)

class AudioHandler(_FFmpegBase):
    name = "Áudio"
    _S = frozenset({"mp3","wav","flac","ogg","m4a","aac","wma","opus"})
    _T = frozenset({"mp3","wav","flac","ogg","m4a","aac"})
    def source_exts(self): return self._S
    def target_exts(self): return self._T
    def convert(self, s, t, d): return self._run(s, t, d)

class VideoHandler(_FFmpegBase):
    name = "Vídeo"
    _S = frozenset({"mp4","mkv","avi","mov","webm","flv","wmv","m4v"})
    _T = frozenset({"mp4","mkv","avi","mov","webm"})
    def source_exts(self): return self._S
    def target_exts(self): return self._T
    def convert(self, s, t, d): return self._run(s, t, d)