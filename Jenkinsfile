pipeline {
    agent any

    environment {
        IMAGE      = 'cicd-site-125'
        TEST_IMAGE = 'selenium-agent-125'
        STAGING    = 'staging-125'
        PROD       = 'prod-125'
        NET        = 'cicd-net-125'
        PROD_PORT  = '8090'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Package') {
            steps {
                sh 'docker build -t ${IMAGE}:${BUILD_NUMBER} -t ${IMAGE}:latest .'
            }
        }

        stage('Start Staging') {
            steps {
                sh '''
                    docker network create ${NET} || true
                    docker rm -f ${STAGING} || true
                    docker run -d --name ${STAGING} --network ${NET} ${IMAGE}:${BUILD_NUMBER}
                    sleep 3
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    docker build -t ${TEST_IMAGE} ./tests
                    docker rm -f tests-125 || true
                    docker run --name tests-125 --network ${NET} \
                        -e BASE_URL=http://${STAGING}:80 \
                        ${TEST_IMAGE} \
                        pytest -v --junitxml=/tests/results.xml
                '''
            }
            post {
                always {
                    sh '''
                        docker cp tests-125:/tests/results.xml ./results.xml || true
                        docker cp tests-125:/tests/screenshots ./screenshots || true
                    '''
                    junit allowEmptyResults: true, testResults: 'results.xml'
                    archiveArtifacts artifacts: 'screenshots/**', allowEmptyArchive: true
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f ${PROD} || true
                    docker run -d --name ${PROD} -p ${PROD_PORT}:80 ${IMAGE}:${BUILD_NUMBER}
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f ${STAGING} tests-125 || true'
        }
    }
}
