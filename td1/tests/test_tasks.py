import pytest


def test_create_list_and_read_task(client):
    response = client.post("/tasks", json={"title": "  Write report  "})
    assert response.status_code == 201
    task = {"id": 1, "title": "Write report", "description": None, "status": "todo"}
    assert response.json() == task
    assert client.get("/tasks").json() == [task]
    assert client.get("/tasks/1").json() == task


@pytest.mark.parametrize("invalid", [
    {"status": "invalid"}, {"status": None}, {"title": " "}, {"title": None},
    {"title": "x" * 201}, {"description": "x" * 2001}, {"id": 999}, {"owner": "other"},
])
def test_invalid_create_fields(client, invalid):
    response = client.post("/tasks", json={"title": "Report", **invalid})
    assert response.status_code == 422


def test_title_is_required(client):
    assert client.post("/tasks", json={}).status_code == 422


@pytest.mark.parametrize("method, kwargs", [
    ("GET", {}), ("PATCH", {"json": {"status": "done"}}), ("DELETE", {}),
])
@pytest.mark.parametrize("task_id, status_code", [
    ("999", 404), ("0", 422), ("-1", 422), ("abc", 422),
])
def test_invalid_or_unknown_task_id(client, method, kwargs, task_id, status_code):
    assert client.request(method, f"/tasks/{task_id}", **kwargs).status_code == status_code


def test_patch_changes_only_the_sent_field(client):
    original = client.post("/tasks", json={
        "title": "Report", "description": "Draft", "status": "in_progress",
    }).json()
    response = client.patch("/tasks/1", json={"status": "done"})
    assert response.status_code == 200
    assert response.json() == {**original, "status": "done"}
    assert client.get("/tasks/1").json() == response.json()


@pytest.mark.parametrize("invalid", [
    {"title": None}, {"status": None}, {"status": "invalid"}, {"title": " "},
    {"title": "x" * 201}, {"description": "x" * 2001}, {"id": 2},
])
def test_invalid_patch_leaves_task_unchanged(client, invalid):
    original = client.post("/tasks", json={"title": "Report"}).json()
    assert client.patch("/tasks/1", json=invalid).status_code == 422
    assert client.get("/tasks/1").json() == original


def test_patch_can_clear_description(client):
    client.post("/tasks", json={"title": "Report", "description": "Draft"})
    response = client.patch("/tasks/1", json={"description": None})
    assert response.status_code == 200
    assert response.json()["description"] is None


def test_delete_returns_empty_204(client):
    client.post("/tasks", json={"title": "Report"})
    response = client.delete("/tasks/1")
    assert response.status_code == 204
    assert response.content == b""
    assert client.get("/tasks/1").status_code == 404


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
