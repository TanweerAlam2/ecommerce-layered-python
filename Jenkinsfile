
pipeline {
    agent any

    environment {
        APP_NAME = 'ecommerce-layered-api'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {

        stage('Git Checkout') {
            steps {
                echo 'Downloading Python source code from GitHub'
                checkout scm
            }
        }

        stage('Python Environment') {
            steps {
                sh '''
                    echo "Checking Python version"
                    python3 --version

                    echo "Creating virtual environment"
                    python3 -m venv .venv

                    echo "Upgrading pip"
                    .venv/bin/python -m pip install --upgrade pip
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Application Validation') {
            steps {
                sh '''
                    echo "Validating Python source files"
                    .venv/bin/python -m compileall -q app
                    echo "Python source validation successful"
                '''
            }
        }

        stage('Docker Build') {
            steps {
                sh '''
                    echo "Building E-commerce Docker image"

                    docker build \
                      -t ${APP_NAME}:${IMAGE_TAG} \
                      -t ${APP_NAME}:latest .

                    docker images
                '''
            }
        }
    }

    post {
        success {
            echo 'E-commerce application CI build completed successfully!'
        }

        failure {
            echo 'CI pipeline failed. Check Jenkins console output.'
        }

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}
