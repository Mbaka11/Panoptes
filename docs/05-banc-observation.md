# Panoptes · Cahier des charges du banc d’observation

## Expérience à reproduire

Sur une table, filmer un jouet roulant qui passe derrière un écran opaque. Comparer les images de Webots et celles de la caméra USB sur une même interface. Utiliser le niveau de gris moyen de chaque image comme premier diagnostic de la chaîne vidéo. Ce nombre de 0 à 255 dépend de l’éclairage et des réglages de la caméra.

## Architecture logicielle proposée

~~~mermaid
flowchart LR
  W[Webots] --> A[Caméra virtuelle]
  W --> B[Vue générale]
  U[Webcam USB] --> C[Adaptateur UVC à développer]
  A --> D[Image RGB et horodatage]
  C --> D
  D --> E[Diagnostic image]
  E --> F[Interface locale]
  D --> F
  B --> F
  D --> G[Journal de mesures à développer]
~~~

Le diagnostic reçoit seulement les pixels. Le numéro de séquence et le temps servent à présenter les résultats. Webots fournit les deux vues dans une réponse commune. La première version physique utilisera une seule caméra. L’interface devra alors masquer la vue générale et afficher la source active.

## Plan physique proposé



```mermaid
flowchart TB
  subgraph Bureau
    T[Mini trépied lesté] --- C[Caméra USB]
    P[Plateau repéré] --- M[Maquette]
    P --- G[Mire grise]
    D[Lampe LED fixe]
  end
  C -->|USB| PC[Phase A · PC Windows]
  C -.->|USB| JE[Phase B · Jetson]
  PC --> S1[SSD interne]
  JE -.-> S2[SSD NVMe]
  X[Prise secteur protégée] --> PC
  X --> D
  X -.-> JE
```


Les phases A et B utilisent successivement la même caméra. Commencer avec le PC Windows existant. Envisager la carte embarquée une fois les essais sur PC réussis et le besoin de fonctionnement autonome confirmé.

## Préparation du montage

1. Essayer une webcam déjà disponible sur le PC. Vérifier les modes vidéo et les réglages accessibles via le pilote.
2. Sur un plateau de départ de 60 × 40 cm, placer un jouet, un écran amovible et une mire grise mate en bord de champ. Le carton-plume convient à cette maquette.
3. Fixer la webcam sur un trépied compatible. Garder les bords du plateau visibles. Lester le pied et attacher le câble avec du mou. Marquer les positions au ruban.
4. Installer la lampe sur le côté avec son alimentation. Brancher la webcam directement au PC par USB. Pour la phase B, vérifier le bloc secteur du kit, le refroidissement, le stockage et la compatibilité Linux de la caméra.
5. Photographier le montage. Relever la distance caméra-plateau, la hauteur et les réglages d’exposition, gain, balance des blancs et mise au point. Les cotes définitives dépendent de la caméra retenue.

## Nomenclature avant achat

Hypothèse de 1 000 CAD maximum, taxes et livraison comprises. Les montants sont des plafonds de planification à confronter à des devis. Déduire les pièces déjà disponibles.

| Article | Phase | Plafond (CAD) |
|---|---|---:|
| Caméra USB UVC | A | 120 |
| Mini trépied | A | 40 |
| Câble USB et attaches | A | 20 |
| Matériaux de maquette et plateau | A | 60 |
| Lampe LED fixe | A | 50 |
| Mire grise | A | 40 |
| Kit Jetson | B | 450 |
| SSD NVMe | B | 90 |
| Réserve | A/B | 130 |
| **Total** | | **1000** |


Total de 330 CAD pour le banc de bureau et de 540 CAD pour la phase embarquée optionnelle, avec 130 CAD de réserve. Vérifier le filetage du trépied, la longueur du câble de données USB, la disponibilité des réglages manuels et le contenu exact du kit avant commande.

## Réception

| Essai | Vérification | État |
|---|---|---|
| V1 | Les deux images de 640 × 360 proviennent du même pas et portent un numéro commun | Contrôlé dans Webots |
| V2 | Le temps simulé avance de 50 ms par numéro de séquence | Contrôlé sur deux observations |
| V3 | Le gris moyen avant compression diffère de 2 niveaux au plus du JPEG décodé, sur un échantillon de chaque ambiance | Contrôlé dans Webots |
| A1 | La webcam montre tout le plateau et le format reçu est consigné | À tester sur PC |
| A2 | Compter les images reçues sur 60 s et relever les intervalles. Objectif proposé de 19 images/s pour une source réglée à 20 | À tester sur PC |
| A3 | Répéter trois fois la scène immobile et examiner tout écart de gris moyen supérieur à 5 % | À tester sur PC |
| A4 | Débrancher la webcam et vérifier que le logiciel signale la coupure puis reprend après reconnexion | À développer |
| B1 | Répéter A1 à A4 sur la carte et relever mémoire, température et consommation | Conditionnel |

Le temps simulé, la cadence murale de production et le rafraîchissement dans Chrome sont trois mesures distinctes. La campagne physique permettra de caractériser le bruit, le flou et les réglages automatiques.
