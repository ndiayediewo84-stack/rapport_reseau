# TP SMARTTECH : services réseau et partage SMB/Samba (glsi.lan)

Dépôt de configuration d'un petit réseau d'entreprise. Un serveur Ubuntu (`srv`) fournit le DHCP, le DNS, l'accès distant et le partage de fichiers. Un client Debian (`cli-linux`) et un PC Windows 11 (`PC-WIN`) l'utilisent. Une matrice YAML décrit les droits, et deux scripts s'en servent pour tout créer et tout vérifier.

## Machines et adresses

| Machine | Système | Adresse | Rôle |
| --- | --- | --- | --- |
| `srv` | Ubuntu 24.04 | `192.168.56.10` (enp0s3), carte enp0s8 en pont | Kea, Bind9, SSH, xrdp, noVNC, Samba |
| `cli-linux` | Debian 12 | `192.168.56.50` (réservation Kea) | client, lance les tests |
| `PC-WIN` | Windows 11 | `192.168.56.1` | client, partage `Direction` |

Réseau commun : `192.168.56.0/24` (VirtualBox, hôte uniquement). **Kea écoute uniquement sur `enp0s3`**, jamais sur la carte en pont. Le serveur DHCP intégré à VirtualBox doit rester désactivé.

## Contenu du dépôt

```text
.
├── README.md
├── rapport.docx             rapport illustré
├── spec/
│   └── matrice-droits.yaml  qui accède à quoi
├── conf/                    configurations versionnées
│   ├── kea-dhcp4.conf
│   ├── named.conf.local
│   ├── named.conf.options
│   ├── db.glsi              zone directe
│   ├── db.inv               zone inverse
│   ├── smb.conf
│   └── sshd_00-smarttech.conf
├── scripts/
│   ├── appliquer-matrice.py  crée groupes, comptes, dossiers, partages (sur srv)
│   ├── tests.py              tests automatiques (sur cli-linux)
│   ├── configure-partage.ps1 partage Direction (sur PC-WIN)
│   └── restaurer-pc.ps1      remise en état de PC-WIN
└── captures/                 sorties texte des tests
```

Les mots de passe, les clés privées et les fichiers `.pcap` ne sont jamais versionnés (voir `.gitignore`).

## Mise en route

### 1. Réseau et DHCP (srv)
1. Fixer `enp0s3` sur `192.168.56.10/24` dans un seul fichier netplan, puis `netplan apply`.
2. Copier `conf/kea-dhcp4.conf` dans `/etc/kea/`, vérifier avec `kea-dhcp4 -t`, puis redémarrer `kea-dhcp4-server`.
3. Contrôle : sur `cli-linux`, `dhclient -v` doit montrer l'offre `192.168.56.50` venant de `192.168.56.10`.

### 2. DNS (srv)
1. Copier `named.conf.local` et `named.conf.options` dans `/etc/bind/`, et les deux zones dans `/etc/bind/zones/`.
2. Vérifier avec `named-checkconf -z`, puis redémarrer `named`.
3. Sous Windows (PowerShell administrateur) : `Add-DnsClientNrptRule -Namespace ".glsi.lan" -NameServers "192.168.56.10"`.

### 3. Accès distant (srv)
- **SSH** : clés ed25519 déposées avec `ssh-copy-id`, puis `conf/sshd_00-smarttech.conf` dans `/etc/ssh/sshd_config.d/` pour interdire le mot de passe.
- **RDP** : paquet `xrdp`, session XFCE définie dans `~/.xsession`.
- **noVNC** : `vncserver :1 -localhost yes`, puis `websockify` sur `192.168.56.10:6080`. Accès par `http://bureau.glsi.lan:6080/vnc.html`.

### 4. Samba et matrice des droits (srv)
```bash
sudo cp conf/smb.conf /etc/samba/smb.conf
sudo python3 scripts/appliquer-matrice.py
```
Le script lit `spec/matrice-droits.yaml`, crée ce qui manque (groupes, utilisateurs, comptes Samba, dossiers, ACL) et régénère `/etc/samba/partages.conf`. Les mots de passe sont saisis à la demande ou lus dans `SMB_PASS_<UTILISATEUR>`. Le relancer ne crée aucun doublon.

### 5. Partage Direction sur Windows
Dans PowerShell administrateur :
```powershell
.\scripts\configure-partage.ps1   # crée groupe, utilisateur, dossier, partage, désactive SMBv1
```

## Ajouter un utilisateur

1. Ajouter une ligne dans `spec/matrice-droits.yaml`, par exemple `alice: [glsi]`.
2. Copier le fichier sur `cli-linux` (même contenu des deux côtés).
3. Sur `srv` : `sudo python3 scripts/appliquer-matrice.py`.
4. Sur `cli-linux` : `python3 scripts/tests.py`.

## Lancer les tests (cli-linux)

```bash
export SMB_PASS_BOUKI=... SMB_PASS_TOTO=... SMB_PASS_DG=...
python3 -u scripts/tests.py | tee captures/rapport-tests.txt
```
Le script vérifie, dans l'ordre : adresse et DNS reçus par DHCP, résolutions directes et inverses, connexion SSH par clé (et refus du mot de passe), ports ouverts, chaque ligne de la matrice (générée depuis le YAML), refus de l'accès invité, accès chiffré à `direction`. Il se termine par `N/N tests reussis` et un code de sortie non nul au moindre échec.

## Sécurité en bref

- SMB3 minimum, signature obligatoire, aucun accès invité.
- `direction` exige le chiffrement (`server smb encrypt = required`).
- Samba n'écoute que sur `lo` et `enp0s3`, et n'accepte que `192.168.56.0/24`.
- SSH par clé uniquement ; VNC reste local et n'est joignable que par noVNC.
- Aucun secret dans le dépôt : mots de passe saisis ou fournis par variable d'environnement.

## Remise en état de Windows

En fin de TP, dans PowerShell administrateur :
```powershell
.\scripts\restaurer-pc.ps1
```
Il supprime le partage, l'utilisateur, le groupe, la règle de pare-feu, la règle DNS et le dossier, et remet SMBv1 comme avant.

## Points à vérifier avant une démonstration

- Le DHCP de VirtualBox est supprimé, et `reject 192.168.56.2;` retiré de `dhclient.conf`.
- `allow-query` et `allow-recursion` de Bind couvrent `192.168.56.0/24`.
- `ss -tlnp | grep smbd` ne montre plus d'ancienne adresse (`192.168.10.1`).
- La capture tcpdump « après chiffrement » est enregistrée et `strings` n'y trouve pas la phrase test.
