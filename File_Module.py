from pathlib import Path
import pickle

class File:
    def __init__(self,path_name:str=None):
        if path_name :
            self.base = Path(path_name).resolve().parent
            self.base.mkdir(parents=True,exist_ok=True)
        else :
            self.base = Path(__file__).resolve().parent

    def check_path(self,path:str,exists:bool=None):
        temp_path = Path(path)
        check ={
            "E": temp_path.exists(),
            "D": temp_path.is_dir(),
            "F": temp_path.is_file(),
        }        
        if exists : 
            if check["E"] :
                if check["D"] :
                    raise IsADirectoryError(f"{path} is directory")
                if check["F"]:
                    raise FileExistsError(f"{path} is a file")
            else :
                return True
        else : 
            return check

    def create_file(self,file_path:str,set_active:bool=None,ignore:bool=None):
        file_temp= self.base / file_path
        if ignore:
            if file_temp.exists():
                if set_active :
                    self.active_file = file_temp
                return None

        self.check_path(file_temp,exists=True)
        file_temp.parent.mkdir(parents=True,exist_ok=True)
        with file_temp.open("wb") as f:
            pickle.dump({},f)
        if set_active :
            self.active_file = file_temp
        return True

    def select_file(self,file_path:str):
        temp_path = self.base / file_path if file_path is not None else self.active_file
        if not temp_path.exists() or not temp_path.is_file():
             raise FileNotFoundError(f"file {file_path} not found")
        else :
            self.active_file = temp_path
            return True 


        
    def delete_file(self,file_path:str=None):
        temp_path = self.base / file_path if file_path is not None else self.active_file
        if temp_path.exists() and temp_path.is_file() :
            temp_path.unlink()
            return True
        else: 
            raise FileNotFoundError(f"file : {file_path} not found")


    def show_file_list(self,suffix:str=None):
        if suffix :
            return [
                str(f.relative_to(self.base))
                for f in self.base.rglob("*")
                if f.is_file() and f.suffix == suffix
            ]
        else :
            return [
                    str(f.relative_to(self.base))
                    for f in self.base.rglob("*")
                    if f.is_file() and f.suffix == ".graph"
            ]


    def load(self,file_path:str=None):
        temp_path = self.base / file_path if file_path is not None else self.active_file
        if not temp_path.exists() or not temp_path.is_file() : 
            raise FileNotFoundError(f"file : {file_path} not found")
        else :
            self.path = temp_path
            with open(self.path,"rb") as f: 
                return pickle.load(f)
            

    def save(self,data,file_path:str=None,):
        temp_path = self.base / file_path if file_path is not None else self.active_file
        if not temp_path.exists() or not temp_path.is_file() : 
            raise FileNotFoundError(f"file : {file_path} not found")
        else :  
            self.path = temp_path
            with open(self.path,"wb") as f :
                pickle.dump(data,f)
                return True
 

