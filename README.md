# Emotion-Aware Interfaces (EMO25.10)

A Python-based facial recognition system that detects users' emotional states in real-time, designed for seminar presentation on emotion-aware user interfaces.

## Overview

This project demonstrates how facial recognition technology can be used to detect and respond to users' emotional states, enabling more empathetic and adaptive user interfaces.

## Features

- Real-time emotion detection via webcam
- Support for multiple emotions: happy, sad, angry, surprise, fear, neutral, disgust
- Visual feedback and emotion statistics
- Configurable detection sensitivity

## Installation

1. Install Python 3.8 or higher (Python 3.13 supported)
2. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note**: If you're using Python 3.13, the requirements have been updated for compatibility. The demo uses `python3` command (not `python`).

3. Download required models (automatically handled on first run)

## Usage

Run the demo application:
```bash
python demo.py
```

Press 'q' to quit the application.

## Project Structure

```
interaction-design/
├── README.md
├── requirements.txt
├── docs/
│   ├── requirements.md
│   ├── principles.md
│   ├── actions.md
│   ├── mapping.md
│   └── flows.md
├── emotion_detector.py
└── demo.py
```

## Documentation

See the `docs/` directory for detailed documentation on:
- **Requirements**: System requirements and constraints
- **Principles**: Design principles for emotion-aware interfaces
- **Actions**: Actions taken based on detected emotions
- **Mapping**: Emotion-to-action mapping strategies
- **Flows**: User interaction flows

## License

Educational project for seminar presentation.

