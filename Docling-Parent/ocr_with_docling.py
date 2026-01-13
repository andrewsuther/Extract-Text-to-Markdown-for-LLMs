from docling.document_converter import DocumentConverter

source = "ColdStartProblem.pdf"  # 👈 must be in the same folder or use absolute path

converter = DocumentConverter()
result = converter.convert(source)

# Export result to Markdown
with open("output.md", "w", encoding="utf-8") as f:
    f.write(result.document.export_to_markdown())

print("✅ Done! Saved to output.md")
