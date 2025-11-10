# AzureVideoIndexerToJSONL

A Python-based tool to convert Azure Video Indexer export files (ZIP format) into JSON Lines (`.jsonl`) format, developed by [David Leal Olivares](https://davidleal.cl/). This repository includes two implementations:
- **Google Colab Notebook**: `Azure Video Indexer to .jsonl converter.ipynb` for users who prefer an interactive, cloud-based environment.
- **Standalone Python Script**: `converter.py` for local execution or integration into other projects.

The tool processes five types of Azure Video Indexer artifacts: transcripts, OCR, visual labels, emotions, and detected objects, combining them with user-provided metadata into a single `.jsonl` file.

## Features
- Converts Azure Video Indexer exports (ZIP) to `.jsonl` format.
- Supports transcripts, OCR, visual labels, emotions, and detected objects.
- Includes user-defined metadata (class/session name, date, course, notes).
- Handles subdirectories in ZIP files (e.g., `live/`, `__MACOSX/`).
- Sanitizes filenames to avoid invalid characters.
- Robust error handling for file processing and environment compatibility.
- UTF-8 encoding for special character support.
- Optimized for Google Colab with automatic file upload/download (Colab version).

## Requirements
### For `Azure Video Indexer to .jsonl converter.ipynb` (Google Colab)
- A Google Colab account (free tier is sufficient).
- No local dependencies required (all libraries are pre-installed in Colab).

### For `converter.py` (Standalone Python)
- Python 3.6+.
- Libraries:
  ```bash
  pip install zipfile36
  ```
  (Note: `os`, `json`, `shutil`, `re`, and `datetime` are part of the Python standard library.)
- Optional: A virtual environment (`venv` or `virtualenv`) is recommended.

## Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/davidlealo/AzureVideoIndexerToJSONL.git
   cd AzureVideoIndexerToJSONL
   ```
2. **For `converter.py`**:
   - Install dependencies:
     ```bash
     pip install zipfile36
     ```
   - Ensure Python 3.6+ is installed.

## Usage
### Option 1: Google Colab Notebook (`Azure Video Indexer to .jsonl converter.ipynb`)
1. Open the notebook in Google Colab:
   - Upload `Azure Video Indexer to .jsonl converter.ipynb` to your Colab environment or access it directly from this repository.
2. Run the notebook cells sequentially.
3. When prompted, upload your Azure Video Indexer ZIP file (e.g., `live.zip`).
4. Enter metadata:
   - **Class/Session Name**: e.g., "Live entre Valentina Gran y David Leal..."
   - **Date**: Format `YYYY-MM-DD` (e.g., `2025-06-23`).
   - **Course/Unit** (optional): e.g., "Uso de Proyectate info".
   - **Notes** (optional): e.g., "Este fue un live de demostración de la aplicación creada en conjunto".
5. The script will:
   - Extract the ZIP.
   - Process `transcript.speechservices.json`, `ocr.json`, `labels.computervision.json`, `emotions.json`, and `detectedobjects.json`.
   - Generate a `.jsonl` file (e.g., `video_indexed_[sanitized_class_name].jsonl`).
   - Download the file automatically (or prompt for manual download if it fails).
6. Check the Colab "Files" tab for the output file if the automatic download fails.

### Option 2: Standalone Python Script (`converter.py`)
1. Ensure dependencies are installed (see Requirements).
2. Place your Azure Video Indexer ZIP file in the same directory as `converter.py`.
3. Run the script:
   ```bash
   python converter.py
   ```
4. When prompted, enter the path to your ZIP file (e.g., `live.zip`) and metadata as above.
5. The script will generate a `.jsonl` file in the current directory.
6. Manually move or process the output file as needed.

## Input
- A ZIP file exported from Azure Video Indexer, containing at least one of:
  - `transcript.speechservices.json` (transcripts)
  - `ocr.json` (OCR text)
  - `labels.computervision.json` (visual labels)
  - `emotions.json` (emotions)
  - `detectedobjects.json` (detected objects)
- The ZIP may have subdirectories (e.g., `live/` or `__MACOSX/`).

## Output
A `.jsonl` file with entries in the format:
```json
{"text": "texto extraído", "source": "transcript|ocr|visual_label|emotion|detected_object", "metadata": {"clase": "...", "fecha": "...", "curso": "...", "notas": "...", "tipo": "...", "dominant_emotion": "...", "confidence": ...}}
```
Example:
```json
{"text": "Vamos.", "source": "transcript", "metadata": {"clase": "Live entre Valentina Gran Directora ejecutiva en Fundación Por Una Carrera y David Leal Director ejecutivo de Innovacien en el Instagram de Fundación Por Una Carrera el 23 de junio en https://www.instagram.com/porunacarrera/reel/DLTQtETxUUF/", "fecha": "2025-06-23", "curso": "Uso de Proyectate info", "notas": "Este fue un live de demostracion de la aplicacion creada en conjunto", "tipo": "transcript"}}
{"text": "human face", "source": "visual_label", "metadata": {"clase": "...", "fecha": "2025-06-23", "curso": "Uso de Proyectate info", "notas": "...", "tipo": "label"}}
```

## Example
1. Upload a ZIP file containing Azure Video Indexer artifacts.
2. Enter metadata:
   - Class: `Live entre Valentina Gran Directora ejecutiva en Fundación Por Una Carrera y David Leal Director ejecutivo de Innovacien en el Instagram de Fundación Por Una Carrera el 23 de junio en https://www.instagram.com/porunacarrera/reel/DLTQtETxUUF/`
   - Date: `2025-06-23`
   - Course: `Uso de Proyectate info`
   - Notes: `Este fue un live de demostracion de la aplicacion creada en conjunto`
3. Output file: `video_indexed_Live_entre_Valentina_Gran_Directora_ejecutiva_en_Fundación_Por_Una_Carrera_y_David_Leal_Director_ejecutivo.jsonl`

## Notes
- The script handles missing files gracefully, processing only available artifacts.
- UTF-8 encoding ensures support for non-ASCII characters (e.g., Spanish text).
- The Colab version is ideal for users without a local Python setup.
- The standalone script is suitable for automation or integration into larger projects.

## Contributing
Contributions are welcome! Please:
1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/YourFeature`).
3. Commit changes (`git commit -m 'Add YourFeature'`).
4. Push to the branch (`git push origin feature/YourFeature`).
5. Open a Pull Request.

## License
[MIT License](LICENSE) - Feel free to use, modify, and distribute this code.

## Contact
For questions, comments, or collaboration opportunities, please contact David Leal Olivares:
- [GitHub](https://github.com/davidlealo)
- [LinkedIn](https://www.linkedin.com/in/davidlealo/)
- [Instagram](https://www.instagram.com/davidlealo/)
- [Website](https://davidleal.cl/)
```


  AzureVideoIndexerToJSONL/
  ├── Azure Video Indexer to .jsonl converter.ipynb
  ├── converter.py
  ├── .gitignore
  ├── README.md
  ├── LICENSE
  └── samples/  # Optional
 
