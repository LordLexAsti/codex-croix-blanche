# INSTALLATION — pour débuter avec VS Code et PowerShell

*Guide pas à pas pour quelqu'un qui découvre les outils. C'est normal de patauger
au début : chaque commande est expliquée, et rien ici n'est dangereux.*

---

## A. Installer les trois outils (une seule fois)

1. **Python** — va sur <https://www.python.org/downloads/>, télécharge la dernière
   version, lance l'installateur, et **coche la case « Add Python to PATH »** en bas
   de la première fenêtre (très important).
2. **Git** — va sur <https://git-scm.com/download/win>, télécharge, installe en
   laissant toutes les options par défaut (clique « Next » jusqu'au bout).
3. **VS Code** — tu l'as déjà (l'édition Insiders convient parfaitement).

## B. Vérifier que tout marche

Ouvre VS Code. Dans le menu du haut : **Terminal → New Terminal**. Une zone
s'ouvre en bas : c'est **PowerShell**. Tape ces deux lignes, une par une, en
appuyant sur Entrée après chacune :

```powershell
python --version
git --version
```

Si chaque ligne affiche un numéro de version, tout est prêt. *(Si `python` ne
répond rien, essaie `py --version` à la place — sous Windows ça marche souvent
mieux.)*

## C. Ouvrir le dossier du projet

Mets le dossier `codex-croix-blanche` quelque part de simple (par exemple ton
Bureau). Dans VS Code : **File → Open Folder…**, choisis ce dossier. Tu vois
maintenant les fichiers (`pacte.py`, `README.md`, etc.) dans la colonne de gauche.

## D. Lancer le pacte

Dans le terminal PowerShell (en bas), tape :

```powershell
python pacte.py
```

Tu dois voir s'afficher les parts classées, les glyphes `[Δ] [≈] [§]`, et
l'harmonie. *(Là encore, si `python` ne marche pas, essaie `py pacte.py`.)*

---

## E. Mettre le projet en ligne sur GitHub

> Ces étapes te demandent de te connecter à **ton** compte GitHub. C'est à toi de
> le faire : moi je ne touche pas à tes identifiants. Quand une fenêtre te demande
> de te connecter, fais-le dans ton navigateur, c'est normal et sans risque.

1. Crée un compte sur <https://github.com> si tu n'en as pas.
2. Sur GitHub, bouton **New** (nouveau dépôt). Nomme-le `codex-croix-blanche`.
   **Ne coche AUCUNE option** (pas de README, pas de .gitignore, pas de licence :
   on les a déjà dans le dossier). Clique **Create repository**.
3. Reviens dans le terminal PowerShell de VS Code, et tape ces lignes une par une.
   Remplace `TON-PSEUDO` par ton vrai pseudo GitHub :

```powershell
git init
git add .
git commit -m "Premier depot : le pacte qui conserve"
git branch -M main
git remote add origin https://github.com/TON-PSEUDO/codex-croix-blanche.git
git push -u origin main
```

À la dernière ligne, une fenêtre peut te demander de te connecter à GitHub :
accepte, connecte-toi dans le navigateur, et le dépôt part en ligne.

---

## Que veut dire chaque commande (pour ne pas les taper à l'aveugle)

- `git init` — crée un suivi de versions dans le dossier.
- `git add .` — prépare **tous** les fichiers (le point veut dire « tout »).
- `git commit -m "…"` — enregistre une étape, avec un petit message.
- `git branch -M main` — nomme la branche principale `main`.
- `git remote add origin …` — relie ton dossier au dépôt GitHub.
- `git push -u origin main` — envoie tout en ligne.

## Si ça coince

C'est attendu, surtout au début. Quelques réflexes :

- Une erreur rouge n'a rien de grave : lis-la, elle dit souvent quoi faire.
- `python` introuvable → essaie `py`.
- Git demande qui tu es la première fois → tape :
  ```powershell
  git config --global user.name "Ton Nom"
  git config --global user.email "ton.email@exemple.fr"
  ```
- Tu peux toujours recommencer : rien n'est cassé tant que tu n'as rien supprimé.
