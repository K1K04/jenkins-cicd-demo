# Proyecto CI/CD con Jenkins

Este proyecto demuestra la implementación de un pipeline de CI/CD completo usando Jenkins, incluyendo construcción, pruebas, y despliegue automatizado.

## 📋 Descripción del Proyecto

Aplicación Python simple (calculadora) con:
- Tests unitarios automatizados
- Pipeline de CI/CD configurado en Jenkins
- Cobertura de código
- Despliegue automatizado a staging y producción

## 🛠️ Tecnologías Utilizadas

- **Python 3.x**: Lenguaje de programación
- **pytest**: Framework de testing
- **Jenkins**: Herramienta de CI/CD
- **Git**: Control de versiones
- **Ubuntu**: Sistema operativo base

## 📁 Estructura del Proyecto

```
proyecto-cicd/
│
├── app.py              # Aplicación principal
├── test_app.py         # Tests unitarios
├── requirements.txt    # Dependencias Python
├── Jenkinsfile        # Definición del pipeline
└── README.md          # Este archivo
```

## 🚀 Instalación Local

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git

### Pasos de Instalación

1. Clonar el repositorio:
```bash
git clone <URL_DEL_REPOSITORIO>
cd proyecto-cicd
```

2. Crear entorno virtual:
```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Ejecutar la aplicación:
```bash
python app.py
```

5. Ejecutar los tests:
```bash
pytest test_app.py -v
```

## 🔄 Pipeline de CI/CD

El pipeline consta de las siguientes etapas:

### 1. **Checkout**
- Descarga el código del repositorio

### 2. **Setup**
- Configura el entorno virtual de Python

### 3. **Build**
- Instala las dependencias del proyecto

### 4. **Test**
- Ejecuta tests unitarios
- Genera reportes de cobertura de código

### 5. **Code Quality**
- Verifica la sintaxis del código

### 6. **Deploy to Staging**
- Despliega la aplicación en entorno de staging
- Ejecuta la aplicación para verificar funcionamiento

### 7. **Smoke Test**
- Pruebas básicas de funcionamiento

### 8. **Deploy to Production**
- Despliega a producción (solo en branch main)
- Requiere aprobación manual

## 🧪 Tests

Ejecutar tests con cobertura:
```bash
pytest test_app.py -v --cov=app --cov-report=html
```

Ver reporte de cobertura:
```bash
open htmlcov/index.html  # En Linux: xdg-open htmlcov/index.html
```

## 🔒 Seguridad Implementada

- ✅ Autenticación basada en usuarios en Jenkins
- ✅ Control de acceso basado en roles (RBAC)
- ✅ Comunicaciones HTTPS entre Jenkins y repositorio
- ✅ Credenciales encriptadas en Jenkins
- ✅ Aprobación manual para producción

## 📊 Métricas del Proyecto

- **Cobertura de tests**: >80%
- **Tests unitarios**: 11 tests
- **Tests de integración**: 2 tests
- **Tiempo promedio de build**: ~2 minutos

## 🐛 Troubleshooting

### Problema: Tests fallan localmente

**Solución**: Asegúrate de tener todas las dependencias instaladas:
```bash
pip install -r requirements.txt
```

### Problema: Jenkins no puede clonar el repositorio

**Solución**: Verifica las credenciales en Jenkins y la URL del repositorio.

### Problema: Pipeline falla en etapa de Build

**Solución**: Verifica que Python 3 esté instalado en el agente de Jenkins:
```bash
python3 --version
```

## 👥 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Añade nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crea un Pull Request

## 📝 Notas del Proyecto

- Este proyecto fue creado como parte de una tarea académica sobre CI/CD
- El despliegue es simulado (no se conecta a servidores reales)
- Las notificaciones por email requieren configuración adicional en Jenkins

## 📧 Contacto

Para preguntas o sugerencias, contacta al equipo de DevOps.

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.
