"""Unit tests for GELF models and transformations."""

import json

import pytest

from src.models.gelf import (
    GELFMessage,
    convert_go_timestamp_to_iso,
    enhance_address_fields,
    flatten_dict,
    parse_go_map,
    parse_ip_port,
    parse_json_fields,
)


class TestGoTimestampConversion:
    """Tests for Go timestamp to ISO conversion (NetBird bug workaround)."""

    def test_convert_go_timestamp(self):
        """Test conversion of Go timestamp format."""
        go_timestamp = "2025-08-28 23:04:20.987971503 +0000 UTC"
        iso_timestamp = convert_go_timestamp_to_iso(go_timestamp)

        assert iso_timestamp == "2025-08-28T23:04:20.987Z"
        assert "T" in iso_timestamp
        assert iso_timestamp.endswith("Z")

    def test_convert_go_timestamp_with_html_entity(self):
        """Test conversion with HTML-encoded plus sign."""
        go_timestamp = "2025-08-28 23:04:20.987971503 &#43;0000 UTC"
        iso_timestamp = convert_go_timestamp_to_iso(go_timestamp)

        assert iso_timestamp == "2025-08-28T23:04:20.987Z"

    def test_convert_non_go_timestamp(self):
        """Test that non-Go timestamps are returned unchanged."""
        regular_timestamp = "2025-08-28T23:04:20.987Z"
        result = convert_go_timestamp_to_iso(regular_timestamp)

        assert result == regular_timestamp

    def test_convert_invalid_input(self):
        """Test conversion with invalid input."""
        assert convert_go_timestamp_to_iso(None) is None
        assert convert_go_timestamp_to_iso(123) == 123
        assert convert_go_timestamp_to_iso("not a timestamp") == "not a timestamp"


class TestGoMapParser:
    """Tests for Go map string parser (NetBird bug workaround)."""

    def test_parse_simple_go_map(self):
        """Test parsing simple Go map."""
        go_map_string = "map[key1:value1 key2:value2]"
        result = parse_go_map(go_map_string)

        assert result == {"key1": "value1", "key2": "value2"}

    def test_parse_go_map_with_timestamp(self):
        """Test parsing Go map with timestamp field."""
        go_map_string = "map[destination_addr:10.0.1.5:8266 received_timestamp:2025-08-28 23:31:16.312662603 +0000 UTC]"
        result = parse_go_map(go_map_string)

        assert "destination_addr" in result
        assert result["destination_addr"] == "10.0.1.5:8266"
        assert "received_timestamp" in result
        # Timestamp should be converted to ISO format
        assert "T" in result["received_timestamp"]

    def test_parse_go_map_empty_values(self):
        """Test parsing Go map with empty values."""
        go_map_string = "map[key1: key2:value2]"
        result = parse_go_map(go_map_string)

        assert result["key1"] == ""
        assert result["key2"] == "value2"

    def test_parse_invalid_go_map(self):
        """Test parsing invalid Go map returns None."""
        assert parse_go_map("not a go map") is None
        assert parse_go_map("map[]") == {}

    def test_parse_go_map_with_special_characters(self):
        """Test parsing Go map with special characters in values."""
        go_map_string = "map[key1:value-with-dash key2:value_with_underscore]"
        result = parse_go_map(go_map_string)

        assert result["key1"] == "value-with-dash"
        assert result["key2"] == "value_with_underscore"


class TestIPPortParsing:
    """Tests for IP:port parsing functionality."""

    def test_parse_ipv4_with_port(self):
        """Test parsing IPv4 address with port."""
        ip, port = parse_ip_port("192.168.1.100:8080")

        assert ip == "192.168.1.100"
        assert port == "8080"

    def test_parse_ipv6_with_port(self):
        """Test parsing IPv6 address with port."""
        ip, port = parse_ip_port("[2001:db8::1]:8080")

        assert ip == "2001:db8::1"
        assert port == "8080"

    def test_parse_ip_without_port(self):
        """Test parsing IP address without port."""
        ip, port = parse_ip_port("192.168.1.100")

        assert ip == "192.168.1.100"
        assert port is None

    def test_parse_invalid_input(self):
        """Test parsing invalid input."""
        ip, port = parse_ip_port("not-an-ip")

        assert ip == "not-an-ip"
        assert port is None

    def test_parse_non_string_input(self):
        """Test parsing non-string input."""
        ip, port = parse_ip_port(12345)

        assert ip == "12345"
        assert port is None


class TestAddressFieldEnhancement:
    """Tests for address field enhancement."""

    def test_enhance_destination_addr(self):
        """Test enhancing destination_addr field."""
        data = {"destination_addr": "10.0.1.5:8266"}
        enhanced = enhance_address_fields(data)

        assert enhanced["destination_addr"] == "10.0.1.5"
        assert enhanced["destination_port"] == "8266"

    def test_enhance_source_addr(self):
        """Test enhancing source_addr field."""
        data = {"source_addr": "192.168.1.100:443"}
        enhanced = enhance_address_fields(data)

        assert enhanced["source_addr"] == "192.168.1.100"
        assert enhanced["source_port"] == "443"

    def test_enhance_multiple_addr_fields(self):
        """Test enhancing multiple address fields."""
        data = {
            "source_addr": "192.168.1.1:443",
            "destination_addr": "10.0.0.1:8080"
        }
        enhanced = enhance_address_fields(data)

        assert enhanced["source_addr"] == "192.168.1.1"
        assert enhanced["source_port"] == "443"
        assert enhanced["destination_addr"] == "10.0.0.1"
        assert enhanced["destination_port"] == "8080"

    def test_enhance_preserves_other_fields(self):
        """Test that non-address fields are preserved."""
        data = {
            "source_addr": "192.168.1.1:443",
            "other_field": "value",
            "numeric_field": 123
        }
        enhanced = enhance_address_fields(data)

        assert enhanced["other_field"] == "value"
        assert enhanced["numeric_field"] == 123


class TestDictFlattening:
    """Tests for dictionary flattening functionality."""

    def test_flatten_simple_dict(self):
        """Test flattening simple dictionary."""
        data = {"key": "value"}
        flattened = flatten_dict(data)

        assert flattened == {"key": "value"}

    def test_flatten_nested_dict(self):
        """Test flattening nested dictionary."""
        data = {"outer": {"inner": "value"}}
        flattened = flatten_dict(data)

        assert flattened == {"outer_inner": "value"}

    def test_flatten_deeply_nested_dict(self):
        """Test flattening deeply nested dictionary."""
        data = {"level1": {"level2": {"level3": "value"}}}
        flattened = flatten_dict(data)

        assert flattened == {"level1_level2_level3": "value"}

    def test_flatten_dict_with_list(self):
        """Test flattening dictionary with list."""
        data = {"key": ["item1", "item2"]}
        flattened = flatten_dict(data)

        assert "key" in flattened
        # List should be converted to JSON string
        assert isinstance(flattened["key"], str)

    def test_flatten_dict_with_none(self):
        """Test that None values are skipped."""
        data = {"key1": "value1", "key2": None}
        flattened = flatten_dict(data)

        assert "key1" in flattened
        assert "key2" not in flattened


class TestJSONFieldParsing:
    """Tests for JSON field parsing."""

    def test_parse_json_string_field(self):
        """Test parsing JSON string in field."""
        data = {"meta": '{"key": "value"}'}
        parsed = parse_json_fields(data)

        assert isinstance(parsed["meta"], dict)
        assert parsed["meta"]["key"] == "value"

    def test_parse_go_map_field(self):
        """Test parsing Go map format in field."""
        data = {"meta": "map[key:value]"}
        parsed = parse_json_fields(data)

        assert isinstance(parsed["meta"], dict)
        assert parsed["meta"]["key"] == "value"

    def test_parse_mixed_fields(self):
        """Test parsing with both JSON and regular fields."""
        data = {
            "meta": '{"key": "value"}',
            "regular_field": "regular value"
        }
        parsed = parse_json_fields(data)

        assert isinstance(parsed["meta"], dict)
        assert parsed["regular_field"] == "regular value"

    def test_parse_preserves_non_parseable_fields(self):
        """Test that non-parseable fields are preserved."""
        data = {"field": "not json"}
        parsed = parse_json_fields(data)

        assert parsed["field"] == "not json"


class TestGELFMessage:
    """Tests for GELF message model."""

    def test_gelf_message_creation(self):
        """Test creating GELF message with required fields."""
        message = GELFMessage(
            host="test-host",
            short_message="Test message"
        )

        assert message.host == "test-host"
        assert message.short_message == "Test message"
        assert message.version == "1.1"
        assert message.level == 6  # Default INFO level
        assert message.facility == "nb_streamer"

    def test_gelf_message_with_custom_fields(self):
        """Test GELF message with custom fields."""
        message = GELFMessage(
            host="test-host",
            short_message="Test",
            custom_fields={"tenant": "test-tenant", "event_type": "test"}
        )

        assert "_tenant" in message.custom_fields
        assert "_event_type" in message.custom_fields

    def test_gelf_message_dict_output(self):
        """Test GELF message dictionary output."""
        message = GELFMessage(
            host="test-host",
            short_message="Test",
            custom_fields={"tenant": "test"}
        )

        output = message.dict()

        assert output["host"] == "test-host"
        assert output["short_message"] == "Test"
        assert "_tenant" in output

    def test_gelf_message_from_netbird_event(self):
        """Test creating GELF from NetBird event."""
        event_data = {
            "ID": "event-123",
            "Timestamp": "2025-08-28T23:04:20.987Z",
            "Message": "Test event",
            "InitiatorID": "user-1",
            "TargetID": "peer-1"
        }

        message = GELFMessage.from_netbird_event(
            event_data=event_data,
            host="test-host",
            tenant_id="test-tenant"
        )

        assert message.host == "test-host"
        assert "_NB_tenant" in message.custom_fields
        assert message.custom_fields["_NB_tenant"] == "test-tenant"

    def test_gelf_message_level_mapping(self):
        """Test log level string to syslog level mapping."""
        event_data_error = {
            "ID": "event-123",
            "Message": "Error event",
            "level": "ERROR"
        }

        message = GELFMessage.from_netbird_event(
            event_data=event_data_error,
            host="test-host",
            tenant_id="test"
        )

        assert message.level == 3  # ERROR level

    def test_gelf_message_to_json(self):
        """Test GELF message JSON serialization."""
        message = GELFMessage(
            host="test-host",
            short_message="Test"
        )

        json_str = message.to_json()

        assert isinstance(json_str, str)
        parsed = json.loads(json_str)
        assert parsed["host"] == "test-host"


class TestTimestampHandling:
    """Tests for timestamp handling in GELF messages."""

    def test_auto_timestamp(self):
        """Test automatic timestamp generation."""
        message = GELFMessage(
            host="test",
            short_message="test"
        )

        assert message.timestamp is not None
        assert isinstance(message.timestamp, float)

    def test_custom_timestamp(self):
        """Test custom timestamp."""
        custom_timestamp = 1693261460.987
        message = GELFMessage(
            host="test",
            short_message="test",
            timestamp=custom_timestamp
        )

        assert message.timestamp == custom_timestamp
