#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pont_vpsi.py — Pont Volume subjectif (V_psi) <-> Vacuité / Plénitude.

Contient :
  1. La note de synthèse complète (MARKDOWN_CONTENT).
  2. L'implémentation de la formule composite du §3 :
         V_psi = V_geom * (1 + alpha*R_holo + beta*M_res + gamma*S_inv)
  3. Des gardes épistémiques : la prétention ontologique est verrouillée.
  4. Une analyse de sensibilité aux poids (étape 2 du §6).
  5. Une CLI : `dump`, `demo`, `sensibilite`.

Améliorations (relecture technique) :
  - Verrou épistémique propagé aussi sur volume_subjectif_brut().
  - Détection explicite du plafonnement dans l'analyse de sensibilité.
  - Traçabilité des normalisations (méthode + bornes) dans ObservablesEnrichissement.

Aucune dépendance externe.
"""

from __future__ import annotations

import argparse
import itertools
import math
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Iterable, Mapping, Optional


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
# 2. Garde épistémique (§5) — renforcée
# ---------------------------------------------------------------------------

class PretentionOntologiqueVerrouillee(NotImplementedError):
    """Levée si l'on tente de faire porter une prétention ontologique à V_psi."""


PRETENTION_ONTOLOGIQUE_AUTORISEE: bool = False
"""Verrou global. Laisser à False. Le code refuse de s'exécuter autrement."""


def _verifier_invariant_epistemique() -> None:
    """Filet de sécurité unique, appelé par toutes les fonctions de volume."""
    if PRETENTION_ONTOLOGIQUE_AUTORISEE:
        raise PretentionOntologiqueVerrouillee(
            "V_psi est une grandeur interne au modèle. "
            "Aucun lien démontré avec l'expérience phénoménale vécue (§5)."
        )


def refuser_pretention_ontologique() -> None:
    """API explicite pour interdire toute interprétation ontologique."""
    raise PretentionOntologiqueVerrouillee(
        "Interprétation ontologique refusée par conception. "
        "V_psi reste strictement interne au modèle."
    )


# ---------------------------------------------------------------------------
# 3. Normalisations documentées + traçabilité (§3)
# ---------------------------------------------------------------------------

class MethodeNormalisation(str, Enum):
    MINMAX = "minmax"
    SIGMOID = "sigmoid"
    IDENTITE = "identite"          # déjà dans [0, 1]
    PERSONNALISEE = "personnalisee"


@dataclass(frozen=True)
class MetaNormalisation:
    """Trace de calibration pour une observable."""
    methode: MethodeNormalisation
    lo: Optional[float] = None     # utilisé pour minmax
    hi: Optional[float] = None
    pente: Optional[float] = None  # utilisé pour sigmoid
    source: str = ""               # ex. "balayage_mmin.py::m_min"

    def resume(self) -> str:
        if self.methode is MethodeNormalisation.MINMAX:
            return f"minmax[{self.lo}, {self.hi}] ← {self.source}"
        if self.methode is MethodeNormalisation.SIGMOID:
            return f"sigmoid(pente={self.pente}) ← {self.source}"
        if self.methode is MethodeNormalisation.IDENTITE:
            return f"identité ← {self.source}"
        return f"personnalisée ← {self.source}"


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
    """
    Les trois observables normalisées dans [0, 1]
    + métadonnées de calibration pour la traçabilité.
    """
    R_holo: float
    M_res: float
    S_inv: float
    meta_R_holo: Optional[MetaNormalisation] = None
    meta_M_res: Optional[MetaNormalisation] = None
    meta_S_inv: Optional[MetaNormalisation] = None

    def __post_init__(self) -> None:
        for nom in ("R_holo", "M_res", "S_inv"):
            v = getattr(self, nom)
            if not (0.0 <= v <= 1.0):
                raise ValueError(f"{nom} doit être dans [0, 1], reçu {v}")

    def trace_calibration(self) -> str:
        """Résumé lisible des normalisations utilisées."""
        lignes = []
        for nom, meta in (
            ("R_holo", self.meta_R_holo),
            ("M_res", self.meta_M_res),
            ("S_inv", self.meta_S_inv),
        ):
            if meta is None:
                lignes.append(f"  {nom}: (pas de métadonnée)")
            else:
                lignes.append(f"  {nom}: {meta.resume()}")
        return "\n".join(lignes)


def volume_subjectif_enrichi(
    V_geom: float,
    obs: ObservablesEnrichissement,
    poids: PoidsVpsi = PoidsVpsi(),
    *,
    borne_enrichissement: tuple[float, float] | None = (1.0, 10.0),
) -> tuple[float, bool]:
    """V_psi = V_geom * (1 + alpha*R_holo + beta*M_res + gamma*S_inv).

    Returns
    -------
    (V_psi, plafonne)
        V_psi          : grandeur interne au modèle
        plafonne       : True si le facteur d'enrichissement a été borné
    """
    _verifier_invariant_epistemique()

    if V_geom < 0:
        raise ValueError(f"V_geom doit être >= 0, reçu {V_geom}")

    enrichissement_brut = (
        1.0
        + poids.alpha * obs.R_holo
        + poids.beta * obs.M_res
        + poids.gamma * obs.S_inv
    )

    plafonne = False
    enrichissement = enrichissement_brut

    if borne_enrichissement is not None:
        lo, hi = borne_enrichissement
        if not (0.0 < lo <= hi):
            raise ValueError(f"borne_enrichissement invalide : {borne_enrichissement}")
        if enrichissement_brut < lo or enrichissement_brut > hi:
            plafonne = True
        enrichissement = max(lo, min(hi, enrichissement_brut))

    return V_geom * enrichissement, plafonne


def volume_subjectif_brut(V_geom: float) -> float:
    """V_psi sans enrichissement (équivalent à poids = 0).

    Le verrou épistémique est également appliqué ici
    pour uniformiser le filet de sécurité.
    """
    _verifier_invariant_epistemique()
    if V_geom < 0:
        raise ValueError(f"V_geom doit être >= 0, reçu {V_geom}")
    return V_geom


# ---------------------------------------------------------------------------
# 5. Analyse de sensibilité (étape 2 du §6) — avec détection de plafond
# ---------------------------------------------------------------------------

@dataclass
class ResultatSensibilite:
    poids: PoidsVpsi
    V_psi: float
    ecart_relatif: float          # (V_psi - V_geom) / V_geom
    plafonne: bool = False        # True si borne_enrichissement a été active


def sensibilite(
    V_geom: float,
    obs: ObservablesEnrichissement,
    grille_alpha: Iterable[float],
    grille_beta: Iterable[float],
    grille_gamma: Iterable[float],
    *,
    borne_enrichissement: tuple[float, float] | None = (1.0, 10.0),
) -> list[ResultatSensibilite]:
    """Balaye la grille (alpha, beta, gamma) et renvoie V_psi pour chaque point.

    Le booléen `plafonne` indique si le facteur d'enrichissement a été
    saturé par `borne_enrichissement`.
    """
    if V_geom <= 0:
        raise ValueError("La sensibilité relative exige V_geom > 0")

    resultats: list[ResultatSensibilite] = []
    for a, b, g in itertools.product(grille_alpha, grille_beta, grille_gamma):
        p = PoidsVpsi(alpha=a, beta=b, gamma=g)
        v, plafonne = volume_subjectif_enrichi(
            V_geom, obs, p, borne_enrichissement=borne_enrichissement
        )
        resultats.append(
            ResultatSensibilite(
                poids=p,
                V_psi=v,
                ecart_relatif=(v - V_geom) / V_geom,
                plafonne=plafonne,
            )
        )
    return resultats


def tableau_sensibilite(resultats: list[ResultatSensibilite]) -> str:
    """Rend la sensibilité en tableau texte trié par écart croissant."""
    lignes = ["alpha  beta   gamma  | V_psi       | Δ relatif  | plafonné"]
    lignes.append("-" * 62)
    for r in sorted(resultats, key=lambda r: r.ecart_relatif):
        flag = "oui" if r.plafonne else "non"
        lignes.append(
            f"{r.poids.alpha:>5.2f}  {r.poids.beta:>5.2f}  {r.poids.gamma:>5.2f}"
            f"  | {r.V_psi:>10.4f} | {r.ecart_relatif:>+9.2%} | {flag}"
        )
    return "\n".join(lignes)


# ---------------------------------------------------------------------------
# 6. Comparateur étape 3 (§6) : brut vs enrichi
# ---------------------------------------------------------------------------

def comparer_brut_vs_enrichi(
    V_geom: float,
    obs: ObservablesEnrichissement,
    poids: PoidsVpsi = PoidsVpsi(),
    *,
    borne_enrichissement: tuple[float, float] | None = (1.0, 10.0),
) -> dict[str, float | bool]:
    """Renvoie les deux volumes, leur rapport et l'indicateur de plafond."""
    brut = volume_subjectif_brut(V_geom)
    enrichi, plafonne = volume_subjectif_enrichi(
        V_geom, obs, poids, borne_enrichissement=borne_enrichissement
    )
    return {
        "V_brut": brut,
        "V_enrichi": enrichi,
        "ratio": enrichi / brut if brut else float("nan"),
        "plafonne": plafonne,
    }


# ---------------------------------------------------------------------------
# 7. CLI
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
    # Exemple avec métadonnées de normalisation (traçabilité)
    meta_r = MetaNormalisation(
        methode=MethodeNormalisation.MINMAX,
        lo=0.5, hi=0.9,
        source="redundancy.py::precision_locale_globale",
    )
    meta_m = MetaNormalisation(
        methode=MethodeNormalisation.MINMAX,
        lo=0.0, hi=1.2,
        source="balayage_mmin.py::m_min",
    )
    meta_s = MetaNormalisation(
        methode=MethodeNormalisation.IDENTITE,
        source="v89_bures_fidelity2.py::ratio_fidelite_purete",
    )

    obs = ObservablesEnrichissement(
        R_holo=0.7, M_res=0.4, S_inv=0.9,
        meta_R_holo=meta_r,
        meta_M_res=meta_m,
        meta_S_inv=meta_s,
    )
    poids = PoidsVpsi(alpha=0.5, beta=0.3, gamma=0.2)
    V_geom = 1.0

    print("Observables : R_holo=0.7, M_res=0.4, S_inv=0.9")
    print("Trace de calibration :")
    print(obs.trace_calibration())
    print()
    print(f"Poids       : alpha=0.5, beta=0.3, gamma=0.2")
    print()
    print(f"V_brut     = {volume_subjectif_brut(V_geom):.4f}")
    v_enr, plaf = volume_subjectif_enrichi(V_geom, obs, poids)
    print(f"V_enrichi  = {v_enr:.4f}   (plafonné : {'oui' if plaf else 'non'})")
    print()
    print("Comparaison brut vs enrichi (§6 étape 3) :")
    for k, v in comparer_brut_vs_enrichi(V_geom, obs, poids).items():
        print(f"  {k:<10} = {v}")
    return 0


def _cmd_sensibilite(args: argparse.Namespace) -> int:
    obs = ObservablesEnrichissement(R_holo=0.7, M_res=0.4, S_inv=0.9)
    grille = [0.0, 0.25, 0.5, 1.0, 2.0, 4.0]   # grille élargie pour illustrer le plafond
    resultats = sensibilite(
        args.V_geom, obs, grille, grille, grille,
        borne_enrichissement=(1.0, 10.0),
    )
    print(tableau_sensibilite(resultats))
    n_plaf = sum(1 for r in resultats if r.plafonne)
    print(f"\n{n_plaf}/{len(resultats)} points ont été plafonnés.")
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
    p_demo.set_defaults(func=_cmd_demo)

    p_sens = sub.add_parser("sensibilite", help="Sensibilité de V_psi aux poids")
    p_sens.add_argument("--V-geom", type=float, default=1.0)
    p_sens.set_defaults(func=_cmd_sensibilite)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
