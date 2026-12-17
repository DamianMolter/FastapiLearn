from ..routers.admin import get_db, get_current_user
from fastapi import status
from .utils import *
from ..models import Todos

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_current_user

def test_admin_read_all_authenticated(test_todo):
    response = client.get("/admin/todos")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{'title': "Learn to code",
        'description': "Need to learn everyday",
        'priority': 5,
        'complete': False,
        'owner_id': 1,
        'id': 1}]

def test_admin_delete_todo(test_todo):
    response = client.delete("/admin/todos/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    with TestingSessionLocal() as db:
        model = db.query(Todos).first()
        assert model is None

def test_admin_delete_todo_not_found(test_todo):
    response = client.delete("/admin/todos/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Todo not found.'}