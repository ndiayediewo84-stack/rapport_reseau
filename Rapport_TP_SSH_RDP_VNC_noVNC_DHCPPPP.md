**ÉCOLE SUPÉRIEURE POLYTECHNIQUE**

Dakar - Sénégal

**RAPPORT DE TRAVAUX PRATIQUES**

Administration à distance : SSH, RDP, VNC et noVNC

Serveur DHCP avec Kea et MariaDB

**Réalisé par : Diewo Ndiaye**

**Enseignant : Dr Keba Gueye**

Année universitaire 2026 - 2027

**Introduction**

Ce rapport regroupe cinq travaux pratiques. Les quatre premiers portent
sur la prise en main à distance de machines : SSH (accès sécurisé en
ligne de commande), RDP (Bureau à distance de Windows et accès à une
machine VirtualBox), VNC (bureau graphique Linux avec TigerVNC) et noVNC
(accès au bureau depuis un navigateur web). Le cinquième porte sur la
mise en place d\'un serveur DHCP avec Kea et une base de données
MariaDB. Chaque étape est illustrée par des captures d\'écran
accompagnées d\'une courte explication.

**TP 1 - Installation et configuration de SSH**

**1. Installation du service SSH**

On met d\'abord à jour les paquets, puis on installe, active et démarre
le serveur OpenSSH.

![](media/image1.png){width="6.299212598425197in"
height="2.03292760279965in"}

On commence par mettre à jour la liste des paquets avec sudo apt update.
Les dépôts Debian sont bien contactés et la liste est à jour.

![](media/image2.png){width="6.299212598425197in"
height="1.750967847769029in"}

On installe le serveur avec sudo apt install openssh-server. Le terminal
indique qu\'il est déjà à la dernière version, donc rien de nouveau n\'a
été installé.

![](media/image3.png){width="6.299212598425197in"
height="0.5012882764654418in"}

La commande sudo systemctl enable ssh active le service au démarrage de
la machine. Il se lancera donc tout seul à chaque redémarrage.

![](media/image4.png){width="4.588020559930008in"
height="0.21562445319335083in"}

On démarre ensuite le service tout de suite avec sudo systemctl start
ssh. Aucune erreur n\'est affichée, ce qui signifie que le démarrage
s\'est bien passé.

![](media/image5.png){width="6.299212598425197in"
height="2.2023206474190724in"}

Le statut du service montre « active (running) » et « enabled ». Le
serveur SSH fonctionne donc et le processus sshd est bien en écoute.

**Vérification que le port 22 est ouvert**

![](media/image6.png){width="6.299212598425197in"
height="0.7897801837270341in"}

La commande netstat filtrée sur le port 22 montre qu\'il est en état
LISTEN, en IPv4 et en IPv6. Le serveur est prêt à recevoir des
connexions SSH.

**2. Connexion SSH depuis le client**

Depuis une autre machine, on se connecte avec la commande ssh
utilisateur@adresse_ip_du_serveur .

![](media/image7.png){width="6.299212598425197in"
height="1.8074015748031496in"}

On relève l\'adresse IP du serveur avec ip a : ici 192.168.1.130 sur
l\'interface enp0s3. C\'est cette adresse que le client utilisera pour
se connecter.

![](media/image8.png){width="6.299212598425197in"
height="1.8116863517060366in"}

Depuis PowerShell sur une autre machine, on se connecte avec ssh
diewondiaye@192.168.1.130. Après le mot de passe, on obtient le shell
Debian du serveur : la connexion fonctionne.

**3. Configuration des clés SSH**

![](media/image9.png){width="6.299212598425197in"
height="4.106235783027121in"}

On génère une paire de clés RSA avec ssh-keygen -t rsa, sans passphrase.
La clé privée id_rsa et la clé publique id_rsa.pub sont enregistrées
dans le dossier .ssh.

![](media/image10.png){width="6.299212598425197in"
height="0.44423884514435696in"}

Avec ls -a, on affiche aussi les fichiers cachés du dossier personnel.
On y voit le dossier .ssh qui contient les clés.

![](media/image11.png){width="6.299212598425197in"
height="1.7862018810148732in"}

On entre dans le dossier .ssh pour voir son contenu. On y trouve id_rsa,
id_rsa.pub et known_hosts, ce qui confirme que les clés ont bien été
créées.

![](media/image12.png){width="6.299212598425197in"
height="5.891281714785652in"}

Connexion réussie à la machine Ubuntu distante (prompt
dieynaba@dieynaba). Cela montre que l\'accès SSH fonctionne aussi vers
cette deuxième machine.

![](media/image13.png){width="6.299212598425197in"
height="4.599102143482065in"}

On crée un tunnel SSH avec l\'option -L, qui redirige un port local vers
le port 80 du serveur distant. Le trafic passe alors à l\'intérieur de
la connexion SSH chiffrée.

![](media/image14.png){width="6.299212598425197in"
height="2.358519247594051in"}

En ouvrant l\'adresse locale du tunnel dans le navigateur, on voit la
page « Welcome to nginx! ». Le serveur web distant est donc joignable de
façon sécurisée grâce au tunnel.

**TP 2 - Accès Bureau à distance (RDP)**

**Partie 1 : Activer le Bureau à distance sur le serveur Windows**

**Vérification de la version de Windows. Le Bureau à distance exige une
édition Professionnelle ou supérieure.**

![](media/image15.png){width="6.3in" height="2.1368055555555556in"}

Dans « Informations sur Windows », on voit que l\'édition est Windows 11
Professionnel Éducation. Cette édition permet d\'activer le serveur
Bureau à distance.

**Activation et choix des utilisateurs autorisés.**

![](media/image16.png){width="6.299212598425197in"
height="3.836169072615923in"}

On active le Bureau à distance dans les paramètres, puis on ouvre la
liste des utilisateurs autorisés. L\'utilisateur Kratos y est ajouté
pour pouvoir se connecter à distance.

**Vérification du pare-feu.**

![](media/image17.png){width="6.299212598425197in"
height="4.373647200349956in"}

Dans le pare-feu Windows Defender, la ligne « Bureau à distance » est
cochée pour les réseaux privé et public. Les connexions RDP ne sont donc
pas bloquées.

**Partie 2 et 3 : Connexion depuis un client Windows et un client
Linux**

![](media/image18.png){width="6.299212598425197in"
height="3.096049868766404in"}

Depuis le client, on arrive sur l\'écran de session de Kratos. Un
message prévient qu\'un autre utilisateur est déjà connecté et qu\'il
sera déconnecté si on continue.

**Partie 4 : Activation du RDP sous VirtualBox**

![](media/image19.png){width="6.3in" height="3.4243055555555557in"}

Dans les paramètres de la VM VirtualBox, onglet Affichage puis Bureau à
distance, on coche « Activer le serveur ». Le port est 3390 avec la
sécurité TLS.

![](media/image20.png){width="6.299212598425197in"
height="4.637704505686789in"}

On se connecte avec le client RDP à 192.168.1.5:3390. La console de la
VM Ubuntu s\'affiche et on s\'y connecte avec l\'utilisateur dieynaba.

![](media/image21.png){width="6.299212598425197in"
height="2.37784886264217in"}

La commande ip a sur la VM donne ses adresses IP : 192.168.50.254 et
192.168.1.23. On s\'en sert pour savoir à quelle adresse se connecter.

**TP 3 - Serveur VNC avec TigerVNC**

**Partie 1 : Installation et configuration du serveur VNC**

On met à jour la machine puis on installe TigerVNC :

sudo apt update && sudo apt upgrade -y

sudo apt install tigervnc-standalone-server -y

**Initialisation du serveur.**

![](media/image22.png){width="6.299212598425197in"
height="1.9997495625546806in"}

On lance vncserver :1 pour la première fois. Le système demande un mot
de passe, puis un mot de passe en lecture seule, et crée le serveur sur
le port 5901.

**Arrêt du serveur pour la configuration avancée.**

![](media/image23.png){width="4.935416666666667in"
height="0.5390627734033245in"}

On arrête la session avec vncserver -kill :1 pour pouvoir modifier la
configuration. Le message « success! » confirme l\'arrêt.

**Personnalisation du fichier de configuration. Le fichier xstartup
lance le bureau XFCE.**

![](media/image24.png){width="2.8337292213473315in"
height="0.8647036307961505in"}

Voici le fichier xstartup ouvert avec nano. Il charge .Xresources puis
lance startxfce4, ce qui démarre le bureau XFCE dans la session VNC.

![](media/image25.png){width="4.52812445319335in"
height="0.2994794400699913in"}

On rend le fichier xstartup exécutable avec chmod +x. Sans cette étape,
le bureau ne se lancerait pas.

![](media/image26.png){width="6.299212598425197in"
height="0.4532283464566929in"}

On relance le serveur avec vncserver :1 en tant que root. Il démarre sur
le port 5901 avec la nouvelle configuration.

**Partie 2 : Connexion depuis une machine cliente**

Dans le fichier /root/.vnc/config , on met localhost=no pour accepter
les connexions venant du réseau.

![](media/image27.png){width="6.3in" height="4.330555555555556in"}

On se connecte avec RealVNC Viewer à 192.168.1.14:5901. Le bureau XFCE
de la machine distante s\'affiche et on peut l\'utiliser comme si on
était devant.

**Partie 3 : Sécurisation par tunnel SSH**

Le trafic VNC n\'étant pas chiffré, on le fait passer par un tunnel SSH.
Le vncserver :1 doit tourner en même temps que le tunnel.

![](media/image28.png){width="6.299212598425197in"
height="4.135196850393701in"}

Depuis PowerShell, on crée un tunnel avec ssh -L 5901:127.0.0.1:5901. Le
port VNC local est ainsi relié au port VNC du serveur à travers SSH.

![](media/image29.png){width="6.3in" height="4.105555555555555in"}

RealVNC Viewer se connecte maintenant à 127.0.0.1:5901, c\'est-à-dire au
tunnel. Le bureau s\'affiche comme avant, mais le trafic est chiffré par
SSH.

**TP 4 - Accès noVNC via un navigateur web**

**Étape 1 : Installation du serveur VNC et de noVNC**

sudo apt install tigervnc-standalone-server -y . Puis récupération de
noVNC depuis GitHub (l\'installation de Websockify est également faite).

![](media/image30.png){width="6.299212598425197in"
height="2.3876826334208223in"}

On clone le dépôt noVNC avec git. La première tentative échoue à cause
d\'une erreur de commande, puis la seconde fonctionne et télécharge tous
les fichiers.

![](media/image31.png){width="6.299212598425197in"
height="0.9232436570428696in"}

Dans /opt/noVNC, la commande ls montre les fichiers du projet. Le
téléchargement est donc bien terminé.

**Étape 2 : Configuration du serveur VNC**

![](media/image32.png){width="6.299212598425197in"
height="0.4948643919510061in"}

En lançant vncserver :1, on voit qu\'un serveur tourne déjà sur
l\'affichage :1. Il faudra donc l\'arrêter pour le relancer proprement.

![](media/image33.png){width="5.306770559930008in"
height="0.25156277340332456in"}

On rend le fichier xstartup exécutable avec chmod +x. C\'est la même
étape que dans le TP VNC.

![](media/image34.png){width="6.299212598425197in"
height="0.9815715223097112in"}

On arrête la session avec vncserver -kill :1, puis on la relance avec
vncserver :1. Le serveur redémarre sur le port 5901.

**Étape 3 : Lancement de noVNC**

![](media/image35.png){width="6.299212598425197in"
height="3.155220909886264in"}

On lance novnc_proxy, qui utilise Websockify. Il écoute sur le port 6080
et transmet les connexions vers le serveur VNC sur localhost:5901.

![](media/image36.png){width="6.3in" height="2.921527777777778in"}

On ouvre l\'adresse du serveur sur le port 6080 dans le navigateur. La
page noVNC s\'affiche avec le bouton Connecter, et un avertissement
signale que la connexion n\'est pas en HTTPS.

![](media/image37.png){width="6.3in" height="3.0708333333333333in"}

Après un clic sur Connecter, le bureau Linux s\'affiche directement dans
le navigateur, sans logiciel installé sur le client.

**Étape 5 : Sécurisation par tunnel SSH**

![](media/image38.png){width="6.299212598425197in"
height="3.261172353455818in"}

On crée un tunnel SSH avec ssh -L 6080:127.0.0.1:6080. Cela permet
d\'accéder à noVNC de manière chiffrée, via localhost.

![](media/image39.png){width="6.3in" height="3.129166666666667in"}

On ouvre localhost:6080/vnc.html et le bureau s\'affiche à travers le
tunnel. Le navigateur demande juste l\'autorisation d\'accéder au
presse-papiers.

**Étape 6 : Tests et vérification**

![](media/image40.png){width="6.3in" height="3.1798611111111112in"}

Pour tester, on ouvre un terminal dans le bureau noVNC et on lance ls
dans /opt/noVNC. Les commandes passent bien, donc l\'accès fonctionne.

**Questions de réflexion**

**1. Quelle est l\'utilité de Websockify dans l\'architecture de noVNC
?**

Un navigateur web ne sait pas communiquer avec un serveur VNC, car il ne
gère que les protocoles HTTP et WebSocket, alors que le serveur VNC
utilise le protocole RFB sur une connexion TCP classique. Websockify
joue le rôle de passerelle entre les deux. Il reçoit les connexions
WebSocket envoyées par le navigateur (port 6080) et les convertit en
connexions TCP vers le serveur VNC (port 5901), puis fait la même chose
dans l\'autre sens pour les réponses. Sans Websockify, noVNC ne pourrait
pas fonctionner.

**2. Quelles sont les différences entre noVNC et les autres clients VNC
standards ?**

Un client VNC standard, comme RealVNC Viewer ou TigerVNC Viewer, est une
application native qu\'il faut télécharger et installer. Elle se
connecte directement au serveur en TCP, sur le port 5900 plus le numéro
d\'écran. noVNC, lui, est un client écrit en HTML5 et JavaScript qui
s\'exécute dans le navigateur, sans aucune installation. Il passe par
Websockify et le port web 6080. Il est donc utilisable sur n\'importe
quel appareil disposant d\'un navigateur moderne, alors qu\'un client
natif dépend du système d\'exploitation.

**3. Quels sont les avantages et inconvénients de noVNC par rapport à
une application VNC native ?**

Le principal avantage de noVNC est sa simplicité : aucun logiciel à
installer côté client, accès depuis un ordinateur, une tablette ou un
téléphone, et mise en place rapide pour l\'administration à distance ou
l\'enseignement. Il traverse aussi plus facilement les pare-feu,
puisqu\'il utilise un port web.

Ses inconvénients sont des performances généralement inférieures à
celles d\'un client natif (latence, fluidité de l\'affichage), un
composant supplémentaire à maintenir (Websockify), et des
fonctionnalités plus limitées (transfert de fichiers, presse-papiers,
qualité d\'image). Côté sécurité, sans HTTPS ou tunnel SSH, les échanges
ne sont pas chiffrés, donc la configuration doit être soignée.

**TP 5 - Serveur DHCP avec Kea et MariaDB**

Ce TP consiste à installer le serveur DHCP Kea sur une machine Ubuntu, à
le configurer pour distribuer des adresses sur le réseau 192.168.10.0/24
et à préparer une base MariaDB pour Kea. On vérifie ensuite que des
clients Linux et Windows reçoivent bien une adresse automatiquement.

**1. Installation et préparation du serveur**

![](media/image41.png){width="6.299212598425197in"
height="0.4430643044619423in"}

On installe en une seule commande le serveur DHCP Kea
(kea-dhcp4-server), le serveur de base de données MariaDB et l\'outil
kea-admin. Ces paquets fournissent tout ce qu\'il faut pour le reste du
TP.

![](media/image42.png){width="6.299212598425197in"
height="0.7567957130358706in"}

Les commandes ip -br a et ip route affichent les adresses et les routes
du serveur. L\'interface enp0s3 possède l\'adresse 192.168.50.254/24 et
la passerelle par défaut est 192.168.1.1.

![](media/image43.png){width="6.299212598425197in"
height="2.5325076552930885in"}

La commande systemctl status montre que le service kea-dhcp4-server est
« active (running) » et « enabled ». Le serveur DHCP fonctionne donc
déjà avec sa configuration par défaut.

![](media/image44.png){width="6.299212598425197in"
height="1.1514687226596676in"}

On passe en root, on entre dans le dossier /etc/kea et on liste son
contenu. On fait ensuite une copie de sauvegarde du fichier
kea-dhcp4.conf avant de le modifier.

**2. Configuration du serveur DHCP**

![](media/image45.png){width="6.299212598425197in"
height="4.64115157480315in"}

Le fichier kea-dhcp4.conf est ouvert avec nano : le serveur écoute sur
enp0s3 et distribue les adresses 192.168.10.100 à 192.168.10.200 du
réseau 192.168.10.0/24. Il donne aussi la passerelle 192.168.10.1 et les
serveurs DNS 1.1.1.1 et 8.8.8.8, avec une durée de bail de 3600
secondes.

![](media/image46.png){width="6.299212598425197in"
height="1.9457786526684164in"}

On redémarre le service pour prendre en compte la nouvelle
configuration, puis on vérifie son état. Il est bien « active (running)
» et les journaux indiquent que Kea DHCPv4 a démarré.

**3. Création de la base de données MariaDB**

![](media/image47.png){width="3.318228346456693in"
height="0.2994794400699913in"}

On ouvre la console MariaDB avec la commande mariadb. C\'est depuis
cette console que l\'on va préparer la base utilisée par Kea.

![](media/image48.png){width="4.2286450131233595in"
height="0.31145778652668415in"}

La commande create database kea crée une base nommée kea. Elle servira à
stocker les informations du serveur DHCP.

![](media/image49.png){width="6.299212598425197in"
height="0.19304024496937883in"}

On crée un utilisateur kea qui se connecte depuis localhost avec un mot
de passe. C\'est ce compte que Kea utilisera pour accéder à la base.

![](media/image50.png){width="6.299212598425197in"
height="0.3903127734033246in"}

On donne à l\'utilisateur kea tous les droits sur la base kea. Il peut
ainsi créer, lire et modifier les tables.

![](media/image51.png){width="4.156770559930009in"
height="0.4671861329833771in"}

La commande flush privileges recharge les droits pour qu\'ils soient
appliqués tout de suite. MariaDB répond « Query OK », donc la commande a
réussi.

![](media/image52.png){width="2.8630205599300087in"
height="0.34739610673665794in"}

On quitte la console MariaDB avec exit. La base et l\'utilisateur sont
maintenant prêts.

**4. Vérification de la base de données**

![](media/image53.png){width="6.299212598425197in"
height="1.4685279965004374in"}

On se reconnecte à MariaDB avec l\'utilisateur kea grâce à mariadb -u
kea -p. La connexion réussit, ce qui confirme que le compte et son mot
de passe fonctionnent.

![](media/image54.png){width="3.1984372265966754in"
height="1.5932294400699913in"}

La commande show databases affiche les bases accessibles à cet
utilisateur. On y retrouve bien la base kea.

![](media/image55.png){width="6.299212598425197in"
height="0.8773895450568678in"}

La commande use kea sélectionne la base kea. Le message « Database
changed » confirme qu\'on travaille maintenant dedans.

![](media/image56.png){width="3.2223950131233594in"
height="7.906246719160105in"}

La liste des tables de la base kea compte 58 tables, comme lease4, hosts
ou dhcp4_subnet. Le schéma de Kea a donc bien été créé dans la base.

![](media/image57.png){width="6.299212598425197in"
height="3.341409667541557in"}

La commande desc lease4 affiche la structure de la table des baux IPv4.
On y voit notamment les champs address, hwaddr, valid_lifetime, expire
et hostname.

**5. Tests au niveau de la machine Linux 2 cliente**

![](media/image58.png){width="6.299212598425197in"
height="4.930494313210849in"}

Sur le client, on libère l\'ancienne adresse avec dhclient -r puis on en
redemande une avec dhclient -v : l\'échange DHCPDISCOVER, DHCPOFFER,
DHCPREQUEST et DHCPACK attribue l\'adresse 192.168.10.100. Le ping vers
la passerelle 192.168.10.1 réussit sans perte et le fichier resolv.conf
contient bien le domaine glsi.local et les DNS 1.1.1.1 et 8.8.8.8.

**6. Tests au niveau de Windows**

![](media/image59.png){width="6.299212598425197in"
height="3.045773184601925in"}

La fenêtre Connexions réseau de Windows affiche les cartes de la
machine, dont les cartes VirtualBox Host-Only. On choisit la carte
Ethernet 4, reliée au même réseau que le serveur DHCP.

![](media/image60.png){width="5.4265616797900265in"
height="5.989582239720035in"}

On ouvre les propriétés de la carte Ethernet 4, qui utilise
l\'adaptateur VirtualBox Host-Only Ethernet Adapter #2. On sélectionne
ensuite le protocole Internet version 4 (TCP/IPv4) pour le configurer.

![](media/image61.png){width="4.719791119860018in"
height="5.450520559930009in"}

Dans les propriétés IPv4, on coche « Obtenir une adresse IP
automatiquement » et « Obtenir les adresses des serveurs DNS
automatiquement ». La carte demandera donc sa configuration au serveur
DHCP.

![](media/image62.png){width="5.270832239720035in"
height="0.5031244531933509in"}

La commande ipconfig /release libère l\'adresse IP actuelle de la carte.
Cela oblige Windows à refaire une demande au serveur DHCP.

![](media/image63.png){width="4.264583333333333in" height="0.2875in"}

La commande ipconfig /renew envoie une nouvelle demande d\'adresse au
serveur DHCP. Windows reçoit alors une nouvelle configuration réseau.

![](media/image64.png){width="6.299212598425197in"
height="1.3097375328083989in"}

La carte Ethernet 4 a reçu l\'adresse 192.168.10.102 avec le masque
255.255.255.0 et la passerelle 192.168.10.1. Le suffixe DNS glsi.local
montre que la configuration vient bien du serveur Kea.

**Conclusion**

Ces TP ont permis de mettre en place quatre solutions d\'accès à
distance : SSH pour l\'administration sécurisée en ligne de commande et
les tunnels, RDP pour le bureau Windows et les machines VirtualBox, VNC
pour le bureau graphique Linux, et noVNC pour y accéder depuis un simple
navigateur. On retient surtout que VNC et noVNC ne chiffrent pas les
échanges par défaut : il est préférable de les faire passer dans un
tunnel SSH. Le TP DHCP a montré comment le serveur Kea attribue
automatiquement les adresses, la passerelle et les DNS aux clients Linux
et Windows, avec une base MariaDB prête pour stocker ses données.
