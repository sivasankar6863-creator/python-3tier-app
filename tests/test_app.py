import os
import pytest
import database
import app as application

@pytest.fixture
def client(tmp_path, monkeypatch):

    db_path = tmp_path / "test.db"

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: __import__("sqlite3").connect(str(db_path))
    )

    database.create_table()

    application.app.config["TESTING"] = True

    with application.app.test_client() as client:
        yield client

def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_add_employee(client):
    response = client.post("/add", data={
        "name": "Siva",
        "role": "DevOps Engineer"
    })

    assert response.status_code == 302

    employees = database.get_employees()
    assert len(employees) == 1
    assert employees[0]["name"] == "Siva"

def test_delete_employee(client):
    database.add_employee("Siva", "DevOps Engineer")
    employees = database.get_employees()

    response = client.post(
        f"/delete/{employees[0]['id']}"
    )

    assert response.status_code == 302
    assert len(database.get_employees()) == 0
