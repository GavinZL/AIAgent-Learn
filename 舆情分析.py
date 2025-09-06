import json
import os

import dashscope
from dashscope.api_entities.dashscope_response import Role

dashscope.api_key = api_key = "sk-c5fffea7ea6b4b4ba3e7abca37a2edc0"


def get_response(message):
    response = dashscope.Generation.call(
        model='qwen-flash',
        messages=messages,
        result_format='message'
    )
    return response

review = '这款音效特别好 给你意想不到的音质'
messages = [
    {"role": "system", "content":"你是一名舆情分析师， 帮我判断产品口碑的正负向， 回复请用一个词语：正向 或者 负向"},
    {"role": "user", "content": review}
]



response = get_response(messages)
print(response.output.choices[0].message.content)
# print(response)