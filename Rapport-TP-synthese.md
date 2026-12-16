Intégration des services et partage de fichiers SMB/Samba pour la PME
SMARTTECH (domaine glsi.lan)

Kea, DNS, SSH, RDP, noVNC, Samba

Membres:Diewo Ndiaye et Bineta Bassoum

CLASSE L3GLSIC

École Supérieure Polytechnique (ESP), Dakar

Décembre 2026

# Présentation du TP

Ce rapport montre, capture par capture, comment les services déjà
installés (Kea, DNS, SSH, RDP, noVNC) ont été reliés autour d'un nouveau
service de partage de fichiers SMB/Samba. Chaque capture est suivie
d'une courte explication. Aucun mot de passe n'apparaît dans ce
document.

## Schéma de l'architecture

<figure>
<img src="./media/image1.png"
style="width:6.10236in;height:3.18088in" />
<figcaption><p>Schéma : les trois machines partagent le réseau hôte
uniquement, où Kea est le seul serveur DHCP. La carte en pont de srv ne
sert qu'à l'accès à Internet.</p></figcaption>
</figure>

## Plan d'adressage

| **Machine** | **Carte** | **Adresse** | **Attribution** |
|----|----|----|----|
| PC-WIN | hôte uniquement | 192.168.56.1 | fixe (VirtualBox) |
| srv | enp0s3 hôte uniquement | 192.168.56.10 | fixe (netplan) |
| srv | enp0s8 pont | réseau de la box | DHCP de la box (Kea n'y écoute pas) |
| cli-linux | enp0s3 hôte uniquement | 192.168.56.50 | réservation Kea (MAC 08:00:27:f5:cb:87) |

Noms DNS du domaine glsi.lan : srv, pc-win et cli-linux (enregistrements
directs et inverses), plus les alias fichiers et bureau qui pointent
vers srv.

## Matrice des droits

| **Utilisateur** | **Groupes** | **projets** | **direction** |
|----|----|----|----|
| bouki | glsi | lecture et écriture | refusé |
| toto | glsi | lecture et écriture | refusé |
| dg | glsi, direction | lecture et écriture | lecture et écriture (chiffré) |

# 1. Réseau et machines

<figure>
<img src="./media/image2.png"
style="width:6.29921in;height:3.29959in" />
<figcaption><p>Le gestionnaire de réseau de VirtualBox liste
l'adaptateur hôte uniquement n°2 en 192.168.56.1/24. Son serveur DHCP
apparaît activé sur cette capture. Il doit être désactivé pour que Kea
soit le seul serveur DHCP.</p></figcaption>
</figure>

<figure>
<img src="./media/image3.png"
style="width:6.29921in;height:0.89872in" />
<figcaption><p>Sur srv, la commande ip -br a montre enp0s3 avec
d'anciennes adresses (192.168.50.254 et 192.168.10.1) et enp0s8 sans
adresse IPv4. Le dossier /etc/netplan contient deux fichiers. C'est
l'état de départ avant la reconfiguration.</p></figcaption>
</figure>

<figure>
<img src="./media/image4.png"
style="width:6.29921in;height:0.74366in" />
<figcaption><p>Le fichier netplan fixe enp0s3 en statique sur
192.168.56.10/24, avec dhcp4 désactivé. C'est l'adresse de srv sur le
réseau hôte uniquement.</p></figcaption>
</figure>

<figure>
<img src="./media/image5.png"
style="width:6.29921in;height:0.54663in" />
<figcaption><p>Sur cli-linux, ip link show donne l'adresse MAC de enp0s3
: 08:00:27:f5:cb:87. Elle sert à écrire la réservation dans
Kea.</p></figcaption>
</figure>

# 2. Kea (DHCP)

<figure>
<img src="./media/image6.png"
style="width:6.29921in;height:4.09355in" />
<figcaption><p>Le fichier kea-dhcp4.conf définit la base de baux
(memfile), les durées de bail et le sous-réseau 192.168.56.0/24. Kea est
lié à l'interface enp0s3, la carte hôte uniquement. Il n'écoute donc
jamais sur la carte en pont.</p></figcaption>
</figure>

<figure>
<img src="./media/image7.png"
style="width:3.46875in;height:0.91875in" />
<figcaption><p>La réservation associe la MAC 08:00:27:f5:cb:87 à
l'adresse 192.168.56.50 pour le nom cli-linux. Ainsi cli-linux reçoit
toujours la même adresse.</p></figcaption>
</figure>

<figure>
<img src="./media/image8.png"
style="width:6.29921in;height:1.91331in" />
<figcaption><p>Après redémarrage, le service kea-dhcp4-server est actif
(running) et activé au démarrage. Quelques avertissements de cohérence
sur d'anciens baux apparaissent dans les journaux. Ils ne bloquent pas
le service.</p></figcaption>
</figure>

<figure>
<img src="./media/image9.png" style="width:6.20625in;height:2.55in" />
<figcaption><p>Sur cli-linux, dhclient rejette l'offre de 192.168.56.2
(le DHCP de VirtualBox) grâce à la règle reject. Il accepte l'offre de
192.168.56.50 venant de 192.168.56.10, donc de Kea. La réservation
fonctionne.</p></figcaption>
</figure>

<figure>
<img src="./media/image10.png"
style="width:6.29921in;height:1.37653in" />
<figcaption><p>La commande ipconfig sur Windows montre la carte
VirtualBox avec 192.168.56.1, le masque 255.255.255.0 et aucune
passerelle. C'est l'adresse fixe de PC-WIN sur le réseau hôte
uniquement.</p></figcaption>
</figure>

# 3. DNS (Bind9)

<figure>
<img src="./media/image11.png"
style="width:6.29921in;height:1.36507in" />
<figcaption><p>named.conf.local déclare deux zones : glsi.lan (fichier
db.glsi) et 56.168.192.in-addr.arpa (fichier db.inv). Les deux fichiers
sont dans /etc/bind/zones.</p></figcaption>
</figure>

<figure>
<img src="./media/image12.png"
style="width:6.29921in;height:1.59866in" />
<figcaption><p>named.conf.options fait écouter Bind sur 127.0.0.1 et
192.168.56.10, active la récursion et définit les redirecteurs 8.8.8.8
et 1.1.1.1. Sur cette capture, allow-query et allow-recursion visent
encore 192.168.1.0/24. Ils doivent couvrir 192.168.56.0/24, sinon
Windows reçoit un refus.</p></figcaption>
</figure>

<figure>
<img src="./media/image13.png" style="width:3.34687in;height:0.525in" />
<figcaption><p>Ouverture du fichier de zone directe db.glsi avec nano,
dans /etc/bind/zones.</p></figcaption>
</figure>

<figure>
<img src="./media/image14.png"
style="width:6.29921in;height:2.93727in" />
<figcaption><p>La zone directe contient l'enregistrement SOA, le serveur
de noms srv et les enregistrements A de srv, pc-win et cli-linux. Elle
contient aussi les alias CNAME comme fichiers, qui pointent vers
srv.</p></figcaption>
</figure>

<figure>
<img src="./media/image15.png"
style="width:6.29921in;height:0.68249in" />
<figcaption><p>named-checkconf ne signale aucune erreur. named-checkzone
confirme que la zone glsi.lan est chargée (serial 2) et répond
OK.</p></figcaption>
</figure>

<figure>
<img src="./media/image16.png"
style="width:6.29921in;height:3.43593in" />
<figcaption><p>Contenu du fichier resolv.conf de srv, géré par
systemd-resolved. Il rappelle le résolveur local utilisé par la
machine.</p></figcaption>
</figure>

<figure>
<img src="./media/image17.png"
style="width:6.29921in;height:2.54968in" />
<figcaption><p>Après redémarrage, le service named est actif (running)
et activé au démarrage. Les messages sur ntp.ubuntu.com en IPv6
indiquent seulement que le réseau IPv6 est injoignable.</p></figcaption>
</figure>

<figure>
<img src="./media/image18.png"
style="width:5.48437in;height:3.23437in" />
<figcaption><p>dig pc-win.glsi.lan répond NOERROR avec l'adresse
192.168.56.1. Le drapeau aa indique que le serveur est bien faisant
autorité.</p></figcaption>
</figure>

<figure>
<img src="./media/image19.png" style="width:5.5875in;height:3.225in" />
<figcaption><p>dig srv.glsi.lan répond NOERROR avec l'adresse
192.168.56.10.</p></figcaption>
</figure>

<figure>
<img src="./media/image20.png"
style="width:5.6625in;height:3.23437in" />
<figcaption><p>dig cli-linux.glsi.lan répond NOERROR avec l'adresse
192.168.56.50.</p></figcaption>
</figure>

<figure>
<img src="./media/image21.png"
style="width:6.29921in;height:2.43339in" />
<figcaption><p>La zone inverse db.inv contient les enregistrements PTR
des trois machines vers srv, pc-win et cli-linux. Les derniers chiffres
de l'adresse servent de clé.</p></figcaption>
</figure>

<figure>
<img src="./media/image22.png" style="width:4.8in;height:0.36563in" />
<figcaption><p>Redémarrage de named, puis named-checkconf sans aucun
message d'erreur. La configuration est donc valide.</p></figcaption>
</figure>

<figure>
<img src="./media/image23.png"
style="width:5.5125in;height:3.24375in" />
<figcaption><p>dig -x 192.168.56.10 répond avec le nom srv.glsi.lan.
Cela valide la résolution inverse de srv.</p></figcaption>
</figure>

<figure>
<img src="./media/image24.png"
style="width:5.5125in;height:3.24375in" />
<figcaption><p>dig -x 192.168.56.1 répond avec le nom pc-win.glsi.lan.
Cela valide la résolution inverse de PC-WIN.</p></figcaption>
</figure>

# 4. SSH par clé et règle DNS Windows

<figure>
<img src="./media/image25.png"
style="width:5.42812in;height:3.13125in" />
<figcaption><p>Génération d'une paire de clés ed25519 avec ssh-keygen.
La clé privée reste dans le dossier .ssh et seule la clé publique sera
copiée sur srv.</p></figcaption>
</figure>

<figure>
<img src="./media/image26.png"
style="width:6.29921in;height:1.49157in" />
<figcaption><p>ssh-copy-id installe la clé publique sur
dieynaba@srv.glsi.lan après confirmation de l'empreinte du serveur. Le
mot de passe n'est demandé que cette fois-ci. Le message indique qu'une
clé a été ajoutée.</p></figcaption>
</figure>

<figure>
<img src="./media/image27.png"
style="width:6.29921in;height:3.70434in" />
<figcaption><p><strong>Capture 26 :</strong> La connexion ssh
dieynaba@srv.glsi.lan s'ouvre directement, sans mot de passe, et affiche
la bannière d'Ubuntu 24.04. La clé fonctionne.</p></figcaption>
</figure>

<figure>
<img src="./media/image28.png" style="width:6.29921in;height:3.645in" />
<figcaption><p>Sous Windows, ssh-keygen crée une paire de clés ed25519
dans C:\Users\LENOVO\.ssh. Aucune phrase secrète n'est demandée, afin
que les tests automatiques puissent se connecter.</p></figcaption>
</figure>

<figure>
<img src="./media/image29.png"
style="width:6.29921in;height:1.11741in" />
<figcaption><p>La clé publique de Windows est envoyée dans le fichier
authorized_keys de dieynaba sur 192.168.56.10. Le dossier .ssh et ses
droits sont créés dans la même commande. Le mot de passe n'est demandé
que pour cet envoi.</p></figcaption>
</figure>

<figure>
<img src="./media/image30.png"
style="width:6.29921in;height:3.89023in" />
<figcaption><p>Depuis Windows, ssh dieynaba@192.168.56.10 ouvre la
session sans demander de mot de passe. La connexion par clé fonctionne
depuis Windows.</p></figcaption>
</figure>

<figure>
<img src="./media/image31.png"
style="width:6.29921in;height:0.22632in" />
<figcaption><p>Add-DnsClientNrptRule crée la règle ciblée : les noms en
.glsi.lan sont envoyés au serveur DNS 192.168.56.10. Les autres noms
continuent d'utiliser le DNS habituel.</p></figcaption>
</figure>

<figure>
<img src="./media/image32.png"
style="width:3.60937in;height:0.76875in" />
<figcaption><p>ipconfig /flushdns vide le cache DNS de Windows, pour que
la nouvelle règle soit prise en compte immédiatement.</p></figcaption>
</figure>

<figure>
<img src="./media/image33.png"
style="width:6.29921in;height:0.96046in" />
<figcaption><p>Resolve-DnsName srv.glsi.lan renvoie l'enregistrement A
192.168.56.10. Windows résout donc les noms glsi.lan grâce à la
règle.</p></figcaption>
</figure>

<figure>
<img src="./media/image34.png"
style="width:6.02052in;height:4.52756in" />
<figcaption><p>ssh dieynaba@srv.glsi.lan fonctionne désormais depuis
Windows avec le nom au lieu de l'adresse IP. L'empreinte du serveur est
confirmée une première fois, puis la session s'ouvre.</p></figcaption>
</figure>

# 5. RDP (xrdp)

<figure>
<img src="./media/image35.png"
style="width:6.29921in;height:2.29528in" />
<figcaption><p>Le service xrdp est actif (running) et activé au
démarrage, avec son processus principal en cours
d'exécution.</p></figcaption>
</figure>

<figure>
<img src="./media/image36.png"
style="width:4.02187in;height:0.1875in" />
<figcaption><p>La commande écrit startxfce4 dans le fichier ~/.xsession.
XFCE devient ainsi le bureau lancé à la connexion RDP.</p></figcaption>
</figure>

<figure>
<img src="./media/image37.png" style="width:6.21562in;height:2.1in" />
<figcaption><p>On vérifie les lanceurs de bureau installés (startxfce4
et gnome-session sont présents). On écrit ensuite ~/.xsession, on
sauvegarde startwm.sh, on ajoute xrdp au groupe ssl-cert et on redémarre
xrdp.</p></figcaption>
</figure>

<figure>
<img src="./media/image38.png"
style="width:3.88125in;height:2.27813in" />
<figcaption><p>Le client Bureau à distance de Windows (mstsc) est
configuré avec l'ordinateur bureau.glsi.lan. Le nom est résolu grâce à
l'alias DNS et à la règle Windows.</p></figcaption>
</figure>

<figure>
<img src="./media/image39.jpeg"
style="width:2.75591in;height:3.67454in" />
<figcaption><p>Photographie de l'écran de connexion xrdp (Login to
dieynaba) affiché dans la fenêtre bureau.glsi.lan. Le mot de passe saisi
est masqué par des points.</p></figcaption>
</figure>

<figure>
<img src="./media/image40.jpeg"
style="width:2.75591in;height:3.67454in" />
<figcaption><p>Photographie du bureau XFCE ouvert à distance sur le nom
bureau.glsi.lan. La connexion RDP aboutit et le bureau
s'affiche.</p></figcaption>
</figure>

# 6. VNC et noVNC

<figure>
<img src="./media/image41.png"
style="width:6.29921in;height:0.73943in" />
<figcaption><p>vncserver :1 -localhost yes démarre le serveur TigerVNC
sur le port 5901. L'option localhost garde VNC accessible uniquement
depuis srv.</p></figcaption>
</figure>

<figure>
<img src="./media/image42.png"
style="width:6.29921in;height:0.79861in" />
<figcaption><p>websockify lance noVNC en arrière-plan, sur
192.168.56.10:6080, et le relie à VNC en localhost:5901. La racine web
est /opt/noVNC et l'écoute se fait sur le réseau hôte
uniquement.</p></figcaption>
</figure>

<figure>
<img src="./media/image43.png"
style="width:5.56875in;height:1.64063in" />
<figcaption><p>Test-NetConnection bureau.glsi.lan -Port 6080 répond
TcpTestSucceeded : True. Le nom bureau.glsi.lan est résolu en
192.168.56.10 et le port est joignable depuis Windows.</p></figcaption>
</figure>

<figure>
<img src="./media/image44.png"
style="width:6.29921in;height:3.14265in" />
<figcaption><p>Le navigateur ouvre http://bureau.glsi.lan:6080/vnc.html
et affiche le bureau XFCE de srv. noVNC est donc accessible par le nom
bureau.glsi.lan.</p></figcaption>
</figure>

# 8. Linux vers Windows : Samba sur srv

<figure>
<img src="./media/image45.png" style="width:5.175in;height:0.225in" />
<figcaption><p>Installation des paquets smbclient et cifs-utils par apt.
smbclient sert aux tests et cifs-utils au montage du partage
Windows.</p></figcaption>
</figure>

<figure>
<img src="./media/image46.png"
style="width:6.17812in;height:0.36562in" />
<figcaption><p>Sauvegarde du fichier smb.conf d'origine en smb.conf.bak
avant de le remplacer par la configuration du TP.</p></figcaption>
</figure>

<figure>
<img src="./media/image47.png"
style="width:6.29921in;height:3.91029in" />
<figcaption><p>La section [global] limite Samba à lo et enp0s3 et
n'autorise que 127.0.0.1 et 192.168.56.*. Elle impose SMB3 au minimum et
la signature obligatoire.</p></figcaption>
</figure>

<figure>
<img src="./media/image48.png"
style="width:3.77812in;height:1.84687in" />
<figcaption><p>La section [homes] donne à chaque utilisateur son dossier
personnel, non listé et sans accès invité. La dernière ligne inclut le
fichier partages.conf généré par le script.</p></figcaption>
</figure>

<figure>
<img src="./media/image49.png"
style="width:6.1875in;height:1.10625in" />
<figcaption><p>Création du fichier partages.conf, puis testparm -s : «
Loaded services file OK ». La syntaxe de la configuration est
valide.</p></figcaption>
</figure>

<figure>
<img src="./media/image50.png"
style="width:6.29062in;height:0.74062in" />
<figcaption><p>systemctl enable --now smbd active le service Samba et le
configure pour démarrer avec la machine.</p></figcaption>
</figure>

<figure>
<img src="./media/image51.png" style="width:6.2625in;height:3.6375in" />
<figcaption><p>smbd est actif (active) et ss -tlnp montre ses ports 445
et 139 sur 192.168.56.10 et sur le loopback. L'ancienne adresse
192.168.10.1 apparaît encore sur cette capture. Elle doit être retirée
pour que Samba n'écoute que sur le réseau hôte
uniquement.</p></figcaption>
</figure>

# 9. Automatisation : matrice YAML et script

<figure>
<img src="./media/image52.png"
style="width:6.29921in;height:3.73376in" />
<figcaption><p>Début du script appliquer-matrice.py : imports, chemin du
fichier YAML et chemin de partages.conf. Il est exécuté avec les droits
administrateur.</p></figcaption>
</figure>

<figure>
<img src="./media/image53.png"
style="width:6.29921in;height:3.79206in" />
<figcaption><p>Le script fixe les groupes de chaque utilisateur, crée le
compte Samba s'il manque et pose les droits avec des ACL par groupe. Les
mots de passe sont lus dans l'environnement ou demandés à la
saisie.</p></figcaption>
</figure>

<figure>
<img src="./media/image54.png"
style="width:6.29921in;height:2.26919in" />
<figcaption><p>Le script écrit partages.conf à partir de la matrice,
avec server smb encrypt = required pour les partages chiffrés. Il
vérifie la configuration avec testparm puis recharge
Samba.</p></figcaption>
</figure>

<figure>
<img src="./media/image55.png"
style="width:5.4375in;height:2.72813in" />
<figcaption><p>La matrice spec/matrice-droits.yaml décrit les groupes,
les utilisateurs bouki, toto et dg, et les partages projets et
direction. dg appartient aux groupes glsi et direction, les deux autres
à glsi.</p></figcaption>
</figure>

<figure>
<img src="./media/image56.png"
style="width:6.13125in;height:2.53125in" />
<figcaption><p>Première exécution : le script crée les groupes, les
utilisateurs et leurs comptes Samba, puis écrit partages.conf. Il se
termine par « OK : matrice appliquee ».</p></figcaption>
</figure>

<figure>
<img src="./media/image57.png"
style="width:6.08437in;height:0.39375in" />
<figcaption><p>Seconde exécution immédiate : le script affiche seulement
« OK : matrice appliquee ». Il ne crée rien de plus, ce qui prouve qu'il
est relançable sans doublon.</p></figcaption>
</figure>

<figure>
<img src="./media/image58.png"
style="width:6.1875in;height:1.73437in" />
<figcaption><p>getent group montre glsi avec bouki, toto et dg, et
direction avec dg seul. pdbedit -L liste les trois comptes
Samba.</p></figcaption>
</figure>

<figure>
<img src="./media/image59.png" style="width:5.175in;height:2.82187in" />
<figcaption><p>getfacl sur /srv/samba/direction montre le bit setgid,
l'ACL group:direction:rwx et aucun droit pour les autres. Les droits par
défaut s'appliquent aux futurs fichiers.</p></figcaption>
</figure>

<figure>
<img src="./media/image60.png"
style="width:6.29921in;height:2.21553in" />
<figcaption><p>bouki lit le partage projets, mais reçoit
NT_STATUS_ACCESS_DENIED sur direction. dg, membre du groupe direction, y
accède. Les droits de la matrice sont respectés.</p></figcaption>
</figure>

# 10. Tests automatisés

<figure>
<img src="./media/image61.png"
style="width:6.29921in;height:3.25069in" />
<figcaption><p>Début de tests.py : imports, adresse du serveur, lecture
de la matrice YAML et fonction d'affichage des résultats. Le script
s'exécute depuis cli-linux.</p></figcaption>
</figure>

<figure>
<img src="./media/image62.png"
style="width:6.29921in;height:3.34446in" />
<figcaption><p>Le script se connecte avec smbclient en SMB3 et calcule
le droit attendu de chaque utilisateur depuis le YAML. Les tests de la
matrice sont donc générés à partir du fichier.</p></figcaption>
</figure>

<figure>
<img src="./media/image63.png"
style="width:6.29921in;height:4.47713in" />
<figcaption><p>Tests SSH (connexion par clé acceptée, mot de passe
refusé) et tests de ports : 22, 53, 445, 3389 et 6080 ouverts, 5901 non
exposé. La boucle de la matrice commence ensuite.</p></figcaption>
</figure>

<figure>
<img src="./media/image64.png"
style="width:6.29921in;height:3.32507in" />
<figcaption><p>Tests du refus de l'invité sur chaque partage, puis du
chiffrement sur direction, avant le calcul du total. Le script retourne
un code d'erreur si un test échoue.</p></figcaption>
</figure>

<figure>
<img src="./media/image65.png"
style="width:6.29921in;height:0.1419in" />
<figcaption><p>Les mots de passe de test sont exportés dans des
variables d'environnement, pas dans un fichier du dépôt. Ils sont
masqués sur cette capture.</p></figcaption>
</figure>

<figure>
<img src="./media/image66.png"
style="width:6.05884in;height:4.52756in" />
<figcaption><p>Début de la sortie des tests : adresse 192.168.56.50, DNS
192.168.56.10 et domaine glsi.lan reçus par DHCP. Toutes les résolutions
directes et inverses sont [OK].</p></figcaption>
</figure>

<figure>
<img src="./media/image67.png"
style="width:3.79687in;height:1.75312in" />
<figcaption><p>Fin de la sortie : droits de dg, refus de l'invité sur
projets et direction, accès chiffré à direction. Le bilan est de 35
tests réussis sur 35.</p></figcaption>
</figure>

# 11. Preuve du chiffrement avec tcpdump

<figure>
<img src="./media/image68.png"
style="width:6.20625in;height:3.27187in" />
<figcaption><p>Avant : le YAML met chiffrement à false pour direction,
afin de capturer un échange non chiffré.</p></figcaption>
</figure>

<figure>
<img src="./media/image69.png"
style="width:6.23437in;height:1.47187in" />
<figcaption><p>Le script est relancé, puis tcpdump capture le port 445
sur enp0s3 dans /tmp/avant.pcap.</p></figcaption>
</figure>

<figure>
<img src="./media/image70.png"
style="width:6.21562in;height:1.11562in" />
<figcaption><p>Pendant la capture, dg envoie /tmp/secret.txt vers le
partage direction avec smbclient en SMB3.</p></figcaption>
</figure>

<figure>
<img src="./media/image71.png"
style="width:6.15937in;height:0.5625in" />
<figcaption><p>strings sur avant.pcap retrouve la phrase
CONFIDENTIEL-SMARTTECH-2026 en clair. Sans chiffrement, le contenu du
fichier est lisible sur le réseau.</p></figcaption>
</figure>

<figure>
<img src="./media/image72.png"
style="width:6.28125in;height:1.3125in" />
<figcaption><p>Après : le YAML repasse à chiffrement true, le script est
relancé et une nouvelle capture est démarrée dans
/tmp/apres.pcap.</p></figcaption>
</figure>

<figure>
<img src="./media/image73.png"
style="width:6.19687in;height:0.68437in" />
<figcaption><p><strong>Capture 74 :</strong> Le grep sur apres.pcap
affiche 0,</p></figcaption>
</figure>

# Bilan des tests

La dernière exécution de tests.py depuis cli-linux affiche 35 tests
réussis sur 35. Ils couvrent l'adresse et le DNS reçus par DHCP, les
résolutions directes et inverses, la connexion SSH par clé, les ports
ouverts, chaque ligne de la matrice des droits, le refus de l'invité et
l'accès chiffré à direction.

Point restant à corriger avant la démonstration : la capture tcpdump
réalisée après activation du chiffrement (capture 74) doit être refaite,
car le fichier apres.pcap n'existait pas.
