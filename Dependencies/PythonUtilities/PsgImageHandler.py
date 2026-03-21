from PIL import Image
import subprocess
import sys
from pathlib import Path
import io
import subprocess

class PsgImageHandler:
    def __init__(self, BASE_PATH, psgPath):
        self.PsgCliTool = Path(BASE_PATH / "Dependencies" / "PsgCliTool" / "PsgCliTool.exe")
        self.psg = Path(psgPath)
        self.DDSBytes = io.BytesIO(self.getDDSBytes())
        self.image = Image.open(self.DDSBytes)

    def getDDSBytes(self):
        try:
            outPut = subprocess.check_output([self.PsgCliTool, self.psg])

        except subprocess.CalledProcessError as e:
            print(f"Command failed with return code {e.returncode}")
        
        hex_values = outPut.decode().strip().split()
        DDSBytes = bytes(int(x, 16) for x in hex_values)

        return DDSBytes
    
    def showPSG(self):
        self.image.load()
        self.image.show()
    
    def setTransparency(self, value):
        transParency = int((value / 100) * 255)
        self.image.putalpha(transParency)
    
    def saveImage(self, path, filename):
        self.image.save(Path(path / filename))



