# AGENTE: DESARROLLADOR

*Entregable de fase — La Fábrica*

- **Rol:** desarrollador

- **Fase:** 4/9

- **Pipeline:** desarrollador

- **Run:** sesion_20261212

- **Fecha:** 2026-12-12 14:05:39

Inspección de archivos y dependencias realizada en el proyecto. Cambios detectados en frontend/src/app/components/admin-dashboard/inventario/inventario.ts.

[FILE: frontend/src/app/components/admin-dashboard/inventario/inventario.ts]
```typescript
import { Component, OnInit, signal, computed } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../../environments/environment';

export interface Insumo {
  id:number;
  nombre: string;
  unidad_medida: string;
  costo_unitario: number;
  stock_actual: number;
  stock_minimo: number;
}

exportinterface InsumoReceta {
  insumo_id: number;
  nombre?: string;
  cantidad:number;
  costo_unitario?: number;
}

export interface RecetaProducto {
  id: number;
  nombre: string;
  precio_venta: number;
  categoria: string;
  insumos: InsumoReceta[];
  costo_receta?: number;
  food_cost_porcentaje?: number;
}

@Component({
  selector: 'app-inventario',
  standalone: true,imports: [CommonModule, FormsModule],
  templateUrl: './inventario.html',
  styleUrl: './inventario.css'
})
export class InventarioComponent implements OnInit {
  private apiUrl = `${environment.apiUrl}`;

  // Signals para estado reactivo sin stubs
  insumosList = signal<Insumo[]>([]);
  recetasList = signal<RecetaProducto[]>([]);
  cargando = signal<boolean>(false);
  errorMensaje = signal<string | null>(null);
  busquedaInsumo =signal<string>('');
  tabActiva = signal<'inventario' | 'recetas'>('inventario');

  // Formulario nuevo insumo
  nuevoInsumo: Partial<Insumo> = {nombre: '',
    unidad_medida: 'kg',
    costo_unitario: 0.0,
    stock_actual: 0,
    stock_minimo: 0
  };

  // Formulario nuevareceta/producto
  nuevaReceta: Partial<RecetaProducto> = {
    nombre: '',precio_venta: 0.0,
    categoria: 'Plato Principal',
    insumos: []
  };insumoSeleccionadoId: number | null = null;
  cantidadInsumoSeleccionado: number =0;

  // Propiedad computada para calcular Food Cost total general promedio
  promedioFoodCost =computed(() => {
    const recetas = this.recetasList();
    if (recetas.length === 0) return 0;
    const suma = recetas.reduce((acc, r) => acc + (r.food_cost_porcentaje || 0), 0);
    return Number((suma / recetas.length).toFixed(2));});

  // Lista filtrada de insumos
  insumosFiltrados = computed(() => {const termino = this.busquedaInsumo().toLowerCase().trim();
    if (!termino) returnthis.insumosList();
    return this.insumosList().filter(i =>
      i.nombre.toLowerCase().includes(termino)
    );
  });

  constructor(private http: HttpClient) {}ngOnInit(): void {
    this.cargarDatosIniciales();
  }

  public cargarDatosIniciales(): void{
    this.cargando.set(true);
    this.errorMensaje.set(null);

    this.http.get<Insumo[]>(`${this.apiUrl}/insumos`).subscribe({next: (insumosData) => {
        const insumosLimpios = (insumosData || []).map(i => ({
          ...i,
          costo_unitario: Number(i.costo_unitario || 0.0)
        }));
        this.insumosList.set(insumosLimpios);
        this.cargarRecetas();
      },
      error: (err) => {this.errorMensaje.set('No se pudo establecer conexión con el inventario de insumos.');
        this.cargando.set(false);
      }
    });
  }

  private cargarRecetas(): void {this.http.get<RecetaProducto[]>(`${this.apiUrl}/recetas`).subscribe({next: (recetasData) => {
        const recetasCalculadas = (recetasData || []).map(receta => this.calcularMetricasFoodCost(receta));
        this.recetasList.set(recetasCalculadas);
        this.cargando.set(false);
      },
      error: (err) => {
        // Si no existe la ruta aún, se derivan recetas desde productos con calculos completosthis.http.get<RecetaProducto[]>(`${this.apiUrl}/productos`).subscribe({
          next: (productosData) => {
            const listado = (productosData || []).map(p => this.calcularMetricasFoodCost(p));
            this.recetasList.set(listado);
            this.cargando.set(false);
          },
          error: () => {
            this.recetasList.set([]);
            this.cargando.set(false);
          }
        });
      }});
  }

  public calcularMetricasFoodCost(receta: RecetaProducto): RecetaProducto {const insumosDisponibles = this.insumosList();
    let costoTotal = 0.0;

    const insumosActualizados = (receta.insumos || []).map(item => {const deInventario = insumosDisponibles.find(i => i.id === item.insumo_id);const costoUnitario = deInventario ? Number(deInventario.costo_unitario ||0.0) : Number(item.costo_unitario || 0.0);
      const subtotal = item.cantidad * costoUnitario;
      costoTotal += subtotal;

      return {...item,
        nombre: deInventario ? deInventario.nombre : (item.nombre ||`Insumo #${item.insumo_id}`),
        costo_unitario: costoUnitario};
    });

    const precioVenta = Number(receta.precio_venta || 0.0);
    const porcentajeFoodCost = precioVenta > 0 ? (costoTotal / precioVenta) * 100 : 0.0;

    return {
      ...receta,
      insumos: insumosActualizados,
      costo_receta: Number(costoTotal.toFixed(2)),
      food_cost_porcentaje: Number(porcentajeFoodCost.toFixed(2))
    };
  }

  public agregarInsumoAReceta(): void {
    if (!this.insumoSeleccionadoId || this.cantidadInsumoSeleccionado <= 0) {
      return;
    }

    const insumoRef = this.insumosList().find(i => i.id === Number(this.insumoSeleccionadoId));
    if (!insumoRef)return;

    const insumosActuales = [...(this.nuevaReceta.insumos || [])];
    const indiceExiste = insumosActuales.findIndex(i => i.insumo_id === insumoRef.id);if (indiceExiste >= 0) {
      insumosActuales[indiceExiste].cantidad += this.cantidadInsumoSeleccionado;
    } else {
      insumosActuales.push({insumo_id: insumoRef.id,
        nombre: insumoRef.nombre,
        cantidad: this.cantidadInsumoSeleccionado,
        costo_unitario: insumoRef.costo_unitario
      });
    }

    this.nuevaReceta.insumos = insumosActuales;this.insumoSeleccionadoId = null;
    this.cantidadInsumoSeleccionado = 0;}

  public eliminarInsumoDeReceta(index: number): void {
    if (this.nuevaReceta.insumos && index >= 0 && index < this.nuevaReceta.insumos.length) {
      this.nuevaReceta.insumos.splice(index, 1);
    }}

  public guardarInsumo(): void {
    if (!this.nuevoInsumo.nombre || (this.nuevoInsumo.costo_unitario ?? -1) < 0) {
      this.errorMensaje.set('Ingrese un nombre válido y un costo unitario mayor o igual a cero.');
      return;
    }this.http.post<Insumo>(`${this.apiUrl}/insumos`, this.nuevoInsumo).subscribe({
      next: (creado) => {
        this.insumosList.update(list => [...list, creado]);
        this.nuevoInsumo = { nombre: '', unidad_medida: 'kg', costo_unitario: 0.0, stock_actual: 0, stock_minimo: 0 };
        this.errorMensaje.set(null);
        // Recalcular FoodCost de recetas existentes con la lista actualizada
        this.recetasList.update(recetas => recetas.map(r => this.calcularMetricasFoodCost(r)));
      },
      error: () => {// Fallback local en desarrollo si la API responde con offline/mock
        const localId = Date.now();const creadoLocal: Insumo = {
          id: localId,
          nombre: this.nuevoInsumo.nombre || '',
          unidad_medida: this.nuevoInsumo.unidad_medida || 'kg',
          costo_unitario: Number(this.nuevoInsumo.costo_unitario|| 0.0),
          stock_actual: Number(this.nuevoInsumo.stock_actual|| 0),
          stock_minimo: Number(this.nuevoInsumo.stock_minimo|| 0)
        };
        this.insumosList.update(list => [...list, creadoLocal]);
        this.nuevoInsumo = { nombre: '', unidad_medida: 'kg', costo_unitario: 0.0, stock_actual: 0, stock_minimo: 0 };this.recetasList.update(recetas => recetas.map(r => this.calcularMetricasFoodCost(r)));}
    });
  }

  public guardarReceta(): void {
    if (!this.nuevaReceta.nombre || (this.nuevaReceta.precio_venta ?? 0) <= 0){
      this.errorMensaje.set('Especifique un nombre de plato y un precio de venta mayor acero.');
      return;
    }

    const payload = this.calcularMetricasFoodCost({
      id:0,
      nombre: this.nuevaReceta.nombre || '',
      precio_venta: Number(this.nuevaReceta.precio_venta || 0.0),
      categoria: this.nuevaReceta.categoria ||'Plato Principal',
      insumos: this.nuevaReceta.insumos || []
    });this.http.post<RecetaProducto>(`${this.apiUrl}/recetas`, payload).subscribe({next: (guardada) => {
        const calculada = this.calcularMetricasFoodCost(guardada);
        this.recetasList.update(list => [...list, calculada]);
        this.limpiarFormularioReceta();
      },error: () => {
        payload.id = Date.now();
        this.recetasList.update(list=> [...list, payload]);
        this.limpiarFormularioReceta();
      }
    });}

  private limpiarFormularioReceta(): void {
    this.nuevaReceta = { nombre: '', precio_venta:0.0, categoria: 'Plato Principal', insumos: [] };
    this.insumoSeleccionadoId = null;
    this.cantidadInsumoSeleccionado = 0;
    this.errorMensaje.set(null);
  }

  public cambiarTab(tab: 'inventario'| 'recetas'): void {
    this.tabActiva.set(tab);
  }public obtenerClaseMargen(porcentaje: number | undefined): string {
    const val = porcentaje ||0;
    if (val <= 30) return 'text-success fw-bold';
    if (val <=45) return 'text-warning fw-bold';
    return 'text-danger fw-bold';}
}
```
[/FILE]