import unittest
from importlib import import_module
from mock_llm import mock_api

agent = import_module('04_agent').agent


class AgentTests(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(agent('25 * 16'), '工具執行結果：400.0')

    def test_memory(self):
        history = []
        agent('我叫 Benny', history)
        self.assertEqual(agent('我的名字是什麼？', history), '你的名字是 Benny')

    def test_clock(self):
        self.assertRegex(agent('現在時間'), r'\d{4}-\d{2}-\d{2}T')

    def test_division_by_zero(self):
        self.assertIn('錯誤', agent('1 / 0'))

    def test_normal_answer(self):
        self.assertIn('大型語言模型', agent('什麼是 LLM？'))

    def test_step_limit(self):
        self.assertEqual(agent('1 + 2', max_steps=1), '已達最大執行步數。')


if __name__ == '__main__':
    unittest.main()
