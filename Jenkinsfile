pipeline {
    agent any

    environment {
        PATH = "/Users/Athithyaraagul/google-cloud-sdk/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
    }

    parameters {
        choice(name: 'MODULE', choices: ['etl','analytics','ingestion'], description: 'Select module')
        string(name: 'GCS_BUCKET', defaultValue: 'my-bucket', description: 'GCS bucket')
        string(name: 'PROJECT_ID', defaultValue: 'my-project', description: 'GCP Project')
    }

    stages {

        stage('Verify Workspace') {
            steps {
                sh '''
                echo "Workspace contents:"
                ls -R
                '''
            }
        }

        stage('Authenticate GCP') {
            steps {
                withCredentials([file(credentialsId: 'gcp-sa', variable: 'SA_KEY')]) {
                    sh '''
                    gcloud auth activate-service-account --key-file=$SA_KEY
                    gcloud config set project ${PROJECT_ID}
                    gcloud auth list
                    '''
                }
            }
        }

        stage('Upload Module') {
            steps {
                sh '''
                SRC="modules/${MODULE}/scripts"
                DEST="gs://${GCS_BUCKET}/pyspark_modules/${MODULE}/"

                gsutil -m cp -r ${SRC}/* ${DEST}
                '''
            }
        }
    }
}