"""Exécute projet13_backtest.ipynb de bout en bout et enregistre les sorties dans le notebook.

Usage :  python run_notebook.py
(Alternative à « jupyter nbconvert --execute », bloqué sur certains PC Windows par le contrôle d'applications.)
"""
import time
from pathlib import Path
import nbformat
from nbclient import NotebookClient

here = Path(__file__).resolve().parent
path = here / "projet13_backtest.ipynb"
nb = nbformat.read(path, as_version=4)
t0 = time.time()
try:
    NotebookClient(nb, timeout=1800, kernel_name="python3", resources={"metadata": {"path": str(here)}}).execute()
finally:
    nbformat.write(nb, path)
print(f"Notebook exécuté en {time.time() - t0:.0f} s — résultats dans results/, graphiques dans figures/")
