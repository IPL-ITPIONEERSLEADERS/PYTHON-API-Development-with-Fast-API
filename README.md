Pour chaque lab :

python -m venv venv
source venv/bin/activate   # Linux/Mac
# ou
venv\Scripts\activate      # Windows
pip install -r requirements.txt

#Voici des copies écran des exécutions des labs

#Lab 1

- /clients : liste des clients depuis une BDD locale

![Aperçu de la BDD locale](shared/images/local_db.png)

![Get clients](shared/images/empty_clients_list.png)


- /clients : ajout d'un client avec des données en URL

![POST des champs](shared/images/add_client.png)


- /clients : recherche d'un client

![Client trouvé](shared/images/client_found.png)

![Client non trouvé](shared/images/client_not_found.png.png)


- /clients : liste des clients

![Liste des clients](shared/images/get_clients_list.png)