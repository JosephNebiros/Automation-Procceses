import tkinter as tk
from tkinter import simpledialog, messagebox
import shutil
import os

import automation_manager as manager

class AutomationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Automatización")

        self.process_listbox = tk.Listbox(root, width=40)
        self.process_listbox.pack(padx=10, pady=10)

        self.load_processes()

        tk.Button(root, text="Ejecutar", command=self.run_process).pack(fill="x")
        tk.Button(root, text="Crear", command=self.create_process).pack(fill="x")
        tk.Button(root, text="Editar", command=self.edit_process).pack(fill="x")
        tk.Button(root, text="Eliminar", command=self.delete_process).pack(fill="x")

    def load_processes(self):
        self.process_listbox.delete(0, tk.END)
        for proc in manager.list_processes():
            self.process_listbox.insert(tk.END, proc)

    def get_selected_process(self):
        try:
            return self.process_listbox.get(self.process_listbox.curselection())
        except:
            return None

    def run_process(self):
        proc = self.get_selected_process()
        if proc:
            manager.run_process(proc)

    def create_process(self):
        name = simpledialog.askstring("Nuevo Proceso", "Nombre del nuevo proceso:")
        if name:
            path = f"processes/{name}.py"
            if os.path.exists(path):
                messagebox.showerror("Error", "Ese proceso ya existe.")
                return
            shutil.copy("process_template.py", path)
            messagebox.showinfo("Creado", f"{name} ha sido creado.")
            self.load_processes()

    def edit_process(self):
        proc = self.get_selected_process()
        if proc:
            path = f"processes/{proc}.py"
            os.system(f"code {path}" if os.name == "nt" else f"xdg-open {path}")

    def delete_process(self):
        proc = self.get_selected_process()
        if proc:
            confirm = messagebox.askyesno("Confirmar", f"¿Eliminar '{proc}'?")
            if confirm:
                os.remove(f"processes/{proc}.py")
                self.load_processes()

if __name__ == "__main__":
    if not os.path.exists("processes"):
        os.mkdir("processes")

    root = tk.Tk()
    app = AutomationGUI(root)
    root.mainloop()
