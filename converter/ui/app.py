from __future__ import annotations
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from pathlib import Path
from ..core.engine import Engine
from ..core.result import Ok

class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Conversor Universal de Arquivos")
        self.geometry("760x600")
        self.engine = Engine()
        self.files: list[Path] = []
        self._build_ui()

    # ---------- construção da UI ----------
    def _build_ui(self) -> None:
        pad = {"padx": 8, "pady": 4}

        top = ttk.Frame(self); top.pack(fill="x", **pad)
        ttk.Button(top, text="Adicionar arquivos...", command=self._add_files).pack(side="left")
        ttk.Button(top, text="Limpar lista", command=self._clear).pack(side="left", padx=6)

        frame_list = ttk.LabelFrame(self, text="Arquivos")
        frame_list.pack(fill="both", expand=True, **pad)
        self.listbox = tk.Listbox(frame_list, selectmode="extended")
        self.listbox.pack(side="left", fill="both", expand=True, padx=(6, 0), pady=6)
        sb = ttk.Scrollbar(frame_list, orient="vertical", command=self.listbox.yview)
        sb.pack(side="right", fill="y", pady=6)
        self.listbox.config(yscrollcommand=sb.set)

        cfg = ttk.Frame(self); cfg.pack(fill="x", **pad)
        ttk.Label(cfg, text="Converter para:").pack(side="left")
        self.fmt_var = tk.StringVar()
        self.fmt_combo = ttk.Combobox(cfg, textvariable=self.fmt_var,
                                      state="readonly", width=14)
        self.fmt_combo.pack(side="left", padx=6)

        ttk.Label(cfg, text="Pasta de saída:").pack(side="left", padx=(16, 0))
        self.out_var = tk.StringVar(value=str(Path.home() / "conversoes"))
        ttk.Entry(cfg, textvariable=self.out_var, width=32).pack(side="left", padx=6)
        ttk.Button(cfg, text="...", command=self._pick_out).pack(side="left")

        actions = ttk.Frame(self); actions.pack(fill="x", **pad)
        self.btn_conv = ttk.Button(actions, text="Converter", command=self._start)
        self.btn_conv.pack(side="left")
        self.progress = ttk.Progressbar(actions, mode="determinate")
        self.progress.pack(side="left", fill="x", expand=True, padx=10)

        log_frame = ttk.LabelFrame(self, text="Log")
        log_frame.pack(fill="both", expand=True, **pad)
        self.log = scrolledtext.ScrolledText(log_frame, height=9, state="disabled")
        self.log.pack(fill="both", expand=True, padx=6, pady=6)

    # ---------- callbacks ----------
    def _log(self, msg: str) -> None:
        self.log.config(state="normal")
        self.log.insert("end", msg + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def _add_files(self) -> None:
        for p in filedialog.askopenfilenames(title="Selecione arquivos"):
            path = Path(p)
            if path not in self.files:
                self.files.append(path)
                self.listbox.insert("end", path.name)
        self._refresh_targets()

    def _clear(self) -> None:
        self.files.clear()
        self.listbox.delete(0, "end")
        self._refresh_targets()

    def _refresh_targets(self) -> None:
        if not self.files:
            self.fmt_combo["values"] = []
            self.fmt_var.set("")
            return
        targets = [f".{t}" for t in self.engine.targets_for(self.files)]
        self.fmt_combo["values"] = targets
        if targets and self.fmt_var.get() not in targets:
            self.fmt_var.set(targets[0])

    def _pick_out(self) -> None:
        if d := filedialog.askdirectory(title="Pasta de saída"):
            self.out_var.set(d)

    def _start(self) -> None:
        if not self.files:
            messagebox.showwarning("Aviso", "Adicione arquivos primeiro.")
            return
        target = self.fmt_var.get().lstrip(".")
        if not target:
            messagebox.showwarning("Aviso", "Escolha o formato de destino.")
            return
        out_dir = Path(self.out_var.get())
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível criar a pasta: {e}")
            return

        self.btn_conv.config(state="disabled")
        self.progress["value"] = 0
        self.progress["maximum"] = len(self.files)
        threading.Thread(target=self._worker,
                         args=(list(self.files), target, out_dir),
                         daemon=True).start()

    def _worker(self, files: list[Path], target: str, out_dir: Path) -> None:
        ok = fail = 0
        for i, f in enumerate(files, 1):
            r = self.engine.convert(f, target, out_dir)
            if isinstance(r, Ok):
                ok += 1
                self.after(0, self._log, f"✓ {f.name} → {r.value.name}")
            else:
                fail += 1
                self.after(0, self._log, f"✗ {r.error}")
            self.after(0, lambda v=i: self.progress.configure(value=v))
        self.after(0, self._done, ok, fail)

    def _done(self, ok: int, fail: int) -> None:
        self.btn_conv.config(state="normal")
        self._log(f"— Concluído: {ok} sucesso(s), {fail} falha(s).")