# COMANDOS.md
## Guía rápida de comandos esenciales para desarrollo ERP Django + Docker

### 1. Preparación y acceso al entorno

- Abre terminal Ubuntu/WSL y sitúate en la carpeta del proyecto:
cd /mnt/e/ERP/ERP_MODULAR

text
_Coloca la terminal en la raíz, donde está tu Dockerfile y manage.py._

- Construir/actualizar la imagen Docker (si cambiaste requirements.txt o Dockerfile):
docker build -t erp-backend .

text

---

### 2. Contenedores Docker día a día

- Lanzar el contenedor de desarrollo:
docker run -it --rm -v $(pwd):/app -p 8000:8000 --name erp-backend-dev erp-backend

text
_Abre un entorno aislado con acceso directo a tu código. El contenedor se elimina al salir._

- Salir del contenedor:
exit

text

---

### 3. Comandos Django habituales

- Arrancar servidor de desarrollo (ver en navegador http://localhost:8000):
python manage.py runserver 0.0.0.0:8000

text

- Detener el servidor:
_Pulsa_ `Ctrl+C` _en la terminal donde está corriendo el servidor._

- Crear una nueva app/módulo:
python manage.py startapp nombre_app

text
_Ejemplo:_
python manage.py startapp miembros

text

- Ver archivos y estructura de proyecto:
ls -l

text

---

### 4. Mantenimiento de la base de datos

- Crear y aplicar migraciones tras cambios en modelos (de una app específica):
python manage.py makemigrations nombre_app
python manage.py migrate

text
_O para todas las apps:_
python manage.py makemigrations
python manage.py migrate

text

- Crear superusuario admin (para acceder a `/admin`):
python manage.py createsuperuser

text

---

### 5. Utilidades y buenas prácticas

- Reiniciar entorno WSL si hay problemas de red (desde PowerShell):
wsl --shutdown

text

- Forzar DNS en WSL2 (si Docker no descarga imágenes):
echo "nameserver 8.8.8.8" | sudo tee /etc/resolv.conf > /dev/null

text

- Abrir VSCode en la carpeta actual desde WSL:
code .

text

---

### 6. Docker: gestión avanzada

- Ver contenedores activos:
docker ps

text
- Ver todos los contenedores (incluidos parados):
docker ps -a

text
- Eliminar contenedores parados (si olvidaste `--rm`):
docker rm $(docker ps -aq)

text
- Eliminar imágenes obsoletas:
docker image prune -a

text

---

### 7. Buenas prácticas para migraciones en proyectos con datos

- Al añadir nuevos campos a modelos existentes, añade primero `null=True, blank=True` o `default=...`, luego quítalo y hazlos obligatorios solo cuando todos los registros lo tengan cubierto.
- Si Django te pide un “one-off default”, usa uno lo más neutro posible (“Sin Nombre”, `0`, `""`, etc.) y actualiza después los registros antiguos según convenga.

---

### 8. Mini flujo diario para empezar a trabajar

cd /mnt/e/ERP/ERP_MODULAR
docker run -it --rm -v $(pwd):/app -p 8000:8000 --name erp-backend-dev erp-backend
python manage.py runserver 0.0.0.0:8000

Trabaja: haz migraciones, pruebas, desarrolla...
Para detener: Ctrl+C
Para salir: exit
text

---