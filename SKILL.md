---
name: academic-pdf-style
description: 用户默认的中文学术 PDF 排版。生成报告、论文、说明等 PDF 文档，或将 Markdown、LaTeX 转为 PDF 时使用。按已确认的样例排版，红色标重点，蓝色标待审核。用户指定的模板或格式优先。适用于文档排版，纯阅读、合并、拆分、表单处理沿用相应 PDF 工具。
---

# 中文 PDF 默认排版

全文题名以用户确认的 [黑体加粗题名样例](assets/approved-title-sample.pdf) 为准。章节标题、正文字体和页面版式见下表，完整用法可参照 [通用 LaTeX 示例](assets/example.tex)。西文和数字使用 Times New Roman。保留文档原有内容、层级、链接、公式及有数据含义的图表颜色。生成样式由 [academic-pdf-style.sty](assets/academic-pdf-style.sty) 统一控制。

| 项目 | 默认样式 |
| --- | --- |
| 页面 | A4 纵向，四边 2.5 cm，白底，无页眉横线，页脚仅居中显示页码 |
| 正文 | 中文宋体（SimSun），英文和数字 Times New Roman，小四 12 pt，1.5 倍行距（正文基线间距约 21.6 PDF pt），两端对齐，首行缩进两字，段间不另空行 |
| 标题 | 全文题名黑体小二（18 pt）加粗居中，西文和数字用 Times New Roman 加粗。一级黑体四号（14 pt）左对齐，编号“一、”；二级黑体小四（12 pt）左对齐，三级及常用四级同为黑体小四并缩进两字，编号如“1.1 / 1.1.1”。标题段前、段后各 0.5 行，按正文基线间距折合约 10.8 pt。已有编号时保持源文档编号 |
| 颜色 | 正文及标题以黑色为主。重点红色 `#C00000`，待审核蓝色 `#0055B3`。有明确语义才着色，避免装饰性背景和底纹 |
| 表、图、公式 | 优先三线表（顶线、表头下分隔线、底线），数值对齐，单位入表头，表题在上、图题在下；公式使用数学排版，独立公式居中，需要引用时右侧编号 |

## 生成

从本 skill 目录运行命令，或把脚本路径换为绝对路径。使用已安装的 XeLaTeX 和 Windows 字体。Markdown 另需 Pandoc，脚本优先从 PATH 检测，也可使用 Codex 用户工具目录中的便携版。

~~~powershell
python scripts/render_pdf.py '源文件.md' '成品.pdf'
python scripts/render_pdf.py '源文件.tex' '成品.pdf'
~~~

- **Markdown**：沿用原文。用 YAML `title:` 或 `--title '全文题名'` 设置文档题名，一级章节使用 `#`。原文已含题名和编号时避免重复添加；需要自动编号时加 `--number-sections`。原文件显式的红蓝标注用 `[重点]{.key-point}` 和 `[待审核]{.pending-review}`，也支持同名 class 的 HTML span。普通粗体保持黑色。用 Markdown 表格及相邻的表题，数学式用 `$…$` 和 `$$…$$`，相对图片路径以源文件目录为基准。现有 Markdown 转换不因这套样式改变内容或审核状态。
- **直接制作 PDF**：以 [starter.tex](assets/starter.tex) 为起点编写 LaTeX。用 `\PdfTitle{…}`、`\PdfKeyPoint{…}` 和 `\PdfPendingReview{…}`。标题、公式、三线表与绘图完整写法见 [example.tex](assets/example.tex)。只有内容需要时才添加封面、摘要、目录或附录。新文档按自身内容从第 1 页开始。
- 当前指定版式优先。已有专用文档源或可编辑格式时，可按该格式实现上述样式。环境缺少字体或引擎时，按实际环境选择可行方法，明确告知替代的字体或其它外观差异。

## 导出检查

按 PDF 技能渲染并检查成品。确认字体嵌入、中文与数学符号、题名与标题层级、表图分页、页码和红蓝语义。文字、图表及公式密集的页面应在正常阅读尺寸下检查是否溢出或遮挡。
