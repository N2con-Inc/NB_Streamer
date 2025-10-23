"""Unit tests for configuration module."""

import os
from unittest.mock import patch

import pytest

from src.config import Config


class TestConfigValidation:
    """Tests for configuration validation."""

    def test_default_config_values(self):
        """Test default configuration values."""
        config = Config()

        assert config.host == "0.0.0.0"
        assert config.port == 8080
        assert config.debug is False
        assert config.graylog_host == "localhost"
        assert config.graylog_port == 12201
        assert config.graylog_protocol == "udp"
        assert config.auth_type == "none"
        assert config.log_level == "INFO"

    def test_bearer_auth_requires_token(self):
        """Test that bearer auth requires token."""
        with pytest.raises(ValueError, match="Bearer token is required"):
            config = Config(nb_auth_type="bearer", nb_auth_token=None)
            config.validate_startup_configuration()

    def test_basic_auth_requires_credentials(self):
        """Test that basic auth requires username and password."""
        with pytest.raises(ValueError, match="Username and password are required"):
            config = Config(
                nb_auth_type="basic",
                nb_auth_username="user",
                nb_auth_password=None
            )
            config.validate_startup_configuration()

    def test_header_auth_requires_header_config(self):
        """Test that header auth requires header name and value."""
        with pytest.raises(ValueError, match="Header name and value are required"):
            config = Config(
                nb_auth_type="header",
                nb_auth_header_name="X-API-Key",
                nb_auth_header_value=None
            )
            config.validate_startup_configuration()

    def test_valid_bearer_config(self):
        """Test valid bearer configuration."""
        config = Config(nb_auth_type="bearer", nb_auth_token="test-token")
        config.validate_startup_configuration()  # Should not raise

        assert config.auth_type == "bearer"
        assert config.auth_token == "test-token"

    def test_valid_basic_config(self):
        """Test valid basic auth configuration."""
        config = Config(
            nb_auth_type="basic",
            nb_auth_username="testuser",
            nb_auth_password="testpass"
        )
        config.validate_startup_configuration()  # Should not raise

        assert config.auth_type == "basic"
        assert config.auth_username == "testuser"
        assert config.auth_password == "testpass"

    def test_valid_header_config(self):
        """Test valid header auth configuration."""
        config = Config(
            nb_auth_type="header",
            nb_auth_header_name="X-API-Key",
            nb_auth_header_value="secret-key"
        )
        config.validate_startup_configuration()  # Should not raise

        assert config.auth_type == "header"
        assert config.auth_header_name == "X-API-Key"
        assert config.auth_header_value == "secret-key"


class TestTenantValidation:
    """Tests for tenant name validation."""

    def test_validate_valid_tenant_names(self):
        """Test validation of valid tenant names."""
        config = Config()

        valid_names = [
            "customer-a",
            "customer_b",
            "test123",
            "UPPERCASE",
            "Mixed-Case_123"
        ]

        for name in valid_names:
            assert config.validate_tenant_format(name) is True

    def test_validate_invalid_tenant_names(self):
        """Test validation of invalid tenant names."""
        config = Config()

        invalid_names = [
            "",
            "tenant with spaces",
            "tenant!special",
            "tenant@example",
            "tenant.with.dots",
            "tenant/with/slash"
        ]

        for name in invalid_names:
            assert config.validate_tenant_format(name) is False


class TestConfigProperties:
    """Tests for configuration property access."""

    def test_property_access(self):
        """Test that properties correctly expose config values."""
        config = Config(
            nb_host="192.168.1.100",
            nb_port=9000,
            nb_debug=True,
            nb_graylog_host="graylog.example.com",
            nb_graylog_port=12301,
            nb_graylog_protocol="tcp",
            nb_compression_enabled=False,
            nb_max_message_size=16384
        )

        assert config.host == "192.168.1.100"
        assert config.port == 9000
        assert config.debug is True
        assert config.graylog_host == "graylog.example.com"
        assert config.graylog_port == 12301
        assert config.graylog_protocol == "tcp"
        assert config.compression_enabled is False
        assert config.max_message_size == 16384


class TestEnvironmentVariables:
    """Tests for environment variable loading."""

    @patch.dict(os.environ, {
        "NB_HOST": "0.0.0.0",
        "NB_PORT": "8000",
        "NB_GRAYLOG_HOST": "graylog.local",
        "NB_AUTH_TYPE": "bearer",
        "NB_AUTH_TOKEN": "env-token"
    })
    def test_load_from_environment(self):
        """Test loading configuration from environment variables."""
        config = Config()

        assert config.host == "0.0.0.0"
        assert config.port == 8000
        assert config.graylog_host == "graylog.local"
        assert config.auth_type == "bearer"
        assert config.auth_token == "env-token"


class TestProtocolValidation:
    """Tests for protocol validation."""

    def test_valid_protocols(self):
        """Test that valid protocols are accepted."""
        for protocol in ["udp", "tcp"]:
            config = Config(nb_graylog_protocol=protocol)
            assert config.graylog_protocol == protocol

    def test_default_protocol(self):
        """Test default protocol is udp."""
        config = Config()
        assert config.graylog_protocol == "udp"


class TestLogLevelValidation:
    """Tests for log level validation."""

    def test_valid_log_levels(self):
        """Test that valid log levels are accepted."""
        for level in ["DEBUG", "INFO", "WARNING", "ERROR"]:
            config = Config(nb_log_level=level)
            assert config.log_level == level

    def test_default_log_level(self):
        """Test default log level is INFO."""
        config = Config()
        assert config.log_level == "INFO"
