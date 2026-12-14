#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pont_vpsi.py — Pont Volume subjectif (V_psi) <-> Vacuité / Plénitude.

Contient :
  1. La note de synthèse complète (MARKDOWN_CONTENT).
  2. L'implémentation de la formule composite du §3 :
         V_psi = V_geom * (1 + alpha*R_holo + beta*M_res + gamma*S_inv)
  3. Une garde épistémique explicite + un tripwire interne (§5).
  4. Des stubs Protocol pour brancher les sorties réelles (§6 étape 1).
  5. Une analyse de sensibilité et un comparateur brut/enrichi (§6 étapes 2-3).
  6. Une CLI : `dump`, `demo`, `sensibilite`, avec observables injectables JSON.

Aucune dépendance externe.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from dataclasses import dataclass
from typing import Callable, Iterable, Protocol, runtime_checkable


# ---------------------------------------------------------------------------
# 1. Le document source
# ---------------------------------------------------------------------------

MARKDOWN_CONTENT: str = r"""# Pont : Volume subjectif (\(V_\psi\)) ↔ Vacuité / Plénitude

**Statut** : Note de synthèse exploratoire  
**Projets concernés** :  
- `panpsychisme-informationnel` (couche dynamique, topologique et quantique)  
- Cadre « Volume subjectif & géométrie des états vécus » (pipeline psychophysique)  
- `Le-champ-de-présence` (interface, topologie perceptive, redondance holographique)

**Avertissement** : Ce document propose une articulation formelle entre des grandeurs de modèles. Il ne constitue en aucun cas une preuve que \(V_\psi\) mesure la conscience, ni que les observables de Vacuité/Plénitude sont des corrélats directs de l'expérience vécue.

---

## 1. Rappel des deux cadres

### 1.1 Volume subjectif

Chaîne computationnelle :

\[
\text{stimulus} \rightarrow \text{jugement perceptif} \rightarrow \text{JND} \rightarrow D_{\mathrm{subj}} \xrightarrow{\mathcal{C}_\theta} W_\theta \xrightarrow{\mathcal{E}} G \xrightarrow{\mathcal{V}} V_\psi
\]

- \(D_{\mathrm{subj}}\) : matrice de dissimilarités issue de jugements psychophysiques  
- \(W_\theta\) : représentation relationnelle calibrée  
- \(G\) : géométrie reconstruite dans l'espace de représentation  
- \(V_\psi\) : volume d'une région dans cette géométrie  

**Distinction stricte** :  
état subjectif ≠ représentation calibrée ≠ géométrie reconstruite ≠ variable physique.

### 1.2 Vacuité / Plénitude (panpsychisme-informationnel)

- **Vacuité** : structure géométrique/relationnelle globale, phase, invariants topologiques, fidélité de Bures.  
- **Plénitude** : actualisation locale, amplitude, pureté.

Ces deux notions guident la construction des modèles sans être présentées comme des résultats démontrés par les simulations.

---

## 2. Articulation proposée

Les observables issues des simulations dynamiques peuvent intervenir à trois niveaux de la chaîne \(V_\psi\).

| Étape de la chaîne \(V_\psi\) | Observable / outil mobilisable | Rôle proposé | Scripts / fichiers sources |
|-------------------------------|-------------------------------|--------------|---------------------------|
| Construction de \(D_{\mathrm{subj}}\) ou \(W_\theta\) | Fidélité de Bures, distance de phase | Candidats de dissimilarité relationnelle plus géométriques que des distances euclidiennes brutes | `v89_bures_fidelity2.py`, moteurs `vacuite_holotelegraphique*` |
| Géométrie \(G\) | Winding number, charge topologique (Skyrme), redondance holographique | Contraintes de forme et d'invariance sous transformation | `v53_vortex_annihilation.py`, `v95_skyrme_soliton.py`, `redundancy.py` (champ de présence) |
| Volume \(V_\psi\) | Marge de sécurité \(m_{\min}\), résistance relative fidélité vs pureté, score holographique | Enrichissement du volume géométrique par une composante d'« épaisseur de résilience » | `balayage_mmin.py`, `predicteur_a_priori.py`, V89 |

---

## 3. Formule composite provisoire

Une première version opérationnelle (à calibrer) peut s'écrire :

\[
V_\psi \;=\; V_{\mathrm{geom}}(G) \;\times\; \bigl(1 + \alpha\, R_{\mathrm{holo}} + \beta\, M_{\mathrm{res}} + \gamma\, S_{\mathrm{inv}}\bigr)
\]

où :

- \(V_{\mathrm{geom}}(G)\) = volume classique calculé dans la géométrie reconstruite à partir des jugements ;
- \(R_{\mathrm{holo}}\) = score de redondance holographique (précision de prédiction locale → globale, normalisée) ;
- \(M_{\mathrm{res}}\) = marge de sécurité normalisée (\(m_{\min}\)) ;
- \(S_{\mathrm{inv}}\) = score de stabilité des invariants (ex. rapport de résistance fidélité-de-Bures / pureté, ou conservation du winding sous perturbation) ;
- \(\alpha, \beta, \gamma \geq 0\) = poids à déterminer empiriquement ou à laisser libres dans une phase exploratoire.

Cette grandeur reste entièrement interne au modèle. Elle combine :
1. la géométrie issue des données psychophysiques ;
2. les signatures de structure relationnelle et de résilience issues des simulations dynamiques.

---

## 4. Fichiers prioritaires pour l'appui

### Depuis `Le-champ-de-présence`

**Résilience / marges**  
- `05_topologie_hybride/balayage_mmin.py`  
- `05_topologie_hybride/predicteur_a_priori.py`  
- `05_topologie_hybride/stereomorphogenese.py`  
- `05_topologie_hybride/Readme.md`

**Redondance holographique**  
- `05_topologie_hybride/redundancy.py`  
- `05_topologie_hybride/v13_2_holographie_PR.py`

**Interface et topologie perceptive**  
- `03_Le corps/04_Etendue_Interface_Topologie_Perceptive.md`  
- `01. philosophie/04_Partie_III_La_Mesure.md`

### Depuis `panpsychisme-informationnel`

- `v53_vortex_annihilation.py` (winding 1 → 0)  
- `v89_bures_fidelity2.py` (fidélité vs pureté)  
- `v95_skyrme_soliton.py`  
- Moteurs `vacuite_holotelegraphique*` (couche quantique / holonomie)

---

## 5. Statut épistémique

| Élément | Statut |
|---------|--------|
| Quantités individuelles (\(m_{\min}\), précision holographique, fidélité de Bures, winding…) | Observées numériquement dans leurs modèles respectifs |
| Combinaison en \(V_\psi\) enrichi | Hypothèse de travail / définition opérationnelle provisoire |
| Lien avec l'expérience phénoménale vécue | Non démontré |

---

## 6. Prochaines étapes possibles

1. Implémenter un module léger qui calcule \(R_{\mathrm{holo}}\), \(M_{\mathrm{res}}\) et \(S_{\mathrm{inv}}\) à partir des sorties existantes.  
2. Tester la sensibilité de \(V_\psi\) aux poids \(\alpha, \beta, \gamma\).  
3. Comparer des volumes obtenus uniquement à partir de \(D_{\mathrm{subj}}\) avec des volumes enrichis par les observables dynamiques.  
4. Documenter explicitement les limites de chaque transfert d'observable.

---

*Note rédigée pour servir de pont conceptuel et technique entre les deux cadres. Toute utilisation ultérieure doit conserver la séparation stricte entre grandeur de modèle et prétention ontologique.*
"""


# ---------------------------------------------------------------------------
# 2. Garde épistémique (§5)
# ---------------------------------------------------------------------------

class PretentionOntologiqueVerrouillee(NotImplementedError):
    """Levée si l'on tente de faire porter une prétention ontologique à V_psi."""


PRETENTION_ONTOLOGIQUE_AUTORISEE: bool = False
"""Verrou global interne. Doit rester False. Cf. `_verifier_invariant_epistemique`."""


def _verifier_invariant_epistemique() -> None:
    """Tripwire interne : filet de sécurité, jamais destiné à l'appelant.

    Si quelqu'un met `PRETENTION_ONTOLOGIQUE_AUTORISEE = True`, tout calcul
    ultérieur échoue bruyamment — c'est précisément ce qu'on veut (§5).
    """
    if PRETENTION_ONTOLOGIQUE_AUTORISEE:
        raise PretentionOntologiqueVerrouillee(
            "§5 : le verrou global 'PRETENTION_ONTOLOGIQUE_AUTORISEE' a été levé. "
            "Configuration interdite : V_psi est une grandeur interne au modèle, "
            "sans lien démontré avec l'expérience phénoménale vécue."
        )


def refuser_pretention_ontologique(pretention: bool) -> None:
    """À appeler explicitement en tout point d'intégration où l'on serait tenté
    d'interpréter V_psi comme mesure de conscience.

    Sémantique explicite côté appelant — c'est le point d'entrée public.
    """
    if pretention:
        raise PretentionOntologiqueVerrouillee(
            "§5 : V_psi est une grandeur interne au modèle. "
            "Aucun lien démontré avec l'expérience phénoménale vécue."
        )


# ---------------------------------------------------------------------------
# 3. Normalisations documentées (§3)
# ---------------------------------------------------------------------------

def normaliser_minmax(x: float, lo: float, hi: float) -> float:
    """Ramène x dans [0, 1] par min-max. Borné aux extrémités."""
    if hi <= lo:
        raise ValueError(f"Intervalle invalide : [{lo}, {hi}]")
    return max(0.0, min(1.0, (x - lo) / (hi - lo)))


def normaliser_sigmoid(x: float, pente: float = 1.0) -> float:
    """Alternative logistique dans ]0, 1[. Utile si la distribution est lourde."""
    return 1.0 / (1.0 + math.exp(-pente * x))


Normaliseur = Callable[[float], float]


# ---------------------------------------------------------------------------
# 4. Formule composite (§3)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class PoidsVpsi:
    """Poids de la formule composite. Tous >= 0 (§3)."""
    alpha: float = 0.0   # R_holo
    beta: float = 0.0    # M_res
    gamma: float = 0.0   # S_inv

    def __post_init__(self) -> None:
        for nom in ("alpha", "beta", "gamma"):
            if getattr(self, nom) < 0:
                raise ValueError(f"{nom} doit être >= 0 (§3)")


@dataclass(frozen=True)
class ObservablesEnrichissement:
    """Les trois observables normalisées dans [0, 1]."""
    R_holo: float
    M_res: float
    S_inv: float

    def __post_init__(self) -> None:
        for nom in ("R_holo", "M_res", "S_inv"):
            v = getattr(self, nom)
            if not (0.0 <= v <= 1.0):
                raise ValueError(f"{nom} doit être dans [0, 1], reçu {v}")


def volume_subjectif_enrichi(
    V_geom: float,
    obs: ObservablesEnrichissement,
    poids: PoidsVpsi = PoidsVpsi(),
    *,
    borne_enrichissement: tuple[float, float] | None = (1.0, 10.0),
) -> float:
    """V_psi = V_geom * (1 + alpha*R_holo + beta*M_res + gamma*S_inv).

    Parameters
    ----------
    V_geom : float
        Volume géométrique issu de D_subj (>= 0).
    obs : ObservablesEnrichissement
        R_holo, M_res, S_inv, chacune dans [0, 1].
    poids : PoidsVpsi
        Poids alpha, beta, gamma >= 0.
    borne_enrichissement : tuple | None
        Borne le facteur multiplicatif pour éviter l'explosion quand
        les poids sont grands. None pour désactiver.

    Returns
    -------
    float
        V_psi, strictement interne au modèle (cf. §5).
    """
    _verifier_invariant_epistemique()

    if V_geom < 0:
        raise ValueError(f"V_geom doit être >= 0, reçu {V_geom}")

    enrichissement = (
        1.0
        + poids.alpha * obs.R_holo
        + poids.beta * obs.M_res
        + poids.gamma * obs.S_inv
    )

    if borne_enrichissement is not None:
        lo, hi = borne_enrichissement
        if not (0.0 < lo <= hi):
            raise ValueError(f"borne_enrichissement invalide : {borne_enrichissement}")
        enrichissement = max(lo, min(hi, enrichissement))

    return V_geom * enrichissement


def volume_subjectif_brut(V_geom: float) -> float:
    """V_psi sans enrichissement (équivalent à poids = 0). Pour l'étape 3 du §6."""
    if V_geom < 0:
        raise ValueError(f"V_geom doit être >= 0, reçu {V_geom}")
    return V_geom


# ---------------------------------------------------------------------------
# 5. Stubs Protocol pour les sorties réelles (§6 étape 1)
# ---------------------------------------------------------------------------

@runtime_checkable
class LecteurRedondance(Protocol):
    """Fournit R_holo dans [0, 1]. Adapter attendu : `redundancy.py`."""
    def lire(self) -> float: ...


@runtime_checkable
class LecteurMarge(Protocol):
    """Fournit M_res dans [0, 1]. Adapter attendu : `balayage_mmin.py`."""
    def lire(self) -> float: ...


@runtime_checkable
class LecteurInvariants(Protocol):
    """Fournit S_inv dans [0, 1]. Adapter attendu : `v89_bures_fidelity2.py`."""
    def lire(self) -> float: ...


def collecter_observables(
    lecteur_holo: LecteurRedondance,
    lecteur_marge: LecteurMarge,
    lecteur_inv: LecteurInvariants,
) -> ObservablesEnrichissement:
    """Assemble les trois observables depuis leurs lecteurs respectifs.

    Ne couple PAS ce module aux repos : les implémentations concrètes vivent
    dans des adapters externes. C'est la traduction en code de la séparation
    stricte du §5.
    """
    return ObservablesEnrichissement(
        R_holo=lecteur_holo.lire(),
        M_res=lecteur_marge.lire(),
        S_inv=lecteur_inv.lire(),
    )


class _LecteurStub:
    """Stub commun : lève NotImplementedError avec le fichier source à brancher."""
    _chemin_source: str = ""
    _nom_observable: str = ""

    def lire(self) -> float:
        raise NotImplementedError(
            f"Lecture réelle de {self._nom_observable} non implémentée. "
            f"Brancher un adapter sur `{self._chemin_source}` "
            f"(cf. §4 de la note)."
        )


class LecteurRedondanceStub(_LecteurStub):
    _chemin_source = "05_topologie_hybride/redundancy.py"
    _nom_observable = "R_holo"


class LecteurMargeStub(_LecteurStub):
    _chemin_source = "05_topologie_hybride/balayage_mmin.py"
    _nom_observable = "M_res"


class LecteurInvariantsStub(_LecteurStub):
    _chemin_source = "v89_bures_fidelity2.py"
    _nom_observable = "S_inv"


# ---------------------------------------------------------------------------
# 6. Analyse de sensibilité (étape 2 du §6)
# ---------------------------------------------------------------------------

@dataclass
class ResultatSensibilite:
    poids: PoidsVpsi
    V_psi: float
    ecart_relatif: float  # (V_psi - V_geom) / V_geom


def sensibilite(
    V_geom: float,
    obs: ObservablesEnrichissement,
    grille_alpha: Iterable[float],
    grille_beta: Iterable[float],
    grille_gamma: Iterable[float],
) -> list[ResultatSensibilite]:
    """Balaye la grille (alpha, beta, gamma) et renvoie V_psi pour chaque point."""
    if V_geom <= 0:
        raise ValueError("La sensibilité relative exige V_geom > 0")

    resultats: list[ResultatSensibilite] = []
    for a, b, g in itertools.product(grille_alpha, grille_beta, grille_gamma):
        p = PoidsVpsi(alpha=a, beta=b, gamma=g)
        v = volume_subjectif_enrichi(V_geom, obs, p)
        resultats.append(
            ResultatSensibilite(
                poids=p,
                V_psi=v,
                ecart_relatif=(v - V_geom) / V_geom,
            )
        )
    return resultats


def tableau_sensibilite(resultats: list[ResultatSensibilite]) -> str:
    """Rend la sensibilité en tableau texte trié par écart croissant."""
    lignes = ["alpha  beta   gamma  | V_psi       | Δ relatif"]
    lignes.append("-" * 52)
    for r in sorted(resultats, key=lambda r: r.ecart_relatif):
        lignes.append(
            f"{r.poids.alpha:>5.2f}  {r.poids.beta:>5.2f}  {r.poids.gamma:>5.2f}"
            f"  | {r.V_psi:>10.4f} | {r.ecart_relatif:>+9.2%}"
        )
    return "\n".join(lignes)


# ---------------------------------------------------------------------------
# 7. Comparateur étape 3 (§6) : brut vs enrichi
# ---------------------------------------------------------------------------

def comparer_brut_vs_enrichi(
    V_geom: float,
    obs: ObservablesEnrichissement,
    poids: PoidsVpsi = PoidsVpsi(),
) -> dict[str, float]:
    """Renvoie les deux volumes et leur rapport (étape 3 du §6)."""
    brut = volume_subjectif_brut(V_geom)
    enrichi = volume_subjectif_enrichi(V_geom, obs, poids)
    return {
        "V_brut": brut,
        "V_enrichi": enrichi,
        "ratio": enrichi / brut if brut else float("nan"),
    }


# ---------------------------------------------------------------------------
# 8. Chargement des observables (JSON) et valeurs par défaut de démo
# ---------------------------------------------------------------------------

OBSERVABLES_DEMO: ObservablesEnrichissement = ObservablesEnrichissement(
    R_holo=0.7, M_res=0.4, S_inv=0.9
)


def charger_observables_json(chemin: str | None) -> ObservablesEnrichissement:
    """Charge un JSON {R_holo, M_res, S_inv}. Si chemin est None, renvoie la démo."""
    if chemin is None:
        return OBSERVABLES_DEMO
    with open(chemin, "r", encoding="utf-8") as f:
        data = json.load(f)
    manquants = {"R_holo", "M_res", "S_inv"} - data.keys()
    if manquants:
        raise ValueError(f"Clés manquantes dans {chemin} : {sorted(manquants)}")
    return ObservablesEnrichissement(
        R_holo=float(data["R_holo"]),
        M_res=float(data["M_res"]),
        S_inv=float(data["S_inv"]),
    )


# ---------------------------------------------------------------------------
# 9. CLI
# ---------------------------------------------------------------------------

def _cmd_dump(args: argparse.Namespace) -> int:
    if args.sortie is None:
        print(MARKDOWN_CONTENT)
    else:
        with open(args.sortie, "w", encoding="utf-8") as f:
            f.write(MARKDOWN_CONTENT)
        print(f"Écrit : {args.sortie}")
    return 0


def _cmd_demo(args: argparse.Namespace) -> int:
    obs = charger_observables_json(args.observables_json)
    poids = PoidsVpsi(alpha=0.5, beta=0.3, gamma=0.2)
    V_geom = 1.0

    print(f"Observables : R_holo={obs.R_holo}, M_res={obs.M_res}, S_inv={obs.S_inv}")
    print(f"Poids       : alpha={poids.alpha}, beta={poids.beta}, gamma={poids.gamma}")
    print()
    print(f"V_brut     = {volume_subjectif_brut(V_geom):.4f}")
    print(f"V_enrichi  = {volume_subjectif_enrichi(V_geom, obs, poids):.4f}")
    print()
    print("Comparaison brut vs enrichi (§6 étape 3) :")
    for k, v in comparer_brut_vs_enrichi(V_geom, obs, poids).items():
        print(f"  {k:<10} = {v:.4f}")
    return 0


def _cmd_sensibilite(args: argparse.Namespace) -> int:
    obs = charger_observables_json(args.observables_json)
    grille = [0.0, 0.25, 0.5, 1.0]
    resultats = sensibilite(args.V_geom, obs, grille, grille, grille)
    print(tableau_sensibilite(resultats))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="pont_vpsi",
        description="Pont V_psi <-> Vacuité/Plénitude — outil de travail.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_dump = sub.add_parser("dump", help="Affiche ou écrit le Markdown source")
    p_dump.add_argument("sortie", nargs="?", default=None)
    p_dump.set_defaults(func=_cmd_dump)

    p_demo = sub.add_parser("demo", help="Démo numérique de la formule du §3")
    p_demo.add_argument(
        "-o", "--observables-json", default=None,
        help="JSON {R_holo, M_res, S_inv} ; défaut : observables de démo.",
    )
    p_demo.set_defaults(func=_cmd_demo)

    p_sens = sub.add_parser("sensibilite", help="Sensibilité de V_psi aux poids")
    p_sens.add_argument("--V-geom", type=float, default=1.0)
    p_sens.add_argument(
        "-o", "--observables-json", default=None,
        help="JSON {R_holo, M_res, S_inv} ; défaut : observables de démo.",
    )
    p_sens.set_defaults(func=_cmd_sensibilite)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
