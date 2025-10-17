# Proyecto: Dashboard Predictivo de Transacciones de Ethereum con Tableau y Machine Learning

Este proyecto demuestra un flujo de trabajo completo de análisis de datos, desde la extracción de transacciones de la blockchain de Ethereum hasta la creación de un dashboard interactivo en Tableau enriquecido con un modelo predictivo de Machine Learning.

## Descripción

El objetivo es analizar 100,000 transacciones de Ethereum para visualizar tendencias y, lo más importante, predecir el valor de una transacción (`Value Eth`) basándose en su costo computacional (`Gas Used`). Esto se logra integrando un modelo de Regresión Lineal de Python (Scikit-learn) directamente en Tableau a través de TabPy.

---

## Flujo de Trabajo

El proceso sigue estos pasos clave:

1.  **Extracción y Limpieza:** Se utiliza un script de Python (`blockchain.py`) para consumir la API de Etherscan, extraer 100,000 transacciones y procesarlas (ej. convertir WEI a ETH). El resultado es un archivo `ethereum_transactions_dataset.csv`.
2.  **Visualización en Tableau:** Se carga el CSV en Tableau para crear un dashboard con tres reportes principales:
    * **Actividad en el Tiempo:** Volumen y valor de transacciones.
    * **Top 10 Wallets:** Identificación de los actores más importantes.
    * **Gas vs. Valor:** Un gráfico de dispersión que sirve como base para el modelo de IA.
3.  **Integración de IA con TabPy:** Se establece una conexión entre Tableau y un servidor TabPy. Un campo calculado en Tableau ejecuta un script de Python en tiempo real para entrenar un modelo de Regresión Lineal y predecir el valor de las transacciones.
4.  **Optimización:** Para manejar la carga computacional, se crea un **Extracto de Datos** de Tableau (`.hyper`). Esto ejecuta el modelo de IA una sola vez y guarda los resultados, permitiendo una interacción fluida y rápida en el dashboard final.

---

## Cómo Ejecutar el Proyecto

Sigue estos pasos para replicar el entorno y ejecutar el proyecto.

### **1. Prerrequisitos**

* Python 3.7 o superior
* Tableau Desktop
* Una cuenta de API en [Etherscan.io](https://etherscan.io/) (para la extracción de datos)

### **2. Configuración del Entorno de Python**

Clona este repositorio y navega a la carpeta del proyecto. Luego, crea un entorno virtual e instala las dependencias.

```bash
# Crea un entorno virtual (recomendado)
python -m venv venv

# Activa el entorno
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate

# Instala todas las librerías necesarias
pip install -r requirements.txt
```

### **3. Ejecutar el Servidor TabPy**

Antes de abrir Tableau, debes iniciar el servidor de Python. Mantén esta terminal abierta mientras trabajas.

```bash
tabpy
```

Deberías ver un mensaje indicando que el servicio está escuchando en el puerto `9004`.

### **4. Configurar la Conexión en Tableau**

1.  Abre el libro de trabajo de Tableau (`.twb`).
2.  Ve al menú **Ayuda > Configuración y rendimiento > Administrar conexión de extensión de análisis...**.
3.  Configura la conexión de la siguiente manera:
    * **Extensión:** TabPy/Extensión externa
    * **Servidor:** `localhost`
    * **Puerto:** `9004`
4.  Cierra la ventana de configuración.

### **5. Usar el Dashboard**

¡Listo! Ahora puedes interactuar con el dashboard. Si necesitas recalcular las predicciones del modelo, asegúrate de que el campo `[Predicción ML]` esté en la vista "Gas vs Valor" y actualiza el extracto de datos.