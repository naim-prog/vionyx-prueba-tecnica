# Ejecución del script

Será necesario tener instalado el manejador de paquetes `uv` (dirigirse al [apartado instalación](https://github.com/astral-sh/uv#installation) de su repositorio y seguir las instrucciones)

Clonamos el repositorio:

```bash
git clone https://github.com/naim-prog/vionyx-prueba-tecnica.git
```

Instalamos las librerías y dependencias necesarias para la ejecución de los scripts:

```bash
uv sync
```

Activamos el entorno virtual:

```bash
# En Windows
.venv\Scripts\activate
```

Ejecutamos los scripts mediante los dos siguientes comandos:

```powershell
# En Windows
.venv\Scripts\python.exe src\script-parte-1.py

.venv\Scripts\python.exe src\script-parte-2.py
```

Se habrá creado la carpeta output con los resultados de sendos comandos y scripts dentro y sus respectivos nombres.
