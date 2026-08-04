# Speech-to-Text Transcription

## Description

This is a simple **Speech-to-Text Transcription** project developed in Python. It converts speech from an audio file into readable text using the **SpeechRecognition** library and Google's Speech Recognition API.


## Language

* Python


## Libraries Used

* SpeechRecognition
* time


## Features

* Convert audio files into text
* Simple and beginner-friendly project
* Supports `.wav` audio files
* Displays the transcription in the terminal
* Basic error handling for invalid or unclear audio


## Folder Structure

```text
Speech-to-Text/
│
├── v2s.py
├── audio.wav
├── requirements.txt
└── README.md
```

---

## Installation

### Requirements

* Python 3.x (Latest Version)
* Internet connection (Required for Google Speech Recognition API)

### Install Required Modules

```bash
pip install SpeechRecognition
pip install pyaudio
```

Or install all dependencies using:

```bash
pip install -r requirements.txt
```

## How to Run

1. Download and install the latest version of Python from **python.org**.
2. Install the required Python modules.
3. Place your audio file (`audio.wav`) in the project folder.
4. Open Command Prompt (CMD) or Terminal.
5. Navigate to the project directory.
6. Run the script:

```bash
python v2s.py
```


## How It Works

1. The program reads the audio file.
2. The SpeechRecognition library processes the audio.
3. The audio is sent to Google's Speech Recognition API.
4. The recognized speech is converted into text.
5. The transcription is displayed in the terminal.

## Possible Outputs

### Successful Transcription

If the audio is clear and contains understandable speech, the program displays the converted text.

### Could Not Understand Audio

If the speech is unclear or cannot be recognized, the program displays:

```
Could not understand the audio.
```

### Service Error

If Google Speech Recognition is unavailable or there is a network issue, the program displays:

```
Google Speech Recognition service is unavailable.
```

## Future Improvements

* Live microphone transcription
* Word-by-word typing animation
* Drag-and-drop audio support
* GUI using Tkinter
* Save transcription as a `.txt` file
* Support for multiple audio formats


## Author

Developed as a beginner-friendly Python Speech Recognition project.


## Thank You

Thank you for using this project. I hope it helps you learn the basics of Speech-to-Text transcription using Python.
