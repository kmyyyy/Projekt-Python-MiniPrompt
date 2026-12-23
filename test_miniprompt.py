import os
import unittest
from unittest.mock import Mock, patch
import requests

from llm_client import LLMClient
from modes.rewrite import rewrite


class TestMiniPrompt(unittest.TestCase):

    def test_missing_key(self):
        with patch.dict(os.environ, {"LLM_API_KEY": ""}):
            with self.assertRaises(RuntimeError):
                LLMClient()

    @patch("llm_client.requests.post")
    def test_generate(self, post):
        post.return_value.status_code = 200
        post.return_value.json.return_value = {
            "candidates": [
                {"content": {"parts": [{"text": "Testowa odpowiedź"}]}}
            ]
        }

        with patch.dict(os.environ, {"LLM_API_KEY": "test-key"}):
            self.assertEqual(LLMClient().generate("Test"), "Testowa odpowiedź")

    @patch("llm_client.requests.post")
    def test_network_error(self, post):
        post.side_effect = requests.ConnectionError()

        with patch.dict(os.environ, {"LLM_API_KEY": "test-key"}):
            with self.assertRaisesRegex(RuntimeError, "Błąd połączenia"):
                LLMClient().generate("Test")

    @patch("llm_client.requests.post")
    def test_limit(self, post):
        post.return_value.status_code = 429

        with patch.dict(os.environ, {"LLM_API_KEY": "test-key"}):
            with self.assertRaisesRegex(RuntimeError, "limit"):
                LLMClient().generate("Test")

    def test_rewrite(self):
        client = Mock()
        client.generate.return_value = "Poprawiony tekst"

        styles = [("formal", "formalnym"), ("casual", "swobodnym"), ("short", "Skróć")]

        for style, instruction in styles:
            with patch("builtins.input", side_effect=["Hej", style]):
                self.assertEqual(rewrite(client), ("Hej", "Poprawiony tekst"))

            self.assertIn(instruction, client.generate.call_args[0][0])

    def test_invalid_input(self):
        client = Mock()
        client.generate.return_value = "Poprawiony tekst"

        with patch("builtins.input", side_effect=["", "Hej", "zly", "FORMAL"]):
            self.assertEqual(rewrite(client), ("Hej", "Poprawiony tekst"))


if __name__ == "__main__":
    unittest.main()
