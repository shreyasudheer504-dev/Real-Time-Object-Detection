# Python Virtual Environment (venv)

## Overview

This project uses Python's built-in `venv` module to create an isolated virtual environment for managing project dependencies.

A virtual environment provides a separate Python environment for the project, allowing the required libraries and packages to be installed without affecting the system-wide Python installation or other Python projects.

Using a virtual environment helps maintain an organized development setup and reduces dependency conflicts.

## Why Use a Virtual Environment?

- **Dependency Isolation:** Keeps project-specific packages separate from other Python environments.
- **Package Management:** Allows required libraries to be installed and managed independently.
- **Version Control:** Helps maintain a consistent development environment.
- **Dependency Conflicts:** Reduces the possibility of package conflicts between different projects.
- **Project Organization:** Keeps the development environment organized and easier to manage.

## Creating the Virtual Environment

Create a virtual environment in the project directory using:

```bash
python -m venv venv
```

This creates a folder named `venv` containing the isolated Python environment.

## Activating the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
venv\Scripts\activate
```

Once activated, `(venv)` appears at the beginning of the terminal prompt, indicating that the virtual environment is active.

## Installing Dependencies

After activating the environment, install the required project packages using:

```bash
pip install -r requirements.txt
```

The installed packages will be available within the virtual environment.

## Deactivating the Virtual Environment

To exit the virtual environment, execute:

```bash
deactivate
```

This returns the terminal to the system's default Python environment.

## Virtual Environment and GitHub

The `venv` folder is not included in the GitHub repository because virtual environments are specific to individual computers and operating systems.

Instead, the required dependencies are listed in `requirements.txt`, allowing other users to create their own virtual environment and install the necessary packages.

**Note:** Each user should create and activate their own virtual environment before running the project.
