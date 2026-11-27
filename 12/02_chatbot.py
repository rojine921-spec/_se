from mock_llm import mock_api

messages = []
while True:
    question = input('你：')
    if question == 'exit':
        break
    messages.append({'role': 'user', 'content': question})
    response = mock_api(messages)
    messages.append(response)
    print('AI:', response['content'])
