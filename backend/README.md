# SchemaMind Backend

Backend de SchemaMind - API para análisis inteligente de esquemas de bases de datos.

## Estructura

```
backend/
├── prompts/
│   ├── system_prompt.md        # Prompt fijo del DBA experto
│   └── business_context.md    # Contexto empresarial editable
├── backend/
│   ├── main.py                 # Entry point FastAPI
│   ├── api/
│   │   ├── routes.py           # Endpoints de la API
│   │   └── models.py           # Modelos Pydantic
│   ├── core/
│   │   ├── config.py           # Configuración
│   │   └── prompt_loader.py    # Carga de prompts
│   ├── agents/
│   │   ├── sql_agent.py        # Agente SQL con LangChain
│   │   └── schema_analyzer.py  # Análisis de esquema
│   ├── db/
│   │   ├── connection.py       # Conexión a BD
│   │   └── schemas.py          # Modelos SQLAlchemy
│   └── services/
│       ├── query_service.py    # Servicios de consulta
│       └── schema_service.py   # Servicios de esquema
├── requirements.txt
└── .env.example
```

## Instalación

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Configuración

Copiar `.env.example` a `.env` y configurar:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
DATABASE_URL=sqlite:///./schemamind.db
```

## Ejecución

```bash
uvicorn backend.main:app --reload
```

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
- `GET /api/v1/sql/validate` - Validar consulta SQL
- `POST /api/v1/sql/execute` - Ejecutar consulta

## Requisitos

- Python 3.11+
- Ollama ejecutándose (https://ollama.com)
