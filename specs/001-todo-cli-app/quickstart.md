# Quickstart: Todo CLI Application

This guide provides instructions to set up and run the Todo CLI Application.

## Prerequisites

- Python 3.13+
- `uv` (Python package installer and resolver)

## Setup Instructions

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd todo_cli_app
    ```

2.  **Create a virtual environment and install dependencies**:
    ```bash
    uv venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    uv pip install pytest
    ```

3.  **Run the application**:
    ```bash
    python src/main.py
    ```
    (Note: `src/main.py` is an assumed entry point and will be created during implementation.)

## Usage

Once the application is running, you will be presented with a greeting message and a menu of options (Add, List, Update, Delete, Mark Complete, Quit). Follow the on-screen prompts to interact with the todo application.
