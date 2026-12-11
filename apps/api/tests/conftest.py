import io, os, sys, tempfile
from pathlib import Path
os.environ["DHAROHAR_DB_PATH"] = str(Path(tempfile.mkdtemp()) / "test.db")
os.environ.pop("GEMINI_API_KEY", None)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pytest
from PIL import Image, ImageDraw
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture(scope="session")
def client():
    with TestClient(app) as c:
        yield c

def scene_bytes(kind="lake", change=False, seed=0):
    img = Image.new("RGB", (640, 480), (180, 210, 220))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 240, 640, 480], fill=(52, 125, 145))
    d.polygon([(0, 240), (200, 110), (400, 240)], fill=(23, 61, 50))
    d.rectangle([430, 120, 570, 240], fill=(217, 197, 165))
    for x in range(445, 565, 28): d.rectangle([x, 145, x+14, 185], fill=(23, 32, 29))
    for i in range(6): d.line([30+i*95, 300+i*24, 200+i*95, 300+i*24], fill=(247, 244, 237), width=4)
    if change:  # big visible difference: dark garbage patch on water
        d.rectangle([80, 320, 330, 450], fill=(25, 25, 25))
    buf = io.BytesIO(); img.save(buf, "PNG"); return buf.getvalue()

def noise_bytes():
    import numpy as np
    rng = np.random.default_rng(42)
    img = Image.fromarray(rng.integers(0, 255, (480, 640, 3), dtype="uint8"))
    buf = io.BytesIO(); img.save(buf, "PNG"); return buf.getvalue()
