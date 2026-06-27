# Sentinel

> **Herramienta CLI de Threat Intelligence para Analistas SOC**

Sentinel es un proyecto personal desarrollado en Python cuyo objetivo es facilitar la investigación de indicadores de compromiso (IOC) desde la terminal.

Actualmente se encuentra en una fase inicial de desarrollo y pretende convertirse, versión tras versión, en una herramienta realmente útil para el trabajo diario de un Analista SOC, manteniendo siempre una arquitectura limpia, modular y fácil de ampliar.

---

╭────────────────────────────── Sentinel • v0.1.2 ──────────────────────────────╮

           ███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗
           ██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║
           ███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║
           ╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║
           ███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗
           ╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝

                Threat Intelligence CLI for SOC Analysts

                      Created by Nacho Naves

╰───────────────────────────────────────────────────────────────────────────────╯

## Estado del proyecto

**Versión actual:** `0.1.2`

Esta primera versión incluye las bases del proyecto y la arquitectura sobre la que irán construyéndose futuras funcionalidades.

El objetivo no es competir con herramientas profesionales ya existentes, sino desarrollar una utilidad propia que evolucione progresivamente con nuevas capacidades y sirva tanto como herramienta de aprendizaje como de uso real.

---

# Características actuales

- Investigación de direcciones IPv4.
- Integración con:
  - VirusTotal
  - AbuseIPDB
  - AlienVault OTX

- Salida enriquecida en terminal mediante Rich.
- Salida en formato JSON para automatización.
- Configuración mediante archivo `.env`.
- Arquitectura modular preparada para crecer.
- Compatible con Windows y Kali Linux.

---

# Instalación

## Requisitos

- Python **3.11** o superior.
- Git.
- Conexión a Internet.
- Claves API de los servicios soportados (opcionales, aunque recomendables).

---

# Instalación en Windows

Clonar el repositorio:

```bash
git clone https://github.com/TU-USUARIO/sentinel-cli.git
cd sentinel-cli
```

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activarlo:

**PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar Sentinel:

```bash
pip install -e .
```

Comprobar la instalación:

```bash
sentinel --version
```

Salida esperada:

```text
sentinel 0.1.2
```

---

# Instalación en Kali Linux

Clonar el repositorio:

```bash
git clone https://github.com/TU-USUARIO/sentinel-cli.git
cd sentinel-cli
```

Crear el entorno virtual:

```bash
python3 -m venv .venv
```

Activarlo:

```bash
source .venv/bin/activate
```

Instalar Sentinel:

```bash
pip install -e .
```

Verificar la instalación:

```bash
sentinel --version
```

---

# Configuración

Sentinel carga automáticamente las claves API desde un archivo `.env`.

Crear el archivo a partir del ejemplo:

```bash
cp .env.example .env
```

Contenido del archivo:

```text
SENTINEL_VIRUSTOTAL_KEY=tu_api_key
SENTINEL_ABUSEIPDB_KEY=tu_api_key
SENTINEL_OTX_KEY=tu_api_key
```

No es necesario modificar ningún otro archivo de configuración.

Si existen variables de entorno definidas en el sistema operativo, tendrán prioridad sobre las definidas en el archivo `.env`.

---

# Uso

Investigar una dirección IP:

```bash
sentinel ip 8.8.8.8
```

Salida en formato JSON:

```bash
sentinel ip --json 8.8.8.8
```

Guardar el informe en un archivo:

```bash
sentinel ip -o informe.txt 8.8.8.8
```

Modo estricto:

```bash
sentinel ip --strict 8.8.8.8
```

Mostrar la ayuda:

```bash
sentinel --help
```

---

# Estructura del proyecto

```
src/
└── sentinel/
    ├── core/
    ├── formatters/
    ├── models/
    ├── modules/
    ├── services/
    └── utils/
```

La arquitectura sigue una filosofía modular, donde cada componente tiene una única responsabilidad, facilitando el mantenimiento y la incorporación de nuevas funcionalidades.

---

# Próximas funcionalidades

El objetivo es continuar desarrollando Sentinel de forma incremental.

Algunas funcionalidades previstas para futuras versiones son:

- Investigación de dominios.
- Investigación de hashes (MD5, SHA1, SHA256).
- Enriquecimiento WHOIS.
- Procesamiento de listas de IOC.
- Monitorización de logs de Linux.
- Análisis de `/var/log/auth.log`.
- Nuevos proveedores de Threat Intelligence.
- Exportación de informes más completa.

---

# ¿Por qué Sentinel?

Este proyecto nace con una doble finalidad.

Por un lado, profundizar en el desarrollo de software aplicando buenas prácticas de arquitectura, modularidad y mantenibilidad.

Por otro, construir una herramienta que pueda resultar útil en el trabajo diario de un Analista SOC y que evolucione de forma constante a medida que se incorporen nuevas funcionalidades.

En lugar de desarrollar una aplicación muy grande desde el principio, Sentinel crecerá paso a paso, manteniendo siempre una base sólida y fácil de mantener.

---

# Licencia

Este proyecto se distribuye bajo licencia **MIT**.

---

# Autor

**Nacho Naves**

Desarrollador Python y estudiante de Ciberseguridad especializado en automatización, Blue Team y desarrollo de herramientas para analistas SOC.

Sentinel es un proyecto en continuo desarrollo y cualquier sugerencia o aportación será siempre bienvenida.
