from scripts.extract.extract_spotify import extract_spotify
from scripts.extract.extract_grammys import extract_grammys

def run_extract():
    spotify = extract_spotify()
    grammys = extract_grammys()
    print("✅ Extract completado")