**ÉCOLE SUPÉRIEURE POLYTECHNIQUE**

Dakar - Sénégal

**RAPPORT DE TRAVAUX PRATIQUES**

Administration à distance : SSH, RDP, VNC et noVNC

Serveur DHCP avec Kea et MariaDB

**Réalisé par : Diewo Ndiaye et Bineta Bassoum**

**Enseignant : Dr Keba Gueye**

Année universitaire 2026 - 2027

**Introduction**

Ce rapport regroupe cinq travaux pratiques. Les quatre premiers portent
sur la prise en main à distance de machines : SSH (accès sécurisé en
ligne de commande), RDP (Bureau à distance de Windows et accès à une
machine VirtualBox), VNC (bureau graphique Linux avec TigerVNC) et noVNC
(accès au bureau depuis un navigateur web). Le cinquième porte sur la
mise en place d'un serveur DHCP avec Kea et une base de données MariaDB.
Chaque étape est illustrée par des captures d'écran accompagnées d'une
courte explication.

**TP 1 - Installation et configuration de SSH**

**1. Installation du service SSH**

On met d'abord à jour les paquets, puis on installe, active et démarre
le serveur OpenSSH.

<img src="media/media/image1.png"
style="width:6.29921in;height:2.03293in" />

On commence par mettre à jour la liste des paquets avec sudo apt update.
Les dépôts Debian sont bien contactés et la liste est à jour.

<img src="media/media/image2.png"
style="width:6.29921in;height:1.75097in" />

On installe le serveur avec sudo apt install openssh-server. Le terminal
indique qu'il est déjà à la dernière version, donc rien de nouveau n'a
été installé.

<img src="media/media/image3.png"
style="width:6.29921in;height:0.50129in" />

La commande sudo systemctl enable ssh active le service au démarrage de
la machine. Il se lancera donc tout seul à chaque redémarrage.

<img src="media/media/image4.png"
style="width:4.58802in;height:0.21562in" />

On démarre ensuite le service tout de suite avec sudo systemctl start
ssh. Aucune erreur n'est affichée, ce qui signifie que le démarrage
s'est bien passé.

<img src="media/media/image5.png"
style="width:6.29921in;height:2.20232in" />

Le statut du service montre « active (running) » et « enabled ». Le
serveur SSH fonctionne donc et le processus sshd est bien en écoute.

**Vérification que le port 22 est ouvert**

<img src="media/media/image6.png"
style="width:6.29921in;height:0.78978in" />

La commande netstat filtrée sur le port 22 montre qu'il est en état
LISTEN, en IPv4 et en IPv6. Le serveur est prêt à recevoir des
connexions SSH.

**2. Connexion SSH depuis le client**

Depuis une autre machine, on se connecte avec la commande ssh
utilisateur@adresse_ip_du_serveur .

<img src="media/media/image7.png"
style="width:6.29921in;height:1.8074in" />

On relève l'adresse IP du serveur avec ip a : ici 192.168.1.130 sur
l'interface enp0s3. C'est cette adresse que le client utilisera pour se
connecter.

<img src="media/media/image8.png"
style="width:6.29921in;height:1.81169in" />

Depuis PowerShell sur une autre machine, on se connecte avec ssh
diewondiaye@192.168.1.130. Après le mot de passe, on obtient le shell
Debian du serveur : la connexion fonctionne.

**3. Configuration des clés SSH**

<img src="media/media/image9.png"
style="width:6.29921in;height:4.10624in" />

On génère une paire de clés RSA avec ssh-keygen -t rsa, sans passphrase.
La clé privée id_rsa et la clé publique id_rsa.pub sont enregistrées
dans le dossier .ssh.

<img src="media/media/image10.png"
style="width:6.29921in;height:0.44424in" />

Avec ls -a, on affiche aussi les fichiers cachés du dossier personnel.
On y voit le dossier .ssh qui contient les clés.

<img src="media/media/image11.png"
style="width:6.29921in;height:1.7862in" />

On entre dans le dossier .ssh pour voir son contenu. On y trouve id_rsa,
id_rsa.pub et known_hosts, ce qui confirme que les clés ont bien été
créées.

<img src="media/media/image12.png"
style="width:6.29921in;height:5.89128in" />

Connexion réussie à la machine Ubuntu distante (prompt
dieynaba@dieynaba). Cela montre que l'accès SSH fonctionne aussi vers
cette deuxième machine.

<img src="media/media/image13.png"
style="width:6.29921in;height:4.5991in" />

On crée un tunnel SSH avec l'option -L, qui redirige un port local vers
le port 80 du serveur distant. Le trafic passe alors à l'intérieur de la
connexion SSH chiffrée.

<img src="media/media/image14.png"
style="width:6.29921in;height:2.35852in" />

En ouvrant l'adresse locale du tunnel dans le navigateur, on voit la
page « Welcome to nginx! ». Le serveur web distant est donc joignable de
façon sécurisée grâce au tunnel.

**TP 2 - Accès Bureau à distance (RDP)**

**Partie 1 : Activer le Bureau à distance sur le serveur Windows**

**Vérification de la version de Windows. Le Bureau à distance exige une
édition Professionnelle ou supérieure.**

<img src="media/media/image15.png"
style="width:6.3in;height:2.13681in" />

Dans « Informations sur Windows », on voit que l'édition est Windows 11
Professionnel Éducation. Cette édition permet d'activer le serveur
Bureau à distance.

**Activation et choix des utilisateurs autorisés.**

<img src="media/media/image16.png"
style="width:6.29921in;height:3.83617in" />

On active le Bureau à distance dans les paramètres, puis on ouvre la
liste des utilisateurs autorisés. L'utilisateur Kratos y est ajouté pour
pouvoir se connecter à distance.

**Vérification du pare-feu.**

<img src="media/media/image17.png"
style="width:6.29921in;height:4.37365in" />

Dans le pare-feu Windows Defender, la ligne « Bureau à distance » est
cochée pour les réseaux privé et public. Les connexions RDP ne sont donc
pas bloquées.

**Partie 2 et 3 : Connexion depuis un client Windows et un client
Linux**

<img src="media/media/image18.png"
style="width:6.29921in;height:3.09605in" />

Depuis le client, on arrive sur l'écran de session de Kratos. Un message
prévient qu'un autre utilisateur est déjà connecté et qu'il sera
déconnecté si on continue.

**Partie 4 : Activation du RDP sous VirtualBox**

<img src="media/media/image19.png"
style="width:6.3in;height:3.42431in" />

Dans les paramètres de la VM VirtualBox, onglet Affichage puis Bureau à
distance, on coche « Activer le serveur ». Le port est 3390 avec la
sécurité TLS.

<img src="media/media/image20.png"
style="width:6.29921in;height:4.6377in" />

On se connecte avec le client RDP à 192.168.1.5:3390. La console de la
VM Ubuntu s'affiche et on s'y connecte avec l'utilisateur dieynaba.

<img src="media/media/image21.png"
style="width:6.29921in;height:2.37785in" />

La commande ip a sur la VM donne ses adresses IP : 192.168.50.254 et
192.168.1.23. On s'en sert pour savoir à quelle adresse se connecter.

**TP 3 - Serveur VNC avec TigerVNC**

**Partie 1 : Installation et configuration du serveur VNC**

On met à jour la machine puis on installe TigerVNC :

sudo apt update && sudo apt upgrade -y

sudo apt install tigervnc-standalone-server -y

**Initialisation du serveur.**

<img src="media/media/image22.png"
style="width:6.29921in;height:1.99975in" />

On lance vncserver :1 pour la première fois. Le système demande un mot
de passe, puis un mot de passe en lecture seule, et crée le serveur sur
le port 5901.

**Arrêt du serveur pour la configuration avancée.**

<img src="media/media/image23.png"
style="width:4.93542in;height:0.53906in" />

On arrête la session avec vncserver -kill :1 pour pouvoir modifier la
configuration. Le message « success! » confirme l'arrêt.

**Personnalisation du fichier de configuration. Le fichier xstartup
lance le bureau XFCE.**

<img src="media/media/image24.png"
style="width:2.83373in;height:0.8647in" />

Voici le fichier xstartup ouvert avec nano. Il charge .Xresources puis
lance startxfce4, ce qui démarre le bureau XFCE dans la session VNC.

<img src="media/media/image25.png"
style="width:4.52812in;height:0.29948in" />

On rend le fichier xstartup exécutable avec chmod +x. Sans cette étape,
le bureau ne se lancerait pas.

<img src="media/media/image26.png"
style="width:6.29921in;height:0.45323in" />

On relance le serveur avec vncserver :1 en tant que root. Il démarre sur
le port 5901 avec la nouvelle configuration.

**Partie 2 : Connexion depuis une machine cliente**

Dans le fichier /root/.vnc/config , on met localhost=no pour accepter
les connexions venant du réseau.

<img src="media/media/image27.png"
style="width:6.3in;height:4.33056in" />

On se connecte avec RealVNC Viewer à 192.168.1.14:5901. Le bureau XFCE
de la machine distante s'affiche et on peut l'utiliser comme si on était
devant.

**Partie 3 : Sécurisation par tunnel SSH**

Le trafic VNC n'étant pas chiffré, on le fait passer par un tunnel SSH.
Le vncserver :1 doit tourner en même temps que le tunnel.

<img src="media/media/image28.png"
style="width:6.29921in;height:4.1352in" />

Depuis PowerShell, on crée un tunnel avec ssh -L 5901:127.0.0.1:5901. Le
port VNC local est ainsi relié au port VNC du serveur à travers SSH.

<img src="media/media/image29.png"
style="width:6.3in;height:4.10556in" />

RealVNC Viewer se connecte maintenant à 127.0.0.1:5901, c'est-à-dire au
tunnel. Le bureau s'affiche comme avant, mais le trafic est chiffré par
SSH.

**TP 4 - Accès noVNC via un navigateur web**

**Étape 1 : Installation du serveur VNC et de noVNC**

sudo apt install tigervnc-standalone-server -y . Puis récupération de
noVNC depuis GitHub (l'installation de Websockify est également faite).

<img src="media/media/image30.png"
style="width:6.29921in;height:2.38768in" />

On clone le dépôt noVNC avec git. La première tentative échoue à cause
d'une erreur de commande, puis la seconde fonctionne et télécharge tous
les fichiers.

<img src="media/media/image31.png"
style="width:6.29921in;height:0.92324in" />

Dans /opt/noVNC, la commande ls montre les fichiers du projet. Le
téléchargement est donc bien terminé.

**Étape 2 : Configuration du serveur VNC**

<img src="media/media/image32.png"
style="width:6.29921in;height:0.49486in" />

En lançant vncserver :1, on voit qu'un serveur tourne déjà sur
l'affichage :1. Il faudra donc l'arrêter pour le relancer proprement.

<img src="media/media/image33.png"
style="width:5.30677in;height:0.25156in" />

On rend le fichier xstartup exécutable avec chmod +x. C'est la même
étape que dans le TP VNC.

<img src="media/media/image34.png"
style="width:6.29921in;height:0.98157in" />

On arrête la session avec vncserver -kill :1, puis on la relance avec
vncserver :1. Le serveur redémarre sur le port 5901.

**Étape 3 : Lancement de noVNC**

<img src="media/media/image35.png"
style="width:6.29921in;height:3.15522in" />

On lance novnc_proxy, qui utilise Websockify. Il écoute sur le port 6080
et transmet les connexions vers le serveur VNC sur localhost:5901.

<img src="media/media/image36.png"
style="width:6.3in;height:2.92153in" />

On ouvre l'adresse du serveur sur le port 6080 dans le navigateur. La
page noVNC s'affiche avec le bouton Connecter, et un avertissement
signale que la connexion n'est pas en HTTPS.

<img src="media/media/image37.png"
style="width:6.3in;height:3.07083in" />

Après un clic sur Connecter, le bureau Linux s'affiche directement dans
le navigateur, sans logiciel installé sur le client.

**Étape 5 : Sécurisation par tunnel SSH**

<img src="media/media/image38.png"
style="width:6.29921in;height:3.26117in" />

On crée un tunnel SSH avec ssh -L 6080:127.0.0.1:6080. Cela permet
d'accéder à noVNC de manière chiffrée, via localhost.

<img src="media/media/image39.png"
style="width:6.3in;height:3.12917in" />

On ouvre localhost:6080/vnc.html et le bureau s'affiche à travers le
tunnel. Le navigateur demande juste l'autorisation d'accéder au
presse-papiers.

**Étape 6 : Tests et vérification**

<img src="media/media/image40.png"
style="width:6.3in;height:3.17986in" />

Pour tester, on ouvre un terminal dans le bureau noVNC et on lance ls
dans /opt/noVNC. Les commandes passent bien, donc l'accès fonctionne.

**Questions de réflexion**

**1. Quelle est l'utilité de Websockify dans l'architecture de noVNC ?**

Un navigateur web ne sait pas communiquer avec un serveur VNC, car il ne
gère que les protocoles HTTP et WebSocket, alors que le serveur VNC
utilise le protocole RFB sur une connexion TCP classique. Websockify
joue le rôle de passerelle entre les deux. Il reçoit les connexions
WebSocket envoyées par le navigateur (port 6080) et les convertit en
connexions TCP vers le serveur VNC (port 5901), puis fait la même chose
dans l'autre sens pour les réponses. Sans Websockify, noVNC ne pourrait
pas fonctionner.

**2. Quelles sont les différences entre noVNC et les autres clients VNC
standards ?**

Un client VNC standard, comme RealVNC Viewer ou TigerVNC Viewer, est une
application native qu'il faut télécharger et installer. Elle se connecte
directement au serveur en TCP, sur le port 5900 plus le numéro d'écran.
noVNC, lui, est un client écrit en HTML5 et JavaScript qui s'exécute
dans le navigateur, sans aucune installation. Il passe par Websockify et
le port web 6080. Il est donc utilisable sur n'importe quel appareil
disposant d'un navigateur moderne, alors qu'un client natif dépend du
système d'exploitation.

**3. Quels sont les avantages et inconvénients de noVNC par rapport à
une application VNC native ?**

Le principal avantage de noVNC est sa simplicité : aucun logiciel à
installer côté client, accès depuis un ordinateur, une tablette ou un
téléphone, et mise en place rapide pour l'administration à distance ou
l'enseignement. Il traverse aussi plus facilement les pare-feu,
puisqu'il utilise un port web.

Ses inconvénients sont des performances généralement inférieures à
celles d'un client natif (latence, fluidité de l'affichage), un
composant supplémentaire à maintenir (Websockify), et des
fonctionnalités plus limitées (transfert de fichiers, presse-papiers,
qualité d'image). Côté sécurité, sans HTTPS ou tunnel SSH, les échanges
ne sont pas chiffrés, donc la configuration doit être soignée.

**TP 5 - Serveur DHCP avec Kea et MariaDB**

Ce TP consiste à installer le serveur DHCP Kea sur une machine Ubuntu, à
le configurer pour distribuer des adresses sur le réseau 192.168.10.0/24
et à préparer une base MariaDB pour Kea. On vérifie ensuite que des
clients Linux et Windows reçoivent bien une adresse automatiquement.

**1. Installation et préparation du serveur**

<img src="media/media/image41.png"
style="width:6.29921in;height:0.44306in" />

On installe en une seule commande le serveur DHCP Kea
(kea-dhcp4-server), le serveur de base de données MariaDB et l'outil
kea-admin. Ces paquets fournissent tout ce qu'il faut pour le reste du
TP.

<img src="media/media/image42.png"
style="width:6.29921in;height:0.7568in" />

Les commandes ip -br a et ip route affichent les adresses et les routes
du serveur. L'interface enp0s3 possède l'adresse 192.168.50.254/24 et la
passerelle par défaut est 192.168.1.1.

<img src="media/media/image43.png"
style="width:6.29921in;height:2.53251in" />

La commande systemctl status montre que le service kea-dhcp4-server est
« active (running) » et « enabled ». Le serveur DHCP fonctionne donc
déjà avec sa configuration par défaut.

<img src="media/media/image44.png"
style="width:6.29921in;height:1.15147in" />

On passe en root, on entre dans le dossier /etc/kea et on liste son
contenu. On fait ensuite une copie de sauvegarde du fichier
kea-dhcp4.conf avant de le modifier.

**2. Configuration du serveur DHCP**

<img src="media/media/image45.png"
style="width:6.29921in;height:4.64115in" />

Le fichier kea-dhcp4.conf est ouvert avec nano : le serveur écoute sur
enp0s3 et distribue les adresses 192.168.10.100 à 192.168.10.200 du
réseau 192.168.10.0/24. Il donne aussi la passerelle 192.168.10.1 et les
serveurs DNS 1.1.1.1 et 8.8.8.8, avec une durée de bail de 3600
secondes.

<img src="media/media/image46.png"
style="width:6.29921in;height:1.94578in" />

On redémarre le service pour prendre en compte la nouvelle
configuration, puis on vérifie son état. Il est bien « active (running)
» et les journaux indiquent que Kea DHCPv4 a démarré.

**3. Création de la base de données MariaDB**

<img src="media/media/image47.png"
style="width:3.31823in;height:0.29948in" />

On ouvre la console MariaDB avec la commande mariadb. C'est depuis cette
console que l'on va préparer la base utilisée par Kea.

<img src="media/media/image48.png"
style="width:4.22865in;height:0.31146in" />

La commande create database kea crée une base nommée kea. Elle servira à
stocker les informations du serveur DHCP.

<img src="media/media/image49.png"
style="width:6.29921in;height:0.19304in" />

On crée un utilisateur kea qui se connecte depuis localhost avec un mot
de passe. C'est ce compte que Kea utilisera pour accéder à la base.

<img src="media/media/image50.png"
style="width:6.29921in;height:0.39031in" />

On donne à l'utilisateur kea tous les droits sur la base kea. Il peut
ainsi créer, lire et modifier les tables.

<img src="media/media/image51.png"
style="width:4.15677in;height:0.46719in" />

La commande flush privileges recharge les droits pour qu'ils soient
appliqués tout de suite. MariaDB répond « Query OK », donc la commande a
réussi.

<img src="media/media/image52.png"
style="width:2.86302in;height:0.3474in" />

On quitte la console MariaDB avec exit. La base et l'utilisateur sont
maintenant prêts.

**4. Vérification de la base de données**

<img src="media/media/image53.png"
style="width:6.29921in;height:1.46853in" />

On se reconnecte à MariaDB avec l'utilisateur kea grâce à mariadb -u kea
-p. La connexion réussit, ce qui confirme que le compte et son mot de
passe fonctionnent.

<img src="media/media/image54.png"
style="width:3.19844in;height:1.59323in" />

La commande show databases affiche les bases accessibles à cet
utilisateur. On y retrouve bien la base kea.

<img src="media/media/image55.png"
style="width:6.29921in;height:0.87739in" />

La commande use kea sélectionne la base kea. Le message « Database
changed » confirme qu'on travaille maintenant dedans.

<img src="media/media/image56.png"
style="width:3.2224in;height:7.90625in" />

La liste des tables de la base kea compte 58 tables, comme lease4, hosts
ou dhcp4_subnet. Le schéma de Kea a donc bien été créé dans la base.

<img src="media/media/image57.png"
style="width:6.29921in;height:3.34141in" />

La commande desc lease4 affiche la structure de la table des baux IPv4.
On y voit notamment les champs address, hwaddr, valid_lifetime, expire
et hostname.

**5. Tests au niveau de la machine Linux 2 cliente**

<img src="media/media/image58.png"
style="width:6.29921in;height:4.93049in" />

Sur le client, on libère l'ancienne adresse avec dhclient -r puis on en
redemande une avec dhclient -v : l'échange DHCPDISCOVER, DHCPOFFER,
DHCPREQUEST et DHCPACK attribue l'adresse 192.168.10.100. Le ping vers
la passerelle 192.168.10.1 réussit sans perte et le fichier resolv.conf
contient bien le domaine glsi.local et les DNS 1.1.1.1 et 8.8.8.8.

**6. Tests au niveau de Windows**

<img src="media/media/image59.png"
style="width:6.29921in;height:3.04577in" />

La fenêtre Connexions réseau de Windows affiche les cartes de la
machine, dont les cartes VirtualBox Host-Only. On choisit la carte
Ethernet 4, reliée au même réseau que le serveur DHCP.

<img src="media/media/image60.png"
style="width:5.42656in;height:5.98958in" />

On ouvre les propriétés de la carte Ethernet 4, qui utilise l'adaptateur
VirtualBox Host-Only Ethernet Adapter \#2. On sélectionne ensuite le
protocole Internet version 4 (TCP/IPv4) pour le configurer.

<img src="media/media/image61.png"
style="width:4.71979in;height:5.45052in" />

Dans les propriétés IPv4, on coche « Obtenir une adresse IP
automatiquement » et « Obtenir les adresses des serveurs DNS
automatiquement ». La carte demandera donc sa configuration au serveur
DHCP.

<img src="media/media/image62.png"
style="width:5.27083in;height:0.50312in" />

La commande ipconfig /release libère l'adresse IP actuelle de la carte.
Cela oblige Windows à refaire une demande au serveur DHCP.

<img src="media/media/image63.png"
style="width:4.26458in;height:0.2875in" />

La commande ipconfig /renew envoie une nouvelle demande d'adresse au
serveur DHCP. Windows reçoit alors une nouvelle configuration réseau.

<img src="media/media/image64.png"
style="width:6.29921in;height:1.30974in" />

La carte Ethernet 4 a reçu l'adresse 192.168.10.102 avec le masque
255.255.255.0 et la passerelle 192.168.10.1. Le suffixe DNS glsi.local
montre que la configuration vient bien du serveur Kea.

**Conclusion**

Ces TP ont permis de mettre en place quatre solutions d'accès à distance
: SSH pour l'administration sécurisée en ligne de commande et les
tunnels, RDP pour le bureau Windows et les machines VirtualBox, VNC pour
le bureau graphique Linux, et noVNC pour y accéder depuis un simple
navigateur. On retient surtout que VNC et noVNC ne chiffrent pas les
échanges par défaut : il est préférable de les faire passer dans un
tunnel SSH. Le TP DHCP a montré comment le serveur Kea attribue
automatiquement les adresses, la passerelle et les DNS aux clients Linux
et Windows, avec une base MariaDB prête pour stocker ses données.
