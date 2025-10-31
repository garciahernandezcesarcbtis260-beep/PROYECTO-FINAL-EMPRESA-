import tkinter as tk
from tkinter import ttk, messagebox

# ========================
# Función para centrar ventana
# ========================
def centrar_ventana(ventana, ancho=700, alto=600):
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = (pantalla_ancho // 2) - (ancho // 2)
    y = (pantalla_alto // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

# ========================
# Clase principal
# ========================
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Fresita Make Up")
        centrar_ventana(self)
        self.configure(bg="white")

        # Encabezado
        header = tk.Frame(self, bg="pink", height=60)
        header.pack(fill="x")
        tk.Label(header, text="🌸 Fresita Make Up 🌸", bg="pink", font=("Arial", 20, "bold")).pack(pady=10)

        # Contenedor principal
        self.contenedor = tk.Frame(self, bg="white")
        self.contenedor.pack(expand=True, fill="both")

        # Pie de página
        footer = tk.Frame(self, bg="pink", height=40)
        footer.pack(fill="x", side="bottom")
        tk.Label(footer, text="© 2025 Fresita Make Up - Todos los derechos reservados",
                 bg="pink", font=("Arial", 10)).pack(side="bottom", pady=5)

        # Botón de hamburguesa
        self.boton_menu = tk.Button(header, text="☰", bg="pink", font=("Arial", 16, "bold"),
                                    bd=0, command=self.mostrar_menu)
        self.boton_menu.place(x=10, y=10)

        # Menú lateral
        self.menu_frame = tk.Frame(self, bg="#fcd4ec", width=180, height=600)
        self.menu_visible = False

        # Opciones del menú
        opciones = [
            ("Inicio", self.mostrar_inicio),
            ("Registro", self.mostrar_registro),
            ("Login", self.mostrar_login),
            ("Contacto", self.mostrar_contacto),
            ("Inventario", self.mostrar_inventario)
        ]

        for texto, comando in opciones:
            tk.Button(self.menu_frame, text=texto, bg="#fcd4ec", font=("Arial", 12, "bold"),
                      relief="flat", command=comando).pack(fill="x", pady=5)

        # Mostrar pantalla inicial
        self.mostrar_inicio()

    # ========================
    # Mostrar/Ocultar Menú
    # ========================
    def mostrar_menu(self):
        if not self.menu_visible:
            self.menu_frame.place(x=0, y=60)
            self.menu_visible = True
        else:
            self.menu_frame.place_forget()
            self.menu_visible = False

    # ========================
    # Limpiar contenedor
    # ========================
    def limpiar_contenedor(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()

    # ========================
    # Ventana Inicio
    # ========================
    def mostrar_inicio(self):
        self.limpiar_contenedor()
        frame = tk.Frame(self.contenedor, bg="white", padx=20, pady=20)
        frame.pack(expand=True)

        tk.Label(frame, text="🌸 Misión de FresitaMKP", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
        tk.Label(frame,
                 text=("Brindar a cada clienta productos de maquillaje accesibles, de calidad y en tendencia, "
                       "ofreciendo una experiencia de compra cercana, confiable y con un toque único y creativo "
                       "que haga sentir especial a cada persona."),
                 wraplength=600, justify="center", font=("Arial", 12), bg="white").pack(pady=5)

        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=15)

        tk.Label(frame, text="🍓 Visión de FresitaMKP", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
        tk.Label(frame,
                 text=("Convertirse en un emprendimiento juvenil sólido y reconocido en el mundo de la belleza, "
                       "creciendo con una comunidad de clientas fieles y empoderadas, y llegar a ser una marca "
                       "inspiradora que motive a más jóvenes a perseguir sus sueños y proyectos."),
                 wraplength=600, justify="center", font=("Arial", 12), bg="white").pack(pady=5)

        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=15)

        tk.Label(frame, text="📋 Datos de la Empresa", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
        tk.Label(frame, text="📍 Dirección: CBTIS 260", bg="white", font=("Arial", 12)).pack(pady=2)
        tk.Label(frame, text="📞 Teléfono: 9292938547", bg="white", font=("Arial", 12)).pack(pady=2)
        tk.Label(frame, text="📮 Código Postal: 72490", bg="white", font=("Arial", 12)).pack(pady=2)

    # ========================
    # Ventana Registro
    # ========================
    def mostrar_registro(self):
        self.limpiar_contenedor()

        tk.Label(self.contenedor, text="Registro de Empleado", font=("Arial", 18, "bold"), bg="white").pack(pady=10)
        tk.Label(self.contenedor, text="Nombre de usuario:", font=("Arial", 12), bg="white").pack(pady=5)
        entrada_usuario = tk.Entry(self.contenedor, font=("Arial", 12))
        entrada_usuario.pack(pady=5)
        tk.Label(self.contenedor, text="Contraseña:", font=("Arial", 12), bg="white").pack(pady=5)
        entrada_contra = tk.Entry(self.contenedor, font=("Arial", 12), show="*")
        entrada_contra.pack(pady=5)

        def registrar_usuario():
            usuario = entrada_usuario.get().strip()
            contra = entrada_contra.get().strip()
            if usuario and contra:
                with open("empleados.txt", "a", encoding="utf-8") as f:
                    f.write(f"{usuario},{contra}\n")
                messagebox.showinfo("Registro exitoso", "Empleado registrado correctamente 💼")
                entrada_usuario.delete(0, tk.END)
                entrada_contra.delete(0, tk.END)
            else:
                messagebox.showwarning("Error", "Complete todos los campos antes de registrar.")

        tk.Button(self.contenedor, text="Registrar", font=("Arial", 12, "bold"),
                  bg="#fcd4ec", command=registrar_usuario).pack(pady=10)

    # ========================
    # Ventana Login
    # ========================
    def mostrar_login(self):
        self.limpiar_contenedor()

        tk.Label(self.contenedor, text="Inicio de Sesión (Empleados)", font=("Arial", 18, "bold"), bg="white").pack(pady=10)
        tk.Label(self.contenedor, text="Usuario:", font=("Arial", 12), bg="white").pack(pady=5)
        usuario = tk.Entry(self.contenedor, font=("Arial", 12))
        usuario.pack(pady=5)

        tk.Label(self.contenedor, text="Contraseña:", font=("Arial", 12), bg="white").pack(pady=5)
        contraseña = tk.Entry(self.contenedor, font=("Arial", 12), show="*")
        contraseña.pack(pady=5)

        def verificar_login():
            u, c = usuario.get().strip(), contraseña.get().strip()
            try:
                with open("empleados.txt", "r", encoding="utf-8") as f:
                    for linea in f:
                        guardado_u, guardado_c = linea.strip().split(",")
                        if u == guardado_u and c == guardado_c:
                            messagebox.showinfo("Bienvenido", f"¡Acceso concedido, bienvenido {u}! 💄")
                            return
                messagebox.showerror("Error", "Usuario o contraseña incorrectos")
            except FileNotFoundError:
                messagebox.showwarning("Sin registros", "No hay empleados registrados todavía.")

        tk.Button(self.contenedor, text="Iniciar Sesión", command=verificar_login,
                  font=("Arial", 12, "bold"), bg="#fcd4ec").pack(pady=10)

    # ========================
    # Ventana Contacto
    # ========================
    def mostrar_contacto(self):
        self.limpiar_contenedor()

        tk.Label(self.contenedor, text="Formulario de Contacto", font=("Arial", 18, "bold"), bg="white").pack(pady=10)
        tk.Label(self.contenedor, text="Nombre:", font=("Arial", 12), bg="white").pack(pady=5)
        nombre = tk.Entry(self.contenedor, font=("Arial", 12))
        nombre.pack(pady=5)

        tk.Label(self.contenedor, text="Correo:", font=("Arial", 12), bg="white").pack(pady=5)
        correo = tk.Entry(self.contenedor, font=("Arial", 12))
        correo.pack(pady=5)

        tk.Label(self.contenedor, text="Comentario:", font=("Arial", 12), bg="white").pack(pady=5)
        comentario = tk.Entry(self.contenedor, font=("Arial", 12))
        comentario.pack(pady=5)

        def enviar_contacto():
            if nombre.get() and correo.get() and comentario.get():
                messagebox.showinfo("Enviado", "Su comentario ha sido enviado correctamente 💌")
                nombre.delete(0, tk.END)
                correo.delete(0, tk.END)
                comentario.delete(0, tk.END)
            else:
                messagebox.showwarning("Atención", "Complete todos los campos antes de enviar.")

        tk.Button(self.contenedor, text="Enviar", font=("Arial", 12, "bold"), bg="#fcd4ec",
                  command=enviar_contacto).pack(pady=10)

    # ========================
    # Ventana Inventario Editable
    # ========================
    def mostrar_inventario(self):
        self.limpiar_contenedor()
        tk.Label(self.contenedor, text="Inventario de Productos", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

        columnas = ("ID", "Producto", "Categoría", "Stock", "Precio")
        tabla = ttk.Treeview(self.contenedor, columns=columnas, show="headings", height=10)

        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, anchor="center", width=120)

        datos = [
            (1, "Labial Rosa", "Labios", 25, "$60"),
            (2, "Base Líquida", "Rostro", 15, "$120"),
            (3, "Sombras Neón", "Ojos", 10, "$95"),
            (4, "Rímel Waterproof", "Ojos", 30, "$80"),
            (5, "Rubor Coral", "Rostro", 18, "$70"),
            (6, "Delineador Negro", "Ojos", 22, "$55"),
            (7, "Brocha Kabuki", "Herramientas", 14, "$90"),
            (8, "Gloss Transparente", "Labios", 20, "$65"),
            (9, "Corrector Líquido", "Rostro", 12, "$85"),
            (10, "Paleta Nude", "Ojos", 9, "$150")
        ]

        for d in datos:
            tabla.insert("", "end", values=d)

        tabla.pack(pady=10)

        # Hacer editable al hacer doble clic
        def editar_celda(event):
            item = tabla.identify_row(event.y)
            columna = tabla.identify_column(event.x)
            if not item or not columna:
                return
            col = int(columna.replace("#", "")) - 1
            valor_actual = tabla.item(item, "values")[col]

            x, y, ancho, alto = tabla.bbox(item, columna)
            entrada = tk.Entry(self.contenedor, width=15)
            entrada.place(x=x + 40, y=y + 180, width=ancho, height=alto)
            entrada.insert(0, valor_actual)
            entrada.focus()

            def guardar_edicion(event):
                nuevo_valor = entrada.get()
                valores = list(tabla.item(item, "values"))
                valores[col] = nuevo_valor
                tabla.item(item, values=valores)
                entrada.destroy()

            entrada.bind("<Return>", guardar_edicion)

        tabla.bind("<Double-1>", editar_celda)

# ========================
# Ejecutar aplicación
# ========================
if __name__ == "__main__":
    app = App()
    app.mainloop()
