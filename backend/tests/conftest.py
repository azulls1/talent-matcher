"""
Fixtures compartidos para todos los tests del proyecto IAgentek Talent Matcher.
"""
import os
import sys
import pytest
from unittest.mock import MagicMock, patch, AsyncMock

# ---------------------------------------------------------------------------
# Ensure the backend package is importable regardless of working directory
# ---------------------------------------------------------------------------
BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

# ---------------------------------------------------------------------------
# Patch settings BEFORE any app module is imported so that pydantic
# validators (which run at import time) do not fail for missing env vars.
# ---------------------------------------------------------------------------
_ENV_DEFAULTS = {
    "OPENAI_API_KEY": "sk-test-key-for-unit-tests-only-1234567890",
    "SUPABASE_URL": "https://test.supabase.co",
    "SUPABASE_ANON_KEY": "test-anon-key",
    "SUPABASE_SERVICE_KEY": "test-service-key",
    "DATABASE_URL": "postgresql://test:test@localhost:5432/test",
    "ENVIRONMENT": "testing",
    "API_KEY": "",
    "RATE_LIMIT": "1000/minute",
    "ALLOWED_ORIGINS": "http://localhost:4200",
}

for key, value in _ENV_DEFAULTS.items():
    os.environ.setdefault(key, value)


# ---------------------------------------------------------------------------
# Now we can safely import app modules
# ---------------------------------------------------------------------------
from app.models.schemas import CVAnalysis, JobDescription, MatchResponse, MatchMethod


# ===== Sample data fixtures =====

@pytest.fixture
def sample_cv_text():
    """Raw CV text used across multiple test modules."""
    return (
        "Juan Perez\n"
        "Email: juan@example.com\n"
        "Telefono: 555-123-4567\n"
        "Ubicacion: Ciudad de Mexico\n\n"
        "Resumen: Ingeniero de software con 8 anos de experiencia en desarrollo web.\n\n"
        "Habilidades: Python, Django, React, PostgreSQL, Docker, AWS, Git, REST APIs\n\n"
        "Experiencia:\n"
        "- Senior Developer en TechCorp (2018-2024): Desarrollo de microservicios\n"
        "- Developer en StartupXYZ (2016-2018): Desarrollo full-stack\n\n"
        "Educacion: Licenciatura en Ingenieria en Sistemas, Universidad Nacional 2016\n"
        "Idiomas: Espanol nativo, Ingles avanzado\n"
        "Certificaciones: AWS Solutions Architect Associate\n"
    )


@pytest.fixture
def sample_jd_text():
    """Raw job description text."""
    return (
        "Vacante: Senior Python Developer\n\n"
        "Requisitos:\n"
        "- 5+ anos de experiencia en Python\n"
        "- Conocimiento de Django o Flask\n"
        "- Experiencia con bases de datos PostgreSQL\n"
        "- Conocimiento de Docker y CI/CD\n"
        "- Ingles avanzado\n\n"
        "Deseables:\n"
        "- Experiencia con AWS\n"
        "- Conocimiento de React\n"
        "- Certificacion AWS\n\n"
        "Responsabilidades:\n"
        "- Disenar y desarrollar APIs REST\n"
        "- Liderar equipo de 3-5 desarrolladores\n"
        "- Participar en code reviews\n"
    )


@pytest.fixture
def sample_cv_analysis():
    """Pre-built CVAnalysis for unit tests that skip the OpenAI call."""
    return CVAnalysis(
        name="Juan Perez",
        email="juan@example.com",
        phone="555-123-4567",
        location="Ciudad de Mexico",
        linkedin=None,
        github=None,
        portfolio=None,
        website=None,
        skills=["Python", "Django", "React", "PostgreSQL", "Docker", "AWS", "Git", "REST APIs"],
        experience_years=8,
        experience_details=[
            "Senior Developer en TechCorp (2018-2024): Desarrollo de microservicios",
            "Developer en StartupXYZ (2016-2018): Desarrollo full-stack",
        ],
        education=["Licenciatura en Ingenieria en Sistemas"],
        languages=["Espanol nativo", "Ingles avanzado"],
        certifications=["AWS Solutions Architect Associate"],
        summary="Ingeniero de software con 8 anos de experiencia en desarrollo web.",
    )


@pytest.fixture
def sample_job_description():
    """Pre-built JobDescription for unit tests."""
    return JobDescription(
        required_skills=["Python", "Django", "PostgreSQL", "Docker"],
        preferred_skills=["AWS", "React", "CI/CD"],
        experience_required=5,
        education_required=["Licenciatura en Ingenieria"],
        responsibilities=["Disenar APIs REST", "Liderar equipo", "Code reviews"],
        summary="Senior Python Developer con experiencia en backend.",
    )


@pytest.fixture
def minimal_cv_analysis():
    """CVAnalysis with only the bare minimum fields."""
    return CVAnalysis(
        skills=[],
        experience_years=None,
        education=[],
        languages=[],
        certifications=[],
        summary="",
    )


@pytest.fixture
def minimal_job_description():
    """JobDescription with only the bare minimum fields."""
    return JobDescription(
        required_skills=[],
        preferred_skills=[],
        experience_required=None,
        education_required=[],
        responsibilities=[],
        summary="",
    )


# ===== Mock OpenAI fixtures =====

@pytest.fixture
def mock_openai_client():
    """
    A fully mocked OpenAI client that returns pre-canned responses.
    Patch `OpenAI` constructor wherever needed.
    """
    client = MagicMock()

    # chat.completions.create
    chat_response = MagicMock()
    chat_response.choices = [MagicMock()]
    chat_response.choices[0].message.content = "{}"
    client.chat.completions.create.return_value = chat_response

    # embeddings.create
    embedding_response = MagicMock()
    embedding_response.data = [MagicMock()]
    embedding_response.data[0].embedding = [0.1] * 1536
    client.embeddings.create.return_value = embedding_response

    return client


@pytest.fixture
def mock_supabase_client():
    """Mocked Supabase client that does not hit the network."""
    client = MagicMock()
    client.table.return_value.insert.return_value.execute.return_value = MagicMock(data=[{"id": "test-uuid"}])
    client.table.return_value.select.return_value.execute.return_value = MagicMock(data=[])
    return client


# ===== FastAPI TestClient =====

@pytest.fixture
def test_client():
    """
    Provides an httpx-based TestClient for the FastAPI app.
    All external services (OpenAI, Supabase) are mocked.
    """
    from fastapi.testclient import TestClient

    # Patch heavy dependencies before importing app
    with patch("app.core.config.settings") as mock_settings, \
         patch("app.services.matching_service.MatchingService") as MockMatching:

        # Configure mock settings to behave like the real Settings
        mock_settings.ENVIRONMENT = "testing"
        mock_settings.OPENAI_API_KEY = "sk-test-key-for-unit-tests-only-1234567890"
        mock_settings.SUPABASE_URL = "https://test.supabase.co"
        mock_settings.SUPABASE_ANON_KEY = "test-anon-key"
        mock_settings.SUPABASE_SERVICE_KEY = "test-service-key"
        mock_settings.DATABASE_URL = "postgresql://test:test@localhost:5432/test"
        mock_settings.PORT = 8000
        mock_settings.ALLOWED_ORIGINS = "http://localhost:4200"
        mock_settings.allowed_origins_list = ["http://localhost:4200"]
        mock_settings.MAX_FILE_SIZE_MB = 10
        mock_settings.max_file_size_bytes = 10 * 1024 * 1024
        mock_settings.API_KEY = ""
        mock_settings.RATE_LIMIT = "1000/minute"
        mock_settings.STORAGE_BUCKET_NAME = "test-bucket"

        from app.main import app
        client = TestClient(app)
        yield client
