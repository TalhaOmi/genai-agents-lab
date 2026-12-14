import dotenv
import os
import tiktoken
from openai import OpenAI

dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages = [
            {
                'role': 'system',
                'content': '''You are a helpul assistant. your name is MR.Man. 
                Introduce yopurself in the first message. give short and helpful answers. '''
            }
        ]

        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0

    def bot(self, message):
        self.messages.append({
            'role': 'user',
            'content': message  # user sends message to llm
        })
        response = self.llm.chat.completions.create(
            # llm using chat completion means one by one and create a request
            model='openai/gpt-oss-20b',
            messages=self.messages)

        # choices 0 means give 1 reply from the list so it s [0] ,role is assistant and content is LLM's Answer
        response_text = response.choices[0].message.content

        self.messages.append({
            'role': 'assistant',
            'content': response_text
        })

        self.total_tokens += response.usage.total_tokens
        self.input_tokens += response.usage.prompt_tokens
        self.output_tokens += response.usage.completion_tokens

        return response_text

    def chat(self):
        encoding = tiktoken.get_encoding('cl100k_base')
        while True:
            # sprip clears spaces, and lopwer to all cpaital
            user_input = input(
                'Ask Something: (type "q" to terminate): ').strip().lower()

            if user_input == 'q':
                print('Good luck')
                break
            token_count = len(encoding.encode(user_input))

            if token_count > 10:
                print('Your prompt exceeded the limit. Try a shorter one please!')
                continue

            bot_answer = self.bot(user_input)
            print(bot_answer)

    def report(self):
        for message in self.messages:
            print(message)

        print(f'Consumed token: {self.total_tokens}')

        print(
            f'$ {(self.input_tokens * 0.05 + self.output_tokens * 0.08) / 1_000_000}')


def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == '__main__':
    main()
