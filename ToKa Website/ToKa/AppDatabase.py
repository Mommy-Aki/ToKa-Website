from sqlite3 import connect
from pathlib import Path
from colorama import Fore as Set
from os import curdir

class Database():
    
    def __init__(self, DatabaseLocation:str | Path):
        self.Location = Path(DatabaseLocation) if Path(DatabaseLocation).absolute().exists() else None
        self.Connection = None
        
        print(f"{Set.RED}Error:{Set.RESET} Location not found, please input the correct location starting from '{curdir}'") if self.Location == None else print(end="")
        
    def Connect(self):
        self.Connection = connect(self.Location, 30)
    
    def Disonnect(self):
        self.Connection.close()
        self.Connection = None
    
    def Query(self, Collumn:str = "*", Table:str = None, Condition:str = ""):
        
        self.Connect()
        
        Condition = f"WHERE {Condition}"

        Query = f"SELECT {Collumn} FROM {Table} {Condition}" if Table != None else None
        
        if Query == None:
            print("Error: Please supply a Table")
            return None
        
        self.Cursor = self.Connection.cursor()
        
        try:
            self.Cursor.execute(Query, [])
            Data = self.Cursor.fetchall()
            
        except Exception as Error:
            print(f"Unable to colect data: {Error}")
            return None
        
        
        #print(Data)
        self.Disonnect()
        return Data
        

        