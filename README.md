# Student Management DevOps Project

A Student Management Web Application built using Flask and PostgreSQL, with Docker, Jenkins, and Selenium for DevOps automation.

## 1. Project Overview

This project demonstrates a complete DevOps workflow for a Student Management System. It uses Docker for containerization, Jenkins for continuous integration and deployment, and Selenium for automated testing.

## 2. Technologies Used

- Python Flask
- PostgreSQL
- Docker
- Docker Compose
- Jenkins
- Selenium
- GitHub

## 3. Run Application Locally

Make sure Docker Desktop is installed and running.

Open the project folder in VS Code and run:

```bash
docker compose up --build -d
```

Open the application in your browser:

http://localhost:5000

You can add students using the application form.

## 4. Check Docker Containers

Run:

```bash
docker compose ps
```

The application and PostgreSQL database should be running.

## 5. Run Selenium Tests

Build the Selenium testing image:

```bash
docker build -t student-management-selenium ./tests
```

Run Selenium tests:

```bash
docker run --rm --network student-management-devops_default -e APP_URL=http://app:5000 student-management-selenium
```

## 6. Stop the Application

Run:

```bash
docker compose down
```

## 7. Jenkins Pipeline

Jenkins is used to automate the DevOps pipeline.

The pipeline includes:

1. Fetching source code from GitHub.
2. Performing code linting.
3. Building the application.
4. Deploying Docker containers.
5. Running Selenium automated tests.
6. Generating test reports.
7. Sending build notifications.

## 8. GitHub Repository

Project source code:

https://github.com/Rabia123456-8/student-management-devops

## 9. Conclusion

This project demonstrates how DevOps tools can automate application development, testing, containerization, and deployment.
