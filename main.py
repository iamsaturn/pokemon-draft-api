from fastapi import FastAPI, HTTPException
import json
import random
from typing import Annotated
from pydantic import BaseModel, field_validator, StringConstraints

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

with open("pokemon.json") as file:
    pokemon_list = json.load(file)

teams = {}
next_id = 1


class TeamCreate(BaseModel):
    name: Annotated[str, StringConstraints(min_length=3, strip_whitespace=True)]

    @field_validator("name")
    @classmethod
    def name_not_blank(cls, v: str):
        v = v.strip()
        if v.lower() == "admin":
            raise ValueError("name cannot be 'admin'")
        return v


class PickRequest(BaseModel):
    name: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]


@app.post("/teams", status_code=201)
def create_team(team: TeamCreate):
    global next_id

    team_id = next_id
    next_id += 1

    team_data = {
        "id": team_id,
        "name": team.name,
        "members": [],
        "draft_options": None
    }

    teams[team_id] = team_data
    return team_data


@app.get("/teams")
def get_teams():
    result = []
    for team in teams.values():
        size = len(team["members"])
        complete = (size == 6)

        result.append({
            "id": team["id"],
            "name": team["name"],
            "size": size,
            "complete": complete
        })

    return result


@app.get("/teams/{team_id}")
def get_team_by_id(team_id: int):
    if team_id not in teams:
        raise HTTPException(status_code=404, detail="ID not found")

    return teams[team_id]


@app.post("/teams/{team_id}/draft")
def draft(team_id: int):
    if team_id not in teams:
        raise HTTPException(status_code=404, detail="ID not found")

    team = teams[team_id]

    if len(team["members"]) == 6:
        raise HTTPException(status_code=409, detail="Full team, can't draft")

    if team["draft_options"] is not None:
        raise HTTPException(status_code=409, detail="Draft already pending")

    picked_names = []
    for member in team["members"]:
        picked_names.append(member["name"])

    available = []
    for pokemon in pokemon_list:
        if pokemon["name"] not in picked_names:
            available.append(pokemon)

    if len(available) < 3:
        raise HTTPException(status_code=409, detail="Not enough Pokémon to draft")

    choices = random.sample(available, 3)

    options = []
    for choice in choices:
        level = random.randint(choice["min_level"], choice["max_level"])

        options.append({
            "name": choice["name"],
            "types": choice["types"],
            "level": level
        })

    team["draft_options"] = options

    return {"team_id": team_id, "options": options}


@app.post("/teams/{team_id}/pick")
def pick(team_id: int, pick: PickRequest):
    if team_id not in teams:
        raise HTTPException(status_code=404, detail="ID not found")

    team = teams[team_id]

    if len(team["members"]) == 6:
        raise HTTPException(status_code=409, detail="Full team")

    if team["draft_options"] is None:
        raise HTTPException(status_code=409, detail="No drafting options, please draw first")

    picked_name = pick.name.strip().lower()
    picked_option = None

    for option in team["draft_options"]:
        if option["name"].lower() == picked_name:
            picked_option = option
            break

    if picked_option is None:
        raise HTTPException(status_code=400, detail="The chosen name was not in the draft")

    team["members"].append(picked_option)
    team["draft_options"] = None

    team_size = len(team["members"])
    complete = (team_size == 6)

    return {
        "team_id": team_id,
        "picked": picked_option,
        "team_size": team_size,
        "complete": complete
    }


@app.get("/teams/{team_id}/summary")
def show_summary(team_id: int):
    if team_id not in teams:
        raise HTTPException(status_code=404, detail="ID not found")

    team = teams[team_id]
    team_size = len(team["members"])

    type_counts = {}
    for member in team["members"]:
        for type_name in member["types"]:
            if type_name not in type_counts:
                type_counts[type_name] = 1
            else:
                type_counts[type_name] += 1

    avg_level = 0
    if team_size > 0:
        total_level = 0
        for member in team["members"]:
            total_level += member["level"]
        avg_level = round(total_level / team_size, 2)

    return {
        "team_id": team_id,
        "size": team_size,
        "members": team["members"],
        "type_counts": type_counts,
        "avg_level": avg_level
    }


@app.delete("/teams/{team_id}", status_code=204)
def delete_team(team_id: int):
    if team_id not in teams:
        raise HTTPException(status_code=404, detail="ID not found")
    del teams[team_id]
    return


@app.get("/catalog")
def catalog():
    return pokemon_list


@app.get("/catalog/names")
def names():
    result = []
    for pokemon in pokemon_list:
        result.append(pokemon["name"])
    return result


@app.get("/catalog/type/{type_name}")
def types(type_name: str):
    result = []
    for pokemon in pokemon_list:
        for t in pokemon["types"]:
            if t.lower() == type_name.lower():
                result.append(pokemon["name"])
    return result