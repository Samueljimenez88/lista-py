import tkinter as tk
from tkinter import messagebox

class FrmEstudiantes(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Gestión de Estudiantes")
        self.geometry("600x500")
        self.configure(bg="lightblue")  # Fondo azul claro

        # Diccionario que simula Map<String, String>
        self.mapa_estudiantes = {}

        # Usaremos grid para organizar mejor
        # Labels a la derecha (col=1), Entradas a la izquierda (col=0)
        tk.Label(self, text="Nombre:", bg="lightblue").grid(row=0, column=1, padx=10, pady=5, sticky="e")
        self.entry_nombre = tk.Entry(self)
        self.entry_nombre.grid(row=0, column=0, padx=10, pady=5)

        tk.Label(self, text="Apellido:", bg="lightblue").grid(row=1, column=1, padx=10, pady=5, sticky="e")
        self.entry_apellido = tk.Entry(self)
        self.entry_apellido.grid(row=1, column=0, padx=10, pady=5)

        tk.Label(self, text="Edad:", bg="lightblue").grid(row=2, column=1, padx=10, pady=5, sticky="e")
        self.entry_edad = tk.Entry(self)
        self.entry_edad.grid(row=2, column=0, padx=10, pady=5)

        tk.Label(self, text="Teléfono:", bg="lightblue").grid(row=3, column=1, padx=10, pady=5, sticky="e")
        self.entry_telefono = tk.Entry(self)
        self.entry_telefono.grid(row=3, column=0, padx=10, pady=5)

        tk.Label(self, text="Correo:", bg="lightblue").grid(row=4, column=1, padx=10, pady=5, sticky="e")
        self.entry_correo = tk.Entry(self)
        self.entry_correo.grid(row=4, column=0, padx=10, pady=5)

        tk.Label(self, text="Asignatura:", bg="lightblue").grid(row=5, column=1, padx=10, pady=5, sticky="e")
        self.entry_asignatura = tk.Entry(self)
        self.entry_asignatura.grid(row=5, column=0, padx=10, pady=5)

        # Botones
        tk.Button(self, text="Guardar", command=self.guardar_estudiante).grid(row=6, column=0, pady=10)
        tk.Button(self, text="Listar", command=self.listar_estudiantes).grid(row=6, column=1, pady=10)

        # Área de texto para listar
        self.area_listado = tk.Text(self, height=12, width=60)
        self.area_listado.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

    def guardar_estudiante(self):
        nombre = self.entry_nombre.get()
        apellido = self.entry_apellido.get()
        edad = self.entry_edad.get()
        telefono = self.entry_telefono.get()
        correo = self.entry_correo.get()
        asignatura = self.entry_asignatura.get()

        if not nombre or not correo:
            messagebox.showwarning("Advertencia", "Nombre y Correo son obligatorios.")
            return

        clave = f"{nombre} {apellido}"
        valor = f"Edad: {edad}, Tel: {telefono}, Correo: {correo}, Asignatura: {asignatura}"

        self.mapa_estudiantes[clave] = valor

        messagebox.showinfo("Éxito", "Estudiante guardado correctamente")

        # limpiar campos
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellido.delete(0, tk.END)
        self.entry_edad.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_correo.delete(0, tk.END)
        self.entry_asignatura.delete(0, tk.END)

    def listar_estudiantes(self):
        self.area_listado.delete("1.0", tk.END)
        for clave, valor in self.mapa_estudiantes.items():
            self.area_listado.insert(tk.END, f"{clave} -> {valor}\n")


if __name__ == "__main__":
    app = FrmEstudiantes()
    app.mainloop()
