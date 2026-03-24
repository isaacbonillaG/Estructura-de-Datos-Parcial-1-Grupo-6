import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import datetime
import random
import os

# --- 1. MODELOS DE DATOS ---

class Plato:
    def __init__(self, id_p, nombre, precio, activo=True):
        self.id = id_p
        self.nombre = nombre
        self.precio = precio
        self.activo = activo

class Proveedor:
    def __init__(self, id_p, nombre, nit, activo=True):
        self.id = id_p
        self.nombre = nombre
        self.nit = nit
        self.activo = activo

class CompraInsumo:
    def __init__(self, id_c, proveedor, desc, costo, d, m, a):
        self.id = id_c
        self.proveedor = proveedor
        self.desc = desc
        self.costo = costo
        self.dia, self.mes, self.anio = d, m, a

class Empleado:
    def __init__(self, id_e, nombre, cargo, salario, activo=True):
        self.id = id_e
        self.nombre = nombre
        self.cargo = cargo
        self.salario = salario
        self.activo = activo

class PagoNomina:
    def __init__(self, id_e, nombre, base, bono, dedu, total, m, a):
        self.id_e, self.nombre = id_e, nombre
        self.base, self.bono, self.dedu = base, bono, dedu
        self.total = total
        self.mes, self.anio = m, a

class Venta:
    def __init__(self, id_v, total, tipo, mesa, resp, d, m, a):
        self.id = id_v
        self.total = total
        self.tipo = tipo
        self.mesa = mesa
        self.resp = resp
        self.dia, self.mes, self.anio = d, m, a

class Reserva:
    def __init__(self, id_r, cliente, pax, fecha, nota, estado="Pendiente"):
        self.id, self.cliente, self.pax = id_r, cliente, pax
        self.fecha, self.nota, self.estado = fecha, nota, estado

# --- 2. LOGICA GLOBAL DEL SISTEMA ---

class SistemaRestaurante:
    def __init__(self):
        self.menu = []
        self.nomina = []
        self.pagos = []
        self.proveedores = []
        self.compras = []
        self.ventas = []
        self.reservas = []
        self.mesas = [{"ocupada": False, "mesero": "", "pedidos": []} for _ in range(20)]
        self.precargar_menu()
        self.cargar_datos()

    def precargar_menu(self):
        self.menu = [
            Plato(101, "Lomo de Cerdo al Carbon", 35000.0),
            Plato(102, "Punta de Anca", 42000.0),
            Plato(103, "Pechuga Gratinada", 28500.0),
            Plato(104, "Arroz de Camaron", 38000.0),
            Plato(105, "Filete de Robalo", 45000.0)
        ]

    def guardar_datos(self):
        try:
            with open("datos_restaurante.txt", "w") as f:
                for p in self.menu: f.write(f"PLA|{p.id}|{p.nombre}|{p.precio}|{1 if p.activo else 0}\n")
                for e in self.nomina: f.write(f"EMP|{e.id}|{e.nombre}|{e.cargo}|{e.salario}|{1 if e.activo else 0}\n")
                for pr in self.proveedores: f.write(f"PRO|{pr.id}|{pr.nombre}|{pr.nit}|{1 if pr.activo else 0}\n")
                for v in self.ventas: f.write(f"VEN|{v.id}|{v.total}|{v.tipo}|{v.mesa}|{v.resp}|{v.dia}|{v.mes}|{v.anio}\n")
                for c in self.compras: f.write(f"COM|{c.id}|{c.proveedor}|{c.desc}|{c.costo}|{c.dia}|{c.mes}|{c.anio}\n")
                for r in self.reservas: f.write(f"RES|{r.id}|{r.cliente}|{r.pax}|{r.fecha}|{r.nota}|{r.estado}\n")
                for h in self.pagos: f.write(f"PAG|{h.id_e}|{h.nombre}|{h.base}|{h.bono}|{h.dedu}|{h.total}|{h.mes}|{h.anio}\n")
            return True
        except: return False

    def cargar_datos(self):
        if not os.path.exists("datos_restaurante.txt"): return
        try:
            with open("datos_restaurante.txt", "r") as f:
                self.nomina, self.proveedores, self.ventas, self.compras, self.reservas, self.pagos = [],[],[],[],[],[]
                for linea in f:
                    p = linea.strip().split('|')
                    t = p[0]
                    if t == "PLA": self.menu.append(Plato(int(p[1]), p[2], float(p[3]), p[4]=="1"))
                    elif t == "EMP": self.nomina.append(Empleado(int(p[1]), p[2], p[3], float(p[4]), p[5]=="1"))
                    elif t == "PRO": self.proveedores.append(Proveedor(int(p[1]), p[2], p[3], p[4]=="1"))
                    elif t == "VEN": self.ventas.append(Venta(int(p[1]), float(p[2]), p[3], int(p[4]), p[5], int(p[6]), int(p[7]), int(p[8])))
                    elif t == "COM": self.compras.append(CompraInsumo(int(p[1]), p[2], p[3], float(p[4]), int(p[5]), int(p[6]), int(p[7])))
                    elif t == "RES": self.reservas.append(Reserva(int(p[1]), p[2], int(p[3]), p[4], p[5], p[6]))
                    elif t == "PAG": self.pagos.append(PagoNomina(int(p[1]), p[2], float(p[3]), float(p[4]), float(p[5]), float(p[6]), int(p[7]), int(p[8])))
        except: pass

# --- 3. INTERFAZ GRAFICA ---

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema ERP - Donde Siempre")
        self.geometry("1100x700")
        self.sistema = SistemaRestaurante()
        self.configure(bg="#f0f2f5")
        
        # Estilos
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", rowheight=25, font=('Segoe UI', 10))
        style.configure("TButton", font=('Segoe UI', 10, 'bold'))
        
        self.setup_layout()
        self.mostrar_dashboard()

    def setup_layout(self):
        # Panel Lateral
        self.sidebar = tk.Frame(self, bg="#2c3e50", width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="DONDE SIEMPRE", bg="#2c3e50", fg="white", font=("Segoe UI", 14, "bold"), pady=20).pack()

        btns = [
            ("Dashboard", self.mostrar_dashboard),
            ("Inventario/Carta", self.mostrar_inventario),
            ("RRHH y Nomina", self.mostrar_rrhh),
            ("Logística/Compras", self.mostrar_logistica),
            ("Ventas y Mesas", self.mostrar_ventas),
            ("Reservas", self.mostrar_reservas),
            ("Simulador", self.mostrar_simulador),
            ("Guardar Datos", self.guardar_todo)
        ]

        for text, cmd in btns:
            tk.Button(self.sidebar, text=text, command=cmd, bg="#34495e", fg="white", 
                      relief="flat", pady=10, font=("Segoe UI", 10), anchor="w", padx=20,
                      activebackground="#1abc9c", cursor="hand2").pack(fill="x", pady=1)

        # Area Principal
        self.main_area = tk.Frame(self, bg="white")
        self.main_area.pack(side="right", fill="both", expand=True, padx=20, pady=20)

    def limpiar_pantalla(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()

    def guardar_todo(self):
        if self.sistema.guardar_datos():
            messagebox.showinfo("Éxito", "Datos guardados correctamente.")
        else:
            messagebox.showerror("Error", "No se pudieron guardar los datos.")

    # --- VISTAS ---

    def mostrar_dashboard(self):
        self.limpiar_pantalla()
        tk.Label(self.main_area, text="Resumen Financiero", font=("Segoe UI", 18, "bold"), bg="white").pack(anchor="w", pady=(0, 20))
        
        container = tk.Frame(self.main_area, bg="white")
        container.pack(fill="x")

        ing = sum(v.total for v in self.sistema.ventas)
        com = sum(c.costo for c in self.sistema.compras)
        nom = sum(p.total for p in self.sistema.pagos)
        bal = ing - com - nom

        cards = [
            ("Ingresos Totales", f"${ing:,.2f}", "#27ae60"),
            ("Costos Insumos", f"${com:,.2f}", "#e67e22"),
            ("Gastos Nomina", f"${nom:,.2f}", "#e74c3c"),
            ("Balance Neto", f"${bal:,.2f}", "#2980b9")
        ]

        for i, (t, v, c) in enumerate(cards):
            card = tk.Frame(container, bg=c, padx=20, pady=20, width=200, height=120)
            card.grid(row=0, column=i, padx=10)
            card.grid_propagate(False)
            tk.Label(card, text=t, bg=c, fg="white", font=("Segoe UI", 10)).pack()
            tk.Label(card, text=v, bg=c, fg="white", font=("Segoe UI", 14, "bold")).pack(pady=10)

    def mostrar_inventario(self):
        self.limpiar_pantalla()
        tk.Label(self.main_area, text="Gestión de Carta de Platos", font=("Segoe UI", 16, "bold"), bg="white").pack(anchor="w")
        
        btn_frame = tk.Frame(self.main_area, bg="white")
        btn_frame.pack(fill="x", pady=10)
        
        tk.Button(btn_frame, text="+ Agregar Plato", command=self.dialogo_plato, bg="#1abc9c", fg="white").pack(side="left")

        cols = ("ID", "Nombre", "Precio", "Estado")
        tree = ttk.Treeview(self.main_area, columns=cols, show="headings")
        for col in cols: tree.heading(col, text=col)
        
        for p in self.sistema.menu:
            tree.insert("", "end", values=(p.id, p.nombre, f"${p.precio:,.2f}", "Activo" if p.activo else "Inactivo"))
        tree.pack(fill="both", expand=True)

    def dialogo_plato(self):
        try:
            id_p = simpledialog.askinteger("ID", "ID del plato:")
            nom = simpledialog.askstring("Nombre", "Nombre del plato:")
            pre = simpledialog.askfloat("Precio", "Precio de venta:")
            if id_p and nom and pre:
                self.sistema.menu.append(Plato(id_p, nom, pre))
                self.mostrar_inventario()
        except: pass

    def mostrar_rrhh(self):
        self.limpiar_pantalla()
        tk.Label(self.main_area, text="Recursos Humanos", font=("Segoe UI", 16, "bold"), bg="white").pack(anchor="w")
        
        btn_frame = tk.Frame(self.main_area, bg="white")
        btn_frame.pack(fill="x", pady=10)
        tk.Button(btn_frame, text="+ Nuevo Empleado", command=self.dialogo_empleado).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Liquidar Nomina", command=self.dialogo_nomina).pack(side="left")

        cols = ("ID", "Nombre", "Cargo", "Salario Base")
        tree = ttk.Treeview(self.main_area, columns=cols, show="headings")
        for col in cols: tree.heading(col, text=col)
        for e in self.sistema.nomina:
            tree.insert("", "end", values=(e.id, e.nombre, e.cargo, f"${e.salario:,.2f}"))
        tree.pack(fill="both", expand=True)

    def dialogo_empleado(self):
        try:
            id_e = simpledialog.askinteger("ID", "ID Empleado:")
            nom = simpledialog.askstring("Nombre", "Nombre Completo:")
            car = simpledialog.askstring("Cargo", "Cargo:")
            sal = simpledialog.askfloat("Salario", "Salario Base:")
            if id_e and nom and car and sal:
                self.sistema.nomina.append(Empleado(id_e, nom, car, sal))
                self.mostrar_rrhh()
        except: pass

    def dialogo_nomina(self):
        try:
            id_e = simpledialog.askinteger("Pago", "ID del Empleado a pagar:")
            emp = next((e for e in self.sistema.nomina if e.id == id_e), None)
            if not emp: return messagebox.showwarning("Error", "No encontrado")
            bono = simpledialog.askfloat("Bonos", "Monto de bonos:")
            dedu = simpledialog.askfloat("Deducciones", "Monto de deducciones:")
            _, m, a = obtener_fecha_actual()
            total = emp.salario + bono - dedu
            self.sistema.pagos.append(PagoNomina(emp.id, emp.nombre, emp.salario, bono, dedu, total, m, a))
            messagebox.showinfo("OK", f"Pagado: ${total:,.2f}")
        except: pass

    def mostrar_logistica(self):
        self.limpiar_pantalla()
        tk.Label(self.main_area, text="Proveedores y Compras", font=("Segoe UI", 16, "bold"), bg="white").pack(anchor="w")
        
        btn_frame = tk.Frame(self.main_area, bg="white")
        btn_frame.pack(fill="x", pady=10)
        tk.Button(btn_frame, text="+ Registrar Proveedor", command=self.dialogo_proveedor).pack(side="left", padx=5)
        tk.Button(btn_frame, text="+ Nueva Compra", command=self.dialogo_compra).pack(side="left")

        cols = ("ID", "Proveedor", "Costo", "Fecha", "Descripción")
        tree = ttk.Treeview(self.main_area, columns=cols, show="headings")
        for col in cols: tree.heading(col, text=col)
        for c in self.sistema.compras:
            tree.insert("", "end", values=(c.id, c.proveedor, f"${c.costo:,.2f}", f"{c.dia}/{c.mes}/{c.anio}", c.desc))
        tree.pack(fill="both", expand=True)

    def dialogo_proveedor(self):
        try:
            id_p = simpledialog.askinteger("Prov", "ID:")
            nom = simpledialog.askstring("Empresa", "Nombre de Empresa:")
            nit = simpledialog.askstring("NIT", "NIT:")
            if id_p and nom: self.sistema.proveedores.append(Proveedor(id_p, nom, nit))
        except: pass

    def dialogo_compra(self):
        try:
            prov = simpledialog.askstring("Proveedor", "Nombre del Proveedor:")
            desc = simpledialog.askstring("Desc", "Descripción de compra:")
            cost = simpledialog.askfloat("Costo", "Costo Total:")
            d, m, a = obtener_fecha_actual()
            self.sistema.compras.append(CompraInsumo(len(self.sistema.compras)+1, prov, desc, cost, d, m, a))
            self.mostrar_logistica()
        except: pass

    def mostrar_ventas(self):
        self.limpiar_pantalla()
        tk.Label(self.main_area, text="Atención a Mesas", font=("Segoe UI", 16, "bold"), bg="white").pack(anchor="w")
        
        grid_frame = tk.Frame(self.main_area, bg="white")
        grid_frame.pack(fill="both", expand=True, pady=10)

        for i in range(20):
            m = self.sistema.mesas[i]
            color = "#e74c3c" if m["ocupada"] else "#2ecc71"
            btn = tk.Button(grid_frame, text=f"MESA {i+1}\n{('Ocupada' if m['ocupada'] else 'Libre')}", 
                            bg=color, fg="white", width=12, height=4, font=("Segoe UI", 9, "bold"),
                            command=lambda idx=i: self.gestionar_mesa(idx))
            btn.grid(row=i//5, column=i%5, padx=10, pady=10)

    def gestionar_mesa(self, idx):
        m = self.sistema.mesas[idx]
        if not m["ocupada"]:
            if not any(e.cargo.lower() == "mesero" for e in self.sistema.nomina):
                return messagebox.showwarning("Aviso", "No hay meseros activos en RRHH.")
            resp = simpledialog.askstring("Apertura", "Nombre del mesero:")
            if resp:
                m["ocupada"] = True
                m["mesero"] = resp
                self.mostrar_ventas()
        else:
            op = messagebox.askyesno("Facturación", f"Atendida por {m['mesero']}\n¿Desea agregar pedido?")
            if op: # Agregar pedido
                id_p = simpledialog.askinteger("Pedido", "ID del plato:")
                cant = simpledialog.askinteger("Cantidad", "Cantidad:")
                plato = next((p for p in self.sistema.menu if p.id == id_p and p.activo), None)
                if plato:
                    for _ in range(cant): m["pedidos"].append(plato)
                    messagebox.showinfo("OK", "Pedido cargado.")
            else: # Facturar
                if not m["pedidos"]: 
                    m["ocupada"] = False
                    self.mostrar_ventas()
                    return
                total = sum(p.precio for p in m["pedidos"])
                d, ma, a = obtener_fecha_actual()
                self.sistema.ventas.append(Venta(len(self.sistema.ventas)+1, total, "Local", idx+1, m["mesero"], d, ma, a))
                m["ocupada"] = False
                m["pedidos"] = []
                messagebox.showinfo("FACTURA", f"Mesa {idx+1} Facturada\nTotal: ${total:,.2f}")
                self.mostrar_ventas()

    def mostrar_reservas(self):
        self.limpiar_pantalla()
        tk.Label(self.main_area, text="Control de Reservas", font=("Segoe UI", 16, "bold"), bg="white").pack(anchor="w")
        tk.Button(self.main_area, text="+ Crear Reserva", command=self.dialogo_reserva).pack(anchor="w", pady=10)
        
        cols = ("Cliente", "Personas", "Fecha", "Estado", "Notas")
        tree = ttk.Treeview(self.main_area, columns=cols, show="headings")
        for col in cols: tree.heading(col, text=col)
        for r in self.sistema.reservas:
            tree.insert("", "end", values=(r.cliente, r.pax, r.fecha, r.estado, r.nota))
        tree.pack(fill="both", expand=True)

    def dialogo_reserva(self):
        try:
            cli = simpledialog.askstring("Reserva", "Nombre Cliente:")
            pax = simpledialog.askinteger("Pax", "Número de personas:")
            fec = simpledialog.askstring("Fecha", "Fecha y Hora:")
            not_ = simpledialog.askstring("Nota", "Solicitud especial:")
            if cli and pax:
                self.sistema.reservas.append(Reserva(len(self.sistema.reservas)+1, cli, pax, fec, not_))
                self.mostrar_reservas()
        except: pass

    def mostrar_simulador(self):
        self.limpiar_pantalla()
        tk.Label(self.main_area, text="Simulador de Operación Dinámica", font=("Segoe UI", 16, "bold"), bg="white").pack(anchor="w")
        tk.Label(self.main_area, text="Proyecta el comportamiento del restaurante en base a números aleatorios.", bg="white").pack(anchor="w", pady=5)
        
        tk.Button(self.main_area, text="Ejecutar Simulación (Ingresar Días)", command=self.ejecutar_simulacion, bg="#9b59b6", fg="white", padx=20, pady=10).pack(pady=20)

    def ejecutar_simulacion(self):
        dias = simpledialog.askinteger("Simulador", "¿Cuántos días simular?")
        if not dias: return
        
        d, m, a = obtener_fecha_actual()
        for _ in range(dias):
            num_v = random.randint(5, 15)
            for _ in range(num_v):
                cant_p = random.randint(1, 4)
                total = sum(random.choice(self.sistema.menu).precio for _ in range(cant_p))
                self.sistema.ventas.append(Venta(len(self.sistema.ventas)+1, total, "Simulado", random.randint(1,20), "Bot", d, m, a))
            d += 1
            if d > 28: d=1; m+=1
            if m > 12: m=1; a+=1
        
        messagebox.showinfo("Listo", f"Simulación de {dias} días terminada. Los datos se reflejan en el Dashboard.")
        self.mostrar_dashboard()

def obtener_fecha_actual():
    now = datetime.datetime.now()
    return now.day, now.month, now.year

if __name__ == "__main__":
    app = App()
    app.mainloop()