import os

temp_html = r"C:\Users\Henrique\AppData\Local\Temp\crossnote-f-c3d4a0198b70180f4af59ec0946.html"

css = """
<style id="custom-readability-fix">
  html, body {
    background-color: #0b0f19 !important;
    color: #e2e8f0 !important;
  }
  .markdown-preview, .markdown-preview.markdown-preview {
    background-color: #0b0f19 !important;
    color: #e2e8f0 !important;
  }
  .markdown-preview h1 {
    color: #38bdf8 !important;
    border-bottom: 2px solid rgba(56, 189, 248, 0.3) !important;
    padding-bottom: 0.3em !important;
  }
  .markdown-preview h2 {
    color: #60a5fa !important;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1) !important;
    padding-bottom: 0.25em !important;
    margin-top: 1.5em !important;
  }
  .markdown-preview h3 {
    color: #93c5fd !important;
    margin-top: 1.2em !important;
  }
  .markdown-preview h4, .markdown-preview h5, .markdown-preview h6 {
    color: #cbd5e1 !important;
  }
  .markdown-preview p, .markdown-preview li, .markdown-preview div {
    color: #e2e8f0 !important;
  }
  .markdown-preview strong, .markdown-preview b {
    color: #ffffff !important;
    font-weight: 700 !important;
  }
  .markdown-preview em, .markdown-preview i {
    color: #94a3b8 !important;
  }
  .markdown-preview a {
    color: #38bdf8 !important;
  }
  .markdown-preview a:hover {
    color: #7dd3fc !important;
    text-decoration: underline !important;
  }
  .markdown-preview code {
    background-color: rgba(56, 189, 248, 0.12) !important;
    color: #38bdf8 !important;
    border: 1px solid rgba(56, 189, 248, 0.25) !important;
  }
  .markdown-preview pre {
    background-color: #0f172a !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
  }
  .markdown-preview pre code {
    color: #e2e8f0 !important;
    background: transparent !important;
    border: none !important;
  }
  .markdown-preview blockquote {
    border-left: 4px solid #38bdf8 !important;
    background: rgba(56, 189, 248, 0.06) !important;
    color: #cbd5e1 !important;
  }
  .markdown-preview blockquote p {
    color: #cbd5e1 !important;
  }
  .markdown-preview blockquote strong {
    color: #ffffff !important;
  }
  .markdown-preview .callout {
    background: rgba(15, 23, 42, 0.9) !important;
    border: 1px solid rgba(56, 189, 248, 0.3) !important;
  }
  .markdown-preview .callout p, .markdown-preview .callout li {
    color: #e2e8f0 !important;
  }
  .markdown-preview .callout strong {
    color: #ffffff !important;
  }
  .markdown-preview table tbody tr td {
    color: #e2e8f0 !important;
  }
  .markdown-preview table tbody tr td strong {
    color: #ffffff !important;
  }
  .md-sidebar-toc {
    background-color: #0b0f19 !important;
  }
  .md-sidebar-toc a, .md-toc a {
    color: #94a3b8 !important;
  }
  .md-sidebar-toc a:hover, .md-toc a:hover {
    color: #38bdf8 !important;
  }
</style>
"""

if os.path.exists(temp_html):
    with open(temp_html, "r", encoding="utf-8") as f:
        html = f.read()
    if "</head>" in html and "custom-readability-fix" not in html:
        html = html.replace("</head>", css + "\n</head>")
        with open(temp_html, "w", encoding="utf-8") as f:
            f.write(html)
        print("Temp HTML updated successfully!")
    else:
        print("Already updated or no head")
else:
    print("File not found")
