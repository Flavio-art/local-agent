# Local AI Coding Agent

Lokaler Coding Agent mit LangGraph + Ollama + Qwen2.5-Coder-7B.
Laeuft auf Mac, Windows und Linux.

## Voraussetzungen

- Python 3.11+
- Ollama (https://ollama.com)

## Setup

### 1. Ollama installieren

- **Mac**: `brew install ollama`
- **Windows**: Download von https://ollama.com
- **Linux**: `curl -fsSL https://ollama.com/install.sh | sh`

### 2. Modell herunterladen

```bash
ollama pull qwen2.5-coder:7b
```

### 3. Python Dependencies installieren

```bash
cd local-agent
pip install -e .
```

## Agent ausfuehren

Ollama muss im Hintergrund laufen (`ollama serve` oder die Ollama App starten).

```bash
python main.py "Deine Aufgabe hier"
```

### Beispiel

```bash
python main.py "Create a file hello.py that prints Hello World, then run it"
```

## Konfiguration

Die `.env` Datei enthaelt:

| Variable         | Beschreibung                     | Default                            |
|------------------|----------------------------------|------------------------------------|
| `MODEL_BASE_URL` | URL des Ollama Servers           | `http://localhost:11434/v1`        |
| `MODEL_NAME`     | Modellname                       | `qwen2.5-coder:7b`                |
