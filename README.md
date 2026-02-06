# SchemaMind

Herramienta web para análisis inteligente de esquemas de bases de datos con IA local.

## Descripción

SchemaMind permite a desarrolladores y empresas conectarse a bases de datos relacionales y obtener un análisis automático e inteligente de su estructura. El sistema inspecciona tablas, columnas, relaciones, índices y tipos de datos, proporcionando una visión clara del esquema y facilitando su comprensión mediante un chat conversacional con IA.

## Arquitectura

```
SchemaMind/
├── prompts/
│   ├── system_prompt.md        # ← FIJO: Rol de DBA experto
│   └── business_context.md     # ← EDITABLE: Info de la empresa
├── backend/                    # FastAPI + Python
├── frontend/                   # Next.js 14 + Tailwind
├── docker-compose.yml          # Orquestación Docker
└── README.md
```

## Inicio Rápido con Docker

### Requisitos

- Docker Engine 20.10+
- Docker Compose v2.0+
- 8GB RAM mínimo

### 1. Clonar y Entrar al Proyecto

```bash
git clone <repo-url>
cd SchemaMind
```

### 2. Iniciar Servicios

```bash
docker-compose up -d
```

### 3. Descargar Modelo de Ollama

```bash
docker exec -it schemamind-ollama ollama pull llama3.2
```

### 4. Acceder

| Servicio | URL |
|----------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |

## Servicios Docker

| Servicio | Puerto | Descripción |
|----------|--------|-------------|
| **ollama** | 11434 | Modelo de IA local (llama3.2) |
| **postgres** | 5432 | PostgreSQL |
| **backend** | 8000 | FastAPI |
| **frontend** | 3000 | Next.js |

## Comandos Docker

```bash
# Iniciar
docker-compose up -d

# Detener
docker-compose down

# Detener con volúmenes
docker-compose down -v

# Ver logs
docker-compose logs -f

# Reiniciar servicio
docker-compose restart backend
```

## Desarrollo Local

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Ollama

```bash
ollama pull llama3.2
```

## Prompts del Sistema

### Prompt 1: system_prompt.md (FIJO)

Define el rol del DBA experto. **No editable.**

### Prompt 2: business_context.md (EDITABLE)

Define el contexto específico de la empresa. Se modifica desde la UI o editando el archivo.

## API Endpoints

### Prompts
- `GET /api/v1/prompt/system` - Obtener prompt de sistema
- `GET /api/v1/prompt/context` - Obtener contexto empresarial
- `PUT /api/v1/prompt/context` - Actualizar contexto empresarial

### Chat
- `POST /api/v1/chat/query` - Pregunta en NL → SQL → Respuesta
- `GET /api/v1/chat/schema/explain` - Explicar esquema
- `POST /api/v1/chat/recommendations` - Recomendaciones

### Schema
- `GET /api/v1/schema/tables` - Listar tablas
- `GET /api/v1/schema/tables/{name}` - Info de tabla
- `GET /api/v1/schema/relations` - Relaciones FK
- `GET /api/v1/schema/full` - Esquema completo

### SQL
- `GET /api/v1/sql/validate` - Validar SQL
- `POST /api/v1/sql/execute` - Ejecutar SQL

## Stack Tecnológico

| Componente | Tecnología |
|------------|-----------|
| Backend | FastAPI + Python |
| ORM | SQLAlchemy |
| IA Framework | LangChain + LangGraph |
| LLM | Ollama local (llama3.2) |
| Frontend | Next.js 14 + Tailwind |
| Database | PostgreSQL |
| Container | Docker Compose |

## Licencia

MIT
