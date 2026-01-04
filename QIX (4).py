#-----------------------------------------Définition des libraries-----------------------------------------------

from fltk import *
from time import *
from random import *

#----------------------------------------Paramètres du personnage-------------------------------------------------
def carre(x,y,cote):
    rectangle(x, y, x+cote, y+cote,"white", "red", tag='carre')

#---------------------------------------Paramètres de la fenêtre---------------------------------------------------
def fenetre():
    largeurFenetre = 600
    hauteurFenetre = 800
    cree_fenetre(largeurFenetre, hauteurFenetre)
    rectangle(0,0,600,800,'white','black',10)
    rectangle(50,200,550,750,'white','black',3)
    texte(60, 75, "QIX", couleur="white", taille=45,police='Copperplate Gothic Bold')

    texte(230, 80, "CLAIMED", couleur="white", taille=20,police='Copperplate Gothic Bold')
    texte(315, 110, "75 %", couleur="white", taille=16,police='Copperplate Gothic Bold')
    texte(270, 110, "%", couleur="white", taille=16,police='Copperplate Gothic Bold')
    texte(235, 110, "0", couleur="white", taille=16,police='Copperplate Gothic Bold',tag="score_pourcentage")

    texte(420, 80, "SCORE", couleur="white", taille=20,police='Copperplate Gothic Bold')
    texte(420, 110, "0", couleur="white", taille=16,police='Copperplate Gothic Bold',tag="score_total")

    cercle(545,90,5,'red','red',tag='coeur1')
    cercle(545,105,5,'red','red',tag='coeur2')
    cercle(545,120,5,'red','red',tag='coeur3')
#------------------------------------Définition des zones-----------------------------------------
historique_positions=[]
historique_ev=[]

trait_joueur=[]
zone_safe=[]
zone_polygone=[]
zone_terrain=[]
zone_bas=[]
zone_haut=[]
zone_gauche=[]
zone_droite=[]
position_QIX=[]
for i in range (0,700,5):
    zone_safe.append([45,45+i])
for i in range (0,705,5):
    zone_gauche.append([45,45+i])
for i in range (0,700,5):
    zone_safe.append([545,45+i])
for i in range (0,705,5):
    zone_droite.append([545,45+i])
for i in range (0,550,5):
    zone_safe.append([45+i,195])
    zone_haut.append([45+i,195])
for i in range (0,550,5):
    zone_safe.append([45+i,745])
    zone_bas.append([45+i,745])

for i in range (195,745,5):
    for k in range (45,545,5):
        zone_terrain.append([k,i])

#-------------------------------------Paramètres du joueur---------------------------------------------------------

def jeu():
    

    # dessin initial du carré
    cx, cy, taille = 300, 745, 10
    carre(cx, cy, taille)
    iteration=0
    vitesse_deplacement = 5
    surface_polygone=0

    #def QIX
    xQIX, yQIX = 250, 400
    speed = 5
    direction_change_interval = 5
    iteration_count = 0

    #def Sparks 
    deplacement_sparks = 5
    cxsparks1,cysparks1,taille = 300,195,10
    cxsparks2,cysparks2,taille = 300,195,10
    rectangle(cxsparks1, cysparks1, cxsparks1+taille, cysparks1+taille,"white", "red", tag='sparks1')
    rectangle(cxsparks2, cysparks2, cxsparks2+taille, cysparks2+taille,"white", "red", tag='sparks2')
    

    
    Nombre_vie=3

    run=True
    while run:
        ev = donne_ev()
        tev=type_ev(ev)
#-------------------------------Déplacement du joueur sur les bordures du terrain-----------------------------------
        if tev == 'Touche':
            nom_touche = touche(ev)    
            dx = 0
            dy = 0
            if nom_touche == 'Escape': #Permet de fermer la fenêtre
                break
            if nom_touche == 'Left' and [cx-5,cy] not in zone_polygone: #Si flèche gauche est pressée
                    if [cx-5,cy] in zone_safe:
                        dx = max(-vitesse_deplacement, 45-cx)
                    
            elif nom_touche == 'Right'and [cx+5,cy] not in zone_polygone:  #Si flèche droite est pressée
                    if [cx+5,cy] in zone_safe :
                        dx = min(vitesse_deplacement, 555 - cx - taille)
                        
            elif nom_touche == 'Down' and [cx,cy+5] not in zone_polygone:  #Si flèche bas est pressée
                    if [cx,cy+5] in zone_safe:
                        dy = min(vitesse_deplacement, 755 - cy - taille)
                    
            elif nom_touche == 'Up' and [cx,cy-5] not in zone_polygone:  #Si flèche haut est pressée
                    if [cx,cy-5] in zone_safe:
                        dy = max(-vitesse_deplacement, 195-cy)

    #-------------------------------Joueur dans le terrain-----------------------------------

            if (touche_pressee("space")) and nom_touche not in "space":
                    if iteration==0:
                        historique_positions.append([cx+5,cy+5])
                        iteration+=1
                    if nom_touche=='Left' and [cx-5,cy] in zone_terrain and [cx-5,cy] not in zone_polygone and [cx-5,cy] not in trait_joueur: #Si flèche gauche est pressée
                        dx = -vitesse_deplacement
                        ligne(cx+5,cy+5,cx-1,cy+5,"white",2)
                        historique_ev.append('Left')

                        if historique_ev[len(historique_ev)-1] != historique_ev[len(historique_ev)-2]: #detecte un changement de direction
                            historique_positions.append([cx+5,cy+5])


                    elif nom_touche=='Right' and [cx+5,cy] in zone_terrain and [cx+5,cy] not in zone_polygone and [cx+5,cy] not in trait_joueur:  #Si flèche droite est pressée
                        dx =vitesse_deplacement
                        ligne(cx+4,cy+5,cx+10,cy+5,"white",2)
                        historique_ev.append('Right')
                        
                        if historique_ev[len(historique_ev)-1] != historique_ev[len(historique_ev)-2]: #detecte un changement de direction
                            historique_positions.append([cx+5,cy+5])
                    

                    elif nom_touche=='Down' and [cx,cy+5] in zone_terrain and [cx,cy+5] not in zone_polygone and [cx,cy+5] not in trait_joueur:  #Si flèche bas est pressée
                        dy = vitesse_deplacement
                        ligne(cx+5,cy+4,cx+5,cy+10,"white",2)
                        historique_ev.append('Down')

                        if historique_ev[len(historique_ev)-1] != historique_ev[len(historique_ev)-2]: #detecte un changement de direction
                            historique_positions.append([cx+5,cy+5])
    

                    elif nom_touche=='Up' and [cx,cy-5] in zone_terrain and [cx,cy-5] not in zone_polygone and [cx,cy-5] not in trait_joueur: #Si flèche haut est pressée     
                        dy = -vitesse_deplacement
                        ligne(cx+5,cy,cx+5,cy+6,"white",2)
                        historique_ev.append('Up')

                        if historique_ev[len(historique_ev)-1] != historique_ev[len(historique_ev)-2]: #detecte un changement de direction
                            historique_positions.append([cx+5,cy+5])
                        



            if dx != 0 or dy != 0: #Si le joueur a changé de position
                    efface('carre')
                    cx = cx + dx
                    cy = cy + dy
                    carre(cx, cy, taille)

            print([cx,cy])
            trait_joueur.append([cx,cy]) #Référence toutes les positions du joueur à l'intérieur du terrain

#------------------------------------CREATION D'UN POLYGONE-----------------------------------------


            if [cx,cy] in zone_safe and historique_positions != []: 
                    historique_positions.append([cx+5,cy+5]) #Ajout de la dernière position, celle quand est dans la zone safe
                    polygone(historique_positions,"white","blue",2)

                    for element in trait_joueur: #Ajoute tout les cotés du polygones à la zone safe
                        zone_safe.append(element)
                    trait_joueur.clear()
                    
                    print("Premier et dernier points: ",historique_positions[0],"et",historique_positions[len(historique_positions)-1])
                

                    for element in zone_safe[::-1]: #Enlève de la zone safe les éléments en communs entre le polygone et la zone safe
                        if historique_positions[len(historique_positions)-1][1]-5==historique_positions[len(historique_positions)-2][1]-5:
                            if historique_positions[0][0]-5<element[0]<historique_positions[len(historique_positions)-1][0]-5 and historique_positions[0][1]-5==element[1]:
                                zone_safe.remove(element)
                            if historique_positions[0][0]-5>element[0]>historique_positions[len(historique_positions)-1][0]-5 and historique_positions[0][1]-5==element[1]:
                                zone_safe.remove(element)

                            if historique_positions[0][1]-5<element[1]<historique_positions[len(historique_positions)-1][1]-5 and historique_positions[len(historique_positions)-1][0]-5==element[0]:
                                zone_safe.remove(element)
                            if historique_positions[0][1]-5>element[1]>historique_positions[len(historique_positions)-1][1]-5 and historique_positions[len(historique_positions)-1][0]-5==element[0]:
                                zone_safe.remove(element)
                                
                        else:
                            if historique_positions[0][0]-5<element[0]<historique_positions[len(historique_positions)-1][0]-5 and historique_positions[len(historique_positions)-1][1]-5==element[1]:
                                zone_safe.remove(element)
                            if historique_positions[0][0]-5>element[0]>historique_positions[len(historique_positions)-1][0]-5 and historique_positions[len(historique_positions)-1][1]-5==element[1]:
                                zone_safe.remove(element)

                            if historique_positions[0][1]-5<element[1]<historique_positions[len(historique_positions)-1][1]-5 and historique_positions[0][0]-5==element[0]:
                                zone_safe.remove(element)
                            if historique_positions[0][1]-5>element[1]>historique_positions[len(historique_positions)-1][1]-5 and historique_positions[0][0]-5==element[0]:
                                zone_safe.remove(element)
    #------------------------------------Surface recouverte par le polygone-----------------------------------------
                    n = len(historique_positions)
                    aire = 0.0

                    for i in range(n):
                        x1, y1 = historique_positions[i]
                        x2, y2 = historique_positions[(i + 1) % n] 

                        determinant = x1 * y2 - x2 * y1
                        aire += determinant

                    aire = abs(aire) / 2.0 
                    surface_polygone+=aire
    #------------------------------------Zone des polygones-----------------------------------------


                    
        
                    #print("La zone polygone est: ",zone_polygone)     
                    historique_positions.clear()

    #------------------------------------Surface conquise en pourcentage-----------------------------------------
        
                    surface_totale=500*550
                    surface_recouverte=surface_polygone*100//surface_totale
                    efface("score_pourcentage")
                    texte(235, 110, int(surface_recouverte), couleur="white", taille=16,police='Copperplate Gothic Bold',tag="score_pourcentage")

    #------------------------------------Score-----------------------------------------
                    score_max=20000
                    score=surface_polygone*score_max/surface_totale
                    efface("score_total")
                    texte(420, 110, int(score), couleur="white", taille=16,police='Copperplate Gothic Bold',tag="score_total")

#------------------------------------Définition du QIX-----------------------------------------
               
        if iteration_count % direction_change_interval == 0:
            fx = (random() * 2 * speed) - speed
            fy = (random() * 2 * speed) - speed

        nouveau_x, nouveau_y = xQIX + fx, yQIX + fy

        # verifie le position de la safe zone
        if [nouveau_x, nouveau_y] not in zone_safe:
            xQIX, yQIX = nouveau_x, nouveau_y

        # Garde de le Qix à l'intérieur du terrain
        if xQIX < 70:
            xQIX = 70
            fx = abs(fx)
        elif xQIX > 530:
            xQIX = 530
            fx = -abs(fx)
        if yQIX < 220:
            yQIX = 220
            fy = abs(fy)
        elif yQIX > 730:
            yQIX = 730
            fy = -abs(fy)
        position_QIX= 
       
        efface("carré_mobile")
        carre_mobile = rectangle(xQIX - 20, yQIX - 20, xQIX + 20, yQIX + 20, couleur="yellow", tag="carré_mobile", remplissage="blue")
        mise_a_jour(position_QIX)
        
        iteration_count += 1
        
#-------------------------------------Définition du sparks 2-----------------------------------------
        dxsparks2 = 0
        dysparks2 = 0
        if [cxsparks2 - 5, cysparks2] in zone_haut:  # gauche
            dxsparks2 = -deplacement_sparks
        elif [cxsparks2, cysparks2 + 5] in zone_gauche:  # bas
            dysparks2 = deplacement_sparks                
        elif [cxsparks2 + 5, cysparks2] in zone_bas:  # droite
            dxsparks2 = deplacement_sparks
        elif [cxsparks2, cysparks2 - 5] in zone_droite:  # haut
            dysparks2 = -deplacement_sparks
         
        if dxsparks2 != 0 or dysparks2 != 0:  # Met à jour sa position
            efface('sparks2')
            cxsparks2 = cxsparks2 + dxsparks2
            cysparks2 = cysparks2 + dysparks2
            rectangle(cxsparks2, cysparks2, cxsparks2+taille, cysparks2+taille,"white", "red", tag='sparks2') 


#-------------------------------------Définition du sparks 1-----------------------------------------

        dxsparks1 = 0
        dysparks1 = 0
        if [cxsparks1 - 5, cysparks1] in zone_bas:  # gauche
            dxsparks1 = -deplacement_sparks
        elif [cxsparks1, cysparks1 + 5] in zone_droite:  #  bas
            dysparks1 = deplacement_sparks                
        elif [cxsparks1 + 5, cysparks1] in zone_haut:  #  droite
            dxsparks1 = deplacement_sparks
        elif [cxsparks1, cysparks1 - 5] in zone_gauche:  #  haut
            dysparks1 = -deplacement_sparks
        
        if dxsparks1 != 0 or dysparks1 != 0:  # Met à jour sa position
            efface('sparks1')
            cxsparks1 = cxsparks1 + dxsparks1
            cysparks1 = cysparks1 + dysparks1
            rectangle(cxsparks1, cysparks1, cxsparks1+taille, cysparks1+taille,"white", "red", tag='sparks1') 


        if [cxsparks1, cysparks1]==[cx,cy] or [cxsparks2, cysparks2]==[cx,cy]: #Si le Sparks touche le joueur
            efface('carre')
            cx,cy=300,745
            cxsparks1,cysparks1,taille = 300,195,10
            cxsparks2,cysparks2,taille = 300,195,10
            carre(cx, cy, taille)
            Nombre_vie-=1
            print("Nombre de vies restante: ",Nombre_vie)
            if Nombre_vie==2:
                efface("coeur1")
            if Nombre_vie==1:
                efface("coeur2")
            if Nombre_vie==0:
                efface("coeur3")
                texte(300, 450, "GAME OVER", couleur="red", taille=40,police='Copperplate Gothic Bold',ancrage="center")
                run=False
                

        mise_a_jour()

#-------------------------------------Game Over-----------------------------------------

if __name__ == '__main__':
    fenetre()
    jeu()
    sleep(3)
    ferme_fenetre()    
