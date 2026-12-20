# MayaMultiTool

Module Maya réalisé pour le TP4 du cours NAND403. Il contient deux outils permettant de renommer des objets et de faciliter la navigation et la création d'objets dans une scène Maya.

## Installation

1. Copier **`MayaMultiTool.mod`** et le dossier **`MayaMultiTool`** dans le dossier `modules` de Maya, côte à côte : `C:\Users\<nom>\Documents\maya\modules`
2. Redémarrer Maya complètement.
3. Ouvrir le Script Editor en mode Python.
4. Exécuter les commandes `import Main` et `Main.main()`.

## Création d'un raccourci dans le Shelf

1. Sélectionner les deux commandes dans le Script Editor.
2. Glisser le code vers le Shelf avec le bouton du milieu de la souris.
3. Cliquer sur le raccourci pour ouvrir l'outil.

## Utilisation

### Rename Tool

- Sélectionner un ou plusieurs objets.
- Ajouter un préfixe, un suffixe ou remplacer une partie du nom.
- Choisir une couleur pour les objets dans l'Outliner.
- Vérifier les changements dans la Preview.
- Cliquer sur **Apply Changes**.

### WASD

- Cliquer sur **Navigate WASD** pour activer le mode de navigation.
- Se déplacer dans la scène avec les touches WASD.
- Sélectionner un type d'objet.
- Cliquer sur **Spawn Object At Current Location** pour créer un objet à la position et à la rotation de la caméra.

## Compatibilité

Autodesk Maya 2026 — Python, MEL et PySide6.
