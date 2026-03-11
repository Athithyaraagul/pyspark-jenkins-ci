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

        string(
            name: 'PROJECT_ID',
            defaultValue: 'my-project',
            description: 'GCP Project'
        )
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

                if [ ! -d "$SRC" ]; then
                    echo "Module directory missing"
                    exit 1
                fi

                gsutil -m cp -r ${SRC}/* ${DEST}
                '''
            }
        }
    }
}