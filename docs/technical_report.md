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