from mock_llm import mock_api, run_tool

messages = [{'role': 'user', 'content': '請計算 25 * 16'}]
response = mock_api(messages, tools=True)
call = response['tool_call']
print('模型選擇工具：', call)
result = run_tool(call['name'], call['arguments'])
print('工具結果：', result)
