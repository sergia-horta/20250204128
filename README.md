# Website Portofóliu Pessoál — Django + MySQL

## Pasu instalasaun (Windows)

1. Kopia pasta `config/`, `portfolio/`, `templates/`, `static/`, `media/`, `manage.py`, `requirements.txt`
   ba iha projetu `website_portfolio` ne'ebé iha ona (ses-troka ficheiru ne'ebé iha).
2. Aktiva venv no instala pakote:
   ```
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Hari'i database MySQL (XAMPP/MySQL Workbench): hatama konteúdu `db_portfolio.sql`
   ka halo `CREATE DATABASE db_portfolio CHARACTER SET utf8mb4;`
4. Se password MySQL la mamuk, define variavel (PowerShell):
   ```
   $env:DB_PASSWORD="password_ita_nian"
   ```
   (Mós bele troka DB_USER, DB_HOST, DB_PORT.)
5. Kria tabela:
   ```
   python manage.py makemigrations portfolio
   python manage.py migrate
   ```
6. Dadus ezemplu + konta admin (opsionál): `python manage.py seed_demo`
   — ka kria admin rasik: `python manage.py createsuperuser`
7. Lori server: `python manage.py runserver`

## Ligasaun
- Website: http://127.0.0.1:8000/
- Dashboard CRUD: http://127.0.0.1:8000/dashboard/ (login ho konta admin ne'ebé is_staff)
- Django Admin: http://127.0.0.1:8000/admin/

## Teste lais la ho MySQL
`$env:USE_SQLITE="1"` molok `migrate` no `runserver`.

## Teste otomátiku
`python manage.py test` (uza SQLite ka MySQL; MySQL presiza permisaun kria database test_db_portfolio).
