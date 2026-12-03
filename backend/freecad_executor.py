import subprocess
import os
import logging

# Ensure directories exist
os.makedirs("backend/generated", exist_ok=True)
os.makedirs("backend/logs", exist_ok=True)

logging.basicConfig(filename="backend/logs/app.log", level=logging.INFO)

def get_freecad_cmd():
    env_path = os.getenv("FREECAD_CMD")
    if env_path and os.path.exists(env_path):
        return env_path
        
    common_paths = [
        r"C:\Program Files\FreeCAD 1.1\bin\FreeCADcmd.exe",
        r"C:\Program Files\FreeCAD 1.0\bin\FreeCADcmd.exe",
        r"C:\Program Files\FreeCAD 0.21\bin\FreeCADcmd.exe",
        r"C:\Program Files\FreeCAD 0.20\bin\FreeCADcmd.exe",
    ]
    for path in common_paths:
        if os.path.exists(path):
            return path
            
    return "FreeCADcmd"

def execute_freecad(code: str) -> dict:
    code_path = "backend/generated/generated.py"
    with open(code_path, "w") as f:
        # Wrap the code to save STL and BREP as well if they are generated
        full_code = f"""
import FreeCAD
import Part
import sys

try:
{chr(10).join('    ' + line for line in code.split(chr(10)))}
    doc = FreeCAD.ActiveDocument
    if doc:
        doc.saveAs('backend/generated/model.FCStd')
        # Simple export of all objects
        import Mesh
        objs = doc.Objects
        if objs:
            Mesh.export(objs, 'backend/generated/model.STL')
            Part.export(objs, 'backend/generated/model.BREP')
except Exception as e:
    print(f"Error: {{e}}", file=sys.stderr)
    sys.exit(1)
"""
        f.write(full_code)

    try:
        freecad_cmd = get_freecad_cmd()
        result = subprocess.run([freecad_cmd, code_path], capture_output=True, text=True, timeout=60)
        
        logging.info(f"FreeCAD stdout: {result.stdout}")
        
        if result.returncode != 0:
            logging.error(f"FreeCAD stderr: {result.stderr}")
            return {"success": False, "error": result.stderr, "code": code}
            
        return {"success": True, "files": ["model.FCStd", "model.STL", "model.BREP"]}
    except Exception as e:
        logging.error(f"Execution error: {str(e)}")
        return {"success": False, "error": str(e), "code": code}
