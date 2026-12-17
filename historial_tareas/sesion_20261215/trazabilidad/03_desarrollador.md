# AGENTE: DESARROLLADOR

*Entregable de fase — La Fábrica*

- **Rol:** desarrollador

- **Fase:** 4/9

- **Pipeline:** desarrollador

- **Run:** sesion_20261215

- **Fecha:** 2026-12-15 12:11:18

[FILE: servicios/costos_service.py]
# FoodMaster - servicios/costos_service.py
# © 2026 FoodMaster. Todos los derechos reservados.
# Servicio de cálculo de costos y rentabilidad para recetas de cocina.

from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Dict, List


class CostosService:
    """Servicio de cálculo de costos y rentabilidad para recetas de cocina."""

    @staticmethod
    def calcular_costo_receta(insumos_receta: List[Dict[str, Any]]) -> float:
        """Suma el costo total de producción de un plato.

        Fórmula: costo_receta = sum(cantidad_insumo * costo_unitario)

        :param insumos_receta: Lista de diccionarios con 'cantidad' y 'costo_unitario'.
        :return: Costo total redondeado a 2 decimales.
        """
        if not isinstance(insumos_receta, list):
            raise TypeError("insumos_receta debe ser una lista de diccionarios")

        total = Decimal('0.00')

        for insumo in insumos_receta:
            if not isinstance(insumo, dict):
                continue
            cantidad = Decimal(str(insumo.get('cantidad', 0)))
            costo_unitario = Decimal(str(insumo.get('costo_unitario', 0.0)))
            total += cantidad * costo_unitario

        return float(total.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

    @staticmethod
    def procesar_rentabilidad_producto(
        costo_receta: float,
        precio_venta: float
    ) -> Dict[str, Any]:
        """Calcula el margen de rentabilidad de un producto.

        :param costo_receta: Costo total de producción del plato.
        :param precio_venta: Precio de venta al público.
        :return: Diccionario con margen bruto, porcentaje de rentabilidad y estado.
        """
        if precio_venta <= 0:
            raise ValueError("precio_venta debe ser mayor a cero")

        costo = Decimal(str(costo_receta))
        venta = Decimal(str(precio_venta))

        margen_bruto = venta - costo
        porcentaje_rentabilidad = (margen_bruto / venta) * 100

        if porcentaje_rentabilidad >= 30:
            estado = "rentable"
        elif porcentaje_rentabilidad >= 15:
            estado = "aceptable"
        else:
            estado = "no_rentable"

        return {
            "costo_receta": float(costo.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            "precio_venta": float(venta.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            "margen_bruto": float(margen_bruto.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            "porcentaje_rentabilidad": float(porcentaje_rentabilidad.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            "estado": estado,
        }
[/FILE]

[FILE: costos_service.py]
```
# FoodMaster - servicios/costos_service.py
# © 2026 FoodMaster. Todos los derechos reservados.
# Servicio de cálculo de costos y rentabilidad para recetas de cocina.

from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Dict, List


class CostosService:
    """Servicio de cálculo de costos y rentabilidad para recetas de cocina."""

    @staticmethod
    def calcular_costo_receta(insumos_receta: List[Dict[str, Any]]) -> float:
        """Suma el costo total de producción de un plato.

        Fórmula: costo_receta = sum(cantidad_insumo * costo_unitario)

        :param insumos_receta: Lista de diccionarios con 'cantidad' y 'costo_unitario'.
        :return: Costo total redondeado a 2 decimales.
        """
        if not isinstance(insumos_receta, list):
            raise TypeError("insumos_receta debe ser una lista de diccionarios")

        total = Decimal('0.00')

        for insumo in insumos_receta:
            if not isinstance(insumo, dict):
                continue
            cantidad = Decimal(str(insumo.get('cantidad', 0)))
            costo_unitario = Decimal(str(insumo.get('costo_unitario', 0.0)))
            total += cantidad * costo_unitario

        return float(total.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

    @staticmethod
    def calcular_porcentaje_food_cost(costo_total: float, precio_venta: float) -> float:
        """Calcula el porcentaje de food cost sobre el precio de venta.

        Fórmula: food_cost % = (costo_total / precio_venta) * 100

        :param costo_total: Costo total de producción del plato.
        :param precio_venta: Precio de venta al público.
        :return: Porcentaje redondeado a 2 decimales. Retorna 0.0 si precio_venta <= 0.
        """
        if precio_venta <= 0:
            return 0.0

        porcentaje = (Decimal(str(costo_total)) / Decimal(str(precio_venta))) * Decimal('100')
        return float(porcentaje.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

    @staticmethod
    def procesar_rentabilidad_producto(
        insumos_receta: List[Dict[str, Any]],
        precio_venta: float
    ) -> Dict[str, Any]:
        """Procesa la rentabilidad completa de un producto.

        Combina el cálculo de costo de receta, porcentaje de food cost y
        margen de utilidad en un único resultado estructurado.

        :param insumos_receta: Lista de insumos con cantidad y costo unitario.
        :param precio_venta: Precio de venta del producto.
        :return: Diccionario con costo_total, food_cost_porcentaje, margen_utilidad y estado_rentabilidad.
        """
        if not isinstance(insumos_receta, list):
            raise TypeError("insumos_receta debe ser una lista de diccionarios")

        if precio_venta <= 0:
            raise ValueError("precio_venta debe ser mayor a cero")

        costo_total = CostosService.calcular_costo_receta(insumos_receta)
        food_cost_porcentaje = CostosService.calcular_porcentaje_food_cost(costo_total, precio_venta)
        margen_utilidad = float(
            (Decimal(str(precio_venta)) - Decimal(str(costo_total))).quantize(
                Decimal('0.01'), rounding=ROUND_HALF_UP
            )
        )

        if food_cost_porcentaje <= 30.0:
            estado_rentabilidad = "Óptimo"
        elif food_cost_porcentaje <= 35.0:
            estado_rentabilidad = "Aceptable"
        else:
            estado_rentabilidad = "Riesgo"

        return {
            "costo_total": costo_total,
            "food_cost_porcentaje": food_cost_porcentaje,
            "margen_utilidad": margen_utilidad,
            "estado_rentabilidad": estado_rentabilidad
        }
```
[/FILE]

[FILE: inventario.ts]
```
// FoodMaster - frontend/src/app/components/admin-dashboard/inventario/inventario.ts
// © 2026 FoodMaster. Todos los derechos reservados.
import { Component, OnInit, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../../environments/environment';

export interface Insumo {
  id: number;
  nombre: string;
  cantidad: number;
  unidad: string;
  precio: number;
  stock_minimo: number;
}

export interface InsumoPayload {
  nombre: string;
  cantidad: number;
  unidad: string;
  precio: number;
  stock_minimo: number;
}

@Component({
  selector: 'app-inventario',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './inventario.html',
  styleUrls: ['./inventario.css']
})
export class InventarioComponent implements OnInit {
  insumos = signal<Insumo[]>([]);
  cargando = signal<boolean>(false);
  mensajeExito = signal<string | null>(null);
  mensajeError = signal<string | null>(null);

  mostrarFormulario = false;
  editandoId: number | null = null;

  unidades: string[] = ['gr', 'ml', 'und', 'oz', 'lb', 'kg'];

  nuevoInsumo: InsumoPayload = {
    nombre: '',
    cantidad: 0,
    unidad: 'gr',
    precio: 0,
    stock_minimo: 0
  };

  edicion: Partial<Insumo> = {};

  private apiUrl = `${environment.apiUrl}/insumos`;

  constructor(private http: HttpClient) { }

  ngOnInit(): void {
    this.cargarInsumos();
  }

  cargarInsumos(): void {
    this.cargando.set(true);
    this.limpiarMensajes();

    this.http.get<Insumo[]>(this.apiUrl).subscribe({
      next: (data) => {
        this.insumos.set(data);
        this.cargando.set(false);
      },
      error: () => {
        this.mensajeError.set('Error al conectar con el servidor');
        this.cargando.set(false);
      }
    });
  }

  toggleFormulario(): void {
    this.mostrarFormulario = !this.mostrarFormulario;
    this.limpiarMensajes();
  }

  limpiarMensajes(): void {
    this.mensajeExito.set(null);
    this.mensajeError.set(null);
  }

  resetFormulario(): void {
    this.nuevoInsumo = {
      nombre: '',
      cantidad: 0,
      unidad: 'gr',
      precio: 0,
      stock_minimo: 0
    };
    this.edicion = {};
    this.editandoId = null;
  }

  agregarInsumo(): void {
    this.limpiarMensajes();

    if (!this.nuevoInsumo.nombre || this.nuevoInsumo.nombre.trim() === '') {
      this.mensajeError.set('El nombre del insumo es obligatorio');
      return;
    }

    if (this.nuevoInsumo.cantidad < 0 || this.nuevoInsumo.precio < 0 || this.nuevoInsumo.stock_minimo < 0) {
      this.mensajeError.set('Los valores numéricos no pueden ser negativos');
      return;
    }

    this.http.post<Insumo>(this.apiUrl, this.nuevoInsumo).subscribe({
      next: (insumoCreado) => {
        this.insumos.set([...this.insumos(), insumoCreado]);
        this.resetFormulario();
        this.mensajeExito.set('Insumo agregado correctamente');
        this.mostrarFormulario = false;
      },
      error: () => {
        this.mensajeError.set('Error al guardar el insumo');
      }
    });
  }

  iniciarEdicion(insumo: Insumo): void {
    this.editandoId = insumo.id;
    this.edicion = { ...insumo };
    this.mostrarFormulario = true;
    this.limpiarMensajes();
  }

  cancelarEdicion(): void {
    this.editandoId = null;
    this.edicion = {};
    this.limpiarMensajes();
  }

  actualizarInsumo(id: number): void {
    this.limpiarMensajes();

    if (!this.edicion.nombre || this.edicion.nombre.trim() === '') {
      this.mensajeError.set('El nombre del insumo es obligatorio');
      return;
    }

    if (
      (this.edicion.cantidad !== undefined && this.edicion.cantidad < 0) ||
      (this.edicion.precio !== undefined && this.edicion.precio < 0) ||
      (this.edicion.stock_minimo !== undefined && this.edicion.stock_minimo < 0)
    ) {
      this.mensajeError.set('Los valores numéricos no pueden ser negativos');
      return;
    }

    const payload: InsumoPayload = {
      nombre: this.edicion.nombre ?? '',
      cantidad: this.edicion.cantidad ?? 0,
      unidad: this.edicion.unidad ?? 'gr',
      precio: this.edicion.precio ?? 0,
      stock_minimo: this.edicion.stock_minimo ?? 0
    };

    this.http.put<Insumo>(`${this.apiUrl}/${id}`, payload).subscribe({
      next: (insumoActualizado) => {
        this.insumos.update((lista) =>
          lista.map((i) => (i.id === id ? insumoActualizado : i))
        );
        this.cancelarEdicion();
        this.mensajeExito.set('Insumo actualizado correctamente');
      },
      error: () => {
        this.mensajeError.set('Error al actualizar el insumo');
      }
    });
  }

  guardarEdicion(id: number): void {
    this.actualizarInsumo(id);
  }

  eliminarInsumo(id: number): void {
    this.limpiarMensajes();

    if (!window.confirm('¿Estás seguro de que deseas eliminar este insumo?')) {
      return;
    }

    this.http.delete<void>(`${this.apiUrl}/${id}`).subscribe({
      next: () => {
        this.insumos.update((lista) => lista.filter((i) => i.id !== id));
        this.mensajeExito.set('Insumo eliminado correctamente');
        if (this.editandoId === id) {
          this.cancelarEdicion();
        }
      },
      error: () => {
        this.mensajeError.set('Error al eliminar el insumo');
      }
    });
  }
}
```
[/FILE]