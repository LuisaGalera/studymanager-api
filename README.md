# StudyManager API

API RESTful desenvolvida com **FastAPI + SQLAlchemy**, seguindo princípios de **Arquitetura Limpa**, **Clean Code**, **ORM** e **tratamento padronizado de erros**.

## Estrutura do projeto

```bash
studymanager_api/
├── app/
│   ├── core/
│   │   ├── database.py
│   │   ├── exceptions.py
│   │   └── responses.py
│   ├── entities/
│   │   └── models.py
│   ├── repositories/
│   │   ├── user_repository.py
│   │   ├── course_repository.py
│   │   └── enrollment_repository.py
│   ├── routes/
│   │   ├── user_routes.py
│   │   ├── course_routes.py
│   │   └── enrollment_routes.py
│   ├── schemas/
│   │   ├── user_schema.py
│   │   ├── course_schema.py
│   │   └── enrollment_schema.py
│   ├── services/
│   │   ├── user_service.py
│   │   ├── course_service.py
│   │   └── enrollment_service.py
│   └── main.py
└── requirements.txt
```

## Justificativa da organização

A organização foi separada em camadas para deixar o projeto mais limpo, escalável e fácil de manter. As **routes** recebem as requisições e devolvem as respostas, sem conter regras de negócio. As **services** concentram a lógica da aplicação e validações. Os **repositories** cuidam do acesso ao banco de dados com SQLAlchemy. As **entities** representam os modelos do sistema, enquanto **schemas** fazem a validação e serialização dos dados. Já a pasta **core** concentra configurações gerais, respostas padronizadas e tratamento de exceções.

## Como rodar

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Execute o projeto
```bash
uvicorn app.main:app --reload
```

### 3. Acesse a documentação
- Swagger: `http://127.0.0.1:8000/docs`

## Endpoints

### Usuários
- `POST /users`
- `GET /users`
- `GET /users/{id}`
- `PUT /users/{id}`
- `DELETE /users/{id}`

### Cursos
- `POST /courses`
- `GET /courses`
- `GET /courses/{id}`
- `PUT /courses/{id}`
- `DELETE /courses/{id}`

### Matrículas
- `POST /enrollments`

### Consulta relacional
- `GET /users/{id}/courses`
