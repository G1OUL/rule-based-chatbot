import unittest
from unittest.mock import patch

import main


def question(text):
    return [{"role": "user", "content": text}]


class ChatTests(unittest.TestCase):
    @patch("main.city_info")
    def test_city(self, city):
        main.local(question("What's the weather in New Delhi today?"), False)
        city.assert_called_with("new delhi", False)
        main.local(question("What time is it in London?"), False)
        city.assert_called_with("london", True)

    @patch("main.headlines")
    def test_news(self, news):
        main.local(question("Latest news about science"), False)
        news.assert_called_with("science")
        main.local(question("Space exploration"), True)
        news.assert_called_with("space exploration")

    @patch("main.fetch")
    def test_conversation(self, fetch):
        fetch.return_value = {"message": {"content": "A fictional concept."}}
        messages = question("What is time travel?")
        messages += [{"role": "assistant", "content": "Moving across time."}]
        messages += question("Can I do that today?")
        main.local(messages, False)
        self.assertEqual(fetch.call_args.args[1]["messages"][1:], messages)
        main.local(question("What is time travel?"), False)
        self.assertEqual(fetch.call_count, 2)

    @patch("main.fetch")
    def test_search_and_sources(self, fetch):
        citation = {"type": "url_citation", "title": "Source", "url": "https://example.com"}
        fetch.return_value = {"output": [{"type": "web_search_call"},
            {"type": "message", "content": [{"text": "An answer", "annotations": [
                citation, citation, dict(citation, url="javascript:bad")]}]}]}
        response = main.cloud(question("What happened today?"), True)
        self.assertEqual(fetch.call_args.args[1]["tool_choice"], "required")
        self.assertEqual(response["sources"], [{"title": "Source", "url": "https://example.com"}])
        main.cloud(question("Hello"), False)
        self.assertEqual(fetch.call_args.args[1]["tool_choice"], "auto")

    @patch("main.fetch", side_effect=TimeoutError)
    def test_timeout(self, fetch):
        self.assertIn("error", main.chat(question("Explain gravity")))
