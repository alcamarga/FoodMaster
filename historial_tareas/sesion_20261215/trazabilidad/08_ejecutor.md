# AGENTE: EJECUTOR

*Entregable de fase — La Fábrica*

- **Rol:** ejecutor

- **Fase:** 9/9

- **Pipeline:** ejecutor

- **Run:** sesion_20261215

- **Fecha:** 2026-12-15 20:59:31

[FILE: servicios/costos_service.py]
```python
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

        costo_total = CostosService.calcular_costo_receta(insumos_receta)
        food_cost_porcentaje = CostosService.calcular_porcentaje_food_cost(costo_total, precio_venta)
        margen_utilidad = precio_venta - costo_total

        if precio_venta > 0:
            margen_porcentaje = (Decimal(str(margen_utilidad)) / Decimal(str(precio_venta))) * Decimal('100')
            margen_porcentaje = float(margen_porcentaje.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        else:
            margen_porcentaje = 0.0

        if food_cost_porcentaje <= 30:
            estado_rentabilidad = 'rentable'
        elif food_cost_porcentaje <= 35:
            estado_rentabilidad = 'atención'
        else:
            estado_rentabilidad = 'no rentable'

        return {
            'costo_total': costo_total,
            'food_cost_porcentaje': food_cost_porcentaje,
            'margen_utilidad': round(margen_utilidad, 2),
            'margen_porcentaje': margen_porcentaje,
            'estado_rentabilidad': estado_rentabilidad
        }
[/FILE]

### EJECUCIÓN FINALIZADA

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

        costo_total = CostosService.calcular_costo_receta(insumos_receta)
        food_cost_porcentaje = CostosService.calcular_porcentaje_food_cost(costo_total, precio_venta)
        margen_utilidad = precio_venta - costo_total

        if precio_venta > 0:
            margen_porcentaje = (Decimal(str(margen_utilidad)) / Decimal(str(precio_venta))) * Decimal('100')
            margen_porcentaje = float(margen_porcentaje.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        else:
            margen_porcentaje = 0.0

        if food_cost_porcentaje <= 30:
            estado_rentabilidad = 'rentable'
        elif food_cost_porcentaje <= 35:
            estado_rentabilidad = 'atención'
        else:
            estado_rentabilidad = 'no rentable'

        return {
            'costo_total': costo_total,
            'food_cost_porcentaje': food_cost_porcentaje,
            'margen_utilidad': round(margen_utilidad, 2),
            'margen_porcentaje': margen_porcentaje,
            'estado_rentabilidad': estado_rentabilidad
        }
```
[/FILE]

[FILE: inventario.ts]
```
import { Component, OnInit, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../../environments/environment';

// --- INTERFACES CORREGIDAS ---
interface Insumo {
  id: number;
  nombre: string;
  cantidad: number;
  unidad: string;
  precio: number;
  stock_minimo: number;
}

interface InsumoPayload {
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
  styleUrls: ['./inventario.css'] // <-- Cambiado de .scss a .css
})
export class InventarioComponent implements OnInit {
  insumos = signal<Insumo[]>([]);
  cargando = signal<boolean>(false);
  mensajeExito = signal<string | null>(null);
  mensajeError = signal<string | null>(null);

  mostrarFormulario = false;
  editandoId: number | null = null;

  // Opciones para el select de unidades
  unidades = ['gr', 'ml', 'und', 'oz', 'lb', 'kg'];

  nuevoInsumo: InsumoPayload = {
    nombre: '',
    cantidad: 0,
    unidad: 'gr',
    precio: 0,
    stock_minimo: 0
  };

  edicion: any = {};

  private apiUrl = `${environment.apiUrl}/insumos`;

  constructor(private http: HttpClient) { }

  ngOnInit() {
    this.cargarInsumos();
  }

  cargarInsumos() {
    this.cargando.set(true);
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

  toggleFormulario() {
    this.mostrarFormulario = !this.mostrarFormulario;
  }

  agregarInsumo() {
    if (!this.nuevoInsumo.nombre) {
      this.mensajeError.set('El nombre es obligatorio');
      return;
    }

    this.http.post<Insumo>(this.apiUrl, this.nuevoInsumo).subscribe({
      next: (insumo) => {
        this.insumos.set([...this.insumos(), insumo]);
        this.resetFormulario();
        this.mensajeExito.set('Insumo agregado correctamente');
        this.mostrarFormulario = false;
      },
      error: (err) => this.mensajeError.set('Error al guardar el insumo')
    });
  }

  iniciarEdicion(insumo: Insumo) {
    this.editandoId = insumo.id;
    this.edicion = { ...insumo };
  }

  cancelarEdicion() {
    this.editandoId = null;
    this.edicion = {};
  }

  guardarEdicion(id: number) {
    this.http.put(`${this.apiUrl}/${id}`, this.edicion).subscribe({
      next: () => {
        const actualizados = this.insumos().map(i => i.id === id ? { ...this.edicion } : i);
        this.insumos.set(actualizados);
        this.cancelarEdicion();
        this.mensajeExito.set('Insumo actualizado');
      },
      error: () => this.mensajeError.set('No se pudo actualizar')
    });
  }

  eliminarInsumo(id: number) {
    if (confirm('¿Estás seguro de eliminar este insumo?')) {
      this.http.delete(`${this.apiUrl}/${id}`).subscribe({
        next: () => {
          this.insumos.set(this.insumos().filter(i => i.id !== id));
          this.mensajeExito.set('Insumo eliminado');
        }
      });
    }
  }

  estadoStock(insumo: Insumo): string {
    return insumo.cantidad <= insumo.stock_minimo ? 'bajo' : 'ok';
  }

  private resetFormulario() {
    this.nuevoInsumo = {
      nombre: '',
      cantidad: 0,
      unidad: 'gr',
      precio: 0,
      stock_minimo: 0
    };
  }
}
```
[/FILE]