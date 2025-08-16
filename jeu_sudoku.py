#importation des bibliothèque
from grille import gridcharge, gridresolu
from random import choice
#implémentation des classes
class Sudoku():
    def __init__(self):
        self.indice = [0, 1, 2, 3, 4]
        self.ligneColonne=[1,2,3,4,5,6,7,8,9]
        self.grid=self.generationGrille()
# La méthode qui permet de jouer au sudoku
    def jeux(self):
        run =True
        while run:
            print()
            self.GrilleRemplie()
            quiter=input("Tapez Q pour quitter ou tapez entrer pour jouer")
            if quiter == "Q" or quiter == "q":
                self.createGrille()
            else:
                ligne=int(input("Veuillez saisir la ligne correspondante"))
                colonne=int(input("Veuillez saisir la colonne correspondante"))
                valeur=input("Veuillez saisir la valeur à jouer")
                if ligne > 0 and ligne<10 and colonne>0 and colonne<10 and int(valeur)>0 and int(valeur)< 10:
                    if self.grid[ligne-1][colonne-1] !=" ":
                        print("\nVeuillez choisir une case vide")
                    else:
                        self.grid[ligne-1][colonne-1]=valeur
                        if self.check_case()==False or self.Checkbottom()==False:
                            self.grid[ligne - 1][colonne - 1] = " "
                else:
                    if (ligne < 0 or ligne>9):
                        print("\nVeuillez entrer une ligne valide (de 1 à 9)")
                    if (colonne<0 or colonne>9):
                        print("\nVeuillez entrer une colonne valide ")
                    if (int(valeur)<0 or int(valeur)>9):
                        print("\nVeuillez entrer une valeur à jouer valide")
                    self.jeux()
# Résolution automatique de la grille
    def resolution(self):
        p=self.resolu
        id_x, id_y = 0, 0
        for x in range(18):
            if x % 2 == 0:
                for j in range(46):
                    print("-", end="")
                print()
            else:
                for j in range(37):
                    if j % 2 == 0 and j % 4 != 0:
                        if p[id_y][id_x] != ".":
                            print(p[id_y][id_x], end="")
                            id_x += 1
                        else:
                            print(" ", end="")
                            id_x += 1

                        print(" ", end="")
                    elif j % 4 == 0:
                        print("|", end="")
                    else:
                        print(" ", end="")

                    if id_x > 8:
                        id_x = 0
                        id_y += 1
                print()
        for j in range(46):
            print("-", end="")
        print()
# Préparer une grille à jouer
    def GrilleRemplie(self):
        id_x, id_y = 0, 0
        for x in range(18):
            if x % 2 == 0:
                for j in range(46):
                    print("-", end="")
                print()
            else:
                for j in range(37):
                    if j % 2 == 0 and j % 4 != 0:
                        if self.grid[id_y][id_x] != ".":
                            print(self.grid[id_y][id_x], end="")
                            id_x += 1
                        else:
                            print(" ", end="")
                            id_x += 1

                        print(" ", end="")
                    elif j % 4 == 0:
                        print("|", end="")
                    else:
                        print(" ", end="")

                    if id_x > 8:
                        id_x = 0
                        id_y += 1
                print()
        for j in range(46):
            print("-", end="")
        print()

# Génération d'une grille
    def generationGrille(self):
        g=choice(self.indice)
        self.grid=gridcharge[g]
        self.resolu=gridresolu[g]
        return self.grid
# Procédure du jeu
    def chargementGrille(self):
        for x in range(18):
             if x % 2 == 0:
                for j in range(37):
                    print("-", end="")
                print()
             else:
                for j in range(37):
                     if j % 2 == 0 and j % 4 != 0:
                        print(" ", end="")
                     elif j % 4 == 0:
                         print("|", end="")
                     else:
                        print(" ", end="")

                print()
        for j in range(37):
             print("-", end="")
        print()
#Grille générée
    def Generateur(self):
        id_x,id_y=0,0
        for x in range(18):
            if x%2 ==0:
                for j in range(46):
                    print("-", end="")
                print()
            else:
                for j in range(37):
                    if j%2==0 and j%4!=0:
                        if self.grid[id_y][id_x]!=".":
                            print(self.grid[id_y][id_x], end="")
                            id_x += 1
                        else:
                            print(" ", end="")
                            id_x += 1

                        print(" ", end="")
                    elif j%4==0:
                        print("|", end="")
                    else:
                        print(" ", end="")

                    if id_x>8:
                       id_x=0
                       id_y+=1
                print()
        for j in range(46):
            print("-", end="")
        print()
        generat=int(input("taper 2 pour regenener à nouveau"))
        while generat == 2:
            self.generationGrille()
            self.Generateur()
        self.jeux()
    def creategrilleVid(self):
        for x in range(18):
            if x%2 ==0:
                for j in range(37):
                    print("-", end="")
                print()
            else:
                for j in range(37):
                    if j%2==0 and j%4!=0:
                        print(" ", end="")
                    elif j%4==0:
                        print("|", end="")
                    else:
                        print(" ", end="")

                print()
        for j in range(37):
            print("-", end="")
        print()
    def createGrillevide(self):
        self.creategrilleVid()
        print("1_Chargement d'une grille")
        print("2_Génération d'une grille")
        print("3_Quitter")
        v=int(input(""))
        if v==1:
            self.creategrilleVid()
            self.EnregistrerGrille()
        elif v==2:
            self.EnregistrerGrille()
            self.Generateur()
        elif v == 3:
            return False
        else:
            print("\nEntrez une valeur valide")
            self.createGrillevide()

    def EnregistrerGrille(self):
        nomfic = input("Veuillez saisir le nom du fichier?\n>>>>")
        nomfichier = open(nomfic, "w")
        nomfichier.writelines(str(self.createGrille()))
        nomfichier.close()

    def createGrille(self):
        id_x,id_y=0,0
        for x in range(18):
            if x%2 ==0:
                for j in range(46):
                    print("-", end="")
                print()
            else:
                for j in range(37):
                    if j%2==0 and j%4!=0:
                        if self.grid[id_y][id_x]!=".":
                            print(self.grid[id_y][id_x], end="")
                            id_x += 1
                        else:
                            print(" ", end="")
                            id_x += 1

                        print(" ", end="")
                    elif j%4==0:
                        print("|", end="")
                    else:
                        print(" ", end="")

                    if id_x>8:
                       id_x=0
                       id_y+=1
                print()
        for j in range(46):
            print("-", end="")
        print()
        print("0_Jeu")
        print("1_Chargement d'une grille")
        print("2_Génération d'une grille")
        print("3_Quitter")
        valeur = int(input(">>>>>"))
        if valeur == 0:
            self.GrilleRemplie()
            choi=int(input("1: Résolution\n2: Interaction\n>>>>>"))
            if choi ==1:
                self.resolution()
            elif choi ==2:
                self.jeux()
        elif valeur == 1:
          self.createGrille()
        elif valeur == 2:
          self.Generateur()
        elif valeur == 3:
            return False
        else:
            print("rentrez une valeur valide")
            self.createGrille()
#Controle général de repétition des valeurs pour chaque ligne et pour chaque colonne de la grille
    def Checkbottom(self):
         for i in range(9):
                for j in range(8):
                    for k in range(j,8):
                        if self.grid[i][j]!=" " and self.grid[i][k+1]!=" " :
                            if self.grid[i][j] == self.grid[i][k+1]:
                                print("\nUne valeur ne doit pas être repetee sur une ligne")
                                return False
                        if  self.grid[j][i]!=" " and self.grid[k+1][i]!=" ":
                            if self.grid[j][i]==self.grid[k+1][i]:
                                print("\nUne valeur ne doit pas être repetee dans une colonne")
                                return False

         return True
# controle de repétition des valeurs pour chaque region de la grille
    def check_case(self):
        for j in range(0,9,3):
            for i in range(0,9,3):
                bloc=[]
                for h in range(j,j+3):
                    for l in range(i,i+3):
                        bloc.append(self.grid[h][l])
                for a in range(9):
                    if bloc[a] != " " and bloc.count(bloc[a])>1:
                        print("\nUne valeur ne doit pas être repetee dans une region")
                        return False
        return True




    #appel
def appeler():
    h1=Sudoku()
    h1.createGrillevide()


#Exécution
appeler()