
import json


def process_posts(
    raw_file_path,
    processed_file_path="data/processed_posts.json"
):
    with open(raw_file_path, encoding="utf-8") as file:
        posts = json.load(file)

    for index, post in enumerate(posts, start=1):
        required_fields = [
            "post_text", "likes", "line_count",
            "language", "tags"
        ]

        for field in required_fields:
            if field not in post:
                raise ValueError(
                    f"Post {index} is missing field: {field}"
                )

        if len(post["tags"]) > 2:
            raise ValueError(
                f"Post {index} has more than two tags"
            )

    with open(processed_file_path, "w", encoding="utf-8") as outfile:
        json.dump(posts, outfile, indent=4, ensure_ascii=False)

    print(f"Successfully processed {len(posts)} AI posts!")


if __name__ == "__main__":
    process_posts(
        "data/raw_posts.json",
        "data/processed_posts.json"
    )
