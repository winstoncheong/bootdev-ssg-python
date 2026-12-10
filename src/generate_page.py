import os
from pathlib import Path

from blocks import extract_title, markdown_to_html_node


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str = "/"
) -> None:
    print(
        f"Generating page from {from_path} to {dest_path} "
        f"using {template_path}"
    )

    markdown = Path(from_path).read_text(encoding="utf-8")
    template = Path(template_path).read_text(encoding="utf-8")

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    output = (
        template.replace("{{ Title }}", title)
        .replace("{{ Content }}", html)
        .replace('href="/', f'href="{basepath}')
        .replace('src="/', f'src="{basepath}')
    )

    destination = Path(dest_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(output, encoding="utf-8")


def generate_pages_recursive(
    dir_path_content: str,
    template_path: str,
    dest_dir_path: str,
    basepath: str = "/",
) -> None:
    for entry in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content, entry)
        if os.path.isfile(content_path):
            if entry.endswith(".md"):
                dest_path = os.path.join(
                    dest_dir_path, entry.replace(".md", ".html")
                )
                generate_page(content_path, template_path, dest_path, basepath)
        else:
            generate_pages_recursive(
                content_path,
                template_path,
                os.path.join(dest_dir_path, entry),
                basepath,
            )
