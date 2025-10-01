import tkinter as tk
from tkinter import messagebox

class FrmEstudiantes(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("FrmEstudiantes")
        self.geometry("400x400")
        self.estudiantes = {}

        # Campos
        self.campos = {}
        for campo in ["Nombre", "Apellido", "Edad", "Teléfono", "Correo"]:
            tk.Label(self, text=campo).pack()
            e = tk.Entry(self)
            e.pack()
            self.campos[campo] = e

        # Combo asignaturas
        tk.Label(self, text="Asignatura").pack()
        self.asignatura = tk.StringVar(value="Matemáticas")
        tk.OptionMenu(self, self.asignatura, "Matemáticas","Inglés","Programación","Historia","Física").pack()

        # Botones
        tk.Button(self, text="Guardar", command=self.guardar).pack(pady=5)
        tk.Button(self, text="Listar", command=self.listar).pack(pady=5)

        # Área de texto
        self.txt_area = tk.Text(self, width=45, height=10)
        self.txt_area.pack()

    def guardar(self):
        nombre = self.campos["Nombre"].get().strip()
        apellido = self.campos["Apellido"].get().strip()
        if not nombre or not apellido:
            return messagebox.showwarning("Error", "Nombre y Apellido requeridos")

        clave = f"{nombre} {apellido}"
        valor = f"Edad:{self.campos['Edad'].get()}, Tel:{self.campos['Teléfono'].get()}, " \
                f"Correo:{self.campos['Correo'].get()}, Asig:{self.asignatura.get()}"
        self.estudiantes[clave] = valor
        messagebox.showinfo("OK", "Estudiante guardado")
        for e in self.campos.values(): e.delete(0, tk.END)

    def listar(self):
        self.txt_area.delete("1.0", tk.END)
        for k, v in self.estudiantes.items():
            self.txt_area.insert(tk.END, f"{k} -> {v}\n")

if __name__ == "__main__":
    FrmEstudiantes().mainloop()
