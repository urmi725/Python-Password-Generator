# Password Generator

This project is a versatile password generator application built with Python. It allows users to create strong, random passwords of a specified length and complexity. The application is available in two versions: a command-line interface (CLI) and a graphical user interface (GUI).

## Features

- **Customizable Length**: Specify the exact length of the password you need.
- **Strong & Secure**: Generates passwords using a mix of uppercase letters, lowercase letters, numbers, and symbols.
- **User-Friendly GUI**: An intuitive interface for generating and copying passwords with ease.
- **Clipboard Integration**: Easily copy the generated password to your clipboard.

## Screenshots

*(You can add a screenshot of the GUI application here)*

## Getting Started

### Prerequisites

- Python 3.x

### Installation

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/your-username/password-generator.git
    cd password-generator
    ```

2.  **Install the required packages:**
    ```sh
    pip install -r requirements.txt
    ```

## Usage

### Command-Line Version

To run the CLI version, execute the following command in your terminal:

```sh
python password_generator.py
```

The script will prompt you to enter the desired password length.

### GUI Version

To launch the GUI application, run:

```sh
python password_generator_gui.py
```

Enter the desired length, click "Generate Password," and use the "Copy to Clipboard" button to copy the password.

## Technologies Used

- **Python**: Core programming language.
- **Tkinter**: For the graphical user interface.
- **Pyperclip**: For clipboard functionality.
