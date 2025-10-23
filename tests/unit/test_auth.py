"""Unit tests for authentication service."""

from unittest.mock import Mock

import pytest
from fastapi import HTTPException

from src.config import Config
from src.services.auth import AuthService


class TestBearerAuth:
    """Tests for Bearer token authentication."""

    @pytest.fixture
    def auth_service_bearer(self):
        """Create auth service with bearer config."""
        with pytest.mock.patch("src.services.auth.config") as mock_config:
            mock_config.auth_type = "bearer"
            mock_config.auth_token = "valid-token"
            return AuthService()

    @pytest.mark.asyncio
    async def test_bearer_auth_success(self, auth_service_bearer):
        """Test successful bearer authentication."""
        mock_request = Mock()
        mock_request.headers.get.return_value = "Bearer valid-token"

        result = await auth_service_bearer.authenticate(mock_request)
        assert result is True

    @pytest.mark.asyncio
    async def test_bearer_auth_missing_header(self, auth_service_bearer):
        """Test bearer auth fails without Authorization header."""
        mock_request = Mock()
        mock_request.headers.get.return_value = None

        with pytest.raises(HTTPException) as exc_info:
            await auth_service_bearer.authenticate(mock_request)

        assert exc_info.value.status_code == 401

    @pytest.mark.asyncio
    async def test_bearer_auth_invalid_token(self, auth_service_bearer):
        """Test bearer auth fails with invalid token."""
        mock_request = Mock()
        mock_request.headers.get.return_value = "Bearer wrong-token"

        with pytest.raises(HTTPException) as exc_info:
            await auth_service_bearer.authenticate(mock_request)

        assert exc_info.value.status_code == 401

    @pytest.mark.asyncio
    async def test_bearer_auth_wrong_scheme(self, auth_service_bearer):
        """Test bearer auth fails with wrong scheme."""
        mock_request = Mock()
        mock_request.headers.get.return_value = "Basic sometoken"

        with pytest.raises(HTTPException) as exc_info:
            await auth_service_bearer.authenticate(mock_request)

        assert exc_info.value.status_code == 401


class TestBasicAuth:
    """Tests for Basic authentication."""

    @pytest.fixture
    def auth_service_basic(self):
        """Create auth service with basic auth config."""
        with pytest.mock.patch("src.services.auth.config") as mock_config:
            mock_config.auth_type = "basic"
            mock_config.auth_username = "testuser"
            mock_config.auth_password = "testpass"
            return AuthService()

    @pytest.mark.asyncio
    async def test_basic_auth_success(self, auth_service_basic):
        """Test successful basic authentication."""
        import base64

        credentials = base64.b64encode(b"testuser:testpass").decode()
        mock_request = Mock()
        mock_request.headers.get.return_value = f"Basic {credentials}"

        result = await auth_service_basic.authenticate(mock_request)
        assert result is True

    @pytest.mark.asyncio
    async def test_basic_auth_wrong_credentials(self, auth_service_basic):
        """Test basic auth fails with wrong credentials."""
        import base64

        credentials = base64.b64encode(b"wrong:credentials").decode()
        mock_request = Mock()
        mock_request.headers.get.return_value = f"Basic {credentials}"

        with pytest.raises(HTTPException) as exc_info:
            await auth_service_basic.authenticate(mock_request)

        assert exc_info.value.status_code == 401


class TestHeaderAuth:
    """Tests for custom header authentication."""

    @pytest.fixture
    def auth_service_header(self):
        """Create auth service with header auth config."""
        with pytest.mock.patch("src.services.auth.config") as mock_config:
            mock_config.auth_type = "header"
            mock_config.auth_header_name = "X-API-Key"
            mock_config.auth_header_value = "secret-key"
            return AuthService()

    @pytest.mark.asyncio
    async def test_header_auth_success(self, auth_service_header):
        """Test successful header authentication."""
        mock_request = Mock()
        mock_request.headers.get.return_value = "secret-key"

        result = await auth_service_header.authenticate(mock_request)
        assert result is True

    @pytest.mark.asyncio
    async def test_header_auth_missing_header(self, auth_service_header):
        """Test header auth fails without required header."""
        mock_request = Mock()
        mock_request.headers.get.return_value = None

        with pytest.raises(HTTPException) as exc_info:
            await auth_service_header.authenticate(mock_request)

        assert exc_info.value.status_code == 401

    @pytest.mark.asyncio
    async def test_header_auth_wrong_value(self, auth_service_header):
        """Test header auth fails with wrong value."""
        mock_request = Mock()
        mock_request.headers.get.return_value = "wrong-key"

        with pytest.raises(HTTPException) as exc_info:
            await auth_service_header.authenticate(mock_request)

        assert exc_info.value.status_code == 401


class TestNoAuth:
    """Tests for no authentication."""

    @pytest.fixture
    def auth_service_none(self):
        """Create auth service with no auth."""
        with pytest.mock.patch("src.services.auth.config") as mock_config:
            mock_config.auth_type = "none"
            return AuthService()

    @pytest.mark.asyncio
    async def test_no_auth_always_succeeds(self, auth_service_none):
        """Test that no auth always allows access."""
        mock_request = Mock()

        result = await auth_service_none.authenticate(mock_request)
        assert result is True


class TestSecureCompare:
    """Tests for timing-safe string comparison."""

    @pytest.fixture
    def auth_service(self):
        """Create basic auth service."""
        with pytest.mock.patch("src.services.auth.config") as mock_config:
            mock_config.auth_type = "none"
            return AuthService()

    def test_secure_compare_equal_strings(self, auth_service):
        """Test secure compare with equal strings."""
        assert auth_service._secure_compare("test", "test") is True

    def test_secure_compare_different_strings(self, auth_service):
        """Test secure compare with different strings."""
        assert auth_service._secure_compare("test", "different") is False

    def test_secure_compare_none_values(self, auth_service):
        """Test secure compare with None values."""
        assert auth_service._secure_compare(None, "test") is False
        assert auth_service._secure_compare("test", None) is False
        assert auth_service._secure_compare(None, None) is False
