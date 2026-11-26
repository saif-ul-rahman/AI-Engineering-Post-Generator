
from llm_helper import llm
from few_shot import FewShotPosts

few_shot = FewShotPosts()


def get_length_str(length):
    if length == "Short":
        return "1 to 5 lines"

    if length == "Medium":
        return "6 to 10 lines"

    if length == "Long":
        return "11 to 15 lines"

    return "6 to 10 lines"


def generate_post(length, language, tag):

    prompt = get_prompt(length, language, tag)

    response = llm.invoke(prompt)

    return response.content


def get_prompt(length, language, tag):

    length_str = get_length_str(length)

    prompt = f'''
    Generate a professional and engaging LinkedIn post
    related to AI Engineering using the information below.

    No preamble. Return only the generated post.

    1) Topic: {tag}
    2) Length: {length_str}
    3) Language: {language}

    Instructions:

    - Write as an AI Engineer sharing knowledge and experience.
    - Start with an attractive hook.
    - Make the content informative and engaging.
    - Use a professional but friendly tone.
    - Include relevant technical insights.
    - Avoid unnecessary repetition.
    - End with an engaging question or call to action.

    If Language is Hinglish, use a natural mix of Hindi
    and English, but always write using English script.
    '''

    examples = few_shot.get_filtered_posts(
        length, language, tag
    )

    if len(examples) > 0:
        prompt += '''
        Use the writing style and structure of the
        following AI Engineering LinkedIn posts as examples.
        Do not copy them directly.
        '''

    for i, post in enumerate(examples):

        post_text = post['post_text']

        prompt += f'''

        Example {i+1}:

        {post_text}
        '''

        if i == 1:
            break

    return prompt


if __name__ == "__main__":

    print(
        generate_post(
            "Medium",
            "English",
            "Large Language Models"
        )
    )
