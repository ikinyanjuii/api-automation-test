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

# Run Performance Test
Run:
```bash:
locust -f performance/locustfile.py
```

# Manually Open Reports
Run:
```bash
open reports/report.html 
```