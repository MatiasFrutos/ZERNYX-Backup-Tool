"""
============================================================
ZERNYX Backup Tool PRO
============================================================

Creado por Matias Frutos · ZERNYX

Funciones:
- Seleccionar carpeta origen
- Seleccionar carpeta destino
- Ver árbol de carpetas y archivos
- Marcar / desmarcar qué copiar
- Marcar todo
- Desmarcar todo
- Marcar solo carpetas
- Marcar solo archivos
- Expandir / contraer árbol
- Backup con fecha y hora
- Pausar / reanudar / cancelar
- Barra de progreso real
- Log de historial

============================================================
"""

import os
import shutil
import threading
import time
import datetime
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk


APP_NAME = "ZERNYX Backup Tool PRO"
LOG_FILE = "backup_historial.txt"


class ZernyxBackupTool:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("980x700")
        self.root.minsize(900, 640)
        self.root.configure(bg="#f4f4f5")

        self.source_path = tk.StringVar()
        self.destination_path = tk.StringVar()
        self.status_text = tk.StringVar(value="Seleccioná una carpeta origen para cargar el árbol.")
        self.current_file_text = tk.StringVar(value="Archivo actual: -")

        self.include_date = tk.BooleanVar(value=True)
        self.open_folder_after = tk.BooleanVar(value=False)

        self.running = False
        self.paused = False
        self.cancelled = False

        self.node_paths = {}
        self.checked_paths = set()
        self.path_to_item = {}

        self.build_ui()

    def build_ui(self):
        self.inject_styles()

        root = tk.Frame(self.root, bg="#f4f4f5")
        root.pack(fill="both", expand=True, padx=18, pady=16)

        self.create_header(root)
        self.create_paths_panel(root)
        self.create_tools_panel(root)
        self.create_tree_panel(root)
        self.create_footer_panel(root)

    def inject_styles(self):
        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "Z.Treeview",
            background="#ffffff",
            foreground="#111111",
            fieldbackground="#ffffff",
            rowheight=25,
            bordercolor="#111111",
            borderwidth=1,
            font=("Consolas", 10)
        )

        style.configure(
            "Z.Treeview.Heading",
            background="#111111",
            foreground="#ffffff",
            font=("Arial", 10, "bold")
        )

        style.map(
            "Z.Treeview",
            background=[("selected", "#111111")],
            foreground=[("selected", "#ffffff")]
        )

        style.configure(
            "Z.Horizontal.TProgressbar",
            troughcolor="#e8e8ea",
            background="#111111",
            bordercolor="#111111",
            lightcolor="#111111",
            darkcolor="#111111"
        )

    def create_header(self, parent):
        header = tk.Frame(parent, bg="#f4f4f5")
        header.pack(fill="x", pady=(0, 12))

        logo = tk.Label(
            header,
            text="Z",
            bg="#111111",
            fg="#ffffff",
            font=("Arial", 26, "bold"),
            width=3,
            height=1
        )
        logo.pack(side="left", padx=(0, 14))

        text_box = tk.Frame(header, bg="#f4f4f5")
        text_box.pack(side="left", fill="x", expand=True)

        title = tk.Label(
            text_box,
            text="ZERNYX Backup Tool PRO",
            bg="#f4f4f5",
            fg="#111111",
            font=("Arial", 24, "bold")
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            text_box,
            text="Seleccioná visualmente qué carpetas y archivos querés copiar",
            bg="#f4f4f5",
            fg="#666666",
            font=("Arial", 11)
        )
        subtitle.pack(anchor="w")

        badge = tk.Label(
            header,
            text="PYTHON / LOCAL",
            bg="#ffffff",
            fg="#111111",
            font=("Arial", 10, "bold"),
            relief="solid",
            bd=1,
            padx=14,
            pady=8
        )
        badge.pack(side="right")

    def create_paths_panel(self, parent):
        panel = tk.Frame(parent, bg="#ffffff", highlightbackground="#111111", highlightthickness=2)
        panel.pack(fill="x", pady=(0, 10))

        self.create_path_row(
            panel,
            "Carpeta origen",
            self.source_path,
            "Seleccionar origen",
            self.select_source,
            True
        )

        self.create_path_row(
            panel,
            "Carpeta destino",
            self.destination_path,
            "Seleccionar destino",
            self.select_destination,
            False
        )

        options = tk.Frame(panel, bg="#ffffff")
        options.pack(fill="x", padx=14, pady=(4, 12))

        tk.Checkbutton(
            options,
            text="Crear carpeta de backup con fecha y hora",
            variable=self.include_date,
            bg="#ffffff",
            fg="#111111",
            activebackground="#ffffff",
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=(0, 18))

        tk.Checkbutton(
            options,
            text="Abrir destino al finalizar",
            variable=self.open_folder_after,
            bg="#ffffff",
            fg="#111111",
            activebackground="#ffffff",
            font=("Arial", 10, "bold")
        ).pack(side="left")

    def create_path_row(self, parent, label, variable, button_text, command, first):
        box = tk.Frame(parent, bg="#ffffff")
        box.pack(fill="x", padx=14, pady=(14 if first else 4, 8))

        tk.Label(
            box,
            text=label,
            bg="#ffffff",
            fg="#111111",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(0, 5))

        row = tk.Frame(box, bg="#ffffff")
        row.pack(fill="x")

        entry = tk.Entry(
            row,
            textvariable=variable,
            bg="#f8f8f9",
            fg="#111111",
            font=("Consolas", 10),
            relief="solid",
            bd=1
        )
        entry.pack(side="left", fill="x", expand=True, ipady=7)

        tk.Button(
            row,
            text=button_text,
            command=command,
            bg="#111111",
            fg="#ffffff",
            activebackground="#333333",
            activeforeground="#ffffff",
            font=("Arial", 9, "bold"),
            relief="flat",
            cursor="hand2",
            width=20
        ).pack(side="left", padx=(10, 0), ipady=7)

    def create_tools_panel(self, parent):
        panel = tk.Frame(parent, bg="#ffffff", highlightbackground="#111111", highlightthickness=1)
        panel.pack(fill="x", pady=(0, 10))

        left = tk.Frame(panel, bg="#ffffff")
        left.pack(side="left", fill="x", expand=True, padx=10, pady=10)

        right = tk.Frame(panel, bg="#ffffff")
        right.pack(side="right", padx=10, pady=10)

        buttons = [
            ("Marcar todo", self.check_all),
            ("Desmarcar todo", self.uncheck_all),
            ("Solo carpetas", self.check_only_dirs),
            ("Solo archivos", self.check_only_files),
            ("Expandir", self.expand_all),
            ("Contraer", self.collapse_all),
            ("Recargar árbol", self.load_tree)
        ]

        for text, command in buttons:
            tk.Button(
                left,
                text=text,
                command=command,
                bg="#ffffff",
                fg="#111111",
                activebackground="#eeeeee",
                activeforeground="#111111",
                font=("Arial", 9, "bold"),
                relief="solid",
                bd=1,
                cursor="hand2"
            ).pack(side="left", padx=4, ipady=5)

        tk.Button(
            right,
            text="INICIAR BACKUP",
            command=self.start_backup,
            bg="#111111",
            fg="#ffffff",
            activebackground="#333333",
            activeforeground="#ffffff",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=18
        ).pack(side="left", padx=4, ipady=7)

        tk.Button(
            right,
            text="PAUSAR",
            command=self.pause_backup,
            bg="#ffffff",
            fg="#111111",
            activebackground="#eeeeee",
            activeforeground="#111111",
            font=("Arial", 10, "bold"),
            relief="solid",
            bd=1,
            cursor="hand2",
            width=10
        ).pack(side="left", padx=4, ipady=6)

        tk.Button(
            right,
            text="REANUDAR",
            command=self.resume_backup,
            bg="#ffffff",
            fg="#111111",
            activebackground="#eeeeee",
            activeforeground="#111111",
            font=("Arial", 10, "bold"),
            relief="solid",
            bd=1,
            cursor="hand2",
            width=11
        ).pack(side="left", padx=4, ipady=6)

        tk.Button(
            right,
            text="CANCELAR",
            command=self.cancel_backup,
            bg="#ffffff",
            fg="#111111",
            activebackground="#eeeeee",
            activeforeground="#111111",
            font=("Arial", 10, "bold"),
            relief="solid",
            bd=1,
            cursor="hand2",
            width=10
        ).pack(side="left", padx=4, ipady=6)

    def create_tree_panel(self, parent):
        panel = tk.Frame(parent, bg="#ffffff", highlightbackground="#111111", highlightthickness=2)
        panel.pack(fill="both", expand=True, pady=(0, 10))

        title_row = tk.Frame(panel, bg="#ffffff")
        title_row.pack(fill="x", padx=12, pady=(10, 6))

        tk.Label(
            title_row,
            text="Árbol de selección",
            bg="#ffffff",
            fg="#111111",
            font=("Arial", 12, "bold")
        ).pack(side="left")

        tk.Label(
            title_row,
            text="Doble click sobre una fila para marcar / desmarcar",
            bg="#ffffff",
            fg="#666666",
            font=("Arial", 9)
        ).pack(side="right")

        tree_box = tk.Frame(panel, bg="#ffffff")
        tree_box.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self.tree = ttk.Treeview(
            tree_box,
            columns=("type", "size"),
            show="tree headings",
            style="Z.Treeview"
        )

        self.tree.heading("#0", text="Nombre")
        self.tree.heading("type", text="Tipo")
        self.tree.heading("size", text="Tamaño")

        self.tree.column("#0", width=520, minwidth=300)
        self.tree.column("type", width=100, anchor="center")
        self.tree.column("size", width=120, anchor="e")

        scrollbar_y = ttk.Scrollbar(tree_box, orient="vertical", command=self.tree.yview)
        scrollbar_x = ttk.Scrollbar(tree_box, orient="horizontal", command=self.tree.xview)

        self.tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        tree_box.grid_rowconfigure(0, weight=1)
        tree_box.grid_columnconfigure(0, weight=1)

        self.tree.bind("<Double-1>", self.toggle_selected_item)
        self.tree.bind("<Button-1>", self.handle_click)

    def create_footer_panel(self, parent):
        panel = tk.Frame(parent, bg="#f4f4f5")
        panel.pack(fill="x")

        progress_box = tk.Frame(panel, bg="#f4f4f5")
        progress_box.pack(fill="x", pady=(0, 8))

        self.progress = ttk.Progressbar(
            progress_box,
            orient="horizontal",
            mode="determinate",
            style="Z.Horizontal.TProgressbar"
        )
        self.progress.pack(fill="x")

        tk.Label(
            panel,
            textvariable=self.status_text,
            bg="#f4f4f5",
            fg="#111111",
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        tk.Label(
            panel,
            textvariable=self.current_file_text,
            bg="#f4f4f5",
            fg="#666666",
            font=("Consolas", 9)
        ).pack(anchor="w", pady=(2, 8))

        bottom = tk.Frame(panel, bg="#f4f4f5")
        bottom.pack(fill="x")

        tk.Label(
            bottom,
            text="Desarrollo realizado por Matias Frutos · ZERNYX",
            bg="#f4f4f5",
            fg="#666666",
            font=("Consolas", 9)
        ).pack(side="left")

        tk.Label(
            bottom,
            text="v3.0 · Selection Backup",
            bg="#f4f4f5",
            fg="#111111",
            font=("Arial", 9, "bold")
        ).pack(side="right")

    def select_source(self):
        folder = filedialog.askdirectory(title="Seleccionar carpeta origen")
        if folder:
            self.source_path.set(folder)
            self.load_tree()

    def select_destination(self):
        folder = filedialog.askdirectory(title="Seleccionar carpeta destino")
        if folder:
            self.destination_path.set(folder)

    def load_tree(self):
        source = self.source_path.get().strip()

        if not source:
            messagebox.showwarning("Falta origen", "Seleccioná una carpeta origen.")
            return

        if not os.path.isdir(source):
            messagebox.showerror("Error", "La carpeta origen no existe.")
            return

        self.tree.delete(*self.tree.get_children())

        self.node_paths.clear()
        self.checked_paths.clear()
        self.path_to_item.clear()

        root_name = os.path.basename(source.rstrip("/\\")) or source
        root_item = self.tree.insert(
            "",
            "end",
            text=f"☑ {root_name}",
            values=("Carpeta", ""),
            open=True
        )

        self.node_paths[root_item] = source
        self.path_to_item[source] = root_item
        self.checked_paths.add(source)

        self.insert_children(root_item, source)

        self.status_text.set("Árbol cargado. Marcá qué querés copiar.")
        self.current_file_text.set("Archivo actual: -")

    def insert_children(self, parent_item, parent_path):
        try:
            entries = sorted(
                os.listdir(parent_path),
                key=lambda name: (not os.path.isdir(os.path.join(parent_path, name)), name.lower())
            )
        except PermissionError:
            return
        except OSError:
            return

        for name in entries:
            full_path = os.path.join(parent_path, name)

            if os.path.isdir(full_path):
                item = self.tree.insert(
                    parent_item,
                    "end",
                    text=f"☑ {name}",
                    values=("Carpeta", ""),
                    open=False
                )

                self.node_paths[item] = full_path
                self.path_to_item[full_path] = item
                self.checked_paths.add(full_path)

                self.insert_children(item, full_path)

            else:
                size = self.format_size(self.safe_get_size(full_path))
                item = self.tree.insert(
                    parent_item,
                    "end",
                    text=f"☑ {name}",
                    values=("Archivo", size),
                    open=False
                )

                self.node_paths[item] = full_path
                self.path_to_item[full_path] = item
                self.checked_paths.add(full_path)

    def handle_click(self, event):
        region = self.tree.identify("region", event.x, event.y)

        if region != "tree":
            return

        item = self.tree.identify_row(event.y)

        if not item:
            return

        bbox = self.tree.bbox(item, "#0")
        if not bbox:
            return

        x, y, width, height = bbox

        if x <= event.x <= x + 28:
            self.toggle_item(item)

    def toggle_selected_item(self, event):
        item = self.tree.identify_row(event.y)

        if item:
            self.toggle_item(item)

    def toggle_item(self, item):
        path = self.node_paths.get(item)

        if not path:
            return

        if path in self.checked_paths:
            self.uncheck_item_recursive(item)
        else:
            self.check_item_recursive(item)

        self.update_parent_states(item)

    def check_item_recursive(self, item):
        path = self.node_paths.get(item)

        if path:
            self.checked_paths.add(path)
            self.set_item_checked_visual(item, True)

        for child in self.tree.get_children(item):
            self.check_item_recursive(child)

    def uncheck_item_recursive(self, item):
        path = self.node_paths.get(item)

        if path and path in self.checked_paths:
            self.checked_paths.remove(path)

        self.set_item_checked_visual(item, False)

        for child in self.tree.get_children(item):
            self.uncheck_item_recursive(child)

    def update_parent_states(self, item):
        parent = self.tree.parent(item)

        while parent:
            children = self.tree.get_children(parent)
            checked_count = 0

            for child in children:
                path = self.node_paths.get(child)
                if path in self.checked_paths:
                    checked_count += 1

            parent_path = self.node_paths.get(parent)

            if checked_count > 0:
                self.checked_paths.add(parent_path)
                self.set_item_checked_visual(parent, True)
            else:
                if parent_path in self.checked_paths:
                    self.checked_paths.remove(parent_path)
                self.set_item_checked_visual(parent, False)

            parent = self.tree.parent(parent)

    def set_item_checked_visual(self, item, checked):
        text = self.tree.item(item, "text")

        if text.startswith("☑ "):
            clean = text[2:]
        elif text.startswith("☐ "):
            clean = text[2:]
        else:
            clean = text

        prefix = "☑ " if checked else "☐ "
        self.tree.item(item, text=prefix + clean)

    def check_all(self):
        for item in self.tree.get_children(""):
            self.check_item_recursive(item)

        self.status_text.set("Todo marcado para backup.")

    def uncheck_all(self):
        for item in self.tree.get_children(""):
            self.uncheck_item_recursive(item)

        self.status_text.set("Todo desmarcado.")

    def check_only_dirs(self):
        self.checked_paths.clear()

        for item in self.node_paths:
            path = self.node_paths[item]

            if os.path.isdir(path):
                self.checked_paths.add(path)
                self.set_item_checked_visual(item, True)
            else:
                self.set_item_checked_visual(item, False)

        self.status_text.set("Solo carpetas marcadas.")

    def check_only_files(self):
        self.checked_paths.clear()

        for item in self.node_paths:
            path = self.node_paths[item]

            if os.path.isfile(path):
                self.checked_paths.add(path)
                self.set_item_checked_visual(item, True)
            else:
                self.set_item_checked_visual(item, False)

        self.status_text.set("Solo archivos marcados.")

    def expand_all(self):
        for item in self.node_paths:
            self.tree.item(item, open=True)

    def collapse_all(self):
        for item in self.node_paths:
            self.tree.item(item, open=False)

        roots = self.tree.get_children("")
        for root in roots:
            self.tree.item(root, open=True)

    def start_backup(self):
        if self.running:
            messagebox.showinfo("Backup en ejecución", "Ya hay un backup en curso.")
            return

        source = self.source_path.get().strip()
        destination = self.destination_path.get().strip()

        if not source:
            messagebox.showwarning("Falta origen", "Seleccioná una carpeta origen.")
            return

        if not destination:
            messagebox.showwarning("Falta destino", "Seleccioná una carpeta destino.")
            return

        if not os.path.isdir(source):
            messagebox.showerror("Error", "La carpeta origen no existe.")
            return

        if not os.path.isdir(destination):
            messagebox.showerror("Error", "La carpeta destino no existe.")
            return

        selected_files = self.get_selected_files()

        if not selected_files:
            messagebox.showwarning("Sin selección", "No hay archivos seleccionados para copiar.")
            return

        self.running = True
        self.paused = False
        self.cancelled = False
        self.progress["value"] = 0

        thread = threading.Thread(
            target=self.run_backup,
            args=(source, destination, selected_files),
            daemon=True
        )
        thread.start()

    def get_selected_files(self):
        files = []

        for path in self.checked_paths:
            if os.path.isfile(path):
                files.append(path)

        return sorted(files)

    def run_backup(self, source, destination, selected_files):
        try:
            backup_root_name = os.path.basename(source.rstrip("/\\")) or "backup"

            if self.include_date.get():
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                backup_root_name = f"{backup_root_name}_BACKUP_{timestamp}"
            else:
                backup_root_name = f"{backup_root_name}_BACKUP"

            final_destination = os.path.join(destination, backup_root_name)
            final_destination = self.get_unique_path(final_destination)

            os.makedirs(final_destination, exist_ok=True)

            total = len(selected_files)
            copied = 0
            errors = 0

            self.safe_ui(lambda: self.status_text.set(f"Iniciando backup: {total} archivos seleccionados."))

            for index, file_path in enumerate(selected_files, start=1):
                if self.cancelled:
                    self.safe_ui(lambda: self.status_text.set("Backup cancelado por el usuario."))
                    self.write_log(source, final_destination, "CANCELADO")
                    self.running = False
                    return

                while self.paused and not self.cancelled:
                    self.safe_ui(lambda: self.status_text.set("Backup pausado..."))
                    time.sleep(0.25)

                rel_path = os.path.relpath(file_path, source)
                target_path = os.path.join(final_destination, rel_path)

                self.safe_ui(lambda p=rel_path: self.current_file_text.set(f"Archivo actual: {p}"))

                try:
                    os.makedirs(os.path.dirname(target_path), exist_ok=True)
                    shutil.copy2(file_path, target_path)
                    copied += 1
                except Exception as error:
                    errors += 1
                    self.write_log(file_path, target_path, f"ERROR ARCHIVO: {error}")

                percent = int((index / total) * 100)

                self.safe_ui(lambda value=percent: self.progress.configure(value=value))
                self.safe_ui(lambda c=copied, e=errors, i=index, t=total: self.status_text.set(
                    f"Copiando archivos {i}/{t} · OK: {c} · Errores: {e}"
                ))

            self.write_log(source, final_destination, f"OK · Archivos copiados: {copied} · Errores: {errors}")

            self.safe_ui(lambda: self.status_text.set(
                f"Backup finalizado · Archivos copiados: {copied} · Errores: {errors}"
            ))
            self.safe_ui(lambda: self.current_file_text.set(f"Destino final: {final_destination}"))
            self.safe_ui(lambda: messagebox.showinfo(
                "Backup finalizado",
                f"Backup creado correctamente.\n\nArchivos copiados: {copied}\nErrores: {errors}\n\nDestino:\n{final_destination}"
            ))

            if self.open_folder_after.get():
                self.open_folder(final_destination)

        except Exception as error:
            self.write_log(source, destination, f"ERROR GENERAL: {error}")
            self.safe_ui(lambda: messagebox.showerror("Error", f"No se pudo completar el backup:\n\n{error}"))
            self.safe_ui(lambda: self.status_text.set("Error al ejecutar backup."))

        finally:
            self.running = False
            self.paused = False
            self.cancelled = False

    def pause_backup(self):
        if self.running:
            self.paused = True
            self.status_text.set("Pausando backup...")

    def resume_backup(self):
        if self.running:
            self.paused = False
            self.status_text.set("Reanudando backup...")

    def cancel_backup(self):
        if self.running:
            self.cancelled = True
            self.status_text.set("Cancelando backup...")

    def safe_ui(self, callback):
        self.root.after(0, callback)

    def get_unique_path(self, path):
        if not os.path.exists(path):
            return path

        counter = 1
        while True:
            candidate = f"{path}_{counter}"
            if not os.path.exists(candidate):
                return candidate
            counter += 1

    def write_log(self, source, destination, result):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        text = (
            "------------------------------------------------------------\n"
            f"Fecha: {timestamp}\n"
            f"Origen: {source}\n"
            f"Destino: {destination}\n"
            f"Resultado: {result}\n"
        )

        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(text)

    def open_folder(self, path):
        try:
            os.startfile(path)
        except Exception:
            pass

    def safe_get_size(self, path):
        try:
            return os.path.getsize(path)
        except OSError:
            return 0

    def format_size(self, size):
        try:
            size = float(size)
        except ValueError:
            return "-"

        units = ["B", "KB", "MB", "GB", "TB"]

        index = 0
        while size >= 1024 and index < len(units) - 1:
            size /= 1024
            index += 1

        if index == 0:
            return f"{int(size)} {units[index]}"

        return f"{size:.2f} {units[index]}"


def main():
    root = tk.Tk()
    app = ZernyxBackupTool(root)
    root.mainloop()


if __name__ == "__main__":
    main()