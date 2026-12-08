import unittest
from unittest.mock import patch
from urllib3.util import Retry

from codeocean.client import CodeOcean


class TestClient(unittest.TestCase):
    """Test cases for the CodeOcean client class."""

    def setUp(self):
        """Set up test fixtures."""
        self.test_domain = "https://codeocean.acme.com"
        self.test_token = "test_token_123"
        self.test_agent_id = "test_agent_456"
        self.test_agent_session_id = "6f1c2a3e-8b4d-4e5f-9a6b-7c8d9e0f1a2b"
        self.test_space_id = "3b2a1c0d-9e8f-4a7b-8c6d-5e4f3a2b1c0d"

    def test_basic_init(self):
        """Test a basic client initialization."""
        client = CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
        )

        # Verify base URL is set correctly
        self.assertEqual(client.session.base_url, f"{self.test_domain}/api/v1/")

        # Verify auth is correctly set
        self.assertEqual(client.session.auth, (self.test_token, ""))

        # Verify the session headers are correctly configured
        headers = client.session.headers
        self.assertIn("Content-Type", headers)
        self.assertEqual(headers["Content-Type"], "application/json")
        self.assertIn("Min-Server-Version", headers)
        self.assertEqual(headers["Min-Server-Version"], CodeOcean.MIN_SERVER_VERSION)

    @patch("codeocean.client.TCPKeepAliveAdapter")
    def test_retry_configuration_types(self, mock_adapter):
        """Test that both integer and Retry object work for retries parameter."""
        # Test with integer
        CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            retries=5,
        )

        # Test with Retry object
        retry_obj = Retry(total=3, backoff_factor=0.3)
        CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            retries=retry_obj,
        )

        # Assert both configurations work
        self.assertEqual(mock_adapter.call_count, 2)
        mock_adapter.assert_any_call(max_retries=5)
        mock_adapter.assert_any_call(max_retries=retry_obj)

    def test_agent_id_header_set_when_provided(self):
        """Test that Agent-Id header is set when agent_id is provided."""
        client = CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            agent_id=self.test_agent_id,
        )

        # Verify the session headers are correctly configured
        headers = client.session.headers
        self.assertIn("Agent-Id", headers)
        self.assertEqual(headers["Agent-Id"], self.test_agent_id)

    def test_agent_id_header_not_set_when_none(self):
        """Test that Agent-Id header is not set when agent_id is None."""
        client = CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            agent_id=None,
        )

        # Verify the session headers are correctly configured
        headers = client.session.headers
        self.assertNotIn("Agent-Id", headers)

    def test_agent_session_id_header_set_when_provided(self):
        """Test that Agent-Session-Id header is set when agent_session_id is provided."""
        client = CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            agent_session_id=self.test_agent_session_id,
        )

        # Verify the session headers are correctly configured
        headers = client.session.headers
        self.assertIn("Agent-Session-Id", headers)
        self.assertEqual(headers["Agent-Session-Id"], self.test_agent_session_id)

    def test_agent_session_id_header_not_set_when_none(self):
        """Test that Agent-Session-Id header is not set when agent_session_id is None."""
        client = CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            agent_session_id=None,
        )

        # Verify the session headers are correctly configured
        headers = client.session.headers
        self.assertNotIn("Agent-Session-Id", headers)

    def test_space_id_header_set_when_provided(self):
        """Test that Space-ID header is set when space_id is provided."""
        client = CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            space_id=self.test_space_id,
        )

        # Verify the session headers are correctly configured
        headers = client.session.headers
        self.assertIn("Space-ID", headers)
        self.assertEqual(headers["Space-ID"], self.test_space_id)

    def test_space_id_header_not_set_when_none(self):
        """Test that Space-ID header is not set when space_id is None."""
        client = CodeOcean(
            domain=self.test_domain,
            token=self.test_token,
            space_id=None,
        )

        # Verify the session headers are correctly configured
        headers = client.session.headers
        self.assertNotIn("Space-ID", headers)
