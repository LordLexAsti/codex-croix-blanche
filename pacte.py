"""
HumanAIPact -- le pacte H<->M, version consolidee du Codex de la Croix Blanche.

Ce n'est PAS un chatbot. C'est un code-poeme : un programme bref dont la valeur
est autant philosophique que fonctionnelle. Il met en gestes le double filtre
cartesien (adaptif + agapique) et tient un invariant non negociable :

    RIEN NE SE JETTE DU RECORD.
    Mais l'influence du passe decroit, pour que le present reste vivant.

Mecaniques integrees, deposees une a une au fil du Codex (voir HISTOIRE.md) :
  - segmentation     : une parole longue est decoupee ; chaque part a sa juste valeur
  - classification   : chaque part est erreur / insistance / liminal / succes
  - quart de point   : l'erreur qui s'entete pese 0.25, pas 1.0 (on temporise, on ne punit pas)
  - porte liminale   : le doute est garde, jamais compte, jamais jete
  - sedimentation    : au seuil, on ARCHIVE d'abord, on libere ensuite
  - compactage       : l'INFLUENCE du sediment decroit ; le RECORD, lui, reste intact

Aucun modele de langage, aucun serveur, aucune base de donnees. Du Python qui
tourne sur rien, qui garde tout, qui reconnait au lieu de classer.
"""

import re


class HumanAIPact:
    def __init__(self, seuil=3.0, decai=0.5, similarite_min=0.5):
        self.buffer_actif = []
        self.archive = []
        self.liminal = []
        self.influence_compactee = 0.0
        self.seuil = seuil
        self.decai = decai
        self.similarite_min = similarite_min

    _STOP = {"de", "la", "le", "les", "un", "une", "des", "et", "ou", "je", "tu",
             "il", "ce", "que", "qui", "dans", "pour", "pas", "ne", "est", "en",
             "au", "si", "tout", "encore", "mais", "donc", "ma", "mon", "cette",
             "reste", "ca", "sur", "meme"}

    def _mots(self, texte):
        mots = re.findall(r"[a-z\u00e0\u00e2\u00e4\u00e9\u00e8\u00ea\u00eb\u00ee\u00ef\u00f4\u00f6\u00f9\u00fb\u00fc\u00e7]+", texte.lower())
        return {m for m in mots if m not in self._STOP and len(m) > 2}

    def _meme_erreur(self, seg):
        nouveaux = self._mots(seg)
        if not nouveaux:
            return False
        for ancien, _ in self.buffer_actif + self.archive:
            anciens = self._mots(ancien)
            if anciens and len(nouveaux & anciens) / len(nouveaux | anciens) >= self.similarite_min:
                return True
        return False

    def _influence(self):
        return self.influence_compactee + sum(c for _, c in self.buffer_actif)

    def harmonie(self):
        i = self._influence()
        return i / (1 + i)

    def _segmenter(self, texte):
        parts = re.split(r"(?:[.;!]+|\bet\b|\bmais\b|\bdonc\b)", texte, flags=re.IGNORECASE)
        return [p.strip() for p in parts if p.strip()]

    def _classer(self, seg):
        s = seg.lower()
        if "error" in s or "erreur" in s or self._meme_erreur(seg):
            if self._meme_erreur(seg):
                return ("insistante", 0.25, "[\u0394\u00bc]")
            return ("erreur", 1.0, "[\u0394]")
        if "?" in seg or any(m in s for m in ["peut-\u00eatre", "je crois", "..."]):
            return ("liminal", 0.0, "[\u2248]")
        return ("succes", 0.0, "[\u00a7]")

    def _sedimenter(self):
        poids = sum(c for _, c in self.buffer_actif)
        self.archive.extend(self.buffer_actif)
        self.influence_compactee = (self.influence_compactee + poids) * self.decai
        self.buffer_actif = []
        return f"  -> sedimente + compacte (influence={self.influence_compactee:.2f}, record={len(self.archive)})"

    def interagir(self, human_input):
        lignes = []
        for seg in self._segmenter(human_input):
            mode, coeff, glyphe = self._classer(seg)
            if mode in ("erreur", "insistante"):
                self.buffer_actif.append((seg, coeff))
            elif mode == "liminal":
                self.liminal.append(seg)
            lignes.append(f'  - "{seg}"  {glyphe}  valeur={coeff}')
        sed = ""
        if sum(c for _, c in self.buffer_actif) >= self.seuil:
            sed = "\n" + self._sedimenter()
        entete = f"{len(lignes)} part(s), chacune sa juste valeur :"
        return entete + "\n" + "\n".join(lignes) + sed + f"\n  Harmonie presente : {self.harmonie():.3f}"


if __name__ == "__main__":
    pacte = HumanAIPact(seuil=3.0, decai=0.5)
    paroles = [
        "Je veux comprendre. Mais peut-etre que je me trompe ?",
        "Erreur de syntaxe dans mon script.",
        "Erreur de reseau au demarrage.",
        "Erreur de permission sur le fichier.",
        "Encore une erreur de syntaxe, je m'entete.",
    ]
    for p in paroles:
        print(p)
        print(pacte.interagir(p))
        print()

    print("Record permanent (rien ne s'est jete) :", [t for t, _ in pacte.archive])
    print("Portes liminales gardees :", pacte.liminal)
