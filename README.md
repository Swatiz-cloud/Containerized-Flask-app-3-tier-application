# 3-Tier Containerized Application Using Docker Compose

## Project Overview

This project demonstrates a 3-Tier Architecture using Docker Compose. It consists of three independent services running in separate Docker containers.

### Technologies Used

- Docker
- Docker Compose
- Nginx
- Python Flask
- MySQL 8.0
- Docker Volumes
- Docker Bridge Networks

## Architecture

```text
                 User / Browser
                       |
                  Port 8080
                       |
                +-------------+
                |  Web Tier   |
                |    Nginx    |
                +-------------+
                       |
                Frontend Network
                       |
                +-------------+
                | Application |
                | Python Flask|
                +-------------+
                       |
                 Backend Network
                       |
                +-------------+
                | Database    |
                |   MySQL     |
                +-------------+
```

## Project Structure

```text
3-tier-docker/
│
├── docker-compose.yml
│
├── web/
│   └── nginx.conf
│
└── app/
    ├── Dockerfile
    ├── requirements.txt
    └── app.py
```

## Architecture Components

### 1. Web Tier - Nginx

- Uses the official Nginx Docker image.
- Exposes application on port 8080.
- Works as a reverse proxy.
- Forwards requests to the Flask application.
- Connected to the frontend network.

### 2. Application Tier - Flask

- Uses a custom Docker image.
- Runs Python Flask application on port 5000.
- Connects to MySQL database.
- Connected to frontend and backend networks.

### 3. Database Tier - MySQL

- Uses the official MySQL 8.0 image.
- Creates a database named `studentdb`.
- Stores database files in a persistent Docker volume.
- Connected only to the backend network.

## Docker Networks

Two custom bridge networks are configured.

| Network | Connected Containers |
|---|---|
| frontend | Web, App |
| backend | App, DB |

Network isolation ensures that the Web container cannot directly communicate with the Database container.

## Docker Volumes

Named volumes are used for persistent storage.

| Volume | Mount Path | Purpose |
|---|---|---|
| web-data | /usr/share/nginx/html | Web content |
| db-data | /var/lib/mysql | Database storage |

Database data remains available even after containers are stopped or recreated.

## Prerequisites

Install the following before running the project:

- Docker Engine
- Docker Compose Plugin
- Git

Verify installation:

```bash
docker --version
docker compose version
```

## How to Run the Project

### Step 1: Clone Repository

```bash
git clone https://github.com/USERNAME/3-tier-docker.git
```

### Step 2: Navigate to Project Directory

```bash
cd 3-tier-docker
```

### Step 3: Build and Start Containers

```bash
docker compose up -d --build
```

### Step 4: Verify Running Containers

```bash
docker compose ps
```

### Step 5: Access Application

Open your browser:

http://localhost:8080

## Useful Docker Compose Commands

### Start Containers

```bash
docker compose up -d
```

### Stop Containers

```bash
docker compose stop
```

### Stop and Remove Containers

```bash
docker compose down
```

### Rebuild Images

```bash
docker compose up -d --build
```

### View Logs

```bash
docker compose logs -f
```

### View Specific Service Logs

```bash
docker compose logs -f web
docker compose logs -f app
docker compose logs -f db
```

### List Running Containers

```bash
docker ps
```

### List Docker Networks

```bash
docker network ls
```

### List Docker Volumes

```bash
docker volume ls
```

## Troubleshooting

### 1. Container Not Starting

```bash
docker compose ps
docker compose logs
```

### 2. Database Connection Error

```bash
docker compose logs db
```

Wait until MySQL initialization is complete before accessing the application.

### 3. Port Already in Use

Change the host port in docker-compose.yml:

```yaml
ports:
  - "9090:80"
```

Now access:

http://localhost:9090

## Learning Outcomes

After completing this project, learners will understand:

- Multi-container application deployment.
- Docker Compose configuration.
- Custom Docker bridge networks.
- Container-to-container communication.
- Named volumes and persistent storage.
- Environment variables.
- Nginx reverse proxy configuration.
- Flask application containerization.
- MySQL container deployment.
- Service dependencies and container management.

## Future Enhancements

- Implement CRUD operations using Flask and MySQL.
- Add MySQL health checks.
- Use Docker secrets for credentials.
- Implement CI/CD using Jenkins or GitHub Actions.
- Deploy the application on AWS EC2.

## Author

**Swati Zampal**
**Fortune Cloud Technologies**

Project: 3-Tier Containerized Application Using Docker Compose

---

**Note:** This project is developed for educational purposes to demonstrate Docker Compose, container networking, and persistent storage.
