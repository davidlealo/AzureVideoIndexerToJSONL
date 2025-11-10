# Azure Video Indexer to .jsonl converter
# Standalone Python script for local execution

import zipfile
import os
import json
import shutil
import re
from datetime import datetime

# --- Paso 1: Solicitar ruta del archivo ZIP ---
print("Ingresa la ruta del archivo ZIP exportado desde Azure Video Indexer (e.g., live.zip):")
zip_path = input().strip()
if not os.path.isfile(zip_path):
    print(f"Error: No se encontró el archivo ZIP en la ruta especificada: {zip_path}")
    raise FileNotFoundError(f"No se encontró el archivo: {zip_path}")

extract_dir = "azure_indexer_artifacts"

# --- Paso 2: Extraer contenido del ZIP ---
try:
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)
    print(f"Archivos extraídos correctamente en: {extract_dir}")
except zipfile.BadZipFile:
    print("Error: El archivo ZIP está dañado o no es válido")
    raise
except Exception as e:
    print(f"Error al extraer el archivo ZIP: {e}")
    raise

# --- Depuración: Mostrar estructura del directorio extraído ---
print("\nEstructura del directorio extraído:")
for root, dirs, files in os.walk(extract_dir):
    for file in files:
        print(f" - {os.path.join(root, file)}")

# --- Paso 3: Pedir metadatos generales ---
print("\nIngresa información contextual para incluir como metadatos comunes")
clase = input("Nombre de la clase o sesión: ").strip()
fecha = input("Fecha (YYYY-MM-DD): ").strip()
curso = input("Curso o unidad (opcional): ").strip()
notas = input("Notas adicionales (opcional): ").strip()

# Validar formato de fecha
try:
    datetime.strptime(fecha, "%Y-%m-%d")
except ValueError:
    print("Error: La fecha debe estar en formato YYYY-MM-DD")
    raise

# --- Paso 4: Funciones para procesar artefactos ---
def extract_transcript(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        entries = []
        for phrase in data.get("RecognizedPhrases", []):
            nbest = phrase.get("NBest", [])
            if nbest:
                text = nbest[0].get("Display", "")
                if text:
                    entries.append({
                        "text": text,
                        "source": "transcript",
                        "metadata": {
                            "clase": clase,
                            "fecha": fecha,
                            "curso": curso,
                            "notas": notas,
                            "tipo": "transcript"
                        }
                    })
        return entries
    except Exception as e:
        print(f"Error al procesar el archivo de transcripción: {e}")
        return []

def extract_ocr(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        entries = []
        for result in data.get("Results", []):
            text = result.get("Ocr", {}).get("content", "")
            if text:
                entries.append({
                    "text": text,
                    "source": "ocr",
                    "metadata": {
                        "clase": clase,
                        "fecha": fecha,
                        "curso": curso,
                        "notas": notas,
                        "tipo": "ocr"
                    }
                })
        return entries
    except Exception as e:
        print(f"Error al procesar el archivo OCR: {e}")
        return []

def extract_labels(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        entries = []
        for result in data.get("Results", []):
            for label in result.get("Label", []):
                name = label.get("name", "")
                if name:
                    entries.append({
                        "text": name,
                        "source": "visual_label",
                        "metadata": {
                            "clase": clase,
                            "fecha": fecha,
                            "curso": curso,
                            "notas": notas,
                            "tipo": "label"
                        }
                    })
        return entries
    except Exception as e:
        print(f"Error al procesar el archivo de etiquetas: {e}")
        return []

def extract_emotions(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        entries = []
        for emotion in data:
            text = emotion.get("Text", "")
            dominant_emotion = emotion.get("DominantEmotion", {}).get("Type", "")
            if text and dominant_emotion:
                entries.append({
                    "text": f"{text} [Dominant Emotion: {dominant_emotion}]",
                    "source": "emotion",
                    "metadata": {
                        "clase": clase,
                        "fecha": fecha,
                        "curso": curso,
                        "notas": notas,
                        "tipo": "emotion",
                        "dominant_emotion": dominant_emotion
                    }
                })
        return entries
    except Exception as e:
        print(f"Error al procesar el archivo de emociones: {e}")
        return []

def extract_detected_objects(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        entries = []
        for result in data.get("results", []):
            obj_type = result.get("type", "")
            for instance in result.get("instances", []):
                if instance.get("confidence", 0) > 0:
                    entries.append({
                        "text": obj_type,
                        "source": "detected_object",
                        "metadata": {
                            "clase": clase,
                            "fecha": fecha,
                            "curso": curso,
                            "notas": notas,
                            "tipo": "detected_object",
                            "confidence": instance.get("confidence", 0)
                        }
                    })
        return entries
    except Exception as e:
        print(f"Error al procesar el archivo de objetos detectados: {e}")
        return []

# --- Paso 5: Buscar y procesar los archivos clave ---
jsonl_entries = []

# Buscar archivos recursivamente
file_paths = {}
for root, _, files in os.walk(extract_dir):
    for file in files:
        file_paths[file] = os.path.join(root, file)

# Procesar archivos si se encuentran
if "transcript.speechservices.json" in file_paths:
    print(f"Procesando transcripción: {file_paths['transcript.speechservices.json']}")
    jsonl_entries.extend(extract_transcript(file_paths["transcript.speechservices.json"]))
else:
    print("Advertencia: No se encontró el archivo de transcripción (transcript.speechservices.json)")

if "ocr.json" in file_paths:
    print(f"Procesando OCR: {file_paths['ocr.json']}")
    jsonl_entries.extend(extract_ocr(file_paths["ocr.json"]))
else:
    print("Advertencia: No se encontró el archivo OCR (ocr.json)")

if "labels.computervision.json" in file_paths:
    print(f"Procesando etiquetas: {file_paths['labels.computervision.json']}")
    jsonl_entries.extend(extract_labels(file_paths["labels.computervision.json"]))
else:
    print("Advertencia: No se encontró el archivo de etiquetas (labels.computervision.json)")

if "emotions.json" in file_paths:
    print(f"Procesando emociones: {file_paths['emotions.json']}")
    jsonl_entries.extend(extract_emotions(file_paths["emotions.json"]))
else:
    print("Advertencia: No se encontró el archivo de emociones (emotions.json)")

if "detectedobjects.json" in file_paths:
    print(f"Procesando objetos detectados: {file_paths['detectedobjects.json']}")
    jsonl_entries.extend(extract_detected_objects(file_paths["detectedobjects.json"]))
else:
    print("Advertencia: No se encontró el archivo de objetos detectados (detectedobjects.json)")

# --- Paso 6: Exportar .jsonl ---
if jsonl_entries:
    sanitized_clase = re.sub(r'[/:*?"<>|]', '_', clase)
    sanitized_clase = sanitized_clase.replace(' ', '_')[:100]  # Truncar a 100 chars
    output_file = f"video_indexed_{sanitized_clase}.jsonl"
    try:
        with open(output_file, "w", encoding='utf-8') as f:
            for entry in jsonl_entries:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        print(f"Archivo exportado correctamente: {output_file}")
        print(f"El archivo .jsonl se encuentra en: {os.path.abspath(output_file)}")
    except Exception as e:
        print(f"Error al exportar el archivo .jsonl: {e}")
        raise
else:
    print("Error: No se encontraron datos válidos para exportar")

# --- Paso 7: Limpieza ---
try:
    shutil.rmtree("azure_indexer_artifacts")  # Limpiar el directorio raíz original
    os.remove(zip_path)
    print("Archivos temporales eliminados correctamente")
except Exception as e:
    print(f"Advertencia: Error al limpiar archivos temporales: {e}")
    