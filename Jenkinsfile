pipeline {
    agent any
    triggers {
        githubPush()
    }

    stages {
        stage('1. Checkout') {
            steps {
                echo "Code checked out automatically from GitHub!"
                echo "Python Testing"
            }
        }

        stage('2. Run Unit Tests') {
            steps {
                sh 'pytest --junitxml=test-results.xml'
            }
            post {
                always {
                    // Publishes visual pass/fail test graphs in the Jenkins UI
                    junit 'test-results.xml'
                }
            }
        }
    }
}
