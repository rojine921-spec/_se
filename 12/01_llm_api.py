from mock_llm import mock_api

messages = [{'role': 'user', 'content': '什麼是 LLM？'}]
response = mock_api(messages)
print('AI:', response['content'])
