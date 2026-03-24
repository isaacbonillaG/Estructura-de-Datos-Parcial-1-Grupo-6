#include <iostream>
#include <vector>
#include <string>
#include <fstream>
#include <iomanip>
#include <ctime>
#include <algorithm>
#include <sstream>
#include <cstdlib> 

using namespace std;

// --- ESTRUCTURAS ---

struct Plato {
    int id;
    string nombre;
    double precioVenta;
    bool activo;
};

struct Proveedor {
    int id;
    string nombre;
    string nit;
    bool activo;
};

struct CompraInsumo {
    int id;
    string nombreProveedor;
    string descripcion;
    double costoTotal;
    int dia, mes, anio;
};

struct Empleado {
    int id;
    string nombre;
    string cargo;
    double salarioBase;
    bool activo;
};

struct PagoNomina {
    int idEmpleado;
    string nombre;
    double salarioBase;
    double bonificaciones;
    double deducciones;
    double totalPagado;
    int mes, anio;
};

struct VentaFinalizada {
    int id;
    double total;
    string tipo;       
    int numeroMesa;    
    string responsable; 
    int dia, mes, anio;
};

struct MesaActiva {
    int numeroMesa;
    string nombreMesero;
    vector<Plato> platosPedidos;
    bool ocupada;
};

struct Reserva {
    int id;
    string nombreCliente;
    int numPersonas;
    string fechaHora;
    int mesaAsignada;
    string solicitudEspecial;
    string estado; 
};

// --- VECTORES ---
vector<Plato> menu;
vector<Empleado> nomina;
vector<PagoNomina> historialPagos;
vector<Proveedor> proveedores;
vector<CompraInsumo> historialCompras;
vector<VentaFinalizada> historialVentas;
vector<Reserva> listaReservas;
vector<MesaActiva> mesas(20); 

// --- FUNCION DE APOYO ---

void obtenerFechaActual(int &d, int &m, int &a) {
    time_t now = time(0);
    tm *ltm = localtime(&now);
    d = ltm->tm_mday; m = 1 + ltm->tm_mon; a = 1900 + ltm->tm_year;
}

void precargarMenuAutentico() {
    if (menu.empty()) {
        menu.push_back({101, "Lomo de Cerdo al Carbon", 35000.00, true});
        menu.push_back({102, "Punta de Anca (Corte Grueso)", 42000.00, true});
        menu.push_back({103, "Pechuga Gratinada", 28500.00, true});
        menu.push_back({104, "Arroz de Camaron Especial", 38000.00, true});
        menu.push_back({105, "Filete de Robalo al Ajillo", 45000.00, true});
    }
}

bool existeCargoActivo(string cargoBuscado) {
    string busqueda = cargoBuscado;
    transform(busqueda.begin(), busqueda.end(), busqueda.begin(), ::tolower);
    for (const auto& e : nomina) {
        string c = e.cargo;
        transform(c.begin(), c.end(), c.begin(), ::tolower);
        if (e.activo && (c == busqueda || (busqueda == "mensajero" && (c == "domiciliario" || c == "mensajero")))) return true;
    }
    return false;
}

// --- PERSISTENCIA DE DATOS ---

void guardarDatos() {
    ofstream archivo("datos_restaurante.txt");
    if (!archivo) return;
    archivo << fixed << setprecision(2);
    for (const auto& p : menu) archivo << "PLA|" << p.id << "|" << p.nombre << "|" << p.precioVenta << "|" << p.activo << "\n";
    for (const auto& e : nomina) archivo << "EMP|" << e.id << "|" << e.nombre << "|" << e.cargo << "|" << e.salarioBase << "|" << e.activo << "\n";
    for (const auto& p : proveedores) archivo << "PRO|" << p.id << "|" << p.nombre << "|" << p.nit << "|" << p.activo << "\n";
    for (const auto& v : historialVentas) archivo << "VEN|" << v.id << "|" << v.total << "|" << v.tipo << "|" << v.numeroMesa << "|" << v.responsable << "|" << v.dia << "|" << v.mes << "|" << v.anio << "\n";
    for (const auto& c : historialCompras) archivo << "COM|" << c.id << "|" << c.nombreProveedor << "|" << c.descripcion << "|" << c.costoTotal << "|" << c.dia << "|" << c.mes << "|" << c.anio << "\n";
    for (const auto& r : listaReservas) archivo << "RES|" << r.id << "|" << r.nombreCliente << "|" << r.numPersonas << "|" << r.fechaHora << "|" << r.mesaAsignada << "|" << r.solicitudEspecial << "|" << r.estado << "\n";
    for (const auto& h : historialPagos) archivo << "PAG|" << h.idEmpleado << "|" << h.nombre << "|" << h.salarioBase << "|" << h.bonificaciones << "|" << h.deducciones << "|" << h.totalPagado << "|" << h.mes << "|" << h.anio << "\n";
    archivo.close();
    cout << "\n[OK] Datos guardados exitosamente.\n";
}

void cargarDatos() {
    ifstream archivo("datos_restaurante.txt");
    if (!archivo) return;
    string linea;
    menu.clear(); nomina.clear(); proveedores.clear(); historialVentas.clear(); historialCompras.clear(); listaReservas.clear(); historialPagos.clear();
    while (getline(archivo, linea)) {
        stringstream ss(linea);
        string tipo, t1, t2, t3, t4, t5, t6, t7, t8, t9;
        getline(ss, tipo, '|');
        if (tipo == "PLA") {
            getline(ss,t1,'|');getline(ss,t2,'|');getline(ss,t3,'|');getline(ss,t4,'|');
            menu.push_back({stoi(t1), t2, stod(t3), t4 == "1"});
        } else if (tipo == "EMP") {
            getline(ss,t1,'|');getline(ss,t2,'|');getline(ss,t3,'|');getline(ss,t4,'|');getline(ss,t5,'|');
            nomina.push_back({stoi(t1), t2, t3, stod(t4), t5 == "1"});
        } else if (tipo == "PRO") {
            getline(ss,t1,'|');getline(ss,t2,'|');getline(ss,t3,'|');getline(ss,t4,'|');
            proveedores.push_back({stoi(t1), t2, t3, t4 == "1"});
        } else if (tipo == "VEN") {
            getline(ss,t1,'|');getline(ss,t2,'|');getline(ss,t3,'|');getline(ss,t4,'|');getline(ss,t5,'|');getline(ss,t6,'|');getline(ss,t7,'|');getline(ss,t8,'|');
            historialVentas.push_back({stoi(t1), stod(t2), t3, stoi(t4), t5, stoi(t6), stoi(t7), stoi(t8)});
        } else if (tipo == "COM") {
            getline(ss,t1,'|');getline(ss,t2,'|');getline(ss,t3,'|');getline(ss,t4,'|');getline(ss,t5,'|');getline(ss,t6,'|');getline(ss,t7,'|');
            historialCompras.push_back({stoi(t1), t2, t3, stod(t4), stoi(t5), stoi(t6), stoi(t7)});
        } else if (tipo == "RES") {
            getline(ss,t1,'|');getline(ss,t2,'|');getline(ss,t3,'|');getline(ss,t4,'|');getline(ss,t5,'|');getline(ss,t6,'|');getline(ss,t7,'|');
            listaReservas.push_back({stoi(t1), t2, stoi(t3), t4, stoi(t5), t6, t7});
        } else if (tipo == "PAG") {
            getline(ss,t1,'|');getline(ss,t2,'|');getline(ss,t3,'|');getline(ss,t4,'|');getline(ss,t5,'|');getline(ss,t6,'|');getline(ss,t7,'|');getline(ss,t8,'|');
            historialPagos.push_back({stoi(t1), t2, stod(t3), stod(t4), stod(t5), stod(t6), stoi(t7), stoi(t8)});
        }
    }
    archivo.close();
    cout << "\n[OK] Datos cargados exitosamente.\n";
}

// --- 5. MODULOS DE GESTION ---

void moduloInventario() {
    int op;
    cout << "\n--- CARTA DE PLATOS ---";
    cout << "\n1. Agregar Plato\n2. Listar\n3. Inactivar\nOpcion: "; cin >> op;
    if (op == 1) {
        Plato p; cout << "ID: "; cin >> p.id; cout << "Nombre: "; cin.ignore(); getline(cin, p.nombre);
        cout << "Precio: "; cin >> p.precioVenta; p.activo = true; menu.push_back(p);
    } else if (op == 2) {
        for (const auto& p : menu) if(p.activo) cout << p.id << ". " << p.nombre << " $" << p.precioVenta << endl;
    } else if (op == 3) {
        int id; cout << "ID: "; cin >> id;
        for (auto& p : menu) if(p.id == id) p.activo = false;
    }
}

void moduloRRHH() {
    int op;
    cout << "\n--- EMPLEADOS Y NOMINA ---";
    cout << "\n1. Registro Empleado\n2. Listar\n3. Liquidar Nomina\nOpcion: "; cin >> op;
    if (op == 1) {
        Empleado e; cout << "ID: "; cin >> e.id; cout << "Nombre: "; cin.ignore(); getline(cin, e.nombre);
        cout << "Cargo (Mesero/Mensajero): "; getline(cin, e.cargo); cout << "Salario: "; cin >> e.salarioBase; e.activo = true; nomina.push_back(e);
    } else if (op == 2) {
        for (const auto& e : nomina) cout << e.id << ". " << e.nombre << " (" << e.cargo << ") [" << (e.activo?"A":"I") << "]\n";
    } else if (op == 3) {
        int id; cout << "ID: "; cin >> id;
        for (auto& e : nomina) if(e.id == id && e.activo) {
            double b, d; cout << "Bonos: "; cin >> b; cout << "Deducciones: "; cin >> d;
            int df, mf, af; obtenerFechaActual(df, mf, af);
            historialPagos.push_back({e.id, e.nombre, e.salarioBase, b, d, e.salarioBase + b - d, mf, af});
            cout << "[OK] Pagado.\n"; break;
        }
    }
}

void moduloLogistica() {
    int op;
    cout << "\n--- PROVEEDORES Y PEDIDOS ---";
    cout << "\n1. Registrar Proveedor\n2. Listar Proveedores\n3. Registrar Compra Insumos\n4. Ver Historial Compras\nOpcion: "; cin >> op;
    if (op == 1) {
        Proveedor p; cout << "ID: "; cin >> p.id; cout << "Empresa: "; cin.ignore(); getline(cin, p.nombre);
        cout << "NIT: "; getline(cin, p.nit); p.activo = true; proveedores.push_back(p);
    } else if (op == 2) {
        for (const auto& p : proveedores) cout << p.id << ". " << p.nombre << " NIT: " << p.nit << endl;
    } else if (op == 3) {
        if(proveedores.empty()) { cout << "No hay proveedores.\n"; return; }
        CompraInsumo c; cout << "ID Compra: "; cin >> c.id;
        cout << "Nombre Proveedor: "; cin.ignore(); getline(cin, c.nombreProveedor);
        cout << "Descripcion: "; getline(cin, c.descripcion);
        cout << "Costo Total: "; cin >> c.costoTotal;
        obtenerFechaActual(c.dia, c.mes, c.anio); historialCompras.push_back(c);
    } else if (op == 4) {
        for (const auto& c : historialCompras) cout << c.dia << "/" << c.mes << " | " << c.nombreProveedor << " | $" << c.costoTotal << " | " << c.descripcion << endl;
    }
}

void moduloReservas() {
    int op;
    cout << "\n--- RESERVAS ---";
    cout << "\n1. Nueva Reserva\n2. Listar\n3. Gestionar Estado\nOpcion: "; cin >> op;
    if (op == 1) {
        Reserva r; r.id = listaReservas.size() + 1;
        cout << "Cliente: "; cin.ignore(); getline(cin, r.nombreCliente);
        cout << "Pax: "; cin >> r.numPersonas; cout << "Fecha: "; cin.ignore(); getline(cin, r.fechaHora);
        cout << "Solicitud: "; getline(cin, r.solicitudEspecial);
        r.estado = "Pendiente"; listaReservas.push_back(r);
    } else if (op == 2) {
        for (const auto& r : listaReservas) cout << r.id << ". " << r.nombreCliente << " (" << r.fechaHora << ") - " << r.estado << endl;
    } else if (op == 3) {
        int id; cout << "ID: "; cin >> id;
        for (auto& r : listaReservas) if(r.id == id) { cout << "Estado: "; cin.ignore(); getline(cin, r.estado); break; }
    }
}

void gestionarMesas() {
    if (!existeCargoActivo("mesero")) { cout << "\n[!] No hay meseros disponibles.\n"; return; }
    int nMesa; cout << "Mesa (1-20): "; cin >> nMesa;
    if (nMesa < 1 || nMesa > 20) return;
    MesaActiva &m = mesas[nMesa-1];
    int op;
    do {
        cout << "\n--- MESA " << nMesa << " [" << (m.ocupada?"OCUPADA":"LIBRE") << "] ---";
        cout << "\n1. Abrir Mesa\n2. Pedir Platos (Con Cantidad)\n3. Facturar\n0. Volver\nOpcion: "; cin >> op;
        if (op == 1) { cout << "Mesero: "; cin.ignore(); getline(cin, m.nombreMesero); m.ocupada = true;
        } else if (op == 2 && m.ocupada) {
            for(auto p : menu) if(p.activo) cout << "[" << p.id << "] " << p.nombre << " $" << p.precioVenta << endl;
            int idp, cant; cout << "ID del plato: "; cin >> idp; cout << "Cantidad: "; cin >> cant;
            for(auto p : menu) if(p.id == idp && p.activo) { for(int i=0; i<cant; i++) m.platosPedidos.push_back(p); break; }
        } else if (op == 3 && m.ocupada && !m.platosPedidos.empty()) {
            double tot = 0; for(auto p : m.platosPedidos) tot += p.precioVenta;
            int d, ma, a; obtenerFechaActual(d, ma, a);
            historialVentas.push_back({(int)historialVentas.size()+1, tot, "Local", nMesa, m.nombreMesero, d, ma, a});
            m.ocupada = false; m.platosPedidos.clear(); cout << "Facturado: $" << tot << endl; op = 0;
        }
    } while (op != 0);
}

void moduloSimulacion() {
    int dias; cout << "\n--- SIMULADOR ---";
    cout << "\nDias a simular: "; cin >> dias;
    if (menu.empty()) return;
    int d, m, a; obtenerFechaActual(d, m, a);
    for (int i = 0; i < dias; i++) {
        int mesasHoy = rand() % 10 + 5;
        for (int j = 0; j < mesasHoy; j++) {
            double total = 0; int cantP = rand() % 4 + 1;
            for (int k = 0; k < cantP; k++) total += menu[rand() % menu.size()].precioVenta;
            historialVentas.push_back({(int)historialVentas.size()+1, total, "Simulado", (rand()%20)+1, "Sistema", d, m, a});
        }
        if(!proveedores.empty() && rand()%2 == 0) {
            historialCompras.push_back({(int)historialCompras.size()+1, proveedores[0].nombre, "Insumos Sim", (rand()%200+50)*1000.0, d, m, a});
        }
        d++; if(d > 28) { d=1; m++; } if(m > 12) { m=1; a++; }
    }
    cout << "[OK] Simulacion completada.\n";
}

void mostrarDashboard() {
    double ing = 0, com = 0, nom = 0;
    for(auto v : historialVentas) ing += v.total;
    for(auto c : historialCompras) com += c.costoTotal;
    for(auto p : historialPagos) nom += p.totalPagado;
    cout << "\n===========================================";
    cout << "\n   FINANZAS 'DONDE SIEMPRE'";
    cout << "\n===========================================";
    cout << "\n (+) Ingresos: $" << fixed << setprecision(2) << ing;
    cout << "\n (-) Compras:  $" << com;
    cout << "\n (-) Nomina:   $" << nom;
    cout << "\n (=) BALANCE:  $" << ing - com - nom;
    cout << "\n===========================================\n";
}

// --- 6. MAIN ---

int main() {
    srand(time(0));
    precargarMenuAutentico();
    cout << "Desea cargar datos guardados?\n1. Si (desde archivo)\n2. No (vacio)\nOpcion: ";
    int ini; cin >> ini; if (ini == 1) cargarDatos();
    int op;
    do {
        cout << "\n--- DONDE SIEMPRE - MENU PRINCIPAL ---";
        cout << "\n1. Inventario (Carta de Platos)";
        cout << "\n2. Empleados y Nomina";
        cout << "\n3. Proveedores o Compras";
        cout << "\n4. Ventas";
        cout << "\n5. Reservas";
        cout << "\n6. Simulacion de Tiempo";
        cout << "\n7. Dashboard Analitico";
        cout << "\n8. Guardar Datos";
        cout << "\n0. Salir\nOpcion: "; cin >> op;
        switch(op) {
            case 1: moduloInventario(); break;
            case 2: moduloRRHH(); break;
            case 3: moduloLogistica(); break;
            case 4: gestionarMesas(); break;
            case 5: moduloReservas(); break;
            case 6: moduloSimulacion(); break;
            case 7: mostrarDashboard(); break;
            case 8: guardarDatos(); break;
        }
    } while (op != 0);
    return 0;
}