pipeline {
    agent any
    
    environment {
        PYTHON = 'python3'
        VENV_DIR = 'venv'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo '📥 Descargando código del repositorio...'
                checkout scm
            }
        }
        
        stage('Setup') {
            steps {
                echo '🔧 Configurando entorno virtual de Python...'
                sh '''
                    ${PYTHON} -m venv ${VENV_DIR}
                    . ${VENV_DIR}/bin/activate
                    pip install --upgrade pip
                '''
            }
        }
        
        stage('Build') {
            steps {
                echo '🔨 Instalando dependencias...'
                sh '''
                    . ${VENV_DIR}/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        
        stage('Test') {
            steps {
                echo '🧪 Ejecutando tests unitarios...'
                sh '''
                    . ${VENV_DIR}/bin/activate
                    pytest test_app.py -v --cov=app --cov-report=html --cov-report=term
                '''
            }
            post {
                always {
                    echo '📊 Publicando reportes de cobertura...'
                    publishHTML(target: [
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'htmlcov',
                        reportFiles: 'index.html',
                        reportName: 'Coverage Report'
                    ])
                }
            }
        }
        
        stage('Code Quality') {
            steps {
                echo '🔍 Verificando calidad del código...'
                sh '''
                    . ${VENV_DIR}/bin/activate
                    ${PYTHON} -m py_compile app.py test_app.py
                '''
            }
        }
        
        stage('Deploy to Staging') {
            steps {
                echo '🚀 Desplegando a entorno de Staging...'
                sh '''
                    . ${VENV_DIR}/bin/activate
                    echo "=== Simulando despliegue a Staging ==="
                    ${PYTHON} app.py
                    echo "✅ Aplicación desplegada en Staging"
                '''
            }
        }
        
        stage('Smoke Test') {
            steps {
                echo '💨 Ejecutando smoke tests...'
                sh '''
                    . ${VENV_DIR}/bin/activate
                    ${PYTHON} app.py > output.log
                    grep -q "¡Aplicación ejecutada exitosamente!" output.log && echo "✅ Smoke test pasado"
                '''
            }
        }
        
        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                echo '🎯 Desplegando a Producción...'
                input message: '¿Desplegar a Producción?', ok: 'Desplegar'
                sh '''
                    echo "=== Despliegue a Producción ==="
                    echo "🎉 Aplicación desplegada exitosamente en Producción"
                    echo "Fecha: $(date)"
                    echo "Usuario: ${USER}"
                '''
            }
        }
    }
    
    post {
        success {
            echo '✅ Pipeline completado exitosamente!'
            emailext (
                subject: "✅ Build Exitoso: ${env.JOB_NAME} - ${env.BUILD_NUMBER}",
                body: """
                    El pipeline se completó exitosamente.
                    
                    Job: ${env.JOB_NAME}
                    Build: ${env.BUILD_NUMBER}
                    URL: ${env.BUILD_URL}
                """,
                to: 'devops@example.com'
            )
        }
        
        failure {
            echo '❌ Pipeline falló!'
            emailext (
                subject: "❌ Build Fallido: ${env.JOB_NAME} - ${env.BUILD_NUMBER}",
                body: """
                    El pipeline falló.
                    
                    Job: ${env.JOB_NAME}
                    Build: ${env.BUILD_NUMBER}
                    URL: ${env.BUILD_URL}
                    
                    Por favor, revisa los logs para más detalles.
                """,
                to: 'devops@example.com'
            )
        }
        
        always {
            echo '🧹 Limpiando workspace...'
            cleanWs()
        }
    }
}

