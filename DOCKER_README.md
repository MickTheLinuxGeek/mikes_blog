# Docker Setup for Modern Blog Application

This document provides instructions for setting up and running the Modern Blog Application using Docker and Docker Compose.

## Prerequisites

- Docker (version 20.10 or higher)
- Docker Compose (version 2.0 or higher)

## Project Structure

```
.
├── Dockerfile.backend          # Django backend container
├── Dockerfile.frontend         # React frontend production container
├── Dockerfile.frontend.dev     # React frontend development container
├── docker-compose.yml          # Main compose file (production)
├── docker-compose.dev.yml      # Development compose file
├── nginx.conf                  # Nginx configuration for production
├── .dockerignore              # Docker ignore file
└── DOCKER_README.md           # This file
```

## Services

The application consists of the following services:

1. **PostgreSQL Database** (`db`) - Port 5432
2. **Redis Cache** (`redis`) - Port 6379
3. **Django Backend** (`backend`) - Port 8000
4. **React Frontend** (`frontend`) - Port 3000 (dev) / Port 80 (prod)

## Development Setup

### 1. Start Development Environment

```bash
# Start all services in development mode
docker-compose -f docker-compose.dev.yml up --build

# Start services in background
docker-compose -f docker-compose.dev.yml up -d --build

# View logs
docker-compose -f docker-compose.dev.yml logs -f
```

### 2. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Django Admin**: http://localhost:8000/admin
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

### 3. Development Commands

```bash
# Stop all services
docker-compose -f docker-compose.dev.yml down

# Stop and remove volumes (clean slate)
docker-compose -f docker-compose.dev.yml down -v

# Rebuild specific service
docker-compose -f docker-compose.dev.yml build backend
docker-compose -f docker-compose.dev.yml build frontend

# Execute commands in running containers
docker-compose -f docker-compose.dev.yml exec backend python manage.py migrate
docker-compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser
docker-compose -f docker-compose.dev.yml exec frontend npm install
```

## Production Setup

### 1. Start Production Environment

```bash
# Start all services in production mode
docker-compose up --build

# Start with production frontend (nginx)
docker-compose --profile production up --build

# Start services in background
docker-compose up -d --build
```

### 2. Access the Application

- **Application**: http://localhost
- **Backend API**: http://localhost/api
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

## Environment Variables

### Backend Environment Variables

- `DEBUG`: Set to 1 for development, 0 for production
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `CORS_ALLOWED_ORIGINS`: Comma-separated list of allowed CORS origins
- `SECRET_KEY`: Django secret key (change in production)

### Frontend Environment Variables

- `REACT_APP_API_URL`: Backend API URL
- `CHOKIDAR_USEPOLLING`: Enable file watching in Docker (development)

## Data Persistence

The following volumes are created for data persistence:

- `postgres_data`: PostgreSQL database files
- `redis_data`: Redis data files
- `media_files`: Django media files (uploads)

## Troubleshooting

### Common Issues

1. **Port conflicts**: Ensure ports 3000, 5432, 6379, and 8000 are not in use
2. **Permission issues**: On Linux, you may need to adjust file permissions
3. **Build failures**: Clear Docker cache with `docker system prune -a`

### Useful Commands

```bash
# View running containers
docker ps

# View all containers (including stopped)
docker ps -a

# View Docker images
docker images

# Remove unused containers, networks, images
docker system prune

# View container logs
docker logs <container_name>

# Execute shell in container
docker exec -it <container_name> /bin/bash
```

### Database Management

```bash
# Create database backup
docker-compose -f docker-compose.dev.yml exec db pg_dump -U blog_user blog_db > backup.sql

# Restore database backup
docker-compose -f docker-compose.dev.yml exec -T db psql -U blog_user blog_db < backup.sql

# Access PostgreSQL shell
docker-compose -f docker-compose.dev.yml exec db psql -U blog_user blog_db
```

### Redis Management

```bash
# Access Redis CLI
docker-compose -f docker-compose.dev.yml exec redis redis-cli

# Clear Redis cache
docker-compose -f docker-compose.dev.yml exec redis redis-cli FLUSHALL
```

## Health Checks

Both PostgreSQL and Redis services include health checks:

- **PostgreSQL**: Checks if the database is ready to accept connections
- **Redis**: Pings the Redis server

Services will wait for dependencies to be healthy before starting.

## Security Notes

- Change default passwords in production
- Use environment files (.env) for sensitive data
- Configure proper firewall rules
- Use HTTPS in production
- Regularly update base images

## Next Steps

1. Create backend and frontend directories with your application code
2. Add requirements.txt for Python dependencies
3. Add package.json for Node.js dependencies
4. Configure environment variables for your specific setup
5. Set up CI/CD pipeline for automated deployments