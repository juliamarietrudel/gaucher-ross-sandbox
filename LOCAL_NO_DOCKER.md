# Lancer la copie sans Docker

Cette copie est isolee du projet original et utilise une config Django locale autonome :

- base SQLite dans `local.sqlite3`
- settings `gaucher_ross_avocats.config.standalone`
- envoi de courriels affiche dans le terminal

## Premiere installation

Depuis ce dossier :

```bash
cd /Users/juliatrudel/Desktop/webix/projets/gaucher/gaucher_siteweb_sandbox
bash setup_local.sh
```

## Lancer le site

```bash
cd /Users/juliatrudel/Desktop/webix/projets/gaucher/gaucher_siteweb_sandbox
bash run_local.sh
```

Puis ouvrir :

```text
http://127.0.0.1:8000
```

## Watchers front

Si tu modifies le CSS ou le JS :

```bash
npm --prefix integration run build_css:watch
npm --prefix integration run build_js:watch
```

## Admin Django

Pour creer un compte admin :

```bash
source .venv/bin/activate
python src/manage.py createsuperuser
```

L'admin sera accessible ici :

```text
http://127.0.0.1:8000/admin/
```

## Important

Cette copie ne touche pas a la prod :

- elle n'utilise pas Docker
- elle n'utilise pas PostgreSQL
- elle n'utilise pas les settings `prod`
- elle ecrit dans `local.sqlite3` uniquement dans ce dossier
