import os
import json
import dotenv


def read_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def build_xml(post_content: str, info_json: dict) -> str:
    title = info_json.get("title", "Untitled")
    categories = info_json.get("categories", [])
    draft = info_json.get("draft", "no")
    category_tags = "".join(
        [f'<category term="{category}"/>' for category in categories]
    )
    xml_content = (
        f'<?xml version="1.0" encoding="utf-8"?>'
        f'<entry xmlns="http://www.w3.org/2005/Atom" '
        f'xmlns:app="http://www.w3.org/2007/app">'
        f"<title>{title}</title>"
        f"{category_tags}"
        f'<content type="text/markdown">{post_content}</content>'
        f"<app:control>"
        f"<app:draft>{draft}</app:draft>"
        f"</app:control>"
        f"</entry>"
    )
    return xml_content


def make_curl_command(
    hatena_id: str,
    blog_id: str,
    hatenablog_api_key: str,
    post_content: str,
    info_json: str,
) -> str:
    curl_command = (
        f'curl -X POST "https://blog.hatena.ne.jp/{hatena_id}/{blog_id}/atom/entry" '
        f'-H "Content-Type: application/json" '
        f'-u "{hatena_id}:{hatenablog_api_key}" '
        f"-d '{build_xml(post_content, info_json)}'"
    )
    return curl_command


def main():
    hatena_id = os.getenv("HATENA_ID")
    blog_id = os.getenv("BLOG_ID")
    hatenablog_api_key = os.getenv("HATENABLOG_API_KEY")
    post_content = read_file(
        os.path.join(os.path.dirname(__file__), "..", "data", "post.md")
    )
    info_json = json.loads(
        read_file(
            os.path.join(
                os.path.dirname(__file__), "..", "data", "hatenablog_info.json"
            )
        )
    )
    curl_command = make_curl_command(
        hatena_id, blog_id, hatenablog_api_key, post_content, info_json
    )
    os.system(curl_command)


if __name__ == "__main__":
    dotenv.load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))
    main()
