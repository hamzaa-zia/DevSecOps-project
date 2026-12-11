pipeline {
    agent any

    stages {

        stage('Test') {
            steps {
                echo 'Pipeline Triggered Successfully'
            }
        }

        stage('SonarQube Analysis') {
            steps {

                script {

                    def scannerHome = tool 'SonarScanner'

                    withSonarQubeEnv('SonarQube') {

                        sh """
                        ${scannerHome}/bin/sonar-scanner
                        """
                    }
                }
            }
        }

    }
}
