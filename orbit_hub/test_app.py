"""Basic tests for orbit-hub-146"""
import pytest
from orbit_hub.app import app
from fastapi.testclient import TestClient


def test_root_endpoint():
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["message"] == "orbit-hub-146 API"


def test_health_endpoint():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_status_endpoint():
    client = TestClient(app)
    response = client.get("/status")
    assert response.status_code == 200
    data = response.json()
    assert data["version"] == "0.1.0"
    assert "environment" in data
    assert "python_version" in data
    assert "workdir" in data


def test_search_endpoint():
    """Test the mock search endpoint."""
    client = TestClient(app)
    response = client.get("/search?q=test+query")
    assert response.status_code == 200
    data = response.json()
    assert data["query"] == "test query"
    assert "results" in data
    assert "source_count" in data
    assert data["note"] == "Mock search - full multi-source implementation pending"
