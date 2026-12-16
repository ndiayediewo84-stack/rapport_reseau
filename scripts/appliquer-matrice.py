#!/usr/bin/env python3
"""Applique spec/matrice-droits.yaml sur srv. Relancable : ne cree que ce qui manque."""
import getpass
import os
import subprocess
import sys
import yaml
CHEMIN_YAML = sys.argv[1] if len(sys.argv) > 1 else "spec/matrice-droits.yaml"
PARTAGES_CONF = "/etc/samba/partages.conf"
def sh(*cmd, entree=None):
    return subprocess.run(cmd, check=True, text=True, input=entree, capture_output=True)
def reussit(*cmd):
    return subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
if os.geteuid() != 0:
    sys.exit("Lancer avec sudo")
with open(CHEMIN_YAML) as f:
    spec = yaml.safe_load(f)
# 1. Groupes
for g in spec["groupes"]:
    if not reussit("getent", "group", g):
        sh("groupadd", g)
        print(f"+ groupe {g}")
# 2. Utilisateurs Linux et comptes Samba
for u, groupes in spec["utilisateurs"].items():
    if not reussit("id", u):
        sh("useradd", "-m", "-s", "/usr/sbin/nologin", u)
        print(f"+ utilisateur {u}")
    sh("usermod", "-G", ",".join(groupes), u)  # fixe les groupes exactement
    if not reussit("pdbedit", "-L", "-u", u):
        mdp = os.environ.get(f"SMB_PASS_{u.upper()}") or getpass.getpass(f"Mot de passe Samba de {u} : ")
        sh("smbpasswd", "-a", "-s", u, entree=f"{mdp}\n{mdp}\n")
        print(f"+ compte Samba {u}")
# 3. Dossiers et droits (ACL par groupe)
for nom, p in spec["partages"].items():
    chemin = p["chemin"]
    os.makedirs(chemin, exist_ok=True)
    sh("chown", "root:root", chemin)
    sh("chmod", "2770", chemin)
    sh("setfacl", "-b", chemin)  # repart d'une base propre a chaque execution
    for g, droit in p["acces"].items():
        perm = "rwx" if droit == "rw" else "r-x"
        sh("setfacl", "-m", f"g:{g}:{perm}", chemin)
        sh("setfacl", "-d", "-m", f"g:{g}:{perm}", chemin)
# 4. Fichier des partages Samba
lignes = ["# Genere par appliquer-matrice.py : ne pas modifier a la main", ""]
for nom, p in spec["partages"].items():
    acces = p["acces"]
    ecriture = " ".join("@" + g for g, d in acces.items() if d == "rw")
    lignes += [
        f"[{nom}]",
        f"   path = {p['chemin']}",
        "   valid users = " + " ".join("@" + g for g in acces),
        "   read only = yes",
    ]
    if ecriture:
        lignes.append(f"   write list = {ecriture}")
    lignes += ["   guest ok = no", "   create mask = 0660", "   directory mask = 2770"]
    if p.get("chiffrement"):
        lignes.append("   server smb encrypt = required")
    lignes.append("")
contenu = "\n".join(lignes)
actuel = open(PARTAGES_CONF).read() if os.path.exists(PARTAGES_CONF) else None
if actuel != contenu:
    with open(PARTAGES_CONF, "w") as f:
        f.write(contenu)
    print(f"+ {PARTAGES_CONF} mis a jour")
sh("testparm", "-s")  # echoue si la configuration est invalide
sh("smbcontrol", "all", "reload-config")
print("OK : matrice appliquee")
