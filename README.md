# AI_Project

Guía del proceso para crear y ejecutar un sistema sencillo de recomendación de productos con Python, pandas, scikit-learn y GitHub Copilot.

## 1. Crear una cuenta de GitHub

1. Entra en [github.com](https://github.com/) y selecciona **Sign up**.
2. Introduce tu correo electrónico, crea una contraseña y elige un nombre de usuario.
3. Completa la verificación de seguridad y confirma la dirección de correo siguiendo el mensaje que recibirás.
4. Inicia sesión con la cuenta recién creada.

## 2. Activar GitHub Copilot

1. En GitHub, abre la configuración de tu cuenta y busca la sección **Copilot** o visita [github.com/settings/copilot](https://github.com/settings/copilot).
2. Activa Copilot con el plan, prueba o beneficio educativo disponible para tu cuenta, y completa la configuración solicitada.
3. En VS Code, instala las extensiones oficiales **GitHub Copilot** y **GitHub Copilot Chat**.
4. Inicia sesión en VS Code con la misma cuenta de GitHub y autoriza el acceso. Comprueba que Copilot esté habilitado en el editor o en el panel de chat.

La disponibilidad de planes y pruebas puede variar según la cuenta.

## 3. Crear el repositorio `AI_Project`

1. En GitHub, pulsa **New repository**.
2. Escribe `AI_Project` como nombre del repositorio.
3. Elige si será público o privado. Para este ejemplo, la captura muestra un repositorio público.
4. Puedes inicializarlo con un `README.md` y, finalmente, pulsa **Create repository**.

![Repositorio AI_Project creado en GitHub](capturas/1_repositorio.png.png)

*Paso 1: la captura muestra el repositorio `AI_Project` y su página inicial en GitHub.*

## 4. Clonar el repositorio en VS Code

1. En la página del repositorio, pulsa **Code**, copia la URL HTTPS y asegúrate de tener Git instalado.
2. En VS Code, abre la paleta de comandos con `Ctrl+Shift+P` y ejecuta **Git: Clone**.
3. Pega la URL, selecciona una carpeta local y abre el repositorio clonado cuando VS Code lo solicite.

También se puede clonar desde una terminal:

```powershell
git clone https://github.com/TU_USUARIO/AI_Project.git
cd AI_Project
code .
```

Sustituye `TU_USUARIO` por tu nombre de usuario de GitHub.

## 5. Generar los archivos con Copilot

Abre el chat de Copilot en VS Code y describe el resultado esperado. Por ejemplo:

> En `recommendation_system.py`, crea un recomendador de productos con pandas y `KNeighborsClassifier` de scikit-learn que cargue `products.csv`, entrene, muestre la precisión y exponga una función `recommend()`. Crea también un CSV de ejemplo con 30 filas y las columnas `feature1`, `feature2`, `feature3` y `label`.

Revisa la propuesta de Copilot, acepta los cambios y comprueba que ambos archivos estén en la carpeta del proyecto:

- [`recommendation_system.py`](./recommendation_system.py): carga los datos, separa un conjunto de prueba estratificado, entrena un pipeline con escalado y `KNeighborsClassifier`, calcula la precisión y define `recommend(feature1, feature2, feature3)`.
- [`products.csv`](./products.csv): contiene 30 productos de ejemplo con tres características numéricas y una etiqueta (`basic`, `standard` o `premium`).

![Generación de los archivos con GitHub Copilot en VS Code](capturas/2_copilot.png.png)

*Paso 2: la captura muestra el prompt en Copilot Chat y los archivos del proyecto generados desde VS Code.*

## 6. Instalar pandas y scikit-learn

Abre una terminal en la carpeta del proyecto e instala las dependencias:

```powershell
python -m pip install pandas scikit-learn
```

Si `python` no está disponible en Windows, prueba con `py`:

```powershell
py -m pip install pandas scikit-learn
```

## 7. Ejecutar el recomendador

Desde la carpeta del repositorio, ejecuta:

```powershell
python recommendation_system.py
```

O, si utilizas el lanzador de Windows:

```powershell
py recommendation_system.py
```

El programa imprime la precisión del conjunto de prueba y una recomendación de ejemplo. Con el CSV de muestra y la partición aleatoria fijada en el código, el resultado documentado es **100 %**:

```text
Precisión (accuracy): 100.00%
Recomendación de ejemplo: basic
```

![Instalación de dependencias y resultado de ejecución](capturas/3_resultado.png.png)

*Paso 3: la captura muestra la instalación de pandas y scikit-learn, la ejecución del script y la precisión obtenida. La precisión depende de los datos y de la partición de prueba; el 100 % corresponde a este conjunto de ejemplo.*
