# Leaderboard App 2025
A Django-based leaderboard web app that ranks participants based on their best 24 submission scores.  
Built with Bootstrap 5, Django on Windows❤️.

---

## Hosting (AWS)
The leaderboard app is currently hosted on an AWS - EC2 Debian server http://54.173.37.166:8000/

Pgadmin - Database GUI is available at http://54.173.37.166:5050

---

## Features & Functionalities
- Ranks users by the sum of their best 24 submissions
- Ignores users with fewer than 3 submissions
- Ranking system (with medals!)
- JSON importer function to populate the database
- Paginated leaderboard (50 per page)
- Click participant name to see all submissions
- Search Participants by their names
- Responsive web app

---

## Tech Stack
- Python 3.12
- Django 5
- Bootstrap 5
- Font Awesome
- Docker + Docker Compose
- PostgreSQL DB
- Pgadmin web interface

---
# App Installation (via Docker)
*Requirement: Expects `Docker Engine` to be installed and running.*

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
It creates 3 containers - `web`, `postgres_db` and `pgadmin`. 

## Create database schema
### Apply migrations

```bash
docker compose exec web python manage.py migrate
```

## Populating the database

Import the database using python function, here are the commands:

```bash
docker compose exec web python manage.py shell
>>> from leaderboard_app.services import import_participant_data
>>> import_participant_data()
```
App is available at http://localhost:8000/
Pgadmin web interface at: http://localhost:5050/, database needs to be setup there. 
Credentials for pgadmin are in .env file.

---

## End points
Leaderboard view - http://localhost:8000/

Participant/Author detail view - http://localhost:8000/participant/96/

Search Participants by names - http://localhost:8000/search/

Django Admin interface (App tables incl) - http://localhost:8000/admin/

---

## Future Improvements 🚀 
- Upload JSON datafile via GUI or Via API
- Export leaderboard to CSV
- Admin panel enhancements
- Add user authentication & authorization
---

## License
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)

---

## Author
- [@lokez21](https://github.com/Lokez21) Lokesh
---

## Feedback
If you have any feedback, please feel free reach out to me at lokez21@gmail.com
