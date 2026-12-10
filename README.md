# Hangman

A multilingual desktop Hangman game built with Python and PySide6 using object-oriented programming (OOP).

## Features

- Three supported languages: Persian, English, and Arabic
- Three difficulty levels: Easy, Medium, and Hard
- 1,800 words across all languages and difficulty levels
- Interactive on-screen keyboard
- Progressive hangman drawing
- Six allowed mistakes per game
- Five free hints per game
- Color-coded letter states
- Automatic saving of language preferences
- Language-specific fonts
- Clean and consistent interface using Qt Style Sheets (QSS)
- Cross-platform desktop interface

## Screenshots

| Main Menu | Gameplay |
| :---: | :---: |
| <img src="screenshots/main-menu.png" width="250"> | <img src="screenshots/gameplay.png" width="500"> |

## Requirements

- Python 3.11 or later
- PySide6 6.7.3 or later (below 7.0)

## Installation

Clone the repository:

```bash
git clone https://github.com/samavatian-mahdi/hangman.git
cd hangman
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Select your preferred language and difficulty level to start playing.

## Game Rules

- Guess the hidden word using the on-screen keyboard.
- Each incorrect guess adds a part to the hangman drawing.
- You lose after six incorrect guesses.
- You win by revealing all letters of the hidden word.
- Each game provides five free hints.
- Each hint eliminates one incorrect letter without adding a mistake.

## Project Structure

```text
hangman/
├── main.py
├── menu.py
├── game.py
├── hangman_engine.py
├── hangman_drawing.py
├── language_config.py
├── word_bank.py
├── font_manager.py
├── settings_manager.py
├── style.qss
├── fonts/
├── translations/
├── words/
├── requirements.txt
└── README.md
```

## Technologies

- Python
- PySide6 (Qt for Python)
- Object-Oriented Programming
- JSON
- QSettings
- Qt Style Sheets (QSS)

## Fonts

- X Titre — Persian and Arabic interface
- Fredoka SemiBold — English interface

Fredoka is licensed under the SIL Open Font License 1.1. Its license is included in the `fonts` directory.

## Contributions

Suggestions, bug reports, translations, and word bank improvements are welcome.

## Author

Developed by [Mahdi Samavatian](https://github.com/samavatian-mahdi).