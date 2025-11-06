def analyse():
    diff = 0
    mdp = input("entrez votre mot de passe: ")
    longueur = len(mdp)
    if longueur > 8:
        diff += 1
    if any(c.islower() for c in mdp):
        diff += 1
    if any(c.isupper() for c in mdp):
        diff += 1
    if any(c.isdigit() for c in mdp):
        diff += 1
    if any(c in "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~" for c in mdp):
        diff += 1
    if diff <= 2:
        print("votre mot de passe est faible")
    elif diff == 3 or diff == 4:
        print("votre mot de passe est moyen")
    else:
        print("votre mot de passe est fort")
    print("la complexité de votre mot de passe est de", diff)
analyse()
    