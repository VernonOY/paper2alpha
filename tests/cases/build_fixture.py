"""Generate a deterministic synthetic Chinese research PDF for offline tests.

Run: ``uv run python tests/cases/build_fixture.py``
Produces: tests/cases/synthetic_factor_report.pdf
"""

from __future__ import annotations

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table

OUT = Path(__file__).parent / "synthetic_factor_report.pdf"

# Built-in CJK font bundled with reportlab. Registering this makes Chinese
# glyphs selectable / extractable via PyMuPDF's get_text().
_CJK_FONT = "STSong-Light"
pdfmetrics.registerFont(UnicodeCIDFont(_CJK_FONT))

BODY = [
    (
        "一、因子定义",
        (
            "本报告提出20日量价背离因子 pv_diverge_20d,"
            "其定义为过去20个交易日成交量变化率与价格变化率的相关系数取负值。"
        ),
    ),
    (
        "二、数据",
        "样本期 2015-01 至 2024-06,全A股票池,剔除 ST 与上市未满60日新股。数据来源:Wind。",
    ),
    (
        "三、实证结果",
        "IC 均值 0.045,ICIR 0.52,月度调仓,Fama-MacBeth 截面回归。",
    ),
    (
        "四、局限",
        "未考虑交易成本;样本期含 2015 年股灾。",
    ),
]


def build() -> Path:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, title="Synthetic Factor Report")
    styles = getSampleStyleSheet()
    # Force all default styles we use to the CJK font so Chinese text renders
    # and embeds as proper Unicode glyphs.
    for style_name in ("Title", "Heading2", "BodyText"):
        styles[style_name].fontName = _CJK_FONT

    story: list = []
    story.append(Paragraph("量价背离因子深度研究(合成样本)", styles["Title"]))
    story.append(Spacer(1, 12))
    for heading, text in BODY:
        story.append(Paragraph(heading, styles["Heading2"]))
        story.append(Paragraph(text, styles["BodyText"]))
        story.append(Spacer(1, 8))
    story.append(Spacer(1, 12))
    story.append(
        Table(
            [
                ["指标", "数值"],
                ["IC_mean", "0.045"],
                ["ICIR", "0.52"],
                ["Period", "2015-01~2024-06"],
            ]
        )
    )
    doc.build(story)
    return OUT


if __name__ == "__main__":
    path = build()
    print(f"Wrote {path}")
