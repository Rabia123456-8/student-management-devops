pipeline {
    agent any
    environment {
        COMPOSE = '/usr/local/bin/docker-compose'
        COMPOSE_PROJECT_NAME = 'student-management-devops'
        EMAIL_TO = 'rabiatahir432@gmail.com'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Stage 1 - Code Linting') {
            steps {
                sh 'python3 -m pip install --user flake8'
                sh 'export PATH="$HOME/.local/bin:$PATH"; flake8 app.py --max-line-length=100 --statistics'
            }
        }
        stage('Stage 2 - Code Build') {
            steps {
                sh 'python3 -m pip install --user -r requirements.txt'
                sh 'docker build -t student-management-app:${BUILD_NUMBER} .'
            }
        }
        stage('Stage 3 - Containerized Deployment') {
            steps {
                sh '''
                    ${COMPOSE} up -d --build db app
                    for i in $(seq 1 30); do
                      if curl -fsS http://localhost:5000/health; then exit 0; fi
                      sleep 2
                    done
                    echo "Application did not become healthy"
                    exit 1
                '''
            }
        }
        stage('Stage 4 - Selenium Testing') {
            steps {
                sh '''
                    docker build -t student-management-selenium:${BUILD_NUMBER} ./tests
                    docker run --rm --network student-management-devops_default \
                      -e APP_URL=http://app.local:5000 \
                      -v "$WORKSPACE:/reports" \
                      student-management-selenium:${BUILD_NUMBER} \
                      pytest -v --junitxml=/reports/report.xml
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'report.xml'
                    archiveArtifacts artifacts: 'report.xml', allowEmptyArchive: true
                }
            }
        }
    }
    post {
        success {
            emailext(
                to: "${EMAIL_TO}",
                subject: "SUCCESS: ${JOB_NAME} #${BUILD_NUMBER}",
                body: "Build: ${BUILD_NUMBER}\nStatus: SUCCESS\nJenkins URL: ${BUILD_URL}",
                attachmentsPattern: 'report.xml'
            )
        }
        failure {
            emailext(
                to: "${EMAIL_TO}",
                subject: "FAILED: ${JOB_NAME} #${BUILD_NUMBER}",
                body: "Build: ${BUILD_NUMBER}\nStatus: FAILURE\nJenkins URL: ${BUILD_URL}",
                attachmentsPattern: 'report.xml'
            )
        }
    }
}
