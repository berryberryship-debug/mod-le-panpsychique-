
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
===============================================================================
pont_vpsi.py — Pont Volume subjectif (V_psi) <-> Vacuité / Plénitude
===============================================================================

Contient :
  1. Note de synthèse complète (MARKDOWN_CONTENT).
  2. Formule composite :
       V_psi = V_geom * (1 + alpha*R_holo + beta*M_res + gamma*S_inv)
  3. Verrou épistémique global.
  4. Normalisations documentées et traçables.
  5. Analyse de sensibilité aux poids.
  6. Comparaison volume brut / enrichi.
  7. CLI : dump, demo, sensibilite.

Garanties :
  - Définitions uniques.
  - Validation des valeurs finies.
  - Poids non négatifs.
  - Observables dans [0, 1].
  - Détection explicite du plafonnement.
  - Aucune prétention ontologique autorisée.

Dépendances : bibliothèque standard Python uniquement.
===============================================================================
"""

from __future__ import annotations

import argparse
import itertools
import math

from dataclasses import dataclass
from enum import Enum
from typing import Callable, Iterable, Optional


# =============================================================================
# 1. DOCUMENT SOURCE
# =============================================================================

MARKDOWN_CONTENT: str = r"""# Pont : Volume subjectif (\(V_\psi\)) ↔ Vacuité / Plénitude

**Statut** : Note de synthèse exploratoire

**Projets concernés** :
- `panpsychisme-informationnel`
- Cadre « Volume subjectif & géométrie des états vécus »
- `Le-champ-de-présence`

**Avertissement** : Ce document propose une articulation formelle entre des
grandeurs de modèles. Il ne constitue pas une preuve que \(V_\psi\) mesure
la conscience, ni que les observables de Vacuité/Plénitude sont des corrélats
directs de l'expérience vécue.

---

## 1. Rappel des deux cadres

### 1.1 Volume subjectif

Chaîne computationnelle :

\[
\text{stimulus} \rightarrow \text{jugement perceptif}
\rightarrow \text{JND} \rightarrow D_{\mathrm{subj}}
\xrightarrow{\mathcal{C}_\theta} W_\theta
\xrightarrow{\mathcal{E}} G
\xrightarrow{\mathcal{V}} V_\psi
\]

- \(D_{\mathrm{subj}}\) : matrice de dissimilarités issue de jugements
  psychophysiques.
- \(W_\theta\) : représentation relationnelle calibrée.
- \(G\) : géométrie reconstruite dans l'espace de représentation.
- \(V_\psi\) : volume d'une région dans cette géométrie.

**Distinction stricte** :

État subjectif ≠ représentation calibrée ≠ géométrie reconstruite
≠ variable physique.

### 1.2 Vacuité / Plénitude

- **Vacuité** : structure géométrique/relationnelle globale, phase,
  invariants topologiques, fidélité de Bures.
- **Plénitude** : actualisation locale, amplitude, pureté.

Ces deux notions guident la construction des modèles sans être présentées
comme des résultats démontrés par les simulations.

---

## 2. Articulation proposée

| Étape | Observable / outil | Rôle proposé |
|---|---|---|
| Construction de \(D_{\mathrm{subj}}\) ou \(W_\theta\) | Fidélité de Bures, distance de phase | Candidats de dissimilarité relationnelle |
| Géométrie \(G\) | Winding number, charge topologique, redondance holographique | Contraintes de forme et d'invariance |
| Volume \(V_\psi\) | Marge de sécurité, résistance fidélité vs pureté, score holographique | Enrichissement du volume géométrique |

Sources candidates :
- `v89_bures_fidelity2.py`
- `v53_vortex_annihilation.py`
- `v95_skyrme_soliton.py`
- `redundancy.py`
- `balayage_mmin.py`
- `predicteur_a_priori.py`

---

## 3. Formule composite provisoire

\[
V_\psi =
V_{\mathrm{geom}}(G)
\left(1+\alpha R_{\mathrm{holo}}
+\beta M_{\mathrm{res}}+\gamma S_{\mathrm{inv}}\right)
\]

avec :

- \(V_{\mathrm{geom}}(G)\) : volume calculé dans la géométrie reconstruite.
- \(R_{\mathrm{holo}}\) : score de redondance holographique normalisé.
- \(M_{\mathrm{res}}\) : marge de sécurité normalisée.
- \(S_{\mathrm{inv}}\) : stabilité des invariants.
- \(\alpha,\beta,\gamma \geq 0\) : poids à calibrer empiriquement.

Cette grandeur reste entièrement interne au modèle.

Elle combine :
1. la géométrie issue des données psychophysiques ;
2. les signatures relationnelles et de résilience issues des simulations.

---

## 4. Fichiers prioritaires

### Le-champ-de-présence

Résilience / marges :
- `05_topologie_hybride/balayage_mmin.py`
- `05_topologie_hybride/predicteur_a_priori.py`
- `05_topologie_hybride/stereomorphogenese.py`

Redondance holographique :
- `05_topologie_hybride/redundancy.py`
- `05_topologie_hybride/v13_2_holographie_PR.py`

Interface :
- `03_Le corps/04_Etendue_Interface_Topologie_Perceptive.md`
- `01. philosophie/04_Partie_III_La_Mesure.md`

### panpsychisme-informationnel

- `v53_vortex_annihilation.py`
- `v89_bures_fidelity2.py`
- `v95_skyrme_soliton.py`
- Moteurs `vacuite_holotelegraphique*`

---

## 5. Statut épistémique

| Élément | Statut |
|---|---|
| Observables individuelles | Observées numériquement dans leurs modèles respectifs |
| Combinaison en \(V_\psi\) enrichi | Hypothèse opérationnelle provisoire |
| Lien avec l'expérience phénoménale vécue | Non démontré |

---

## 6. Prochaines étapes

1. Calculer les observables depuis les sorties existantes.
2. Tester la sensibilité de \(V_\psi\) aux poids.
3. Comparer les volumes bruts et enrichis.
4. Documenter les limites de chaque transfert d'observable.
5. Calibrer les poids sur des données indépendantes.
6. Tester la robustesse hors échantillon.

---

*Toute utilisation ultérieure doit conserver la séparation stricte entre
grandeur de modèle et prétention ontologique.*
"""


# =============================================================================
# 2. GARDE ÉPISTÉMIQUE
# =============================================================================

class PretentionOntologiqueVerrouillee(NotImplementedError):
    """Levée si une interprétation ontologique est tentée."""


PRETENTION_ONTOLOGIQUE_AUTORISEE: bool = False


def _verifier_invariant_epistemique() -> None:
    """Verrou global appliqué aux fonctions de calcul de volume."""

    if PRETENTION_ONTOLOGIQUE_AUTORISEE:
        raise PretentionOntologiqueVerrouillee(
            "V_psi est une grandeur interne au modèle. "
            "Aucun lien démontré avec l'expérience phénoménale vécue."
        )


def refuser_pretention_ontologique() -> None:
    """Refus explicite de toute prétention ontologique."""

    raise PretentionOntologiqueVerrouillee(
        "Interprétation ontologique refusée par conception. "
        "V_psi reste strictement interne au modèle."
    )


# =============================================================================
# 3. VALIDATION NUMÉRIQUE
# =============================================================================

def _verifier_fini(nom: str, valeur: float) -> None:
    """Refuse les valeurs NaN et infinies."""

    try:
        valeur = float(valeur)
    except (TypeError, ValueError, OverflowError) as erreur:
        raise ValueError(
            f"{nom} doit être une valeur numérique finie."
        ) from erreur

    if not math.isfinite(valeur):
        raise ValueError(
            f"{nom} doit être fini, valeur reçue : {valeur}"
        )


# =============================================================================
# 4. NORMALISATIONS ET TRAÇABILITÉ
# =============================================================================

class MethodeNormalisation(str, Enum):
    MINMAX = "minmax"
    SIGMOID = "sigmoid"
    IDENTITE = "identite"
    PERSONNALISEE = "personnalisee"


@dataclass(frozen=True)
class MetaNormalisation:
    """Métadonnées de calibration d'une observable."""

    methode: MethodeNormalisation
    lo: Optional[float] = None
    hi: Optional[float] = None
    pente: Optional[float] = None
    source: str = ""

    def __post_init__(self) -> None:

        if not isinstance(self.methode, MethodeNormalisation):
            raise ValueError("Méthode de normalisation invalide.")

        if self.methode is MethodeNormalisation.MINMAX:

            if self.lo is None or self.hi is None:
                raise ValueError(
                    "MINMAX exige les bornes lo et hi."
                )

            _verifier_fini("lo", self.lo)
            _verifier_fini("hi", self.hi)

            if self.hi <= self.lo:
                raise ValueError(
                    "hi doit être strictement supérieur à lo."
                )

        if self.methode is MethodeNormalisation.SIGMOID:

            if self.pente is None:
                raise ValueError(
                    "SIGMOID exige une pente."
                )

            _verifier_fini("pente", self.pente)

    def resume(self) -> str:

        if self.methode is MethodeNormalisation.MINMAX:
            return (
                f"minmax[{self.lo}, {self.hi}] "
                f"<- {self.source}"
            )

        if self.methode is MethodeNormalisation.SIGMOID:
            return (
                f"sigmoid(pente={self.pente}) "
                f"<- {self.source}"
            )

        if self.methode is MethodeNormalisation.IDENTITE:
            return f"identité <- {self.source}"

        return f"personnalisée <- {self.source}"


def normaliser_minmax(
    x: float,
    lo: float,
    hi: float,
) -> float:
    """Normalisation min-max bornée dans [0, 1]."""

    _verifier_fini("x", x)
    _verifier_fini("lo", lo)
    _verifier_fini("hi", hi)

    if hi <= lo:
        raise ValueError(
            f"Intervalle invalide : [{lo}, {hi}]"
        )

    return max(
        0.0,
        min(1.0, (x - lo) / (hi - lo))
    )


def normaliser_sigmoid(
    x: float,
    pente: float = 1.0,
) -> float:
    """Normalisation logistique stable numériquement."""

    _verifier_fini("x", x)
    _verifier_fini("pente", pente)

    z = pente * x

    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))

    ez = math.exp(z)
    return ez / (1.0 + ez)


Normaliseur = Callable[[float], float]


# =============================================================================
# 5. POIDS DE LA FORMULE
# =============================================================================

@dataclass(frozen=True)
class PoidsVpsi:
    """Poids non négatifs de la formule composite."""

    alpha: float = 0.0
    beta: float = 0.0
    gamma: float = 0.0

    def __post_init__(self) -> None:

        for nom in ("alpha", "beta", "gamma"):

            valeur = getattr(self, nom)

            _verifier_fini(nom, valeur)

            if valeur < 0:
                raise ValueError(
                    f"{nom} doit être >= 0, reçu {valeur}"
                )


# =============================================================================
# 6. OBSERVABLES D'ENRICHISSEMENT
# =============================================================================

@dataclass(frozen=True)
class ObservablesEnrichissement:
    """
    Observables normalisées :

        R_holo : redondance holographique
        M_res  : marge de résilience
        S_inv  : stabilité des invariants

    Chaque observable doit appartenir à [0, 1].
    """

    R_holo: float
    M_res: float
    S_inv: float

    meta_R_holo: Optional[MetaNormalisation] = None
    meta_M_res: Optional[MetaNormalisation] = None
    meta_S_inv: Optional[MetaNormalisation] = None

    def __post_init__(self) -> None:

        for nom in ("R_holo", "M_res", "S_inv"):

            valeur = getattr(self, nom)

            _verifier_fini(nom, valeur)

            if not 0.0 <= valeur <= 1.0:
                raise ValueError(
                    f"{nom} doit être dans [0, 1], "
                    f"reçu {valeur}"
                )

        for nom in (
            "meta_R_holo",
            "meta_M_res",
            "meta_S_inv",
        ):

            meta = getattr(self, nom)

            if meta is not None and not isinstance(
                meta, MetaNormalisation
            ):
                raise TypeError(
                    f"{nom} doit être MetaNormalisation ou None."
                )

    def trace_calibration(self) -> str:
        """Résumé lisible des normalisations."""

        lignes = []

        for nom, meta in (
            ("R_holo", self.meta_R_holo),
            ("M_res", self.meta_M_res),
            ("S_inv", self.meta_S_inv),
        ):

            if meta is None:
                lignes.append(
                    f"  {nom}: (pas de métadonnée)"
                )
            else:
                lignes.append(
                    f"  {nom}: {meta.resume()}"
                )

        return "\n".join(lignes)


# =============================================================================
# 7. VALIDATION DES BORNES D'ENRICHISSEMENT
# =============================================================================

def _valider_bornes(
    bornes: Optional[tuple[float, float]],
) -> None:

    if bornes is None:
        return

    if not isinstance(bornes, tuple) or len(bornes) != 2:
        raise ValueError(
            "Les bornes doivent être un tuple (lo, hi) ou None."
        )

    lo, hi = bornes

    _verifier_fini("borne inférieure", lo)
    _verifier_fini("borne supérieure", hi)

    if not (0.0 < lo <= hi):
        raise ValueError(
            f"Bornes d'enrichissement invalides : {bornes}"
        )


# =============================================================================
# 8. FORMULE COMPOSITE V_PSI
# =============================================================================

def volume_subjectif_enrichi(
    V_geom: float,
    obs: ObservablesEnrichissement,
    poids: PoidsVpsi = PoidsVpsi(),
    *,
    borne_enrichissement: Optional[
        tuple[float, float]
    ] = (1.0, 10.0),
) -> tuple[float, bool]:
    """
    Calcule :

        V_psi = V_geom * (
            1 + alpha*R_holo
              + beta*M_res
              + gamma*S_inv
        )

    Retour :
        (V_psi, plafonne)
    """

    _verifier_invariant_epistemique()

    _verifier_fini("V_geom", V_geom)

    if V_geom < 0:
        raise ValueError(
            f"V_geom doit être >= 0, reçu {V_geom}"
        )

    if not isinstance(obs, ObservablesEnrichissement):
        raise TypeError("obs doit être ObservablesEnrichissement.")

    if not isinstance(poids, PoidsVpsi):
        raise TypeError("poids doit être PoidsVpsi.")

    _valider_bornes(borne_enrichissement)

    enrichissement_brut = (
        1.0
        + poids.alpha * obs.R_holo
        + poids.beta * obs.M_res
        + poids.gamma * obs.S_inv
    )

    _verifier_fini(
        "enrichissement_brut",
        enrichissement_brut
    )

    plafonne = False
    enrichissement = enrichissement_brut

    if borne_enrichissement is not None:

        lo, hi = borne_enrichissement

        if (
            enrichissement_brut < lo
            or enrichissement_brut > hi
        ):
            plafonne = True

        enrichissement = max(
            lo,
            min(hi, enrichissement_brut)
        )

    resultat = V_geom * enrichissement

    _verifier_fini("V_psi", resultat)

    return resultat, plafonne


def volume_subjectif_brut(V_geom: float) -> float:
    """Volume géométrique sans enrichissement."""

    _verifier_invariant_epistemique()

    _verifier_fini("V_geom", V_geom)

    if V_geom < 0:
        raise ValueError(
            f"V_geom doit être >= 0, reçu {V_geom}"
        )

    return V_geom


# =============================================================================
# 9. ANALYSE DE SENSIBILITÉ
# =============================================================================

@dataclass(frozen=True)
class ResultatSensibilite:

    poids: PoidsVpsi
    V_psi: float
    ecart_relatif: float
    plafonne: bool = False


def sensibilite(
    V_geom: float,
    obs: ObservablesEnrichissement,
    grille_alpha: Iterable[float],
    grille_beta: Iterable[float],
    grille_gamma: Iterable[float],
    *,
    borne_enrichissement: Optional[
        tuple[float, float]
    ] = (1.0, 10.0),
) -> list[ResultatSensibilite]:
    """
    Balaye les combinaisons alpha, beta, gamma.

    L'écart relatif est défini par :

        (V_psi - V_geom) / V_geom
    """

    _verifier_invariant_epistemique()

    _verifier_fini("V_geom", V_geom)

    if V_geom <= 0:
        raise ValueError(
            "La sensibilité relative exige V_geom > 0."
        )

    if not isinstance(obs, ObservablesEnrichissement):
        raise TypeError("obs doit être ObservablesEnrichissement.")

    _valider_bornes(borne_enrichissement)

    # Matérialisation pour garantir un balayage reproductible.
    grille_alpha = tuple(grille_alpha)
    grille_beta = tuple(grille_beta)
    grille_gamma = tuple(grille_gamma)

    for nom, grille in (
        ("alpha", grille_alpha),
        ("beta", grille_beta),
        ("gamma", grille_gamma),
    ):

        if not grille:
            raise ValueError(
                f"La grille {nom} ne peut pas être vide."
            )

        for valeur in grille:
            _verifier_fini(f"grille {nom}", valeur)

    resultats = []

    for a, b, g in itertools.product(
        grille_alpha,
        grille_beta,
        grille_gamma,
    ):

        poids = PoidsVpsi(
            alpha=a,
            beta=b,
            gamma=g,
        )

        volume, plafonne = volume_subjectif_enrichi(
            V_geom,
            obs,
            poids,
            borne_enrichissement=borne_enrichissement,
        )

        ecart = (volume - V_geom) / V_geom

        resultats.append(
            ResultatSensibilite(
                poids=poids,
                V_psi=volume,
                ecart_relatif=ecart,
                plafonne=plafonne,
            )
        )

    return resultats


def tableau_sensibilite(
    resultats: list[ResultatSensibilite],
) -> str:
    """Produit un tableau texte trié par écart relatif."""

    lignes = [
        "alpha  beta   gamma  | V_psi       | Δ relatif  | plafonné",
        "-" * 66,
    ]

    for resultat in sorted(
        resultats,
        key=lambda r: r.ecart_relatif,
    ):

        flag = "oui" if resultat.plafonne else "non"

        lignes.append(
            f"{resultat.poids.alpha:>5.2f}  "
            f"{resultat.poids.beta:>5.2f}  "
            f"{resultat.poids.gamma:>5.2f}  "
            f"| {resultat.V_psi:>10.4f} "
            f"| {resultat.ecart_relatif:>+9.2%} "
            f"| {flag}"
        )

    return "\n".join(lignes)


# =============================================================================
# 10. COMPARATEUR BRUT VS ENRICHI
# =============================================================================

def comparer_brut_vs_enrichi(
    V_geom: float,
    obs: ObservablesEnrichissement,
    poids: PoidsVpsi = PoidsVpsi(),
    *,
    borne_enrichissement: Optional[
        tuple[float, float]
    ] = (1.0, 10.0),
) -> dict[str, float | bool]:
    """Compare le volume brut et le volume enrichi."""

    brut = volume_subjectif_brut(V_geom)

    enrichi, plafonne = volume_subjectif_enrichi(
        V_geom,
        obs,
        poids,
        borne_enrichissement=borne_enrichissement,
    )

    return {
        "V_brut": brut,
        "V_enrichi": enrichi,
        "ratio": enrichi / brut if brut else float("nan"),
        "plafonne": plafonne,
    }


# =============================================================================
# 11. CLI — DUMP
# =============================================================================

def _cmd_dump(args: argparse.Namespace) -> int:

    if args.sortie is None:

        print(MARKDOWN_CONTENT)

    else:

        with open(
            args.sortie,
            "w",
            encoding="utf-8",
        ) as fichier:

            fichier.write(MARKDOWN_CONTENT)

        print(f"Écrit : {args.sortie}")

    return 0


# =============================================================================
# 12. CLI — DÉMONSTRATION
# =============================================================================

def _cmd_demo(args: argparse.Namespace) -> int:

    meta_r = MetaNormalisation(
        methode=MethodeNormalisation.MINMAX,
        lo=0.5,
        hi=0.9,
        source="redundancy.py::precision_locale_globale",
    )

    meta_m = MetaNormalisation(
        methode=MethodeNormalisation.MINMAX,
        lo=0.0,
        hi=1.2,
        source="balayage_mmin.py::m_min",
    )

    meta_s = MetaNormalisation(
        methode=MethodeNormalisation.IDENTITE,
        source="v89_bures_fidelity2.py::ratio_fidelite_purete",
    )

    obs = ObservablesEnrichissement(
        R_holo=0.7,
        M_res=0.4,
        S_inv=0.9,
        meta_R_holo=meta_r,
        meta_M_res=meta_m,
        meta_S_inv=meta_s,
    )

    poids = PoidsVpsi(
        alpha=0.5,
        beta=0.3,
        gamma=0.2,
    )

    V_geom = 1.0

    print("=" * 66)
    print("PONT V_PSI — DÉMONSTRATION")
    print("=" * 66)

    print(
        "Observables : "
        "R_holo=0.7, M_res=0.4, S_inv=0.9"
    )

    print("\nTrace de calibration :")
    print(obs.trace_calibration())

    print("\nPoids :")
    print(poids)

    print("\nRésultats :")

    print(
        f"V_brut = "
        f"{volume_subjectif_brut(V_geom):.4f}"
    )

    enrichi, plafonne = volume_subjectif_enrichi(
        V_geom,
        obs,
        poids,
    )

    print(
        f"V_enrichi = {enrichi:.4f} "
        f"(plafonné : {'oui' if plafonne else 'non'})"
    )

    print("\nComparaison brut / enrichi :")

    comparaison = comparer_brut_vs_enrichi(
        V_geom,
        obs,
        poids,
    )

    for cle, valeur in comparaison.items():
        print(f"  {cle:<12} = {valeur}")

    print("\n" + "=" * 66)

    return 0


# =============================================================================
# 13. CLI — SENSIBILITÉ
# =============================================================================

def _cmd_sensibilite(args: argparse.Namespace) -> int:

    obs = ObservablesEnrichissement(
        R_holo=0.7,
        M_res=0.4,
        S_inv=0.9,
    )

    grille = [
        0.0,
        0.25,
        0.5,
        1.0,
        2.0,
        4.0,
    ]

    resultats = sensibilite(
        args.V_geom,
        obs,
        grille,
        grille,
        grille,
        borne_enrichissement=(1.0, 10.0),
    )

    print(tableau_sensibilite(resultats))

    n_plafonnes = sum(
        resultat.plafonne
        for resultat in resultats
    )

    print(
        f"\n{n_plafonnes}/{len(resultats)} "
        "points ont été plafonnés."
    )

    return 0


# =============================================================================
# 14. POINT D'ENTRÉE
# =============================================================================

def main(
    argv: Optional[list[str]] = None,
) -> int:

    parser = argparse.ArgumentParser(
        prog="pont_vpsi",
        description=(
            "Pont V_psi <-> Vacuité/Plénitude "
            "— outil de travail exploratoire."
        ),
    )

    sub = parser.add_subparsers(
        dest="cmd",
        required=True,
    )

    # dump
    p_dump = sub.add_parser(
        "dump",
        help="Affiche ou écrit le Markdown source.",
    )

    p_dump.add_argument(
        "sortie",
        nargs="?",
        default=None,
    )

    p_dump.set_defaults(func=_cmd_dump)

    # demo
    p_demo = sub.add_parser(
        "demo",
        help="Démonstration numérique de la formule.",
    )

    p_demo.set_defaults(func=_cmd_demo)

    # sensibilite
    p_sens = sub.add_parser(
        "sensibilite",
        help="Analyse de sensibilité aux poids.",
    )

    p_sens.add_argument(
        "--V-geom",
        type=float,
        default=1.0,
    )

    p_sens.set_defaults(func=_cmd_sensibilite)

    args = parser.parse_args(argv)

    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
