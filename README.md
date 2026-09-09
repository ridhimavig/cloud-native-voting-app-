# CI/CD enabled
# Cloud-Native Voting App

A containerized, Kubernetes-based voting application with automated CI/CD using GitHub Actions and GitHub Container Registry (GHCR).

## Architecture

```text
                         ┌─────────────────┐
                         │     GitHub      │
                         │     Repository  │
                         └────────┬────────┘
                                  │
                                  ▼
                         ┌─────────────────┐
                         │ GitHub Actions  │
                         │     CI/CD       │
                         └────────┬────────┘
                                  │
                           Build & Push
                                  │
                                  ▼
                         ┌─────────────────┐
                         │      GHCR       │
                         │ Container Images│
                         └────────┬────────┘
                                  │
                                  ▼
                     ┌────────────────────────┐
                     │       Kubernetes       │
                     │                        │
                     │  ┌──────┐    ┌──────┐ │
                     │  │ Vote │───▶│ Redis│ │
                     │  └──────┘    └──┬───┘ │
                     │                  │     │
                     │                  ▼     │
                     │              ┌────────┐│
                     │              │ Worker ││
                     │              └───┬────┘│
                     │                  │     │
                     │                  ▼     │
                     │            ┌──────────┐│
                     │            │PostgreSQL││
                     │            └────┬─────┘│
                     │                 │      │
                     │                 ▼      │
                     │            ┌────────┐  │
                     │            │ Result │  │
                     │            └────────┘  │
                     └────────────────────────┘
```

## Tech Stack

* **Docker** – Containerization
* **Docker Compose** – Local multi-container development
* **Kubernetes** – Container orchestration
* **Helm** – Kubernetes package management
* **GitHub Actions** – CI/CD automation
* **GitHub Container Registry (GHCR)** – Container image registry
* **Redis** – Voting queue
* **PostgreSQL** – Persistent vote storage
* **Python** – Application and worker services

## Application Flow

1. Users submit votes through the **Vote** frontend.
2. Votes are sent to **Redis**.
3. The **Worker** consumes votes from Redis.
4. Votes are stored in **PostgreSQL**.
5. The **Result** frontend reads the stored data and displays the results.

## Project Structure

```text
cloud-native-voting-app/
│
├── .github/
│   └── workflows/
│       └── docker-build.yml
│
├── vote/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
│
├── worker/
│   ├── Dockerfile
│   ├── worker.py
│   └── requirements.txt
│
├── result/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
│
├── postgres/
│   └── init.sql
│
├── k8s/
│   ├── backend.yaml
│   ├── redis.yaml
│   └── vote.yaml
│
├── helm/
│   └── voting-app/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│
├── docker-compose.yml
└── README.md
```

## CI/CD Pipeline

The project uses GitHub Actions to automatically build and publish application images.

On every push to the `main` branch:

```text
Git Push
   │
   ▼
GitHub Actions
   │
   ├── Build vote image
   ├── Build worker image
   └── Build result image
   │
   ▼
Push images to GHCR
```

Images are tagged using the Git commit SHA to provide immutable image versions.

Example:

```text
ghcr.io/<username>/voting-vote:<commit-sha>
ghcr.io/<username>/voting-worker:<commit-sha>
ghcr.io/<username>/voting-result:<commit-sha>
```

## Running Locally with Docker Compose

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

Stop the application:

```bash
docker compose down
```

## Deploying to Kubernetes with Helm

Make sure the Docker Desktop Kubernetes context is active:

```bash
kubectl config use-context docker-desktop
```

Check the cluster:

```bash
kubectl get nodes
```

Install the Helm chart:

```bash
helm install voting-app ./helm/voting-app
```

If the release already exists, upgrade it:

```bash
helm upgrade voting-app ./helm/voting-app
```

Check the deployment:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
```

## Accessing the Voting Application

Forward the Kubernetes service to the local machine:

```bash
kubectl port-forward svc/vote 8080:5000
```

Open:

```text
http://localhost:8080
```

## Useful Kubernetes Commands

Check pods:

```bash
kubectl get pods
```

Check services:

```bash
kubectl get svc
```

Check deployments:

```bash
kubectl get deployments
```

Check Helm releases:

```bash
helm list
```

Check Helm release status:

```bash
helm status voting-app
```

View application logs:

```bash
kubectl logs deployment/vote
kubectl logs deployment/worker
kubectl logs deployment/result
```

## Key DevOps Concepts Demonstrated

* Containerization with Docker
* Multi-service application architecture
* Kubernetes Deployments and Services
* Helm chart templating
* Environment-based configuration using Helm values
* Immutable container image versioning
* CI/CD automation with GitHub Actions
* Container image publishing to GHCR
* Kubernetes application deployment and troubleshooting
* Service-to-service communication inside Kubernetes

## Future Improvements

Potential next steps include:

* Kubernetes Ingress
* TLS with cert-manager
* Horizontal Pod Autoscaling (HPA)
* Prometheus and Grafana monitoring
* GitOps deployment with Argo CD
* Infrastructure as Code with Terraform
* Automated deployment from CI/CD to Kubernetes
* Security scanning for container images

## Author

**Ridhima Vig**

Cloud / DevOps project demonstrating containerization, Kubernetes orchestration, Helm, and CI/CD automation.

