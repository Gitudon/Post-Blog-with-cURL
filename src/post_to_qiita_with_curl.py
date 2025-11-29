import os
import json
import dotenv


def read_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def build_json_body(post_content: str, info_json: dict) -> str:
    body = {
        "body": post_content,
        "private": info_json["private"],
        "tags": info_json["tags"],
        "title": info_json["title"],
    }
    return json.dumps(body)


def make_curl_command(token: str, post_content: str, info_json: str) -> str:
    curl_command = (
        f"curl -X POST https://qiita.com/api/v2/items "
        f'-H "Authorization: Bearer {token}" '
        f'-H "Content-Type: application/json" '
        f"-d '{build_json_body(post_content, info_json)}'"
    )
    return curl_command


def main():
    token = os.getenv("QIITA_TOKEN")
    post_content = read_file(
        os.path.join(os.path.dirname(__file__), "..", "data", "post.md")
    )
    info_json = json.loads(
        read_file(
            os.path.join(os.path.dirname(__file__), "..", "data", "qiita_info.json")
        )
    )
    curl_command = make_curl_command(token, post_content, info_json)
    os.system(curl_command)


if __name__ == "__main__":
    dotenv.load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))
    main()
