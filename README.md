# Student Management DevOps Project

Flask + PostgreSQL application with Docker, Jenkins and Selenium.

## Run locally
Install Docker Desktop. Open this folder in VS Code and run:

```bash
docker compose up --build -d
```

Open http://localhost:5000 and add a student.

Check containers:
```bash
docker compose ps
```

Run the separate Selenium test image:
```bash
docker build -t student-management-selenium ./tests
docker run --rm --network student-management-devops_default -e APP_URL=http://app:5000 student-management-selenium
```

Stop:
```bash
docker compose down
```

## Jenkins / EC2
1. Give Jenkins Docker access: `sudo usermod -aG docker jenkins`
2. Restart Jenkins: `sudo systemctl restart jenkins`
3. Confirm `/usr/local/bin/docker-compose` exists and is executable.
4. Create a Jenkins Pipeline job. Choose **Pipeline script from SCM**, Git, your public GitHub URL, actual default branch, and Script Path `Jenkinsfile`.
5. Allow inbound TCP 5000 from your own IP in the EC2 security group. Restrict port 8080 to your own IP.
6. Jenkinsfile assumes Docker Compose network `student-management-devops_default`. Keep this project name or update that network name.

## Assignment email stage
SMTP server details and recipient email are account-specific, so they are not hardcoded. Configure SMTP in **Manage Jenkins > System**, then add the Email Extension post-build step with build number, result, Jenkins URL and `report.xml` attachment. Never commit SMTP passwords.


## Configure the Jenkins email stage
Before running the pipeline, replace `YOUR_EMAIL@example.com` in `Jenkinsfile` with your email address. In Jenkins, install/enable the **Email Extension** plugin and configure SMTP under **Manage Jenkins > System**. The pipeline then sends build number, status, Jenkins URL and attaches `report.xml`. Email delivery will fail until valid SMTP settings and a valid recipient are configured.
