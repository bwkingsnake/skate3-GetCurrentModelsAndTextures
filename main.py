import sys
from pathlib import Path
import shutil
from S3RecipeHandler.Recipe import Recipe
from S3RecipeHandler.Helpers import Helpers
import shutil

from Dependencies.PythonUtilities.rpcs3Handle import rpcs3_mem
from Dependencies.PythonUtilities.Item import Item
from Dependencies.PythonUtilities.PsgLocator import PsgLocator 
from Dependencies.PythonUtilities.FolderManager import FolderManager
from Dependencies.PythonUtilities.PsgImageHandler import PsgImageHandler

def get_base_path():
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent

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
    BASE_PATH = get_base_path()
    outPutPath = Path(BASE_PATH / "Output")
    folderManager = FolderManager()
    psgLocator = PsgLocator(BASE_PATH)
    
    
    
    if outPutPath.exists() == False:
        print("making Output folder")
        folderManager.makeFolder(outPutPath)
    else:
        print("clearing Output folder")
        folderManager.clearFolder(outPutPath)

    items = getAllCurrentItemsAndModels()

    for item in items:

        textureChannels = item.getTextureChannels()
        itemFolder = folderManager.makeFolder(Path(outPutPath / item.folderName))
        modelFolder = folderManager.makeFolder(Path(itemFolder / "model"))
        modelPath = psgLocator.getModelPath(item.modelName)
        texturesFolder = folderManager.makeFolder(Path(itemFolder / "Textures"))

        if modelPath != None:
            x = (item.modelName).split(".")
            modelName = x[0] + ".glb"
            shutil.copy(modelPath, Path(modelFolder / modelName))

        for channel in textureChannels:
            if textureChannels[channel] != None:
                chanelFolder = folderManager.makeFolder(Path(texturesFolder / channel))
                psgPath = psgLocator.getTexturePath(textureChannels[channel])
                if psgPath != None:
                    shutil.copy(psgPath, chanelFolder)
                    psgImageHandler = PsgImageHandler(BASE_PATH,psgPath)
                    psgImageHandler.setTransparency(100)
                    psgImageHandler.saveImage(chanelFolder, "Output.png")
    
    input("output folder created you may now exit the program!!!")
                    
if __name__ == "__main__":
    Main()