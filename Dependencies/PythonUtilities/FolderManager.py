import shutil
class FolderManager:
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