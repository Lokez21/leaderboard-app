# Leaderboard App 2025

A Django-based leaderboard web app that ranks participants based on their best 24 submission scores.  
Built with Bootstrap 5, Django on Windows❤️.

---

## Features & Functionalities

- Ranks users by the sum of their best 24 submissions
- Ignores users with fewer than 3 submissions
- Ranking system (with medals!)
- One-time JSON importer function
- Paginated leaderboard (50 per page)
- Click participant name to see all submissions
- Responsive web app

---

## Tech Stack

- Python 3.12
- Django 5
- Bootstrap 5
- Font Awesome
- Docker + Docker Compose
- PostgreSQL DB
- Pgadmin web interface(http://localhost:5050/)

---
# App Installation (via Docker)
```bash
git clone https://github.com/lokez21/leaderboard-app.git
cd leaderboard_app
docker compose build
docker compose up -d
docker compose ps
```
Please make sure the 3 containers are running - `web`, `postgres_db` and `pgadmin`. 

You can load/export the db.json file into your database using the below command:
```bash
docker compose exec web python manage.py loaddata db.json
```

App will be available at http://localhost:8000/

For convenience jsondump file is already included in this repo at `leaderboard_app/db.json`. Import this file 
to populate the database.

`Alternatively`, if you wish to use/test the import function, here is the command for that

```bash
docker compose exec web python manage.py shell
>>> from leaderboard_app.services import import_participant_data
>>> import_participant_data()
```
---
## End points
Leaderboard view - http://localhost:8000/ 

Participant/Author detail view - http://localhost:8000/participant/96/

Django Admin interface (App tables incl) - http://localhost:8000/admin/

---

## 🚀 Future Improvements
- Upload JSON datafile via GUI or Via API
- Export leaderboard to CSV
- Search participants
- Admin panel enhancements
- Add user authentication
---

## License
[MIT](https://choosealicense.com/licenses/mit/)

---

## Author
- [@lokez21](https://github.com/Lokez21) Lokesh
---

## Feedback
If you have any feedback, please feel free reach out to me at lokez21@gmail.com