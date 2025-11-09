from docling.document_converter import DocumentConverter

source = "ColdStartProblem.pdf"  # 👈 must be in the same folder or use absolute path

import os

if not os.path.exists(source):
    raise FileNotFoundError(f"❌ File not found: {source}")


converter = DocumentConverter()
result = converter.convert(source)

# Export result to Markdown
with open("output.md", "w", encoding="utf-8") as f:
    f.write(result.document.export_to_markdown())

print("✅ Done! Saved to output.md")
