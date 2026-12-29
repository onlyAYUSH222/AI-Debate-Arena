import unittest
from unittest.mock import Mock, patch

from app import debate_engine


class RunDebateTests(unittest.TestCase):
    def tearDown(self):
        debate_engine._client = None

    @patch("app.debate_engine.judge_debate", return_value="judge")
    @patch("app.debate_engine.generate_con_rebuttal", return_value="con rebuttal")
    @patch("app.debate_engine.generate_pro_rebuttal", return_value="pro rebuttal")
    @patch("app.debate_engine.generate_con_argument", return_value="con opening")
    @patch("app.debate_engine.generate_pro_argument", return_value="pro opening")
    def test_runs_two_rounds_with_judge(
        self,
        generate_pro_argument,
        generate_con_argument,
        generate_pro_rebuttal,
        generate_con_rebuttal,
        judge_debate,
    ):
        result = debate_engine.run_debate(
            "Should AI replace programmers?",
            rounds=2,
            judge_enabled=True
        )

        self.assertEqual(len(result["rounds"]), 2)
        self.assertEqual(result["judge_result"], "judge")
        generate_pro_argument.assert_called_once()
        generate_con_argument.assert_called_once()
        generate_pro_rebuttal.assert_called_once()
        generate_con_rebuttal.assert_called_once()
        judge_debate.assert_called_once()

    @patch("app.debate_engine.judge_debate")
    @patch("app.debate_engine.generate_con_rebuttal")
    @patch("app.debate_engine.generate_pro_rebuttal")
    @patch("app.debate_engine.generate_con_argument", return_value="con opening")
    @patch("app.debate_engine.generate_pro_argument", return_value="pro opening")
    def test_runs_one_round_without_judge(
        self,
        generate_pro_argument,
        generate_con_argument,
        generate_pro_rebuttal,
        generate_con_rebuttal,
        judge_debate,
    ):
        result = debate_engine.run_debate(
            "Should schools ban homework?",
            rounds=1,
            judge_enabled=False
        )

        self.assertEqual(len(result["rounds"]), 1)
        self.assertIsNone(result["judge_result"])
        generate_pro_argument.assert_called_once()
        generate_con_argument.assert_called_once()
        generate_pro_rebuttal.assert_not_called()
        generate_con_rebuttal.assert_not_called()
        judge_debate.assert_not_called()

    def test_rejects_blank_topic(self):
        with self.assertRaises(ValueError):
            debate_engine.run_debate("   ")

    def test_rejects_invalid_round_count(self):
        with self.assertRaises(ValueError):
            debate_engine.run_debate("Topic", rounds=3)

    @patch.dict(
        "os.environ",
        {
            "GEMINI_API_KEY": "test-key",
            "HTTP_PROXY": "http://127.0.0.1:9999",
            "HTTPS_PROXY": "http://127.0.0.1:9999",
            "ALL_PROXY": "http://127.0.0.1:9999",
            "http_proxy": "http://127.0.0.1:9999",
            "https_proxy": "http://127.0.0.1:9999",
            "all_proxy": "http://127.0.0.1:9999",
        },
        clear=True,
    )
    @patch("app.debate_engine.genai.Client", return_value=Mock())
    def test_clears_proxy_environment_before_creating_client(self, client):
        debate_engine.get_client()

        for proxy_var in debate_engine.PROXY_ENV_VARS:
            self.assertNotIn(proxy_var, debate_engine.os.environ)

        client.assert_called_once_with(api_key="test-key")


if __name__ == "__main__":
    unittest.main()
