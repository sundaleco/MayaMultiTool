# MayaMultiTool

Module Maya réalisé pour le TP4 du cours NAND403. Il ajoute un shelf **MayaMultiTool** avec un bouton qui ouvre une fenêtre PySide6 contenant deux outils : Rename Tool et WASD Navigation.

## Installation

1. Copier **`MayaMultiTool.mod`** et le dossier **`MayaMultiTool`** dans le dossier `modules` de Maya, côte à côte : `C:\Users\<nom>\Documents\maya\modules`

> Note : Si le dossier `modules` n'existe pas, le créer.

2. Redémarrer Maya complètement.
3. Un onglet **MayaMultiTool** apparaît dans le shelf.

## Utilisation

Cliquer sur le bouton **MayaMultiTool** dans le shelf pour ouvrir l'outil.

### Rename Tool

- Sélectionner un ou plusieurs objets.
- Ajouter un préfixe, un suffixe ou remplacer une partie du nom.
- Choisir une couleur pour les objets dans l'Outliner.
- Vérifier les changements dans la Preview.
- Cliquer sur **Apply Changes**.

### WASD Navigation

- Cliquer sur **Navigate WASD** pour activer la navigation.
- Se déplacer dans la scène avec les touches WASD.
- Sélectionner un type d'objet.
- Cliquer sur **Spawn Object At Current Location** pour créer un objet à la position et à la rotation de la caméra.


