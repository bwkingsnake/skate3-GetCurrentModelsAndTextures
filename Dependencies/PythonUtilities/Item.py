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
    
