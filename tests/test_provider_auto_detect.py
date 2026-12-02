"""Tests for provider auto-detection."""
from server.core.providers import auto_detect_available, get_provider, list_providers


def test_auto_detect_available():
    """Test auto-detection of available providers."""
    available = auto_detect_available()
    # At minimum, mock provider should always be available
    assert len(available) > 0, "At least mock provider should be available"
    # Check that all returned providers have is_available() returning True
    for provider in available:
        assert provider.is_available(), f"Provider {provider.name} should be available"


def test_auto_detect_mock_provider():
    """Test that mock provider is detected by auto-detection."""
    available = auto_detect_available()
    mock_providers = [p for p in available if p.name == "mock"]
    assert len(mock_providers) >= 1, "Mock provider should be auto-detected"


def test_auto_detect_registry_consistency():
    """Test that auto-detection is consistent with registry."""
    available = auto_detect_available()
    registered = list_providers()
    # All auto-detected providers should be in the registry
    for provider in available:
        assert provider in registered, f"Provider {provider.name} from auto-detect should be in registry"


def test_get_provider_basic():
    """Test getting a provider by name."""
    provider = get_provider("mock")
    assert provider is not None
    assert provider.name == "mock"


def test_get_provider_nonexistent():
    """Test getting a non-existent provider returns None."""
    provider = get_provider("nonexistent")
    assert provider is None


def test_list_providers_has_mock():
    """Test that list_providers includes mock."""
    providers = list_providers()
    mock_providers = [p for p in providers if p.name == "mock"]
    assert len(mock_providers) >= 1
