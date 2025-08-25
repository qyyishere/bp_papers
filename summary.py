from config import config
from openai import OpenAI

language = "cn"
if "language" in config["summary"].keys():
    language = config["summary"]["language"]

language = "中文" if language == "cn" else "English"

word_num = "300"
if "word_num" in config["summary"].keys():
    word_num = config["summary"]["word_num"]

assert "summary" in config.keys()

system=config["summary"]["system_prompt_template"]
user=config["summary"]["user_prompt_template"]

system = system.format(language=language, word_num=word_num)

def get_long_summary(content:str)->str:
    global user,system
    user = "<content_start>\n"
    user += content
    user += "\n<content_end>"


    assert "llm" in config.keys()
    assert all(key in config["llm"] for key in ["url", "apikey", "model"])
    client = OpenAI(api_key=config["llm"]["apikey"], base_url=config["llm"]["url"])

    response = client.chat.completions.create(
        model=config["llm"]["model"],
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        stream=False
    )

    return response.choices[0].message.content