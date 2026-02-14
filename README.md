# Pokémon Draft Team API

API built with **FastAPI** that simulates a Pokémon draft
system.\
User can create teams, generate random draft options, pick Pokémon, and
view team summaries.

This project was built to **PRACTICE** backend development concepts

------------------------------------------------------------------------

## Features

-   Create and manage teams
-   Generate 3 random draft options (no duplicates)
-   Pick one Pokémon per draft round
-   Prevent invalid state transitions (full team, pending draft, etc.)
-   Compute team summary:
    -   Team size
    -   Average level
    -   Type distribution
-   Delete teams
-   Interactive documentation via `/docs`

------------------------------------------------------------------------

## 🛠 Tech Stack

-   Python 3.11+
-   FastAPI
-   Uvicorn
-   Pydantic
-   In-memory storage (no database)

------------------------------------------------------------------------

## ▶️ How to Run Locally

### 1️⃣ Clone the repository

``` bash
git clone https://github.com/YOUR_USERNAME/pokemon-draft-api.git
cd pokemon-draft-api
```

### 2️⃣ Create and activate virtual environment

``` bash
python -m venv venv
```

Windows:

``` bash
venv\Scripts\activate
```

Mac/Linux:

``` bash
source venv/bin/activate
```

### 3️⃣ Install dependencies

``` bash
pip install -r requirements.txt
```

### 4️⃣ Run the server

``` bash
uvicorn main:app --reload
```

API will be available at:

    http://localhost:8000

Interactive documentation:

    http://localhost:8000/docs

------------------------------------------------------------------------

## 📌 API Overview

### Health

-   `GET /health`

### Teams

-   `POST /teams`
-   `GET /teams`
-   `GET /teams/{team_id}`
-   `DELETE /teams/{team_id}`

### Draft System

-   `POST /teams/{team_id}/draft`
-   `POST /teams/{team_id}/pick`

### Summary

-   `GET /teams/{team_id}/summary`

### Catalog

-   `GET /catalog`
-   `GET /catalog/names`
-   `GET /catalog/type/{type_name}`

------------------------------------------------------------------------

## Example Flow

1.  Create a team\
2.  Generate draft options\
3.  Pick one Pokémon\
4.  Repeat until 6 members\
5.  View team summary

------------------------------------------------------------------------

## Limitations (MVP Scope)

-   No database (in-memory storage only)
-   No authentication
-   No deployment (local development only)
-   No persistence between restarts

------------------------------------------------------------------------

## Future Improvements

-   Add SQLite/PostgreSQL persistence
-   Add authentication system
-   Deploy to Render or Railway
-   Add unit tests (pytest)
-   Add filtering and rarity logic to draft

------------------------------------------------------------------------

## 👨‍💻 Author

Built as a backend practice project focused on clean API design and
business logic implementation.
