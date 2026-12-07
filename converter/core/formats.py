from __future__ import annotations
from dataclasses import dataclass
from enum import Enum

class Category(Enum):
    IMAGE = "Imagem"
    AUDIO = "Áudio"
    VIDEO = "Vídeo"

@dataclass(frozen=True)
class Format:
    ext: str
    category: Category
    label: str

CATALOG: tuple[Format, ...] = (
    Format("jpg",  Category.IMAGE, "JPEG (.jpg)"),
    Format("jpeg", Category.IMAGE, "JPEG (.jpeg)"),
    Format("png",  Category.IMAGE, "PNG (.png)"),
    Format("webp", Category.IMAGE, "WebP (.webp)"),
    Format("bmp",  Category.IMAGE, "Bitmap (.bmp)"),
    Format("tiff", Category.IMAGE, "TIFF (.tiff)"),
    Format("heic", Category.IMAGE, "HEIC (.heic)"),
    Format("mp3",  Category.AUDIO, "MP3 (.mp3)"),
    Format("wav",  Category.AUDIO, "WAV (.wav)"),
    Format("flac", Category.AUDIO, "FLAC (.flac)"),
    Format("ogg",  Category.AUDIO, "OGG (.ogg)"),
    Format("m4a",  Category.AUDIO, "M4A (.m4a)"),
    Format("aac",  Category.AUDIO, "AAC (.aac)"),
    Format("mp4",  Category.VIDEO, "MP4 (.mp4)"),
    Format("mkv",  Category.VIDEO, "MKV (.mkv)"),
    Format("avi",  Category.VIDEO, "AVI (.avi)"),
    Format("mov",  Category.VIDEO, "MOV (.mov)"),
    Format("webm", Category.VIDEO, "WebM (.webm)"),
)