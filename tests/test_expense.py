from helpers import auth_headers


def test_create_and_list_own_expenses(client):
    headers = auth_headers(client, "rushi")

    create = client.post(
        "/expenses",
        json={"amount": 100, "category": "Housing", "expense_note": "first"},
        headers=headers,
    )
    assert create.status_code == 201

    listing = client.get("/expenses", headers=headers)
    assert listing.status_code == 200
    assert len(listing.json()) == 1
    assert listing.json()[0]["amount"] == 100
    assert listing.json()[0]["category"] == "Housing"
    assert listing.json()[0]["expense_note"] == "first"


def test_create_with_empty_expense_note_and_list_own_expenses(client):
    headers = auth_headers(client, "rushi")

    create = client.post(
        "/expenses",
        json={"amount": 100, "category": "Housing", "expense_note": ""},
        headers=headers,
    )
    assert create.status_code == 201
    
    listing = client.get("/expenses", headers=headers)
    assert listing.status_code == 200
    assert len(listing.json()) == 1
    assert listing.json()[0]["amount"] == 100
    assert listing.json()[0]["category"] == "Housing"
    assert listing.json()[0]["expense_note"] == ""


def test_user_cannot_create_expense_with_invalid_category(client):

    headers = auth_headers(client, "rushi")

    create = client.post(
        "/expenses",
        json={"amount": 100, "category": "hello", "expense_note": "first"},
        headers=headers,
    )
    assert create.status_code == 422


def test_user_cannot_read_another_users_expenses(client):
    rushi = auth_headers(client, "rushi")
    asha = auth_headers(client, "asha")

    create = client.post(
        "/expenses",
        json={"amount": 100, "category": "Housing", "expense_note": "first"},
        headers=rushi,
    )
    expense_id = create.json()["id"]

    response = client.get(f"/expenses/{expense_id}", headers=asha)
    assert response.status_code == 404


def test_user_cannot_update_another_users_expense(client):
    rushi = auth_headers(client, "rushi")
    asha = auth_headers(client, "asha")

    create = client.post(
        "/expenses",
        json={"amount": 100, "category": "Housing", "expense_note": "first"},
        headers=rushi,
    )
    expense_id = create.json()["id"]

    response = client.put(
        f"/expenses/{expense_id}",
        json={"amount": 211, "category": "Food", "expense_note": "second"},
        headers=asha,
    )
    assert response.status_code == 404

    listing = client.get("/expenses", headers=rushi)
    assert listing.status_code == 200
    assert len(listing.json()) == 1
    assert listing.json()[0]["amount"] == 100
    assert listing.json()[0]["category"] == "Housing"
    assert listing.json()[0]["expense_note"] == "first"
    


def test_user_cannot_delete_another_users_expense(client):
    rushi = auth_headers(client, "rushi")
    asha = auth_headers(client, "asha")

    create = client.post(
        "/expenses",
        json={"amount": 100, "category": "Housing", "expense_note": "first"},
        headers=rushi,
    )
    expense_id = create.json()["id"]

    response = client.delete(f"/notes/{expense_id}", headers=asha)
    assert response.status_code == 404

    check = client.get(f"/expenses/{expense_id}", headers=rushi)
    assert check.status_code == 200


def test_notes_routes_require_login(client):
    assert client.get("/expenses").status_code == 401
    assert (
        client.post(
            "/expenses",
            json={"amount": 100, "category": "Housing", "expense_note": "first"},
        ).status_code
        == 401
    )
    assert client.get("/expenses/1").status_code == 401
    assert (
        client.put(
            "/expenses/1",
            json={"amount": 100, "category": "Housing", "expense_note": "first"},
        ).status_code
        == 401
    )
    assert client.delete("/expenses/1").status_code == 401
