import pytest

@pytest.mark.asyncio
async def test_addition(test_client):
    payload = {"a": 12, "b": 4, "op": "+"}
    response = await test_client.post("/calculate", json=payload)
    body = response.json()

    assert response.status_code == 200
    assert body["result"] == 16
    assert body["message"] is None

@pytest.mark.asyncio
async def test_multiplication(test_client):
    payload = {"a": 3, "b": 5, "op": "*"}
    response = await test_client.post("/calculate", json=payload)
    body = response.json()

    assert response.status_code == 200
    assert body["result"] == 15
    assert body["message"] is None


@pytest.mark.asyncio
async def test_divide_by_zero_returns_message(test_client):
    payload = {"a": 7, "b": 0, "op": "/"}
    response = await test_client.post("/calculate", json=payload)
    body = response.json()

    assert response.status_code == 200
    assert body["result"] is None
    assert body["message"] == "Cannot divide by zero"
