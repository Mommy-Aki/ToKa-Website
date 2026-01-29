from ToKa.AppDatabase import Database
from hashlib import md5

def VerifyLogin(Email:str, Password:str):
    DatabaseLink = Database("./ToKa/Database/Main Database/Main.db")
    
    PasswordFromServer = DatabaseLink.Query(Collumn="UserID, Password", Table="Users", Condition=f"Email = '{Email}'")
    
    PasswordFromUser = Encode(Password) # encodes password into hash for security
    
    PasswordFromServer = PasswordFromServer[0]

    return [True, PasswordFromServer[0]] if PasswordFromServer[1] == PasswordFromUser else [False, -1]

def Encode(Data:str):
    return md5(Data.encode()).hexdigest()