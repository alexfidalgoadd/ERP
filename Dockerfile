# Usa la versión 3.10-slim de Python como base (compatible con la mayoría de librerías)
FROM python:3.10-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de dependencias (requirements.txt) al directorio de trabajo del contenedor
COPY requirements.txt /app/

# Instala las dependencias indicadas en requirements.txt. 
# --no-cache-dir evita que pip guarde archivos temporales innecesarios
RUN pip install --no-cache-dir -r requirements.txt

# Copia TODO el contenido de tu carpeta local al contenedor (incluyendo el código fuente, gestionado desde tu disco)
COPY . /app/

# Expone el puerto 8000 del contenedor (puedes cambiarlo si usas otro puerto en Django)
EXPOSE 8000

# Comando por defecto al iniciar el contenedor (inicia una terminal bash por ahora)
CMD ["bash"]
