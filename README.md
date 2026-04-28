# Gaucher Ross Sandbox

Copie de travail independante du site Gaucher Ross, simplifiee pour :

- developper localement sans Docker
- pousser dans un nouveau repo GitHub
- deployer sur un nouveau service Render sans toucher au site live

## Ce que cette copie ne fait pas

- elle ne depend pas de Docker
- elle ne pointe pas vers la prod existante
- elle n'utilise pas la base de donnees du site live

## Developpement local

```bash
cd /Users/juliatrudel/Desktop/webix/projets/gaucher/gaucher_siteweb_sandbox
bash setup_local.sh
bash run_local.sh
```

Le site sera disponible sur `http://127.0.0.1:8000`.

## Front-end

Pour rebuild les assets une fois :

```bash
npm --prefix integration install
npm --prefix integration run build_css:local
npm --prefix integration run build_js:local
```

Pour les watchers :

```bash
npm --prefix integration run build_css:watch
npm --prefix integration run build_js:watch
```

## Deploiement sur Render

Cette copie inclut :

- `build_render.sh`
- `render.yaml`
- `requirements-render.txt`

Variables Render recommandees :

- `DJANGO_SETTINGS_MODULE=gaucher_ross_avocats.config.render`
- `SECRET_KEY`
- `DATABASE_NAME`
- `DATABASE_USER`
- `DATABASE_PASSWORD`
- `DATABASE_HOST`
- `DATABASE_PORT`
- `RENDER_EXTERNAL_HOSTNAME`

Tu peux aussi connecter une base PostgreSQL Render separee pour isoler completement ce nouveau site.

## Important

Tant que tu :

- utilises un nouveau repo
- crees un nouveau service Render
- utilises une nouvelle base de donnees
- ne modifies pas le DNS du domaine live

alors ce projet n'affectera pas le site actuellement en ligne.
# gaucher-ross-sandbox
