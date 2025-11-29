import pytest
from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

#test login
def test_login():
  res = client.post('/login',
                    json={
                      'userName':'test',
                      'password':'string'
                    }
                    )
  assert res.status_code == 200

# test accès protégé sans token

def test_access():
  res = client.post('/translate',
                    json={
                      'userName':'test',
                      'password':'string'             
                    })
  assert res.status_code==401