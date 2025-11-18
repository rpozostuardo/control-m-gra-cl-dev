# 📦 Despliegue de Ejecutables a Control-M vía GitLab CI/CD

Este repositorio contiene los ejecutables necesarios para ser utilizados por la malla de **Control-M**. El objetivo principal del pipeline configurado en GitLab es **copiar automáticamente** todos los archivos y carpetas del directorio `bin/` del repositorio hacia un servidor remoto donde se encuentra instalado **Control-M**, siguiendo una estructura predeterminada.

## 📁 Estructura del Proyecto

```
├── bin/
│ ├── script.sh
│ ├── subfolder/
│ │ └── script2.sh
│ └── ...
├── .gitlab-ci.yml
└── README.md
```

- La carpeta `bin/` contiene todos los **scripts ejecutables** que utilizará Control-M.
- Se permiten **subdirectorios dentro de `bin/`**. Todos serán replicados tal cual en el destino remoto.

## 🚀 Funcionamiento del Pipeline

El pipeline de GitLab está diseñado para:

1. Detectar la rama actual (por ejemplo, `dev`, `qa`, `prod`).
2. Según la rama, conectarse al servidor correspondiente al ambiente (por ejemplo, servidor control m de ambiente `dev`).
3. Copiar todo el contenido de la carpeta `bin/` —incluyendo subcarpetas— al servidor remoto, en la ruta:

```
/u01/home/apli/BFACLGRA/bin
```

> ⚠️ **Cualquier archivo nuevo o carpeta creada dentro de `bin/` será automáticamente copiado al servidor en la misma estructura.**

## 🌐 Ambientes

El presente repositorio está organizado en **ramas** según el ambiente de destino:

| Rama gitlab  | Ambiente   | Servidor de destino       | Ruta destino                         |
|--------------|------------|---------------------------|--------------------------------------|
| `dev`        | DEV        | Control-M DEV             | `/u01/home/apli/BFACLGRA/bin`        |
| `qa`         | QA         | Control-M QA              | `/u01/home/apli/BFACLGRA/bin`        |
| `prod`       | Producción | Control-M PROD            | `/u01/home/apli/BFACLGRA/bin`        |

Cada rama contiene un pipeline independiente que realiza la copia solo si está en su respectivo entorno.


## 📂 Ejemplo de ejecución

Si se hace un `push` en la rama `dev`, el pipeline:

1. Empaquetará el contenido de `bin/`
2. Establecerá conexión SSH con el servidor UAT
3. Copiará todos los archivos y directorios dentro de `bin/` al destino
