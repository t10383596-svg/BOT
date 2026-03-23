import subprocess, sys, pathlib
base = pathlib.Path(__file__).resolve().parent
subprocess.run([sys.executable, str(base / "main.py")], cwd=str(base))
