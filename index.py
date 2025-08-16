#Importation des biblitèques
from tkinter import *
from tkinter import messagebox
from grille import *

#corps du programme
class Sudoku():
    def __init__(self,window):
        self.window=window
        self.window.title("Sudoku")
        self.lon=900
        self.lar=550
        self.window.geometry("{}x{}+240+80".format(self.lon, self.lar))
        self.affichageFreme()
    def affichageFreme(self):
        freme=Frame(self.window, bg='blue')
        freme.place(x=95,y=30,width=self.lon*0.8, height=self.lar*0.8)
        Titre= Label(freme, text="SUDOKU", font=("ubunto", 12, "bold"), fg="white", bg="#424344")
        Titre.grid(row=0, column=0, pady=10, padx=2)
        grille=gridcharge[0]

        fremeGrille = Frame(freme, bg='red')
        fremeGrille.place(x=160, y=70, width=self.lon * 0.47, height=self.lar * 0.6)
        ind_y=0
        for i in range(0,9):
            ind_x=0
            for j in range(0,9):
                #if grille[ind_y][ind_x]=="":
                grivide[i][j]=Entry(fremeGrille,font=('ubuntu', 10, 'bold'), width=5,bd=5)
                grivide[i][j].grid(row=i,column=j)
                if grille[i][j]!="":
                    grivide[i][j].insert(END,  grille[i][j])
                ind_x+=1
            ind_y+=1
        valider=Button(fremeGrille,text="valider", font=('times roman',10,'bold'),bg='green',command=self.verification)
        valider.grid(row=15,column=0,columnspan=3)
        validerfinal = Button(fremeGrille, text="valideFIn", font=('times roman', 10, 'bold'), bg='green', command=self.verifFinal)
        validerfinal.grid(row=15, column=4, columnspan=3)


    def verification(self):
        for i in range(9):
            for j in range(8):
                for k in range(j, 8):
                    if grivide[i][j].get() != " " and grivide[i][k + 1].get() != " ":
                        if grivide[i][j].get() == grivide[i][k + 1].get():
                            messagebox.showerror("Erreur", "une valeur ne doit pas être répétée  sur une même ligne")
                            return False
                    if grivide[j][i].get() != " " and grivide[k + 1][i].get() != " ":
                        if grivide[j][i].get() == grivide[k + 1][i].get():
                            messagebox.showerror("Erreur", "une valeur ne doit pas être répétée  dans une même colunne")
                            return False

        for j in range(0,9,3):
            for i in range(0,9,3):
                bloc=[]
                for h in range(j,j+3):
                    for l in range(i,i+3):
                        bloc.append(grivide[h][l].get())
                for a in range(9):
                    if bloc[a] != " " and bloc.count(bloc[a])>1:
                        messagebox.showerror("Erreur", "une valeur ne doit pas être répétée  dans une même région")
                        return False


    def verifFinal(self):
        for i in range(9):
            for j in range(9):
                if grivide[i][j].get() ==" ":
                    messagebox.showerror("Erreur", "REMPLIR TOUS LES CHAMPS")
                    return False
        return True


    def affichageGrille(self):
              pass


#Exécution du programme
master=Tk()
app=Sudoku(master)
master.mainloop()