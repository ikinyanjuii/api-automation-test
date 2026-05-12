#!/bin/bash
docker-compose -f docker/docker-compose.yml up -d
sleep 10
pytest --html=reports/report.html
locust -f performance/locustfile.py --headless -u 100 -r 100 -t 1m
open reports/report.html 
