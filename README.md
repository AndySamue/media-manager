# Media Manager — Sistema Integrado con Dashboard de Análisis

Aplicación full-stack distribuida y contenerizada con Docker, compuesta por cuatro servicios: base de datos, backend REST, frontend web y dashboard de análisis.

## Arquitectura

```
                ┌───────────────────┐
   navegador -> │ angular-frontend  │  (Nginx, puerto 80)
                │  Angular 21       │
                └─────────┬─────────┘
                          │ /api  (proxy Nginx)
                          v
                ┌───────────────────┐        ┌──────────────────────┐
                │  spring-backend   │ <----> │ streamlit-dashboard  │
                │  Spring Boot      │  GET   │ Python + Streamlit   │
                │  puerto 8080      │ /api   │  puerto 8501         │
                └─────────┬─────────┘        └──────────────────────┘
                          │ JDBC
                          v
                ┌───────────────────┐
                │   postgres-db     │
                │   PostgreSQL 16   │
                │   volumen persist.│
                └───────────────────┘
```

- **postgres-db**: base de datos relacional, con volumen (`postgres-data`) para persistir los datos entre reinicios.
- **spring-backend**: API REST (`GET`/`POST /api/media`) sobre la entidad `Media` (título, tipo, año, calificación, visto).
- **angular-frontend**: interfaz web para listar y agregar medios, servida en producción con Nginx (que además hace de proxy reverso de `/api` hacia el backend).
- **streamlit-dashboard**: dashboard de análisis en Python que consume la misma API y genera visualizaciones (distribución por tipo, promedio de calificación por tipo), refrescándose automáticamente cada 5 segundos.

## Estructura del repositorio

Un solo repositorio con las 3 aplicaciones y el `docker-compose.yml` que las orquesta:

```
media-manager/
├── docker-compose.yml    # orquesta los 4 servicios
├── backend/               # Spring Boot + Dockerfile
├── frontend/              # Angular + Dockerfile (build Nginx)
├── dashboard/             # Streamlit + Dockerfile
└── README.md
```

## Requisitos

- Docker y Docker Compose
- (Opcional para desarrollo local sin Docker) JDK 17+, Node.js 20+, Python 3.12

## Cómo levantar el sistema

```bash
git clone https://github.com/AndySamue/media-manager.git
cd media-manager
docker compose build
docker compose up -d
```

Servicios disponibles:

| Servicio | URL |
|---|---|
| Frontend (Angular) | http://localhost |
| API REST (Spring Boot) | http://localhost:8080/api/media |
| Dashboard (Streamlit) | http://localhost:8501 |
| PostgreSQL | localhost:5432 |

Para detener todo:

```bash
docker compose down
```

Para detener y borrar también los datos persistidos:

```bash
docker compose down -v
```

## Flujo de uso

1. Abrir `http://localhost` y agregar un medio desde el formulario de Angular.
2. Verificar que quedó guardado con `curl http://localhost:8080/api/media`.
3. Abrir `http://localhost:8501` y ver el dashboard actualizarse automáticamente (refresca cada 5 segundos) con el nuevo registro.

## Variables de entorno relevantes

| Servicio | Variable | Propósito |
|---|---|---|
| spring-backend | `DB_URL`, `DB_USERNAME`, `DB_PASSWORD` | Conexión a `postgres-db` |
| streamlit-dashboard | `API_URL` | URL del endpoint de medios (por defecto `http://spring-backend:8080/api/media`) |
