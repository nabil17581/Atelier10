from Data.data_utilisateur import DataUtilisateur
from Models.utilisateur import utilisateur
from Services.services_utilisateur import ServiceUtilisateur

user=utilisateur(300151784,"Medjras","",13)
service = ServiceUtilisateur()
service.inscrire_utilisateur(user)