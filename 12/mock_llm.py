import re
from datetime import datetime
from operator import add, sub, mul, truediv


def run_tool(name, arguments):
    if name == 'clock':
        return datetime.now().isoformat(timespec='seconds')
    if name == 'calculator':
        a, b, op = arguments['a'], arguments['b'], arguments['op']
        return str({'+': add, '-': sub, '*': mul, '/': truediv}[op](a, b))
    return '未知工具'


def mock_api(messages, tools=False):
    last = messages[-1]
    if last['role'] == 'tool':
        return {'role': 'assistant', 'content': '工具執行結果：' + last['content']}
    question = last['content']
    if tools:
        match = re.search(r'(-?\d+(?:\.\d+)?)\s*([+*/-])\s*(-?\d+(?:\.\d+)?)', question)
        if match:
            a, op, b = match.groups()
            return {'role': 'assistant', 'tool_call': {'name': 'calculator', 'arguments': {'a': float(a), 'b': float(b), 'op': op}}}
        if '時間' in question:
            return {'role': 'assistant', 'tool_call': {'name': 'clock', 'arguments': {}}}
    if question.startswith('我叫'):
        answer = '你好，' + question[2:].strip() + '！'
    elif '名字' in question:
        names = [m['content'][2:].strip() for m in messages if m['role'] == 'user' and m['content'].startswith('我叫')]
        answer = '你的名字是 ' + names[-1] if names else '我還不知道你的名字。'
    elif 'LLM' in question.upper():
        answer = 'LLM 是大型語言模型，可根據輸入產生文字。'
    elif 'agent' in question.lower():
        answer = 'Agent 可以選擇工具、執行工具並依結果繼續處理任務。'
    else:
        answer = '模擬模型收到：' + question
    return {'role': 'assistant', 'content': answer}
