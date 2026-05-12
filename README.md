# Scalable Folder Structure 

api-automation/
│
├── docker/
│   └── docker-compose.yml
│
├── src/
│   ├── clients/
│   │   ├── api_client.py
│   │   ├── auth.py
│   │
│   ├── config/
│   │   ├── settings.py
│   │
│   ├── utils/
│   │   ├── logger.py
│   │   ├── faker_data.py
│   │
│   ├── schemas/
│   │   ├── openapi_schema.py
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_tenant_isolation.py
│   ├── test_contract.py
│   ├── test_crud.py
│   ├── test_negative.py
│
├── performance/
│   ├── locustfile.py
│
├── reports/
│   ├── .gitkeep
│
├── pytest.ini
├── requirements.txt
├── README.md
└── exec_all.sh

# To run as a Single Execution run the below command 

```bash:
chmod +x exec_all.sh
./exec_all.sh
```

# Manual Run Script 
Run:
```bash
docker-compose -f docker/docker-compose.yml up -d
pytest -v --html=reports/report.html
```
# Manually Open Reports
Run:
```bash
open reports/report.html 