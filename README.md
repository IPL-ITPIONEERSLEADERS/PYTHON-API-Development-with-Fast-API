Pour chaque lab :

python -m venv venv
source venv/bin/activate   # Linux/Mac
# ou
venv\Scripts\activate      # Windows
pip install -r requirements.txt

uvicorn main:app --reload --host 0.0.0.0 --port 8000


***Voici des copies écran des exécutions des labs***

# Lab 1

- /clients : liste des clients depuis une BDD locale

![Aperçu de la BDD locale](shared/images/local_db.png)

![Get clients](shared/images/empty_clients_list.png)


- /clients : ajout d'un client avec des données en URL

![POST des champs](shared/images/add_client.png)


- /clients : recherche d'un client

![Client trouvé](shared/images/client_found.png)

![Client non trouvé](shared/images/client_not_found.png)


- /clients : liste des clients

![Liste des clients](shared/images/get_clients_list.png)


# Lab 2

- /clients : accès à la BDD MySQL avec génération de requête SQL dans les logs

![SQL généré par l'ORM](shared/images/generated_queries.png)


- /accounts : ajout d'un compte avec des données en Body request

![POST Body JSON](shared/images/add_account_body_request.png)


- Les relations

![Client et ses comptes](shared/images/accounts_of_customer.png)

![Clients avec des comptes](shared/images/clients_accounts_relation.png)

![Clients sans comptes](shared/images/clients_without_accounts.png)


- Extra : Swagger-ui (la doc), la BDD MySQL et les APIs GET sont accessibles simplement sur le navigateur

![Swagger](shared/images/swaggerui.png)

![PhpMyAdmin](shared/images/phpmyadmin.png)

![MySQL](shared/images/mysql.png)

![Accès depuis le navigateur](shared/images/browser_get.png)