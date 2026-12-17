from ..routers.users import get_db, get_current_user
from fastapi import status
from .utils import *
from ..models import Users

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_current_user

def test_user_get_one(test_user):
    response = client.get("/users/")
    assert response.status_code == status.HTTP_200_OK
    with TestingSessionLocal() as db:
        model = db.query(Users).filter(Users.id == 1).first()
        assert model.id == test_user.id
        assert model.username == test_user.username
        assert model.email == test_user.email
        assert model.phone_number == test_user.phone_number
        assert model.is_active == test_user.is_active
        assert model.role == test_user.role

def test_change_password_successful(test_user):
    request_data = {"password": "test123", "new_password": "test123"}
    response = client.put("/users/password", json=request_data)
    assert response.status_code == status.HTTP_201_CREATED

def test_change_password_unsuccessful(test_user):
    request_data = {"password": "bad", "new_password": "test123"}
    response = client.put("/users/password", json=request_data)
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail': 'Password change unsuccessful.'}

def test_change_phone_number(test_user):
    response = client.put("/users/phone_number/222222222")
    assert response.status_code == status.HTTP_204_NO_CONTENT