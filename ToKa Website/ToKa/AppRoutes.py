from __main__ import Application
from flask import render_template, redirect, request, session
from pathlib import Path
from ToKa.AppDatabase import Database
from ToKa.AppSecurity import VerifyLogin

class Routes:

    @Application.route("/", methods=["GET","POST"]) # page you get sent to when you first start the server and where the url will take you if no path is given
    def Index():
        if request.method == "POST":
            Form = request.form
            Valid = VerifyLogin(Form.get("Email"), Form.get("Pass"))
            
            print(Valid)
            
            if Valid[0]:
                session.update({"UserID":Valid[1]})
            
            
        return render_template(["./Pages/Home.html", "./Extra/Error404.html"], User = session.get("UserID",-1), Page = "Home")
    

    @Application.route("/Home", methods=["GET","POST"]) # Home Page
    def Home():

        #print(session)
        #playsound(Path("./ToKa/Static/Audio/HomeBG.mp3").absolute())
        return redirect("/")

    @Application.route("/Login", methods=["GET","POST"]) # Login Page
    def Login():
        if session.get("UserID", -1) == -1:
            return render_template(["./Pages/Login.html", "./Extra/Error404.html"], User = session.get("UserID", -1), Page = "Log")
        else:
            return redirect("/Home")

    @Application.route("/Register", methods=["GET","POST"]) # Register Page
    def Register():
        if session.get("UserID", -1) == -1:
            return render_template(["./Pages/Home.html", "./Extra/Error404.html"], User = session.get("UserID", -1), Page = "Reg")
        else:
            return redirect("/Home")
        
    @Application.route("/Help=<Filter>", methods=["GET","POST"]) # Help Page
    def Help(Filter):
        #print(session)
        HelpContent = Database("./ToKa/Database/Content Database/PageContent.db")
        PageContent = HelpContent.Query(Table="'Help Content'", Condition=f"Name == '{Filter}'")
        #print(PageContent[0])
        try:
            return render_template(["./Pages/Help.html", "./Extra/Error404.html"], OriginalPath = f"/Help?={Filter}", User = session.get("UserID", -1), Page = None, PageContent = PageContent[0]) if PageContent != None else render_template("./Extra/Error404.html", OriginalPath = f"/Help?={Filter}", User = session.get("UserID",-1), Page = None)
        except:
            return render_template("./Extra/Error404.html", OriginalPath = f"/Help?={Filter}", User = session.get("UserID",-1), Page = None)

    @Application.route("/<UnknownPath>", methods=["GET","POST"]) # Error handler for unknown pages
    def Fallback(UnknownPath):
        #print(session)
        return render_template("./Extra/Error404.html", OriginalPath = f"{UnknownPath}", User = session.get("UserID",-1), Page = None) 
