# 🔄 Conversor Universal de Arquivos

Aplicação desktop para conversão de **imagens**, **áudio** e **vídeo** — incluindo o tão procurado **HEIC → JPEG** — com interface gráfica simples e arquitetura modular inspirada em Ada.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![Status](https://img.shields.io/badge/status-estável-brightgreen)

---

## ✨ Funcionalidades

- 🖼️ **Imagens:** JPG, JPEG, PNG, WebP, BMP, TIFF, **HEIC/HEIF** (entrada)
- 🎵 **Áudio:** MP3, WAV, FLAC, OGG, M4A, AAC, WMA, OPUS
- 🎬 **Vídeo:** MP4, MKV, AVI, MOV, WebM, FLV, WMV, M4V
- 📦 Conversão em lote (vários arquivos de uma vez, misturando categorias)
- 🎯 Filtro automático de formatos de destino válidos por arquivo
- 📊 Barra de progresso e log em tempo real
- 🧵 Processamento em thread separada (UI não trava)
- 🔁 Falha em um arquivo não interrompe os demais

---

## 🧱 Arquitetura

O projeto segue uma abordagem **modular e hierárquica**, inspirada nos *packages*, *child packages* e *abstract tagged types* de **Ada**:

| Ada | Equivalente em Python |
|---|---|
| `package` / `child package` | Diretório com `__init__.py` |
| `abstract tagged type` | Classe abstrata `Handler` (ABC) |
| Registro discriminado | `Ok` / `Err` (variantes tipadas de `Result`) |
| Spec separada do body | `engine.py` só conhece `Handler`, nunca implementações |
| Extensão por nova tag | Novo `Handler` + uma linha em `Engine.__init__` |

```
conversor/
├── main.py
├── requirements.txt
└── converter/
    ├── core/
    │   ├── result.py        # tipo Result (Ok | Err)
    │   ├── formats.py       # catálogo tipado de formatos
    │   └── engine.py        # orquestração / despacho
    ├── handlers/
    │   ├── base.py          # Handler abstrato
    │   ├── image_handler.py # Pillow + pillow-heif
    │   └── ffmpeg_handler.py# áudio e vídeo via ffmpeg
    └── ui/
        └── app.py           # Tkinter
```

Adicionar um novo conversor (ex.: PDF → imagem) é só criar `handlers/pdf_handler.py` implementando `Handler` e registrá-lo em `Engine.__init__`. **Nenhuma alteração na UI.**

---

## 🚀 Instalação

### Pré-requisitos

- **Python 3.10+**
- **ffmpeg** no `PATH` (necessário apenas para áudio e vídeo)

### 1. Clonar e entrar no projeto

```bash
git clone https://github.com/ianlucasalmeida/conversor_util.git
cd conversor_util
```

### 2. Criar e ativar o ambiente virtual

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Se der erro de *ExecutionPolicy*, rode uma vez:
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Instalar ffmpeg

| Sistema | Comando |
|---|---|
| Windows | `winget install ffmpeg` (ou `choco install ffmpeg`) |
| macOS | `brew install ffmpeg` |
| Debian/Ubuntu | `sudo apt install ffmpeg` |
| Fedora | `sudo dnf install ffmpeg` |

---

## 🎮 Como usar

```bash
python main.py
```

1. Clique em **Adicionar arquivos…** e selecione um ou vários arquivos (pode misturar imagens, áudios e vídeos).
2. Escolha o **formato de destino** na combobox — ela se ajusta automaticamente aos arquivos carregados.
3. Defina a **pasta de saída** (criada automaticamente se não existir).
4. Clique em **Converter** e acompanhe o progresso no log.

---

## 🧪 Formatos suportados

| Categoria | Entrada | Saída |
|---|---|---|
| Imagem | jpg, jpeg, png, heic, heif, bmp, gif, tif, tiff, webp | jpg, jpeg, png, webp, bmp, tiff |
| Áudio | mp3, wav, flac, ogg, m4a, aac, wma, opus | mp3, wav, flac, ogg, m4a, aac |
| Vídeo | mp4, mkv, avi, mov, webm, flv, wmv, m4v | mp4, mkv, avi, mov, webm |

> O suporte a **HEIC** depende do pacote `pillow-heif` (já incluído no `requirements.txt`).

---

## 🛠️ Stack

- **Python 3.10+**
- [Pillow](https://python-pillow.org/) — manipulação de imagens
- [pillow-heif](https://github.com/bigcat88/pillow_heif) — leitura de HEIC/HEIF
- [FFmpeg](https://ffmpeg.org/) — conversão de áudio e vídeo
- **Tkinter** — interface gráfica (embutida no Python)

---

## 🤝 Contribuindo

1. Faça um **fork** do projeto
2. Crie uma branch: `git checkout -b feature/minha-feature`
3. Commit: `git commit -m "feat: minha feature"`
4. Push: `git push origin feature/minha-feature`
5. Abra um **Pull Request**

Sugestões de melhoria bem-vindas:
- Presets de qualidade (bitrate, resolução, compressão)
- Drag & drop de arquivos
- Conversão recursiva de pastas
- Suporte a mais formatos (PDF, SVG, GIF animado)

---

## 📄 Licença

Distribuído sob a licença **MIT**. Veja `LICENSE` para mais informações.

---

## 👤 Autor

**Ian Lucas Almeida** — [@ianlucasalmeida](https://github.com/ianlucasalmeida)

Projeto criado como utilitário pessoal de conversão de arquivos e como experimento de arquitetura modular inspirada em Ada aplicada a Python.