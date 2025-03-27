# Leaderboard App 2025

A Django-based leaderboard web app that ranks participants based on their best 24 submission scores.  
Built with Bootstrap 5, Django on Windows❤️.

---

## Features & Functionalities

- Ranks users by the sum of their best 24 submissions
- Ignores users with fewer than 3 submissions
- Ranking system (with medals!)
- JSON importer function to populate the database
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

Clone the project and navigate inside the project root
```bash
git clone https://github.com/lokez21/leaderboard-app.git
cd leaderboard_app
```

Create the .env file using the contents from .env-template file inside the project root. To Note: Since the project is private I have left the passwords as it is in there. 
```bash 
cp .env-template .env
```

Build the app in docker
```bash
docker compose build
docker compose up -d
docker compose ps
```
Please make sure the 3 containers are running - `web`, `postgres_db` and `pgadmin`. 

App will be available at http://localhost:8000/
Pgadmin web interface at: http://localhost:5050/
Credentials for pgadmin are in .env file.

## Populating the database
### Option 1
For convenience jsondump file is already included in this repo at `leaderboard_app/db.json`. Import this file 
to populate the database.

```bash
docker compose exec web python manage.py loaddata db.json
```

### Option 2
`Alternatively`, if you wish to use/test the import database function in python, here are the commands:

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
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)

---

## Author
- [@lokez21](https://github.com/Lokez21) Lokesh
---

## Feedback
If you have any feedback, please feel free reach out to me at lokez21@gmail.com
