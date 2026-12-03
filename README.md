# Academic PDF Style · 中文学术 PDF 排版

适用于把中文报告、论文、说明以及 Markdown、LaTeX 源文件排成 PDF。默认 A4、白底黑字，中文正文用宋体小四，西文和数字用 Times New Roman，重点红色，待审核蓝色。样例含数学公式、三线表和曲线图。

- [查看两页排版示例](assets/approved-title-sample.pdf)
- [查看 Skill 说明](SKILL.md)
- [LaTeX 入门文件](assets/starter.tex) · [完整 LaTeX 示例](assets/example.tex)

## 安装

下载仓库后，将含 `SKILL.md` 的目录命名为 `academic-pdf-style`，整个放入 `%USERPROFILE%\.codex\skills`（Windows）或 `~/.codex/skills`。在 Codex 里可说「按 academic-pdf-style 把这份 Markdown 转成 PDF」。

## 直接转换

需要 Python、XeLaTeX 和相应字体。Markdown 转换还需要 Pandoc。实际排版所用字体见 [SKILL.md](SKILL.md)。

```powershell
python scripts/render_pdf.py "input.md" "output.pdf"
python scripts/render_pdf.py assets/example.tex "example.pdf"
```

这是可公开转载链接的分享版，只含通用示例，不包含个人论文样稿。
