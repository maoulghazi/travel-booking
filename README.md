SkyTravel — End-to-End DevOps & Cloud-Native Pipeline

A containerized travel booking backend API built with FastAPI, designed to demonstrate an end-to-end DevOps workflow covering containerization, orchestration, Infrastructure as Code (IaC), automated testing, CI/CD, and centralized observability.

🏗️ Architecture & Tech Stack

Afficher le code
Télécharger le diagramme au format SVG

Domain	Tools Used	Purpose
Application
	Python 3.11, FastAPI, Uvicorn	REST API serving flight/hotel listings and health probes (/, /api/v1/flights, /api/v1/hotels)
Containerization
	Docker, Docker Compose	Lightweight multi-layer container image and local multi-service orchestration
Orchestration
	Kubernetes (Minikube)	High-availability Deployment (replicas: 2), liveness probes, and NodePort Service routing
Infrastructure as Code
	Terraform, Floci (Local AWS)	Declarative provisioning of AWS S3 (skytravel-booking-receipts) and DynamoDB (skytravel-bookings)
Config Management
	Ansible	Idempotent environment setup and configuration generation via YAML playbooks
Testing & Reporting
	Pytest, Allure, Apache JMeter	Automated unit test suite, HTML test reporting, and concurrent load/stress testing
CI/CD Automation
	GitHub Actions	Automated pipeline running unit tests, Allure artifact uploads, and Docker builds on every push
Observability
	Fluentd, Grafana	Centralized JSON log aggregation via Docker logging drivers and metrics visualization UI

🏗️ Architecture & Tech StackExporter vers Sheets

📂 Repository Structure

Afficher le code
Télécharger le diagramme au format SVG

🚀 Quick Start


1. Run the Full Stack with Observability (Docker Compose)

bash
docker compose up -d
Utilisez le code avec précaution.
• API Docs (Swagger UI): http://localhost:8000/docs
• Grafana Dashboard: http://localhost:3000 (admin / admin)
• Centralized Logs: Streamed via Fluentd to ./logs/

2. Deploy to Kubernetes (Minikube)

bash
docker build -t travel-app:v1 .
minikube image load travel-app:v1
kubectl apply -f k8s/
minikube service travel-api-service
Utilisez le code avec précaution.

3. Provision Cloud Resources (Terraform + Floci)

bash
cd terraform
terraform init
terraform apply
Utilisez le code avec précaution.

4. Run Automated Tests

bash
pytest --alluredir=allure-results
Utilisez le code avec précaution.