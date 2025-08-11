import os
import sys
import subprocess
import platform

# Set the path to your Python 3.12.8 executable
if platform.system() == "Windows":
    # On Windows, it might be something like "python" or a full path like "C:\\Python312\\python.exe"
    python_executable = "python"  # Make sure Python 3.12 is the default version in your PATH
else:
    # On macOS/Linux, it's typically "python3.12" or the full path to the Python executable
    python_executable = "python3.12"  # Or specify the full path like "/usr/bin/python3.12"

# Path to the virtual environment directory
venv_dir = "venv"

if not os.path.isdir(venv_dir):
    # Create the virtual environment using the specified Python executable
    subprocess.check_call([python_executable, "-m", "venv", venv_dir])
    print(f"Virtual environment created at {venv_dir}\n")
else:
    print(f"Virtual environment already exists at {venv_dir}\n")

# Platform-dependent activation script path
if platform.system() == "Windows":
    activate_script = os.path.join(venv_dir, "Scripts", "Activate.ps1")
else:
    activate_script = os.path.join(venv_dir, "bin", "activate")

print(f"To activate the virtual environment, run:\n{activate_script}")

# After activation, you can install packages using the following command:
#
# pip install -r requirements.txt


# After activation, you can install packages using the following command:
#
# pip install -r requirements.txt