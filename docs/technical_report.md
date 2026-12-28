# BankOps Data Pipeline — Memoria técnica

## 1. Introducción

BankOps es un proyecto demostrativo de ingeniería de datos
orientado a la gestión de incidencias bancarias.

El objetivo es construir un flujo de datos que permita
obtener información, transformarla, almacenarla y
facilitar su explotación mediante herramientas de análisis.

## 2. Arquitectura inicial

El proyecto utiliza una arquitectura modular compuesta por:

- API REST desarrollada con FastAPI.
- Datos ficticios almacenados en formato JSON.
- Python para la comunicación y procesamiento de datos.
- SQLite como futura capa de almacenamiento.
- Streamlit como futura capa de visualización.

## 3. Desarrollo de la API REST

Se ha desarrollado una API utilizando FastAPI y Uvicorn.

### Endpoints implementados

| Método | Endpoint | Funcionalidad |
|---|---|---|
| GET | / | Estado de la API |
| GET | /incidents | Consultar todas las incidencias |
| GET | /incidents/{incident_id} | Consultar una incidencia |

### Gestión de errores

Se ha incorporado una respuesta HTTP 404
para las incidencias que no existen.

### Formato de intercambio

Los datos se almacenan inicialmente en JSON y se
devuelven mediante respuestas HTTP en formato JSON.

## 4. Extracción de datos mediante API REST

Se ha desarrollado un módulo de extracción en Python
utilizando la librería Requests.

El proceso realiza una petición HTTP GET al endpoint
/incidents de nuestra API REST.

### Funcionamiento

1. Envío de petición HTTP GET.
2. Comprobación del código de respuesta.
3. Conversión de la respuesta JSON a objetos Python.
4. Validación básica del formato recibido.
5. Almacenamiento de los datos originales en formato JSON.

### Gestión de errores

Se han incorporado mecanismos para gestionar errores
de conexión y respuestas HTTP no satisfactorias.

### Almacenamiento

Los datos originales se guardan en:

data/raw/incidents.json

Esta separación permite conservar los datos extraídos
antes de aplicar las transformaciones posteriores.

### Tecnologías utilizadas

- Python
- Requests
- JSON
- HTTP REST


## 5. Almacenamiento de datos mediante SQL

Se ha implementado una base de datos relacional local utilizando SQLite para almacenar los datos procesados durante la fase ETL.

### Proceso de carga

1. Lectura del archivo CSV procesado mediante Pandas.
2. Creación de una conexión con SQLite.
3. Almacenamiento de los registros en la tabla incidents.
4. Verificación del número de registros insertados mediante una consulta SQL.

### Estructura

- Base de datos: database/bankops.db
- Tabla: incidents
- Fuente: data/processed/incidents.csv

### Consultas SQL

Se han realizado consultas para comprobar la integridad de la carga y obtener indicadores básicos:

- Número total de incidencias.
- Número de incidencias por canal.
- Tiempo medio de resolución.

### Tecnologías utilizadas

- Python
- SQLite
- SQL
- Pandas

## Visualización y explotación de datos

Se ha desarrollado una aplicación web interactiva
mediante Streamlit y Plotly.

El dashboard obtiene los datos directamente de
SQLite mediante consultas SQL.

### Funcionalidades

- Indicadores operativos de gestión de incidencias.
- Seguimiento de tiempos de resolución.
- Análisis del incumplimiento de SLA.
- Visualizaciones interactivas.
- Filtros por canal, producto y prioridad.
- Tabla detallada de incidencias.

### Valor de negocio

La solución permite centralizar la información
y facilita la identificación de problemas operativos
en los diferentes canales y productos bancarios.

### Limitaciones

Los datos utilizados son sintéticos.
El análisis de SLA se limita a incidencias resueltas.
La aplicación se ejecuta en un entorno local.

## Visualización y explotación de datos

Se ha desarrollado una aplicación web interactiva
mediante Streamlit y Plotly.

El dashboard obtiene los datos directamente de
SQLite mediante consultas SQL.

### Funcionalidades

- Indicadores operativos de gestión de incidencias.
- Seguimiento de tiempos de resolución.
- Análisis del incumplimiento de SLA.
- Visualizaciones interactivas.
- Filtros por canal, producto y prioridad.
- Tabla detallada de incidencias.

### Valor de negocio

La solución permite centralizar la información
y facilita la identificación de problemas operativos
en los diferentes canales y productos bancarios.

### Limitaciones

Los datos utilizados son sintéticos.
El análisis de SLA se limita a incidencias resueltas.
La aplicación se ejecuta en un entorno local.