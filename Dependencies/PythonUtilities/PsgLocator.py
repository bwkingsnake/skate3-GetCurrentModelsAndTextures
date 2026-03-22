from pathlib import Path

class PsgLocator:
    def __init__(self, BASE_PATH):
        self.Textures = Path(BASE_PATH / "Dependencies" / "PSGS" / "Textures") 
        self.Models = Path(BASE_PATH / "Dependencies" / "PSGS" / "Models") 

    def getModelPath(self, psg : str)-> str | None: 
        x = psg.split(".")
        glbPath = x[0] + ".glb"
        psgPath = Path(self.Models / glbPath)
        if psgPath.exists():
            return psgPath
        else:
            return None
    
    def getTexturePath(self, psg :str)-> str | None:
        psgPath = Path(self.Textures / psg)
        if psgPath.exists():
            return psgPath
        else:
            return None