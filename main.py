import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

class AnalisisConsumoFamiliar:
    def __init__(self, archivo_csv='datos_ejemplo.csv'):
        """
        Inicializa el análisis con los datos del archivo CSV
        """
        self.datos = None
        self.presupuesto_mensual = 500000  # Presupuesto predefinido según enunciado
        self.cargar_datos(archivo_csv)
        
        # Crear carpetas si no existen
        os.makedirs('resultados/graficos', exist_ok=True)
        os.makedirs('resultados/reportes', exist_ok=True)
    
    def cargar_datos(self, archivo_csv):
        """
        Actividad 1: Carga de Datos - Importar el archivo CSV
        """
        try:
            print("=" * 60)
            print("📂 ACTIVIDAD 1: CARGA DE DATOS")
            print("=" * 60)
            
            # Cargar datos del CSV
            self.datos = pd.read_csv(archivo_csv)
            print(f"✅ Datos cargados exitosamente desde '{archivo_csv}'")
            
            # Convertir fecha a datetime para análisis temporal
            self.datos['Fecha'] = pd.to_datetime(self.datos['Fecha'])
            
            # Crear columnas auxiliares para agrupación
            self.datos['Año'] = self.datos['Fecha'].dt.year
            self.datos['Mes'] = self.datos['Fecha'].dt.month
            self.datos['Año_Mes'] = self.datos['Fecha'].dt.to_period('M')
            
            print(f"📊 Total de registros: {len(self.datos)}")
            print(f"📅 Período analizado: {self.datos['Fecha'].min().date()} a {self.datos['Fecha'].max().date()}")
            print(f"🏷️ Categorías encontradas: {', '.join(self.datos['Categoría'].unique())}")
            
            # Mostrar muestra de datos
            print("\n📋 Muestra de los datos:")
            print(self.datos.head().to_string())
            
        except FileNotFoundError:
            print(f"❌ Error: No se encontró el archivo '{archivo_csv}'")
            print("💡 Asegúrate de que el archivo CSV esté en la carpeta del proyecto")
        except Exception as e:
            print(f"❌ Error al cargar datos: {e}")
    
    def realizar_analisis(self):
        """
        Actividad 2: Análisis de datos según requerimientos
        """
        if self.datos is None:
            print("❌ No hay datos para analizar")
            return None, None, None
            
        print("\n" + "=" * 60)
        print("📈 ACTIVIDAD 2: ANÁLISIS DE DATOS")
        print("=" * 60)
        
        # 2.1 Calcular gasto total por mes
        print("\n💰 2.1 GASTO TOTAL POR MES:")
        gastos_mensuales = self.datos.groupby('Año_Mes')['Monto'].sum()
        for mes, gasto in gastos_mensuales.items():
            print(f"  📅 {mes}: ${gasto:,.0f}")
        
        # 2.2 Calcular gasto total por categoría
        print(f"\n🏷️ 2.2 GASTO TOTAL POR CATEGORÍA:")
        gastos_categoria = self.datos.groupby('Categoría')['Monto'].sum().sort_values(ascending=False)
        for categoria, gasto in gastos_categoria.items():
            porcentaje = (gasto / gastos_categoria.sum()) * 100
            print(f"  📊 {categoria}: ${gasto:,.0f} ({porcentaje:.1f}%)")
        
        # 2.3 Identificar meses con gastos superiores al presupuesto
        print(f"\n⚠️ 2.3 MESES CON GASTOS SUPERIORES A ${self.presupuesto_mensual:,.0f}:")
        meses_exceso = gastos_mensuales[gastos_mensuales > self.presupuesto_mensual]
        if len(meses_exceso) > 0:
            for mes, gasto in meses_exceso.items():
                exceso = gasto - self.presupuesto_mensual
                porcentaje_exceso = (exceso / self.presupuesto_mensual) * 100
                print(f"  🚨 {mes}: ${gasto:,.0f} (Exceso: ${exceso:,.0f} - {porcentaje_exceso:.1f}%)")
        else:
            print("  ✅ Ningún mes superó el presupuesto establecido")
        
        # 2.4 Determinar la categoría más onerosa del año
        categoria_mayor = gastos_categoria.index[0]
        monto_mayor = gastos_categoria.iloc[0]
        porcentaje_mayor = (monto_mayor / gastos_categoria.sum()) * 100
        print(f"\n🔥 2.4 CATEGORÍA MÁS ONEROSA DEL AÑO:")
        print(f"  🏆 {categoria_mayor}: ${monto_mayor:,.0f} ({porcentaje_mayor:.1f}% del total)")
        
        return gastos_mensuales, gastos_categoria, meses_exceso
    
    def crear_visualizaciones(self, gastos_mensuales, gastos_categoria):
        """
        Actividad 3: Visualización de datos
        """
        print("\n" + "=" * 60)
        print("📊 ACTIVIDAD 3: VISUALIZACIONES")
        print("=" * 60)
        
        # Configurar estilo para gráficos más profesionales
        plt.style.use('seaborn-v0_8-darkgrid')
        
        # 3.1 Gráfico de barras para gastos mensuales
        print("\n📊 3.1 Generando gráfico de barras - Gastos mensuales...")
        fig, ax = plt.subplots(figsize=(12, 8))
        
        bars = gastos_mensuales.plot(kind='bar', ax=ax, color='steelblue', alpha=0.8)
        ax.set_title('💰 Gastos Mensuales vs Presupuesto', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Mes', fontsize=12)
        ax.set_ylabel('Monto ($)', fontsize=12)
        
        # Agregar línea de presupuesto
        ax.axhline(y=self.presupuesto_mensual, color='red', linestyle='--', linewidth=2,
                  label=f'Presupuesto: ${self.presupuesto_mensual:,.0f}')
        
        # Formatear valores en las barras
        for bar in ax.patches:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${height/1000:.0f}K',
                   ha='center', va='bottom', fontweight='bold')
        
        ax.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('resultados/graficos/gastos_mensuales.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # 3.2 Gráfico de torta para gastos por categoría
        print("🥧 3.2 Generando gráfico de torta - Gastos por categoría...")
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Colores simples para el gráfico
        colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#ff99cc', '#c2c2f0', '#ffb3e6', '#ff6666']
        
        wedges, texts, autotexts = ax.pie(gastos_categoria.values, 
                                         labels=gastos_categoria.index,
                                         autopct='%1.1f%%',
                                         colors=colors[:len(gastos_categoria)],
                                         startangle=90,
                                         textprops={'fontsize': 11})
        
        ax.set_title('🏷️ Distribución de Gastos por Categoría', fontsize=16, fontweight='bold', pad=20)
        
        # Mejorar formato de porcentajes
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        plt.tight_layout()
        plt.savefig('resultados/graficos/gastos_categoria.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("✅ Gráficos guardados en la carpeta 'resultados/graficos/'")
    
    def implementar_extras(self, gastos_mensuales, gastos_categoria, meses_exceso):
        """
        Actividad 4: Extras - Simulación y alertas
        """
        print("\n" + "=" * 60)
        print("🎯 ACTIVIDAD 4: EXTRAS")
        print("=" * 60)
        
        # 4.1 Simulación de presupuesto ideal
        print("\n💡 4.1 SIMULACIÓN DE PRESUPUESTO IDEAL:")
        
        # Definir distribución ideal según buenas prácticas financieras
        presupuesto_ideal_pct = {
            'Comida': 35,        # 35% del presupuesto
            'Servicios': 25,     # 25% del presupuesto  
            'Transporte': 15,    # 15% del presupuesto
            'Salud': 10,         # 10% del presupuesto
            'Entretenimiento': 10, # 10% del presupuesto
            'Otros': 5           # 5% del presupuesto
        }
        
        total_anual = gastos_categoria.sum()
        presupuesto_anual = self.presupuesto_mensual * 12
        
        print(f"  📊 Presupuesto anual objetivo: ${presupuesto_anual:,.0f}")
        print(f"  📊 Gasto real anual: ${total_anual:,.0f}")
        diferencia_anual = total_anual - presupuesto_anual
        print(f"  📊 Diferencia: ${diferencia_anual:,.0f} ({'Exceso' if diferencia_anual > 0 else 'Ahorro'})")
        
        print(f"\n  🎯 Comparación por categoría:")
        for categoria in gastos_categoria.index:
            gasto_real = gastos_categoria[categoria]
            porcentaje_real = (gasto_real / total_anual) * 100
            
            # Buscar porcentaje ideal (usar categoría más similar)
            porcentaje_ideal = 5  # Default
            for cat_ideal, porc in presupuesto_ideal_pct.items():
                if cat_ideal.lower() in categoria.lower() or categoria.lower() in cat_ideal.lower():
                    porcentaje_ideal = porc
                    break
            
            presupuesto_ideal_categoria = presupuesto_anual * (porcentaje_ideal / 100)
            diferencia = gasto_real - presupuesto_ideal_categoria
            estado = "🔴 Exceso" if diferencia > 0 else "🟢 Dentro"
            
            print(f"    • {categoria}:")
            print(f"      Real: ${gasto_real:,.0f} ({porcentaje_real:.1f}%)")
            print(f"      Ideal: ${presupuesto_ideal_categoria:,.0f} ({porcentaje_ideal}%)")
            print(f"      Estado: {estado} ${abs(diferencia):,.0f}")
        
        # 4.2 Implementar alertas programáticas
        print(f"\n🚨 4.2 SISTEMA DE ALERTAS PROGRAMÁTICAS:")
        alertas_generadas = []
        
        # Alerta 1: Exceso de presupuesto mensual
        if len(meses_exceso) > 0:
            total_exceso = sum(meses_exceso - self.presupuesto_mensual)
            alerta = f"⚠️ ALERTA CRÍTICA: {len(meses_exceso)} mes(es) superaron el presupuesto (Exceso total: ${total_exceso:,.0f})"
            alertas_generadas.append(alerta)
            print(f"  {alerta}")
        
        # Alerta 2: Gasto promedio alto
        promedio_mensual = gastos_mensuales.mean()
        if promedio_mensual > self.presupuesto_mensual * 0.9:
            alerta = f"⚠️ ALERTA: Gasto promedio mensual alto (${promedio_mensual:,.0f} - {(promedio_mensual/self.presupuesto_mensual)*100:.1f}% del presupuesto)"
            alertas_generadas.append(alerta)
            print(f"  {alerta}")
        
        # Alerta 3: Variabilidad alta en gastos
        std_gastos = gastos_mensuales.std()
        coef_variacion = std_gastos / promedio_mensual
        if coef_variacion > 0.2:  # Más del 20% de variabilidad
            alerta = f"⚠️ ALERTA: Alta variabilidad en gastos mensuales (Coef. variación: {coef_variacion:.1%})"
            alertas_generadas.append(alerta)
            print(f"  {alerta}")
        
        # Alerta 4: Categoría dominante
        categoria_principal_pct = (gastos_categoria.iloc[0] / total_anual) * 100
        if categoria_principal_pct > 50:
            alerta = f"⚠️ ALERTA: Una sola categoría representa más del 50% del gasto ({gastos_categoria.index[0]}: {categoria_principal_pct:.1f}%)"
            alertas_generadas.append(alerta)
            print(f"  {alerta}")
        
        if not alertas_generadas:
            print("  ✅ Sin alertas críticas - Gastos bajo control")
        
        return alertas_generadas
    
    def generar_informe_html(self, gastos_mensuales, gastos_categoria, meses_exceso, alertas):
        """
        Actividad 4: Generar informe HTML interactivo básico
        """
        print("\n📄 Generando informe HTML...")
        
        # Preparar datos básicos
        total_anual = gastos_categoria.sum()
        promedio_mensual = gastos_mensuales.mean()
        categoria_mayor = gastos_categoria.index[0]
        monto_mayor = gastos_categoria.iloc[0]
        
        html_content = f'''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Análisis de Consumo Familiar</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }}
        .container {{ background: white; padding: 30px; border-radius: 10px; max-width: 800px; margin: 0 auto; }}
        h1 {{ color: #333; text-align: center; }}
        h2 {{ color: #666; border-bottom: 2px solid #ddd; padding-bottom: 5px; }}
        .resumen {{ background: #e7f3ff; padding: 15px; border-radius: 5px; margin: 20px 0; }}
        table {{ width: 100%; border-collapse: collapse; margin: 15px 0; }}
        th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background-color: #f0f0f0; }}
        .alerta {{ background: #fff3cd; padding: 10px; border-left: 4px solid #ffc107; margin: 10px 0; }}
        .ok {{ background: #d4edda; padding: 10px; border-left: 4px solid #28a745; margin: 10px 0; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🏠 Análisis de Consumo Familiar</h1>
        <p style="text-align: center;">Informe generado el {datetime.now().strftime("%d/%m/%Y")}</p>
        
        <div class="resumen">
            <h3>📊 Resumen General</h3>
            <ul>
                <li><strong>Total gastado en el año:</strong> ${total_anual:,.0f}</li>
                <li><strong>Promedio mensual:</strong> ${promedio_mensual:,.0f}</li>
                <li><strong>Presupuesto mensual:</strong> ${self.presupuesto_mensual:,.0f}</li>
                <li><strong>Categoría que más gasta:</strong> {categoria_mayor} (${monto_mayor:,.0f})</li>
            </ul>
        </div>
        
        <h2>📅 Gastos por Mes</h2>
        <table>
            <tr><th>Mes</th><th>Gasto Total</th><th>Estado</th></tr>'''
        
        for mes, gasto in gastos_mensuales.items():
            estado = "🔴 Excedido" if gasto > self.presupuesto_mensual else "✅ OK"
            html_content += f'<tr><td>{mes}</td><td>${gasto:,.0f}</td><td>{estado}</td></tr>'
        
        html_content += f'''
        </table>
        
        <h2>🏷️ Gastos por Categoría</h2>
        <table>
            <tr><th>Categoría</th><th>Total</th><th>Porcentaje</th></tr>'''
        
        for categoria, monto in gastos_categoria.items():
            porcentaje = (monto / total_anual) * 100
            html_content += f'<tr><td>{categoria}</td><td>${monto:,.0f}</td><td>{porcentaje:.1f}%</td></tr>'
        
        html_content += '''
        </table>
        
        <h2>🚨 Alertas</h2>'''
        
        if alertas:
            for alerta in alertas:
                html_content += f'<div class="alerta">{alerta}</div>'
        else:
            html_content += '<div class="ok">✅ No hay alertas - Gastos controlados</div>'
        
        html_content += f'''
        
        <h2>💡 Recomendaciones</h2>
        <ul>
            <li>Tu categoría de mayor gasto es <strong>{categoria_mayor}</strong> con ${monto_mayor:,.0f}. Revisa si puedes optimizar estos gastos.</li>
            <li>Tu promedio mensual es ${promedio_mensual:,.0f}. {'Estás dentro del presupuesto' if promedio_mensual <= self.presupuesto_mensual else 'Considera reducir gastos para ajustarte al presupuesto'}.</li>
            <li>Revisa mensualmente tus gastos para mantener el control del presupuesto familiar.</li>
        </ul>
        
        <hr>
        <p style="text-align: center; color: #666; font-size: 0.9em;">
            Informe generado automáticamente - Proyecto Análisis de Consumo Familiar
        </p>
    </div>
</body>
</html>'''
        
        # Guardar archivo HTML
        with open('resultados/reportes/informe_consumo.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print("✅ Informe HTML guardado en 'resultados/reportes/informe_consumo.html'")
    
    def ejecutar_analisis_completo(self):
        """
        Ejecuta todas las actividades del proyecto
        """
        print("🏠 PROYECTO: ANÁLISIS Y VISUALIZACIÓN DE CONSUMO EN EL HOGAR")
        print("=" * 80)
        
        if self.datos is None:
            print("❌ No se pueden realizar análisis sin datos")
            return
        
        # Actividad 2: Análisis
        gastos_mensuales, gastos_categoria, meses_exceso = self.realizar_analisis()
        
        # Actividad 3: Visualización
        self.crear_visualizaciones(gastos_mensuales, gastos_categoria)
        
        # Actividad 4: Extras
        alertas = self.implementar_extras(gastos_mensuales, gastos_categoria, meses_exceso)
        
        # Generar informe HTML
        self.generar_informe_html(gastos_mensuales, gastos_categoria, meses_exceso, alertas)
        
        print("\n" + "=" * 80)
        print("🎉 ANÁLISIS COMPLETADO EXITOSAMENTE")
        print("=" * 80)
        print("📁 Archivos generados:")
        print("  • resultados/graficos/gastos_mensuales.png")
        print("  • resultados/graficos/gastos_categoria.png") 
        print("  • resultados/reportes/informe_consumo.html")
        print("\n💡 Abre el archivo HTML en tu navegador para ver el informe interactivo")


def main():
    """
    Función principal para ejecutar el proyecto
    """
    try:
        # Crear instancia del análisis
        analizador = AnalisisConsumoFamiliar('datos_ejemplo.csv')
        
        # Ejecutar análisis completo
        analizador.ejecutar_analisis_completo()
        
    except Exception as e:
        print(f"❌ Error durante la ejecución: {e}")
        print("💡 Verifica que el archivo 'datos_ejemplo.csv' esté en la carpeta del proyecto")


if __name__ == "__main__":
    main()