pipeline {
    agent any

    parameters {
        choice(
            name: 'MODULE',
            choices: ['etl','analytics','ingestion'],
            description: 'Select module'
        )

        string(
            name: 'GCS_BUCKET',
            defaultValue: 'my-bucket',
            description: 'GCS bucket'
        )
    }

    stages {

        stage('Checkout') {
            steps {
                git url: 'https://github.com/<your-org>/my-pyspark-ci.git'
            }
        }

        stage('Authenticate GCP') {
            steps {
                withCredentials([file(credentialsId: 'gcp-sa', variable: 'SA_KEY')]) {
                    sh '''
                    gcloud auth activate-service-account --key-file=$SA_KEY
                    '''
                }
            }
        }

        stage('Upload Module') {
            steps {
                sh '''
                SRC="modules/${MODULE}/scripts"
                DEST="gs://${GCS_BUCKET}/pyspark_modules/${MODULE}/"

                echo "Uploading ${SRC} → ${DEST}"

                gsutil -m cp -r ${SRC}/* ${DEST}
                '''
            }
        }

    }
}