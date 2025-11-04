# Fonda Café — Sitio en Django

Proyecto Django adaptado para **Fonda Café** con autenticación, perfiles (avatar), sección de **Novedades** (blog con CRUD), herencia de templates y estilos con identidad visual.

## Requisitos
- Python 3.11+
- Pip / venv

## Puesta en marcha
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Rutas principales
- Home: `/`
- Acerca de Fonda Café: `/about/`
- Novedades (CRUD): `/blog/`
- Cuentas (login/signup/perfil): `/accounts/...`
- Admin: `/admin/`

## Estilos
- Color principal: `#4bbeb8`
- Logo editable en `playground/static/img/logo-fonda.svg`

## Despliegue
- Configurar variables `.env` (`DEBUG`, `SECRET_KEY`, `ALLOWED_HOSTS`)
- `python manage.py collectstatic --noinput`
- `python manage.py migrate`

## Video
- [
](https://drive.google.com/file/d/1NFo08gPIORxXMyGiUaBPKVgUbmzoOREp/view?usp=sharing)
