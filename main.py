import sys
from pathlib import Path
import shutil
from rpcs3_handle import rpcs3_mem
from S3RecipeHandler.Recipe import Recipe
from S3RecipeHandler.Helpers import Helpers
import shutil

if getattr(sys, 'frozen', False):
    BASE_PATH = Path(sys.executable).parent
else:
    BASE_PATH = Path(__file__).resolve().parent

class Item:
    def __init__(self, folderName):
         self.folderName = folderName
         self.modelName = None
         self.blurmask = None
         self.specular = None
         self.normal = None
         self.decal = None
         self.decal2 = None
         self.environment = None
         self.diffuse = None
         self.alpha = None
    
    def getTextureChannels(self) -> dict:
        return {
            "blurmask" : self.blurmask,
            "specular" : self.specular,
            "normal" : self.normal,
            "decal" : self.decal,
            "decal2" : self.decal2,
            "environment" : self.environment,
            "diffuse" : self.diffuse,
            "alpha" : self.alpha 
            }
    

class PsgChecker:
    def __init__(self):
        self.Textures = Path(BASE_PATH / "Dependencies" / "PSGS" / "Textures") 
        self.Models = Path(BASE_PATH / "Dependencies" / "PSGS" / "Models") 

    def getModelPath(self, psg : str)-> str: 
        psgPath = Path(self.Models / psg)
        if psgPath.exists():
            return psgPath
        else:
            return None
    
    def getTexturePath(self, psg : str)-> str:
        psgPath = Path(self.Textures / psg)
        if psgPath.exists():
            return psgPath
        else:
            return None

class FileManger:
    def makeFolder(self, folderPath):
         
        if not folderPath.exists():
            folderPath.mkdir()
            return folderPath
        else:
            print(f"error ({folderPath}) : allready exist")
        
    def clearFolder(self, folderPath):
        if folderPath.exists():
            shutil.rmtree(folderPath)
            self.makeFolder(folderPath)
        else:
            print(f"({folderPath}) does not exist")

           
            
def getAllCurrentItemsAndModels() -> list:
    try:
        rpcs3 = rpcs3_mem()
    except:
        print("RPCS3 was not found please make sure rpcs3 is open or S3RecipeHandler might be out of date")
        exit()

  
    gameRecipe = Recipe(rpcs3.read_recipe_bytes())
    gameRecipe.remove_low_lod_models()

    items = []
    for assetList in gameRecipe.asset_lists:
        item = Item(assetList.asset_folder_name)
        for asset in assetList.assets:
            for model in asset.Models:        
                item.modelName = Helpers.file_name_bytes_to_string(model.ModelName)
                for Texture in model.Textures:
                    textureChannel = Texture.texture_channel
                    textureName = Helpers.file_name_bytes_to_string(Texture.texture_name)
                    if hasattr(item, textureChannel):    
                        setattr(item, textureChannel, textureName)
        
        items.append(item)
    return items



def Main():
    fileManger = FileManger()
    psgChecker = PsgChecker()

    outPutPath = Path(BASE_PATH / "Output")
    items = getAllCurrentItemsAndModels()

    if outPutPath.exists() == False:
        fileManger.makeFolder(outPutPath)

    fileManger.clearFolder(outPutPath)
    

    for item in items:

        textureChannels = item.getTextureChannels()
        itemFolder = fileManger.makeFolder(Path(outPutPath / item.folderName))
        
        modelFolder = fileManger.makeFolder(Path(itemFolder / "model"))
        modelPath = psgChecker.getModelPath(item.modelName)

        texturesFolder = fileManger.makeFolder(Path(itemFolder / "Textures"))


        if modelPath != None:
            shutil.copy(modelPath, Path(modelFolder / item.modelName))
        
        for channel in textureChannels:
            if textureChannels[channel] != None:
                chanelFolder = fileManger.makeFolder(Path(texturesFolder / channel))
                TexturePath = psgChecker.getTexturePath(textureChannels[channel])
                if TexturePath != None:
                    shutil.copy(TexturePath, chanelFolder)
    
    input("output folder created you may now exit the program!!!")
                    


        
if __name__ == "__main__":
    Main()