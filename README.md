# VetAgenda API

API de agendamento de consultas para clínicas veterinárias.

## Tecnologias
- Python 3.12+
- FastAPI
- Uvicorn

## Como rodar o projeto

```bash
git clone https://github.com/GabrielSantos92/vetagenda-api.git
cd vetagenda-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Acesse a documentação em http://127.0.0.1:8000/docs

## Endpoints disponíveis
| Método | Rota | Descrição |
| --- | --- | --- |
| GET | /health | Verifica se a API está no ar |