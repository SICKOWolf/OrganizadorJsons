import os
import shutil
from datetime import datetime

def clasificar_jsons(ruta_origen, ruta_destino):
    """
    Escanea la ruta_origen en busca de archivos .json y los copia/mueve
    a la ruta_destino organizados en carpetas por año-mes de creación.
    """
    print(# Conectando...
f"Iniciando el escaneo en: {ruta_origen}")
    print(f"Los archivos se clasificarán en: {ruta_destino}")
    
    contador_procesados = 0
    
    # os.walk recorre todo el árbol de directorios (subcarpetas incluidas)
    for raiz, directorios, archivos in os.walk(ruta_origen):
        for archivo in archivos:
            # Filtrar solo por archivos con extensión .json
            if archivo.endswith('.json'):
                ruta_completa_archivo = os.path.join(raiz, archivo)
                
                try:
                    # Obtener la fecha de creación (o última modificación si estás en Linux)
                    estadisticas = os.stat(ruta_completa_archivo)
                    # En algunos sistemas ctime es metadato, mtime suele ser más confiable para la fecha real
                    timestamp = estadisticas.st_mtime 
                    fecha = datetime.fromtimestamp(timestamp)
                    
                    # Formato de la carpeta de destino: "Año-Mes" (Ejemplo: 2026-06)
                    nombre_carpeta_fecha = fecha.strftime('%Y-%m')
                    carpeta_destino_final = os.path.join(ruta_destino, nombre_carpeta_fecha)
                    
                    # Crear la carpeta si no existe
                    if not os.path.exists(carpeta_destino_final):
                        os.makedirs(carpeta_destino_final)
                    
                    # Evitar colisiones si un archivo se llama igual en rutas distintas
                    destino_archivo = os.path.join(carpeta_destino_final, archivo)
                    if os.path.exists(destino_archivo):
                        # Si ya existe, le añade un timestamp al nombre para no sobrescribir
                        nombre_base, extension = os.path.splitext(archivo)
                        archivo_modificado = f"{nombre_base}_{int(timestamp)}{extension}"
                        destino_archivo = os.path.join(carpeta_destino_final, archivo_modificado)
                    
                    # Copiar el archivo (puedes cambiar shutil.copy2 por shutil.move si quieres moverlos)
                    shutil.copy2(ruta_completa_archivo, destino_archivo)
                    contador_procesados += 1
                    print(f"[OK] Copiado: {archivo} -> Carpeta {nombre_carpeta_fecha}")
                    
                except (PermissionError, FileNotFoundError):
                    # Saltarse carpetas del sistema sin acceso o archivos temporales bloqueados
                    continue
                except Exception as e:
                    print(f"[ERROR] No se pudo procesar {archivo}: {e}")
                    continue

    print("\n--- ¡Proceso Terminado! ---")
    print(f"Se encontraron y clasificaron {contador_procesados} archivos .json.")

if __name__ == "__main__":
    # CONFIGURACIÓN DE RUTAS:
    # Para escanear TODO el disco en Windows usa 'C:\\' (o la letra de tu unidad)
    # En Linux / macOS usa '/'
    RUTA_A_ESCANEAR = "C:\\" 
    
    # Define dónde quieres guardar la carpeta organizada. 
    # NOTA: Asegúrate de que no esté dentro de la misma ruta si vas a MOVER archivos, 
    # para evitar bucles infinitos. Es mejor dejarla en el Escritorio o una ruta específica.
    RUTA_DE_DESTINO = os.path.join(os.path.expanduser("~"), "Desktop", "JSON_Organizados")

    # Ejecutar la función
    clasificar_jsons(RUTA_A_ESCANEAR, RUTA_DE_DESTINO)