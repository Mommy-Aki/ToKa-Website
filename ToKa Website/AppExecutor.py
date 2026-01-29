# Runs The App after setting up
import ToKa.AppConfig as ConfigManager # manages configurations

Config = ConfigManager.ConfigSetup.CollectConfig() # allows to collects App Config
Application = ConfigManager.ConfigSetup.SetupApp() # Sets up and returns the App

import ToKa.AppRoutes # imports routes

Application.run(debug=Config["Debugging"]) # runs
    

