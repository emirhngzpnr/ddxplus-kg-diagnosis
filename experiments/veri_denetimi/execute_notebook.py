from pathlib import Path
import nbformat
from nbclient import NotebookClient

path = Path(__file__).resolve().parent / "02_veri_dogrulama_ve_ilk_graf.ipynb"
nb = nbformat.read(path, as_version=4)
print("Notebook çekirdeği başlatılıyor.", flush=True)
client = NotebookClient(
    nb, timeout=90, startup_timeout=40, kernel_name="python3",
    resources={"metadata": {"path": str(path.parent)}},
)
client.execute()
nbformat.write(nb, path)
errors = [o for c in nb.cells if c.cell_type == "code" for o in c.outputs if o.output_type == "error"]
assert not errors, errors
print(f"{sum(c.cell_type == 'code' for c in nb.cells)} kod hücresi çalıştı; hata yok.", flush=True)
