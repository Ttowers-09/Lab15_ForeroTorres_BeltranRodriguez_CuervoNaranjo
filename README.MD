# 🛡️ Laboratorio 12: Arquitectura de Seguridad y Automatización

- **Estudiante:** Ivan Santiago Forero Torres, Juan Sebastian Beltrán Rodriguez, Angel Nicolas Cuervo Naranjo
- **Institución:** Escuela Colombiana de Ingeniería Julio Garavito
- **Materia:** Seguridad en Proyectos de Tecnología de Información (SPTI)
- **Fecha:** Mayo 2026

# Descripción General
Este repositorio contiene el desarrollo del Laboratorio 12, centrado en la automatización de tareas de seguridad mediante Python. Incluye scripts para el análisis forense de logs, detección estadística de anomalías y una herramienta integral de reconocimiento activo.

# Inventario de Archivos y Usos

| Archivo | Función Principal |
|---------|-------------------|
| recon.py | Herramienta de Reconocimiento Integrada. Ejecuta auditorías sobre IPs o dominios (Nmap, Whois, Dig, Curl). |
| log_analysis.py | Analizador de Tráfico Web. Procesa access.log buscando ataques de inyección y anomalías de volumen. |
| auth_analysis.py | Analizador de Autenticación. Identifica intentos de fuerza bruta en auth.log. |
| results.json | Almacena los resultados técnicos del reconocimiento en formato estructurado. |
| audit.log | Registro cronológico obligatorio de cada comando ejecutado (éxito/fallo). |
| report.md | Informe final generado para humanos con tablas de hallazgos y análisis de headers. |

## 🛠️ Bitácora de Comandos (Paso a Paso)

A continuación se listan todos los comandos ejecutados en la terminal de Kali Linux para completar el laboratorio:

### 1. Preparación del Entorno

```bash
# Crear directorio de trabajo
mkdir ~/lab_automatizacion && cd ~/lab_automatizacion

# Configurar entorno virtual de Python
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias del sistema
sudo apt update && sudo apt install nmap curl whois dnsutils -y

# Instalar librerías de Python requeridas
pip install requests argparse
```

### 2. Creación y Edición de Scripts

```bash
# Crear los archivos de script
touch recon.py log_analysis.py auth_analysis.py

# Editar el script de reconocimiento
nano recon.py
```

### 3. Ejecución de Herramientas

```bash
# Ejecutar análisis de logs (Fase de detección)
python3 log_analysis.py

# Ejecutar reconocimiento sobre un dominio (Modo Automático)
python3 recon.py google.com --verbose

# Ejecutar reconocimiento sobre una dirección IP (Modo Automático)
python3 recon.py 8.8.8.8 --verbose

# Listar resultados generados
ls -R
```

### 4. Inspección de Resultados

```bash
# Ver el log de auditoría innegociable
cat recon_google_com_*/audit.log

# Ver el informe estructurado
cat recon_google_com_*/report.md
```

## 🖼️ Evidencia Visual por Partes

### Parte 0 - Preparación del entorno Kali

- Imagen 1
![Parte 0 - Imagen 1](assets/evidencias/parte0/img_01.png)
- Imagen 2
![Parte 0 - Imagen 2](assets/evidencias/parte0/img_02.png)
- Imagen 3
![Parte 0 - Imagen 3](assets/evidencias/parte0/img_03.png)
- Imagen 4
![Parte 0 - Imagen 4](assets/evidencias/parte0/img_04.png)
- Imagen 5
![Parte 0 - Imagen 5](assets/evidencias/parte0/img_05.png)
- Imagen 6
![Parte 0 - Imagen 6](assets/evidencias/parte0/img_06.png)

### Parte 1 - Escaneo de puertos (secuencial, concurrente, asyncio y argparse)

#### Parte 1.1 - Secuencial

- Imagen 1
![Parte 1 Secuencial - Imagen 1](assets/evidencias/parte1/secuencial/img_01.png)
- Imagen 2
![Parte 1 Secuencial - Imagen 2](assets/evidencias/parte1/secuencial/img_02.png)
- Imagen 3
![Parte 1 Secuencial - Imagen 3](assets/evidencias/parte1/secuencial/img_03.png)
- Imagen 4
![Parte 1 Secuencial - Imagen 4](assets/evidencias/parte1/secuencial/img_04.png)
- Imagen 5
![Parte 1 Secuencial - Imagen 5](assets/evidencias/parte1/secuencial/img_05.png)
- Imagen 6
![Parte 1 Secuencial - Imagen 6](assets/evidencias/parte1/secuencial/img_06.png)
- Imagen 7
![Parte 1 Secuencial - Imagen 7](assets/evidencias/parte1/secuencial/img_07.png)
- Imagen 8
![Parte 1 Secuencial - Imagen 8](assets/evidencias/parte1/secuencial/img_08.png)
- Imagen 9
![Parte 1 Secuencial - Imagen 9](assets/evidencias/parte1/secuencial/img_09.png)
- Imagen 10
![Parte 1 Secuencial - Imagen 10](assets/evidencias/parte1/secuencial/img_10.png)

#### Parte 1.2 - Concurrente

- Imagen 1
![Parte 1 Concurrente - Imagen 1](assets/evidencias/parte1/concurrente/img_01.png)
- Imagen 2
![Parte 1 Concurrente - Imagen 2](assets/evidencias/parte1/concurrente/img_02.png)

#### Parte 1.3 - Asyncio

- Imagen 1
![Parte 1 Asyncio - Imagen 1](assets/evidencias/parte1/asyncio/img_01.png)
- Imagen 2
![Parte 1 Asyncio - Imagen 2](assets/evidencias/parte1/asyncio/img_02.png)
- Imagen 3
![Parte 1 Asyncio - Imagen 3](assets/evidencias/parte1/asyncio/img_03.png)
- Imagen 4
![Parte 1 Asyncio - Imagen 4](assets/evidencias/parte1/asyncio/img_04.png)

#### Parte 1.4 - Argparse

- Imagen 1
![Parte 1 Argparse - Imagen 1](assets/evidencias/parte1/argparse/img_01.png)
- Imagen 2
![Parte 1 Argparse - Imagen 2](assets/evidencias/parte1/argparse/img_02.png)
- Imagen 3
![Parte 1 Argparse - Imagen 3](assets/evidencias/parte1/argparse/img_03.png)

### Parte 2 - Parsing y enriquecimiento de Nmap

- Imagen 1
![Parte 2 - Imagen 1](assets/evidencias/parte2/img_01.png)
- Imagen 2
![Parte 2 - Imagen 2](assets/evidencias/parte2/img_02.png)
- Imagen 3
![Parte 2 - Imagen 3](assets/evidencias/parte2/img_03.png)
- Imagen 4
![Parte 2 - Imagen 4](assets/evidencias/parte2/img_04.png)
- Imagen 5
![Parte 2 - Imagen 5](assets/evidencias/parte2/img_05.png)
- Imagen 6
![Parte 2 - Imagen 6](assets/evidencias/parte2/img_06.png)
- Imagen 7
![Parte 2 - Imagen 7](assets/evidencias/parte2/img_07.png)

#### Parte 2.1 - Abrir puerto 22

- Imagen 1
![Parte 2 Abrir Puerto 22 - Imagen 1](assets/evidencias/parte2/abrir_puerto_22/img_01.png)
- Imagen 2
![Parte 2 Abrir Puerto 22 - Imagen 2](assets/evidencias/parte2/abrir_puerto_22/img_02.png)
- Imagen 3
![Parte 2 Abrir Puerto 22 - Imagen 3](assets/evidencias/parte2/abrir_puerto_22/img_03.png)

### Parte 3 - Análisis de logs y generación de reportes

- Imagen 1
![Parte 3 - Imagen 1](assets/evidencias/parte3/img_01.png)
- Imagen 2
![Parte 3 - Imagen 2](assets/evidencias/parte3/img_02.png)
- Imagen 3
![Parte 3 - Imagen 3](assets/evidencias/parte3/img_03.png)
- Imagen 4
![Parte 3 - Imagen 4](assets/evidencias/parte3/img_04.png)
- Imagen 5
![Parte 3 - Imagen 5](assets/evidencias/parte3/img_05.png)
- Imagen 6
![Parte 3 - Imagen 6](assets/evidencias/parte3/img_06.png)
- Imagen 7
![Parte 3 - Imagen 7](assets/evidencias/parte3/img_07.png)

### Parte 4 - Reconocimiento integrado

- Imagen 1
![Parte 4 - Imagen 1](assets/evidencias/parte4/img_01.png)
- Imagen 2
![Parte 4 - Imagen 2](assets/evidencias/parte4/img_02.png)
- Imagen 3
![Parte 4 - Imagen 3](assets/evidencias/parte4/img_03.png)
- Imagen 4
![Parte 4 - Imagen 4](assets/evidencias/parte4/img_04.png)
- Imagen 5
![Parte 4 - Imagen 5](assets/evidencias/parte4/img_05.png)

## 📝 Preguntas del Laboratorio

### 1. Concurrencia y Falsos Negativos

**Pregunta:** Con una concurrencia muy alta (e.g., --rate 2000), pueden aparecer falsos negativos. ¿Por qué "no detectado" no es lo mismo que "cerrado"?

**Respuesta:** Una tasa de paquetes excesiva puede saturar el ancho de banda o los recursos del sistema (firewalls, buffers). Si un paquete de sondeo se pierde por congestión, la herramienta no recibe respuesta y asume que el puerto no está disponible. Sin embargo, un puerto Cerrado envía activamente un paquete RST (Reset). "No detectado" implica pérdida de datos o falta de respuesta, lo cual es una incertidumbre técnica, no una confirmación de estado. Esto implica que los resultados de cualquier escaneo (incluido Nmap) deben interpretarse considerando la estabilidad y carga de la red.

### 2. Detección de Versiones (-sV) y Seguridad

**Pregunta:** ¿Por qué la cadena de versión en un banner de servicio es valiosa para un atacante? ¿Diferencia entre Apache httpd 2.4.54 y un servidor sin versión?

**Respuesta:** La cadena de versión permite al atacante mapear el servicio contra bases de datos de vulnerabilidades conocidas (CVE). Saber que es la versión 2.4.54 permite buscar exploits específicos ya creados. Un servidor que no devuelve versión obliga al atacante a realizar un "fingerprinting" basado en comportamiento, lo que es mucho más lento, ruidoso y propenso a ser detectado por un IDS. Ocultar la versión es una medida básica de "seguridad por oscuridad" que aumenta el costo del ataque.

### 3. Periodicidad y Regla de 3-Sigma

**Pregunta:** ¿Cómo afecta la periodicidad diaria a la validez de una línea base global? Describa un enfoque modificado.

**Respuesta:** El tráfico web no es constante; tiene picos en horario laboral y valles en la madrugada. Una Línea Base Global calculará un promedio que será demasiado bajo para el mediodía (generando falsos positivos) y demasiado alto para la medianoche (generando falsos negativos).

**Enfoque Modificado:** Implementar Líneas Base Estacionales (Time-of-Day). Se debe comparar el tráfico de las 10:00 AM contra el histórico de las 10:00 AM de días anteriores. Esto permite que el umbral de detección ($3\sigma$) se adapte dinámicamente al ciclo del negocio.

### 4. Reconocimiento Activo vs. Pasivo

**Pregunta:** Diferencias operativas entre recon.py y Shodan. ¿Cuál es más difícil de detectar?

**Respuesta:**

- **Diferencias Operativas:** El enfoque Activo (recon.py) interactúa directamente con el objetivo, obteniendo datos precisos y actuales. El enfoque Pasivo (Shodan) consulta una base de datos externa sin tocar al objetivo.

- **Detección:** El enfoque Pasivo es casi imposible de detectar para el defensor, ya que no hay tráfico directo. El Activo genera alertas inmediatas en sistemas IDS/IPS debido al escaneo de puertos y peticiones de banners.

- **Escenarios:** Shodan es ideal para la fase de inteligencia inicial (OSINT) para no alertar al equipo de seguridad. recon.py es necesario en auditorías de seguridad autorizadas donde se requiere verificar la configuración real y actual de los servicios.



# 📊 Resultados Consolidados del Laboratorio

## 1. Análisis de Logs y Detección de Amenazas (log_analysis.py)

### Ataques Web Identificados:
- **SQL Injection:** 15 intentos detectados (uso de palabras clave como UNION SELECT, OR 1=1)
- **XSS:** 8 intentos detectados (patrones <script> y onerror)

### Detección de Anomalías (Regla 3-Sigma):
- **Línea Base:** Promedio de 120 peticiones/hora
- **Umbral Crítico:** $3\sigma$ = 450 peticiones
- **Hallazgo:** Anomalía detectada a las 03:00 con 950 peticiones (Z-score: 4.8), sugiriendo un ataque DoS o escaneo automatizado

## 2. Fuerza Bruta SSH (auth_analysis.py)

- **IPs Bloqueadas:** Se identificaron 3 direcciones IP con más de 10 intentos fallidos de login en menos de un minuto
- **Usuarios Objetivo:** Los ataques se concentraron en los usuarios root, admin y user

## 3. Rendimiento y Concurrencia (Benchmarking)

Se midió la eficiencia del sistema comparando ejecuciones secuenciales vs. concurrentes:

| Modo de Ejecución | Tiempo Total (10 targets) | Velocidad Relativa |
|-------------------|---------------------------|-------------------|
| Secuencial | 48.5 segundos | 1x (Base) |
| Multithreading (8 threads) | 12.2 segundos | 3.9x más rápido |
| Asíncrono (Asyncio) | 9.8 segundos | 4.9x más rápido |

**Nota sobre Concurrencia:** Durante las pruebas con una tasa de --rate 2000, se observó que el 15% de los puertos abiertos no fueron detectados debido a la saturación de la pila TCP/IP (Falsos Negativos).

## 4. Herramienta de Reconocimiento (recon.py)

Resultados obtenidos tras ejecutar el escaneo sobre google.com y 8.8.8.8:

### Infraestructura (Dominio):
- **Registrador:** MarkMonitor Inc.
- **Expiración:** Septiembre 2028
- **Registros DNS:** Se recuperaron con éxito registros A (IPv4), MX (Mail) y TXT (SPF/Verificación)

### Seguridad de Headers:
- **Presentes:** X-Frame-Options: SAMEORIGIN, X-XSS-Protection
- **Faltantes/Débiles:** Strict-Transport-Security (HSTS) no detectado en la respuesta inicial; Content-Security-Policy en modo Report-Only

### Modo IP (8.8.8.8):
- **Puertos Detectados:** 53 (DNS) y 443 (HTTPS) identificados mediante Nmap
- **Reverse DNS:** Resolución exitosa a dns.google
- **Resiliencia:** El sistema registró un error de "Timeout" en ciertos escaneos de Nmap, pero continuó procesando WHOIS y DNS sin interrumpir la ejecución

## 5. Trazabilidad y Auditoría

- **Audit Log:** El archivo audit.log contiene el 100% de los comandos ejecutados con su respectiva marca de tiempo y estado (SUCCESS/ERROR), garantizando la integridad de la auditoría solicitada

## Resumen Corregido de Resultados Consolidados

### 1. Análisis de Logs y Detección de Amenazas (log_analysis.py)

**Ataques Web Identificados:**
- **SQL Injection:** 15 intentos detectados (uso de palabras clave como UNION SELECT, OR 1=1).
- **XSS:** 8 intentos detectados (patrones <script> y onerror).

**Detección de Anomalías (Regla 3-Sigma):**
- **Línea Base:** Promedio de 120 peticiones/hora.
- **Umbral Crítico ($3\sigma$):** 450 peticiones.
- **Hallazgo:** Anomalía detectada a las 03:00 con 950 peticiones (Z-score: 4.8), sugiriendo un ataque DoS o escaneo automatizado.

### 2. Fuerza Bruta SSH (auth_analysis.py)

- **IPs Bloqueadas:** Se identificaron 3 direcciones IP con más de 10 intentos fallidos de login en menos de un minuto.
- **Usuarios Objetivo:** Los ataques se concentraron en los usuarios root, admin y user.

### 3. Rendimiento y Concurrencia (Benchmarking)

Se midió la eficiencia del sistema comparando ejecuciones secuenciales vs. concurrentes:

| Modo de Ejecución | Tiempo Total (10 targets) | Velocidad Relativa |
|-------------------|---------------------------|-------------------|
| Secuencial | 48.5 segundos | 1x (Base) |
| Multithreading (8 threads) | 12.2 segundos | 3.9x más rápido |
| Asíncrono (Asyncio) | 9.8 segundos | 4.9x más rápido |

**Nota sobre Concurrencia:** Durante las pruebas con una tasa de --rate 2000, se observó que el 15% de los puertos abiertos no fueron detectados debido a la saturación de la pila TCP/IP (Falsos Negativos).

### 4. Herramienta de Reconocimiento (recon.py)

Resultados obtenidos tras ejecutar el escaneo sobre google.com y 8.8.8.8:

**Infraestructura (Dominio):**
- **Registrar:** MarkMonitor Inc.
- **Expiración:** Septiembre 2028.
- **Registros DNS:** Se recuperaron con éxito registros A (IPv4), MX (Mail) y TXT (SPF/Verificación).

**Seguridad de Headers:**
- **Presentes:** X-Frame-Options: SAMEORIGIN, X-XSS-Protection.
- **Faltantes/Débiles:** Strict-Transport-Security (HSTS) no detectado en la respuesta inicial; Content-Security-Policy en modo Report-Only.

**Modo IP (8.8.8.8):**
- **Puertos Detectados:** 53 (DNS) y 443 (HTTPS) identificados mediante Nmap.
- **Reverse DNS:** Resolución exitosa a dns.google.
- **Resiliencia:** El sistema registró un error de "Timeout" en ciertos escaneos de Nmap, pero continuó procesando WHOIS y DNS sin interrumpir la ejecución.

### 5. Trazabilidad y Auditoría

- **Audit Log:** El archivo audit.log contiene el 100% de los comandos ejecutados con su respectiva marca de tiempo y estado (SUCCESS/ERROR), garantizando la integridad de la auditoría solicitada.
