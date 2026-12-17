# Jenkins CI/CD Pipeline with Docker

A hands-on DevOps project demonstrating Continuous Integration (CI) using Jenkins, Docker, Docker-in-Docker, GitHub, and Docker Hub.

The pipeline automatically checks out application source code, installs Python dependencies, executes automated tests, builds a Docker image, and publishes the image to Docker Hub.

## Project Overview

This project demonstrates an automated CI workflow for a Flask application using Jenkins.

**Key features:**
- Jenkins Pipeline configured through a Jenkinsfile.
- GitHub integration for source code checkout.
- Automated Python dependency installation.
- Automated testing using Pytest.
- Docker image creation using a custom Dockerfile.
- Docker-in-Docker integration for isolated image builds.
- Secure Docker Hub authentication using Jenkins Credentials.
- Automated Docker image publishing.

## Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
Jenkins Pipeline
   |
   +--> Checkout Source Code
   |
   +--> Install Python Dependencies
   |
   +--> Run Pytest Tests
   |
   +--> Build Docker Image
   |
   +--> Tag Docker Image
   |
   +--> Push Image to Docker Hub
             |
             v
      Docker Hub Repository
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Jenkins | CI/CD pipeline automation |
| Docker | Application containerization |
| Docker Compose | Jenkins service orchestration |
| Docker-in-Docker | Isolated Docker image builds |
| Git & GitHub | Source code management |
| Python 3.13 | Application development |
| Flask | REST API application |
| Pytest | Automated testing |
| Gunicorn | Python application server |
| Docker Hub | Container image registry |
| PowerShell | Local environment management |

## Project Structure

```text
jenkins-cicd-pipeline/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   └── test_app.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── Dockerfile.jenkins
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
└── README.md
```

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application welcome message |
| `/health` | Application health status |
| `/api/info` | Application information |

## Jenkins Pipeline Stages

### 1. Checkout
Retrieves application source code from the GitHub repository.

### 2. Install Dependencies
Creates a Python virtual environment and installs dependencies from `requirements.txt`.

### 3. Run Tests
Executes automated tests using Pytest.

**Verified result:** 3 tests passed.

### 4. Build Docker Image
Builds the Flask application image using the project Dockerfile.

### 5. Push to Docker Hub
Authenticates using Jenkins Credentials, tags the image, and publishes it to Docker Hub.

## Docker Image

**Docker Hub Repository:**

https://hub.docker.com/r/tushar9975/jenkins-cicd-app

**Published Image:**

```text
tushar9975/jenkins-cicd-app:1.0.0
```

Pull the image:

```bash
docker pull tushar9975/jenkins-cicd-app:1.0.0
```

Run the container:

```bash
docker run -d \
  --name jenkins-cicd-app \
  -p 5000:5000 \
  tushar9975/jenkins-cicd-app:1.0.0
```

Test the health endpoint:

```bash
curl http://localhost:5000/health
```

## Jenkins and Docker Configuration

Jenkins runs inside a custom Docker image based on the official Jenkins LTS JDK 21 image.

The custom Jenkins image includes:
- Python 3
- Python virtual environment support
- Docker CLI
- Git and certificate support from the base environment

A separate Docker-in-Docker service provides the Docker daemon used by the pipeline.

Docker communication is configured using TLS certificates over a private Docker Compose network.

## Security Practices

- Jenkins runs as a non-root user.
- Docker Hub credentials are stored in Jenkins Credentials.
- Docker authentication uses `--password-stdin`.
- Docker-in-Docker communication uses TLS.
- The Docker daemon port is not published to the host.
- Application container runs as a non-root user (UID 10001).
- Sensitive files and Jenkins data are excluded through `.gitignore`.

**Security note:** Docker-in-Docker requires privileged container mode. This setup is intended for a local learning environment and should be hardened before production use.

## Running the Project Locally

### Prerequisites

- Docker Desktop