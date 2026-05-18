pipeline {
    agent any
    
    stages {
        stage('Setup Environment') {
            steps {
                sh '''
                python3 -m venv venv
                . venv/bin/activate
                pip install -r requirements.txt
                '''
            }
        }
        stage('Data Preparation') {
            steps {
                sh '''
                . venv/bin/activate
                python data_prep.py
                '''
            }
        }
        stage('Train Model') {
            steps {
                sh '''
                . venv/bin/activate
                python train.py
                '''
            }
        }
        stage('Deploy Service') {
            steps {
                sh '''
                . venv/bin/activate
                # Убиваем старый процесс Flask, если он вдруг остался
                pkill -f "python app.py" || true
                
                # Магия для Jenkins: запрещаем ему убивать фоновые процессы этой сборки
                export JENKINS_NODE_COOKIE=dontKillMe
                export BUILD_ID=dontKillMe
                
                # Запускаем Flask в фоновом режиме
                nohup python app.py > flask.log 2>&1 &
                
                # Даем серверу 5 секунд, чтобы он точно успел инициализироваться
                sleep 5
                '''
       
            }
        }
    }
}
