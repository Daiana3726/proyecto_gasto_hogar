Análisis de Consumo Familiar
Este proyecto analiza los gastos mensuales de una familia y muestra gráficos útiles para entender mejor el presupuesto familiar.

Antes de empezar, instala las librerías necesarias:
pip install -r requirements.txt

¿Cómo usarlo?

Ejecuta el análisis principal:
python main.py

¿Qué hace exactamente?

Analiza tus gastos por mes y por categoría
Te dice si te pasaste del presupuesto ($500.000)
Muestra qué categoría gasta más plata
Crea gráficos bonitos para visualizar todo
Genera un informe HTML con recomendaciones

¿Cómo están organizados los archivos?
proyecto_gastos_hogar/
├── main.py              # El programa principal
├── datos_ejemplo.csv    # Los datos de ejemplo
├── generador_datos.py   # Para crear nuevos datos (opcional)
└── resultados/          # Aquí aparecen los resultados
    ├── graficos/        # Gráficos en PNG
    └── reportes/        # Informe en HTML

Extra: Crear tus propios datos
Si querés probar con datos diferentes:
python generador_datos.py

