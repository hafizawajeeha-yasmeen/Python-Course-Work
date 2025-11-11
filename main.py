import sys
import os
from PyQt5 import QtWidgets
from PyQt5.QtGui import QRegExpValidator
from PyQt5.QtWidgets import QDialog, QApplication
from PyQt5.uic import loadUi

class Login(QDialog):
    def __init__(self):
        super(Login,self).__init__()
        loadUi("login.ui",self)    
        self.loginbutton.clicked.connect(self.gotocal)
        self.password.setEchoMode(QtWidgets.QLineEdit.Password)
        self.createaccbutton.clicked.connect(self.gotocreate)
        #self.close() 
        
    #def destroyfunc(self):
        #Login.destroy(self)

    

    def loginfunction(self):
        loginnn=LoginFunc()
        widget.addWidget(loginnn)
        

    def gotocreate(self):
        createacc=CreateAcc()
        widget.addWidget(createacc)
        widget.setCurrentIndex(widget.currentIndex()+1)
    
    def gotocal(self):
        print("in Cal function")
        from Calculator import Window
        window= Window()
        widget.addWidget(window)
        widget.setCurrentIndex(widget.currentIndex()+1)

    

class LoginFunc(QDialog):
    def __init__(self):
        super(LoginFunc,self).__init__()

        # self.loginbutton.clicked.connect(self.loginfunction)
       #sys.exit()
        #self.destroy()
    
    



class CreateAcc(QDialog):
    def __init__(self):
        super(CreateAcc,self).__init__()
        loadUi("createacc.ui",self)
        self.signupbutton.clicked.connect(self.createaccfunction)
        self.password.setEchoMode(QtWidgets.QLineEdit.Password)
        self.confirmpass.setEchoMode(QtWidgets.QLineEdit.Password)

    def createaccfunction(self):
        email = self.email.text()
        password=self.password.text()
        print("Successfully created acc with email: ", email, "and password: ", password)
        login=Login()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)
        



app=QApplication(sys.argv)
mainwindow=Login()
widget=QtWidgets.QStackedWidget()
widget.addWidget(mainwindow)
widget.setFixedWidth(480)
widget.setFixedHeight(620)
widget.show()
app.exec_()