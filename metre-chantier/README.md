# Métré de chantier

Appli de relevé de chantier (français / arabe) : pièces, cotes, périmètre, hauteur, menuiseries,
plâtre, peinture, plinthes, contrôle par rapport au plan, versions par métier.

## Mise en ligne (GitHub Pages)

1. Settings > Pages > Source : « Deploy from a branch », branche `main`, dossier `/ (root)` (l'appli est dans le sous-dossier metre-chantier).
2. L'appli est servie à `https://elbaroudikarim-cloud.github.io/Budgetv2/metre-chantier/`.
3. Sur téléphone : ouvrir le lien, puis « Ajouter à l'écran d'accueil ». Elle marche hors ligne.

## Base de données (Supabase) — étape suivante

1. Créer un projet Supabase.
2. SQL Editor : coller et exécuter `supabase/schema.sql`.
3. Authentication > Providers : activer « Email » (lien magique).
4. Authentication > URL Configuration : ajouter l'adresse GitHub Pages ci-dessus.
5. Transmettre l'URL du projet et la clé `anon` (publique). Ne jamais publier la clé `service_role`.

Droits : seul le propriétaire modifie un projet. Un artisan, invité par e-mail pour un métier,
lit le projet et ne peut qu'ajouter des retours de son métier, que le propriétaire intègre.

## Fichiers

- `index.html` : l'appli complète (un seul fichier).
- `manifest.json`, `sw.js`, `icon-*.png` : installation sur téléphone et mode hors ligne.
- `supabase/schema.sql` : tables et règles d'accès.
