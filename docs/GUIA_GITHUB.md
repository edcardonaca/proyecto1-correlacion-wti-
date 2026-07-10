# Guía paso a paso: subir el proyecto a GitHub

## Prerequisito: tener Git instalado

Verificar con:
```bash
git --version
```

Si no está instalado → https://git-scm.com/downloads

---

## Parte 1: Configurar Git por primera vez (solo si es la primera vez)

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@email.com"
```

---

## Parte 2: Crear el repositorio en GitHub

1. Ir a https://github.com/new
2. Nombre del repositorio: `proyecto1-correlacion-commodities`
3. Descripción: `Análisis de correlación entre el precio del petróleo y activos financieros`
4. Visibilidad: Público (para portafolio) o Privado
5. NO marcar "Initialize this repository" (ya tenemos archivos locales)
6. Clic en **Create repository**
7. Copiar la URL que aparece, por ejemplo:
   `https://github.com/TU_USUARIO/proyecto1-correlacion-commodities.git`

---

## Parte 3: Inicializar Git en la carpeta local

Abrir terminal en la carpeta del proyecto:

```bash
cd ruta/a/proyecto1_correlacion
```

Inicializar Git:
```bash
git init
```

Conectar con el repositorio remoto:
```bash
git remote add origin https://github.com/TU_USUARIO/proyecto1-correlacion-commodities.git
```

---

## Parte 4: Primer commit y push

```bash
# Ver todos los archivos que se van a agregar
git status

# Agregar todos los archivos
git add .

# Crear el primer commit
git commit -m "feat: análisis inicial de correlación commodities vs mercados de capitales"

# Cambiar rama principal a 'main' (si git usa 'master' por defecto)
git branch -M main

# Subir al repositorio remoto
git push -u origin main
```

---

## Parte 5: Flujo de trabajo para actualizaciones futuras

Cada vez que hagas cambios:

```bash
# Ver qué cambió
git status

# Agregar los cambios
git add .

# Hacer commit con mensaje descriptivo
git commit -m "análisis: agregar correlación rolling con Brent"

# Subir al repositorio
git push
```

---

## Parte 6: Buenas prácticas para mensajes de commit

Usar prefijos para claridad:

| Prefijo | Cuándo usarlo |
|---|---|
| `feat:` | Agrego algo nuevo (nuevo script, nueva visualización) |
| `fix:` | Corrijo un error en el código |
| `data:` | Actualizo o cambio los datos de entrada |
| `docs:` | Cambios en README o documentación |
| `refactor:` | Reorganizo código sin cambiar su funcionamiento |
| `viz:` | Agrego o modifico visualizaciones |

**Ejemplos:**
```
feat: agregar análisis de correlación rolling 90 días
data: actualizar datos hasta diciembre 2024
viz: mejorar colores del heatmap para publicación
docs: agregar guía de Power BI al README
fix: corregir cálculo de retornos logarítmicos para días sin precio
```

---

## Estructura final del repositorio en GitHub

```
📁 proyecto1-correlacion-commodities
│
├── 📄 README.md                ← Lo primero que ve cualquier visitante
├── 📄 requirements.txt
├── 📄 .gitignore
│
├── 📁 notebooks/
│   └── 📓 analisis_completo.ipynb
│
├── 📁 scripts/
│   ├── 🐍 01_extraccion_datos.py
│   ├── 🐍 02_analisis_correlacion.py
│   └── 🐍 03_visualizaciones.py
│
├── 📁 powerbi/
│   ├── 📄 INSTRUCCIONES_POWERBI.md
│   └── 📄 tema_proyecto1.json
│
└── 📁 data/
    └── (vacío — los datos se generan localmente con los scripts)
```

> Los archivos en `/data/outputs/` están en `.gitignore` y NO se suben.
> Los reclutadores o colaboradores ejecutan los scripts para regenerarlos.

---

## Tips para que el repositorio sea atractivo como portafolio

1. **Agregar una imagen de preview** al README (captura del heatmap o dashboard)
2. **Agregar badges** al inicio del README (Python version, licencia, etc.)
3. **Activar GitHub Pages** si quieres una web de portafolio (Settings → Pages)
4. **Agregar topics** al repo en GitHub: `python`, `finance`, `data-analysis`, `correlation`, `pandas`
5. **Hacer el repo público** para que aparezca en tu perfil

---

## Autenticación: si GitHub pide usuario y contraseña

Desde 2021, GitHub requiere token en vez de contraseña:

1. Ir a https://github.com/settings/tokens
2. **Generate new token (classic)**
3. Nombre: `mi-laptop-proyecto1`
4. Expiración: 90 días
5. Permisos: marcar `repo`
6. Copiar el token generado
7. Usarlo como "contraseña" cuando Git lo pida

O configurar SSH (más permanente): https://docs.github.com/es/authentication/connecting-to-github-with-ssh
