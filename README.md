# Timing du S&P 500 par Machine Learning

**Peut-on battre le buy & hold sur le SPY, après coûts, avec un modèle de ML qui décide chaque soir d'être investi ou en cash le lendemain ?**

Projet de fin d'études d'école d'ingénieurs (ESME Sudria) sur les stratégies de trading avec des outils de ML et d'IA. Ce dépôt contient le backtest de mi-projet : le code, les résultats chiffrés et les graphiques.

## La stratégie testée

- **Actif** : SPY (ETF qui réplique le S&P 500), long ou cash, pas de vente à découvert, cash rémunéré à 0 %.
- **Décision** à la clôture du jour *t*, **exécution** à l'ouverture de *t+1*. Le rendement capté est donc `O(t+2) / O(t+1) − 1`.
- **Coûts** : 5 points de base (0,05 %) à chaque changement de position.
- **21 variables** connues à la clôture : rendements passés, momentum (5 à 250 jours), distance aux moyennes mobiles 50/200 jours, volatilités, RSI 14, gap, amplitude intraday, VIX et prime de variance.
- **Modèles** : régression logistique L2 et gradient boosting (`HistGradientBoostingClassifier`), investis si la probabilité de hausse dépasse 0,5.
- **Références**, sur la même période et avec les mêmes coûts : buy & hold, règle de tendance SMA 200, et un modèle de série temporelle AR(1)-GARCH(1,1) (investi si le rendement prévu est > 0).

## Protocole

| Période | Dates | Rôle |
|---|---|---|
| Entraînement | 2001 → 2014 | apprentissage |
| Validation | 2015 → 2018 | choix des hyperparamètres (AUC, 4 réglages par modèle) |
| Test | 02/01/2019 → 25/11/2026 (1 987 séances) | évaluation finale, jamais utilisée avant |

Garde-fous contre les fuites d'information : découpage chronologique, réentraînement annuel en fenêtre croissante (walk-forward), embargo de 2 jours entre apprentissage et prédiction, normalisation à l'intérieur du pipeline, seuil de 0,5 fixé à l'avance, et un test qui recalcule les variables sur des données tronquées pour vérifier qu'elles n'utilisent pas le futur.

## Résultats sur la période de test

| Stratégie | Rendement total | Rendement annuel | Sharpe | Drawdown max | Rotations / an | Exposition |
|---|---:|---:|---:|---:|---:|---:|
| Buy & Hold | +230 % | 16,4 % | 0,92 | −32,0 % | 0,1 | 100 % |
| Tendance SMA 200 | +117 % | 10,3 % | 0,83 | −20,1 % | 5,3 | 82 % |
| Gradient Boosting | +134 % | 11,4 % | 0,71 | −31,0 % | 33,4 | 85 % |
| Régression logistique | +175 % | 13,7 % | 0,82 | −31,0 % | 8,0 | 96 % |
| AR(1)-GARCH(1,1) | +237 % | 16,6 % | 0,97 | −30,1 % | 19,2 | 96 % |

![Valeur des stratégies sur la période de test](figures/equity_test.png)

Ce qu'il faut en retenir :

- **Aucun modèle de ML ne bat le buy & hold.** Leur AUC sur le test est de 0,502 (logit) et 0,504 (gradient boosting), soit à peine mieux que le hasard. Leur précision (54 à 55 %) est même un peu inférieure à celle de la règle « toujours investi » (56,1 %).
- **L'écart n'est pas significatif pour la plupart des stratégies.** L'intervalle de confiance à 90 % (bootstrap) de l'écart de Sharpe avec le buy & hold contient 0 pour le logit [−0,23 ; 0,02] et pour l'AR(1)-GARCH(1,1) [−0,14 ; 0,24]. Pour le gradient boosting, il est entièrement négatif.
- **Les coûts pèsent sur les stratégies qui tradent souvent** : le Sharpe du gradient boosting passe de 0,81 sans coûts à 0,42 à 20 pb.
- La règle SMA 200 ne bat pas le buy & hold en Sharpe, mais elle réduit nettement le drawdown maximal (−20 % contre −32 %).

Le détail est dans le notebook et dans le dossier `results/` (métriques, grille de validation, bootstrap, sensibilité aux coûts, robustesse sur QQQ, IWM et EFA, rendements annuels, importance des variables).

## Lancer le projet

```bash
pip install -r requirements.txt
python run_notebook.py
```

Ou ouvrir `projet13_backtest.ipynb` dans Jupyter et tout exécuter. Toutes les hypothèses (dates, coûts, seuil, embargo…) sont regroupées dans la cellule « Paramètres ».

**Données** : elles ne sont pas incluses dans ce dépôt. Au premier lancement, le notebook les télécharge depuis Yahoo Finance avec `yfinance` et les met en cache dans `data/`. Les chiffres peuvent légèrement varier si Yahoo corrige ses séries historiques.

## Contenu du dépôt

| Fichier | Contenu |
|---|---|
| `projet13_backtest.ipynb` | le backtest complet, avec ses sorties |
| `run_notebook.py` | exécute le notebook de bout en bout |
| `requirements.txt` | versions des bibliothèques testées (Python 3.12) |
| `results/` | tableaux de résultats (CSV) |
| `figures/` | graphiques (PNG) |

Projet pédagogique : ce n'est pas un conseil en investissement.
