from flask import Flask, session
from datetime import timedelta
import json
from os import abort

class ConfigSetup: # organises the configs
    def CollectConfig(): # collects app config and returns it
        try:
            with open("./ToKa/Static/Config/Config.json") as JSON: # Config file
                LoadedJSON = json.loads(JSON.read())

        except Exception as Error:
            print(f"Error:{Error}")
            abort() # Crashes
            
        else:
            return LoadedJSON # returned dict

    def SetupApp(): # sets up the App for the flaks server
        Config = ConfigSetup.CollectConfig() # collects config data
        
        #print(f"\n {Config}, {type(Config)}")

        AppName = str(Config["AppName"]) # gets app name
        #print(AppName)

        App = Flask(AppName, template_folder=Config["TemplateRootPath"], static_folder=Config["StaticRootPath"], root_path="./") # initialises flask app
        
        App.secret_key = Config["SecretKey"] # adds secure secret key
        
        App.permanent_session_lifetime = timedelta(days=Config["Lifetime [Days]"]) # sets session lifetime [needs improving soon]
        
        return App