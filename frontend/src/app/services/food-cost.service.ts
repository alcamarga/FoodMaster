import { Injectable, inject, signal, computed } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, tap, catchError, of } from 'rxjs';
import { environment } from '../../environments/environment';

export interface InsumoReceta {
  id: number;
  nombre: string;
  cantidad: number;
  unidadMedida: string;
  costoUnitario: number;
  subtotalCosto: number;
}

export interface RecetaProducto {
  id: number;
  nombre: string;
  precioVenta: number;
  insumos: InsumoReceta[];
  costoReceta: number;
  foodCostPorcentaje: number;
  margenGananciaPorcentaje: number;
  margenBrutoMoneda: number;
  estadoMargen: 'OPTIMO' | 'ACEPTABLE' | 'CRITICO';
}

@Injectable({
  providedIn: 'root',
})
export class FoodCostService {
  private http = inject(HttpClient);
  private apiUrl = `${environment.apiUrl}/recetas`;

  // Signals para gestión reactiva de estado
  readonly recetasSignal = signal<RecetaProducto[]>([]);
  readonly recetaSeleccionadaSignal = signal<RecetaProducto | null>(null);
  readonly cargandoSignal = signal<boolean>(false);
  readonly errorSignal = signal<string | null>(null);

  // Computados derivados para métricas del panel de rentabilidad
  readonly totalRecetas = computed(() => this.recetasSignal().length);

  readonly promedioFoodCost = computed(() => {
    const recetas = this.recetasSignal();
    if (recetas.length === 0) return 0;
    const suma = recetas.reduce((acc, r) => acc + r.foodCostPorcentaje, 0);
    return Math.round((suma / recetas.length) * 100) / 100;
  });

  readonly recetasAlertadasCount = computed(() => {
    return this.recetasSignal().filter((r) => r.foodCostPorcentaje > 35).length;
  });

  /**
   * Realiza el cálculo determinista de costo_receta y food_cost_porcentaje.
   * Reglas del contrato:
   * costo_receta = sum(cantidad_insumo * costo_unitario)
   * food_cost_porcentaje = (costo_receta / precio_venta) * 100
   * Si costo_unitario no está presente, se asume 0.0.
   */
  calcularFoodCostLocal(precioVenta: number, insumos: Array<{ cantidad: number; costoUnitario?: number }>): {
    costoReceta: number;
    foodCostPorcentaje: number;
    margenGananciaPorcentaje: number;
    margenBrutoMoneda: number;
    estadoMargen: 'OPTIMO' | 'ACEPTABLE' | 'CRITICO';
  } {
    const costoReceta = insumos.reduce((acc, item) => {
      const costo = item.costoUnitario && item.costoUnitario > 0 ? item.costoUnitario : 0.0;
      return acc + item.cantidad * costo;
    }, 0);

    const foodCostPorcentaje = precioVenta > 0 ? (costoReceta / precioVenta) * 100 : 0.0;
    const margenGananciaPorcentaje = precioVenta > 0 ? 100 - foodCostPorcentaje : 0.0;
    const margenBrutoMoneda = Math.max(0, precioVenta - costoReceta);

    let estadoMargen: 'OPTIMO' | 'ACEPTABLE' | 'CRITICO' = 'OPTIMO';
    if (foodCostPorcentaje > 35) {
      estadoMargen = 'CRITICO';
    } else if (foodCostPorcentaje > 30) {
      estadoMargen = 'ACEPTABLE';
    }

    return {
      costoReceta: Math.round(costoReceta * 100) / 100,
      foodCostPorcentaje: Math.round(foodCostPorcentaje * 100) / 100,
      margenGananciaPorcentaje: Math.round(margenGananciaPorcentaje * 100) / 100,
      margenBrutoMoneda: Math.round(margenBrutoMoneda * 100) / 100,
      estadoMargen,
    };
  }

  /**
   * Obtiene la lista de recetas desde la API REST e inyecta los cálculos actualizados.
   */
  cargarRecetas(): Observable<RecetaProducto[]> {
    this.cargandoSignal.set(true);
    this.errorSignal.set(null);

    return this.http.get<RecetaProducto[]>(this.apiUrl).pipe(
      tap((recetas) => {
        const procesadas = recetas.map((r) => {
          const calc = this.calcularFoodCostLocal(r.precioVenta, r.insumos);
          return {
            ...r,
            costoReceta: calc.costoReceta,
            foodCostPorcentaje: calc.foodCostPorcentaje,
            margenGananciaPorcentaje: calc.margenGananciaPorcentaje,
            margenBrutoMoneda: calc.margenBrutoMoneda,
            estadoMargen: calc.estadoMargen,
          };
        });
        this.recetasSignal.set(procesadas);
        this.cargandoSignal.set(false);
      }),
      catchError(() => {
        this.errorSignal.set('Error al cargar la lista de recetas e insumos');
        this.cargandoSignal.set(false);
        return of([]);
      })
    );
  }

  /**
   * Selecciona una receta específica para detallar su desglose de costo en pantalla.
   */
  seleccionarReceta(receta: RecetaProducto): void {
    this.recetaSeleccionadaSignal.set(receta);
  }
}
