\# Akaion – LifeOS Workflow Service (FastAPI)



This project is a minimal workflow execution service built with FastAPI.



It accepts task requests, executes a multi-step workflow in the background, and exposes task status and results via API.



\## Features



\- FastAPI with Swagger documentation

\- Background task execution (async workflow)

\- Modular workflow engine separation

\- Docker-ready for cloud deployment



\## Run locally (Windows)



Install dependencies:

python -m pip install -r requirements.txt



Start server:

python -m uvicorn app.main:app --reload



Open:

http://127.0.0.1:8000/docs



\## API Endpoints



GET /health  

POST /tasks  

GET /tasks/{task\_id}



Example request:



{

&nbsp; "type": "clean\_inbox",

&nbsp; "user\_id": "123"

}



\## Docker



Build:

docker build -t akaion-lifeos .



Run:

docker run -p 8080:8080 akaion-lifeos



