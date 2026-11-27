from mock_llm import mock_api, run_tool


def agent(question, messages=None, max_steps=5):
    if messages is None:
        messages = []
    messages.append({'role': 'user', 'content': question})
    for _ in range(max_steps):
        response = mock_api(messages, tools=True)
        messages.append(response)
        if 'tool_call' not in response:
            return response['content']
        call = response['tool_call']
        try:
            result = run_tool(call['name'], call['arguments'])
        except (ValueError, ZeroDivisionError, KeyError, TypeError) as error:
            result = '錯誤：' + str(error)
        messages.append({'role': 'tool', 'content': result})
    return '已達最大執行步數。'


if __name__ == '__main__':
    history = []
    while True:
        question = input('你：')
        if question == 'exit':
            break
        print('Agent:', agent(question, history))
