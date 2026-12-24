import io
import json
import os
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from ai_agent import OpenRouterError, _request_completion


class OpenRouterRequestTests(unittest.TestCase):
    @patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key", "OPENROUTER_MODEL": "test/model"})
    @patch("ai_agent.urlopen")
    def test_sends_chat_and_returns_assistant_text(self, mock_urlopen):
        mock_urlopen.return_value.__enter__.return_value = io.BytesIO(
            b'{"choices":[{"message":{"content":"Salom!"}}]}'
        )

        result = _request_completion([{"role": "user", "content": "Salom"}])

        self.assertEqual(result, "Salom!")
        request = mock_urlopen.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
        self.assertEqual(json.loads(request.data)["model"], "test/model")

    @patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"})
    @patch("ai_agent.urlopen", side_effect=HTTPError("url", 401, "unauthorized", {}, None))
    def test_does_not_expose_api_key_on_auth_error(self, _mock_urlopen):
        with self.assertRaises(OpenRouterError) as error:
            _request_completion([])

        self.assertNotIn("test-key", str(error.exception))
        self.assertIn("noto‘g‘ri", str(error.exception))

    @patch.dict(os.environ, {}, clear=True)
    def test_requires_api_key(self):
        with self.assertRaisesRegex(OpenRouterError, "OPENROUTER_API_KEY"):
            _request_completion([])


if __name__ == "__main__":
    unittest.main()
