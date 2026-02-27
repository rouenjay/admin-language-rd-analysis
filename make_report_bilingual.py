from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, HRFlowable)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

# ── 한글 폰트 등록 ─────────────────────────────────────
# 나눔고딕 설치
os.system("apt-get install -y fonts-nanum > /dev/null 2>&1")

font_paths = [
    "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
    "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
]

KOREAN = False
for fp in font_paths:
    if os.path.exists(fp):
        KOREAN = True
        break

if KOREAN:
    pdfmetrics.registerFont(TTFont('NanumGothic',     font_paths[0]))
    pdfmetrics.registerFont(TTFont('NanumGothicBold', font_paths[1]))
    BODY_FONT  = 'NanumGothic'
    BOLD_FONT  = 'NanumGothicBold'
else:
    BODY_FONT  = 'Helvetica'
    BOLD_FONT  = 'Helvetica-Bold'

# ── 문서 설정 ──────────────────────────────────────────
doc = SimpleDocTemplate(
    "/home/claude/OECD_CORDIS_Analysis_Report_bilingual.pdf",
    pagesize=A4,
    leftMargin=2.2*cm, rightMargin=2.2*cm,
    topMargin=2.2*cm,  bottomMargin=2.2*cm
)
W = A4[0] - 4.4*cm

NAVY  = colors.HexColor("#1F3864")
BLUE  = colors.HexColor("#2E75B6")
LGRAY = colors.HexColor("#F2F2F2")
DGRAY = colors.HexColor("#555555")

def S(base_name, font=BODY_FONT, **kw):
    styles = getSampleStyleSheet()
    return ParagraphStyle(
        base_name + str(id(kw)),
        parent=styles.get(base_name, styles['Normal']),
        fontName=font, **kw
    )

# ── 스타일 정의 ───────────────────────────────────────
title_s  = S('Normal', font=BOLD_FONT,  fontSize=17, textColor=NAVY,
              spaceAfter=4, leading=22)
sub_s    = S('Normal', font=BODY_FONT,  fontSize=10, textColor=BLUE,  spaceAfter=16)
h1_s     = S('Normal', font=BOLD_FONT,  fontSize=12, textColor=NAVY,
              spaceBefore=16, spaceAfter=5)
h2_s     = S('Normal', font=BOLD_FONT,  fontSize=10, textColor=BLUE,
              spaceBefore=10, spaceAfter=3)
body_s   = S('Normal', font=BODY_FONT,  fontSize=9,  leading=14,
              spaceAfter=6,  alignment=TA_JUSTIFY)
note_s   = S('Normal', font=BODY_FONT,  fontSize=8,  textColor=DGRAY,
              spaceAfter=6,  alignment=TA_JUSTIFY, leftIndent=8)
cap_s    = S('Normal', font=BODY_FONT,  fontSize=8,  textColor=DGRAY,
              spaceAfter=8,  alignment=TA_CENTER)
footer_s = S('Normal', font=BODY_FONT,  fontSize=8,  textColor=colors.gray,
              alignment=TA_CENTER)

def HR(): return HRFlowable(width="100%", thickness=0.4,
                             color=colors.HexColor("#CCCCCC"), spaceAfter=5)
def SP(n=6): return Spacer(1, n)

def tbl(data, col_widths, hbg=BLUE, fontname=BODY_FONT, bold_font=BOLD_FONT):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style = [
        ('BACKGROUND',    (0,0), (-1,0), hbg),
        ('TEXTCOLOR',     (0,0), (-1,0), colors.white),
        ('FONTNAME',      (0,0), (-1,0), bold_font),
        ('FONTNAME',      (0,1), (-1,-1), fontname),
        ('FONTSIZE',      (0,0), (-1,-1), 8),
        ('ALIGN',         (0,0), (-1,-1), 'CENTER'),
        ('VALIGN',        (0,0), (-1,-1), 'MIDDLE'),
        ('ROWBACKGROUNDS',(0,1), (-1,-1), [colors.white, LGRAY]),
        ('GRID',          (0,0), (-1,-1), 0.3, colors.HexColor("#CCCCCC")),
        ('TOPPADDING',    (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING',   (0,0), (-1,-1), 5),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
    ]
    t.setStyle(TableStyle(style))
    return t

def bilingual_tbl(data_en, data_ko, col_widths):
    """영어 헤더 / 한국어 병기 테이블"""
    merged = []
    for i, (row_en, row_ko) in enumerate(zip(data_en, data_ko)):
        if i == 0:
            merged.append(row_en)  # 헤더는 영어만
        else:
            merged_row = []
            for en, ko in zip(row_en, row_ko):
                if en == ko or not ko:
                    merged_row.append(Paragraph(str(en),
                        S('Normal', font=BODY_FONT, fontSize=8, leading=12)))
                else:
                    combined = f"{en}\n{ko}"
                    merged_row.append(Paragraph(combined,
                        S('Normal', font=BODY_FONT, fontSize=8, leading=12)))
            merged.append(merged_row)
    t = Table(merged, colWidths=col_widths, repeatRows=1)
    style = [
        ('BACKGROUND',    (0,0), (-1,0), BLUE),
        ('TEXTCOLOR',     (0,0), (-1,0), colors.white),
        ('FONTNAME',      (0,0), (-1,0), BOLD_FONT),
        ('FONTSIZE',      (0,0), (-1,-1), 8),
        ('ALIGN',         (0,0), (-1,-1), 'LEFT'),
        ('VALIGN',        (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS',(0,1), (-1,-1), [colors.white, LGRAY]),
        ('GRID',          (0,0), (-1,-1), 0.3, colors.HexColor("#CCCCCC")),
        ('TOPPADDING',    (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING',   (0,0), (-1,-1), 5),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
    ]
    t.setStyle(TableStyle(style))
    return t

# ── 본문 ──────────────────────────────────────────────
story = []

# ── 표지 ─
story.append(SP(20))
story.append(Paragraph("Exploratory Analysis Report | 탐색적 분석 보고서", sub_s))
story.append(SP(4))
story.append(Paragraph(
    "Administrative Language Density and Semantic Coherence<br/>"
    "in EU Horizon Europe R&amp;D Projects",
    title_s))
story.append(Paragraph(
    "EU 호라이즌 유럽 R&amp;D 과제의 행정어 밀도 및 의미론적 응집성 분석",
    S('Normal', font=BODY_FONT, fontSize=12, textColor=NAVY, spaceAfter=12)))
story.append(HR())
story.append(Paragraph(
    "Data: CORDIS Open Data (Horizon Europe, 2021–2027) &nbsp;|&nbsp; "
    "Prepared: February 2026 &nbsp;|&nbsp; For interview reference",
    footer_s))
story.append(SP(20))

# ── 1. 데이터 ─
story.append(Paragraph("1. Data Sources | 데이터 출처", h1_s))
story.append(HR())

story.append(Paragraph("1.1 Primary Dataset — CORDIS Horizon Europe | 주 데이터셋", h2_s))
story.append(bilingual_tbl(
    [["Item","Detail"],
     ["Source","European Commission — CORDIS Open Data Portal"],
     ["File","project.xlsx"],
     ["Records","19,495 projects → 18,618 (after dropping null objectives)"],
     ["Coverage","Horizon Europe Framework Programme (2021–2027)"],
     ["License","Open Data, CC BY 4.0"],
     ["URL","cordis.europa.eu/data/cordis-HORIZONprojects.zip"],],
    [["항목","내용"],
     ["출처","유럽집행위원회 — CORDIS 오픈데이터 포털"],
     ["파일명","project.xlsx"],
     ["레코드 수","19,495건 → 18,618건 (objective 결측 제거 후)"],
     ["대상","호라이즌 유럽 프레임워크 프로그램 (2021~2027)"],
     ["라이선스","오픈데이터, CC BY 4.0"],
     ["URL","cordis.europa.eu/data/cordis-HORIZONprojects.zip"],],
    [3*cm, W-3*cm]))
story.append(SP(6))

story.append(Paragraph("1.2 EuroSciVoc Field Classification | 기술분야 분류", h2_s))
story.append(bilingual_tbl(
    [["Item","Detail"],
     ["File","euroSciVoc.xlsx"],
     ["Records","37,701 project–field mappings (15,154 unique projects tagged)"],
     ["Structure","projectID → euroSciVocPath (e.g. /natural sciences/biological sciences/...)"],
     ["Coverage","6 top-level fields, 1,000+ categories"],],
    [["항목","내용"],
     ["파일명","euroSciVoc.xlsx"],
     ["레코드 수","37,701건 (프로젝트-분야 매핑), 고유 프로젝트 15,154건 태그"],
     ["구조","projectID → 계층적 분야 경로 (예: /자연과학/생물과학/...)"],
     ["범위","대분류 6개, 1,000개 이상 카테고리"],],
    [3*cm, W-3*cm]))
story.append(SP(6))

story.append(Paragraph("1.3 OECD STI Vocabulary | OECD STI 어휘 목록", h2_s))
story.append(bilingual_tbl(
    [["Item","Detail"],
     ["File","STIPvocabulary.xlsx (1,477 OECD STI concepts)"],
     ["Purpose","Classify 26 admin words → 19 STI-legitimate + 7 pure buzzwords"],
     ["Pure buzzwords","mechanism, ecosystem, deployment, streamlining, leveraging, strengthening, synergy"],],
    [["항목","내용"],
     ["파일명","STIPvocabulary.xlsx (OECD STI 개념 1,477개)"],
     ["목적","행정어 26개를 STI 정당용어(19개) vs 순수 버즈워드(7개)로 분류"],
     ["순수 버즈워드","mechanism, ecosystem, deployment, streamlining, leveraging, strengthening, synergy"],],
    [3*cm, W-3*cm]))

# ── 2. 변수 ─
story.append(Paragraph("2. Variables & Columns Used | 사용 변수 및 컬럼", h1_s))
story.append(HR())
story.append(bilingual_tbl(
    [["Variable","Source Column","Definition"],
     ["title_density_admin","title","Admin words / total tokens"],
     ["title_density_pure", "title","Pure buzzwords / total tokens"],
     ["title_smi",          "title","Non-admin vocab hits / content tokens"],
     ["obj_density_admin",  "objective","Admin words / total tokens"],
     ["obj_density_pure",   "objective","Pure buzzwords / total tokens"],
     ["obj_smi",            "objective","Non-admin vocab hits / content tokens"],
     ["top_field",   "euroSciVoc.xlsx","EuroSciVoc top-level scientific domain"],
     ["sub_field",   "euroSciVoc.xlsx","EuroSciVoc 2nd-level sub-domain"],
     ["fundingScheme","fundingScheme","Simplified: ERC/MSCA/RIA/IA/CSA/EIC"],
     ["BERTopic",    "objective","Topic cluster ID (-1 = noise)"],],
    [["변수명","원본 컬럼","정의"],
     ["title_density_admin","title","행정어 수 / 전체 토큰"],
     ["title_density_pure", "title","순수 버즈워드 수 / 전체 토큰"],
     ["title_smi",          "title","비행정 vocab 적중 / 내용 토큰"],
     ["obj_density_admin",  "objective","행정어 수 / 전체 토큰"],
     ["obj_density_pure",   "objective","순수 버즈워드 수 / 전체 토큰"],
     ["obj_smi",            "objective","비행정 vocab 적중 / 내용 토큰"],
     ["top_field",   "euroSciVoc.xlsx","EuroSciVoc 대분류"],
     ["sub_field",   "euroSciVoc.xlsx","EuroSciVoc 중분류"],
     ["fundingScheme","fundingScheme","단순화: ERC/MSCA/RIA/IA/CSA/EIC"],
     ["BERTopic",    "objective","토픽 클러스터 ID (-1 = 노이즈)"],],
    [4*cm, 3.5*cm, W-7.5*cm]))

# ── 3. 방법론 ─
story.append(Paragraph("3. Methods | 분석 방법", h1_s))
story.append(HR())

story.append(Paragraph("3.1 Lexical Density | 어휘 밀도 분석", h2_s))
story.append(Paragraph(
    "Token-level matching applied to title and objective fields. "
    "100+ stop words excluded from content token counts. "
    "Metrics aggregated by funding scheme and EuroSciVoc field.",
    body_s))
story.append(Paragraph(
    "title 및 objective 필드에 토큰 수준 매칭 적용. "
    "100개 이상의 불용어를 내용 토큰 계산에서 제외. "
    "펀딩 스킴 및 EuroSciVoc 분야별로 집계.",
    note_s))

story.append(Paragraph("3.2 EuroSciVoc Join | 기술분야 조인", h2_s))
story.append(Paragraph(
    "euroSciVoc.xlsx joined to project.xlsx on projectID. "
    "14,543 / 18,618 projects (78.1%) received at least one field tag.",
    body_s))
story.append(Paragraph(
    "euroSciVoc.xlsx를 projectID 기준으로 project.xlsx와 조인. "
    "18,618건 중 14,543건(78.1%)에 분야 태그 부여.",
    note_s))

story.append(Paragraph("3.3 BERTopic | 의미 클러스터링", h2_s))
story.append(bilingual_tbl(
    [["Parameter","Value"],
     ["Library","BERTopic"],
     ["Embedding","all-MiniLM-L6-v2 (sentence-transformers)"],
     ["Input","objective field, 18,618 documents"],
     ["Topics found","10 (Topic 0–9) + noise (Topic -1)"],
     ["Overall noise rate","~38% (7,000 projects)"],],
    [["파라미터","값"],
     ["라이브러리","BERTopic"],
     ["임베딩 모델","all-MiniLM-L6-v2 (sentence-transformers)"],
     ["입력","objective 컬럼, 18,618건"],
     ["도출 토픽","10개 (Topic 0~9) + 노이즈 (Topic -1)"],
     ["전체 노이즈 비율","약 38% (7,000건)"],],
    [4*cm, W-4*cm]))

# ── 4. 결과 ─
story.append(Paragraph("4. Key Findings | 핵심 발견", h1_s))
story.append(HR())

story.append(Paragraph("4.1 Admin Language by Funding Scheme | 펀딩 스킴별 행정어 밀도", h2_s))
story.append(tbl(
    [["Scheme","N","title_admin","title_pure","obj_admin","obj_pure","특징"],
     ["ERC",    "4,392","0.0052","0.0008","0.0035","0.0007","연구자 자율 → 최저"],
     ["ERC-POC","941",  "0.0098","0.0003","0.0053","0.0007","기술이전, 정책연계 낮음"],
     ["MSCA",   "6,616","0.0093","0.0012","0.0046","0.0008","연구자 이동성, bottom-up"],
     ["EIC",    "1,232","0.0120","0.0005","0.0057","0.0008","딥테크, 시장 지향"],
     ["RIA",    "2,828","0.0214","0.0027","0.0110","0.0015","다국적 컨소시엄"],
     ["IA",     "1,202","0.0254","0.0035","0.0126","0.0017","산업 연계"],
     ["CSA",    "1,353","0.0325","0.0070","0.0128","0.0022","정책조정 → 최고"],],
    [2*cm, 1.3*cm, 2*cm, 2*cm, 2*cm, 2*cm, W-11.3*cm]))
story.append(Paragraph(
    "CSA title_pure (0.0070) = ERC (0.0008) x 8.75 | "
    "정책 개입도 낮을수록 행정어 밀도 낮아지는 단조 패턴 확인",
    cap_s))

story.append(Paragraph("4.2 Title vs. Objective Gap | 과제명 vs. 목적 행정어 격차", h2_s))
story.append(tbl(
    [["Field / 필드","density_admin","density_pure","해석"],
     ["title",     "0.0131","0.0018","—"],
     ["objective", "0.0066","0.0010","—"],
     ["비율 (title/obj)","2.00×","1.72×","과제명이 목적보다 행정어 2배 많음"],],
    [3.5*cm, 3*cm, 3*cm, W-9.5*cm]))
story.append(Paragraph(
    "같은 프로젝트에서 title이 objective보다 행정어 밀도 2배. "
    "과제명 = 펀더에게 보여주는 공간, objective = 실제 연구 내용 공간.",
    note_s))

story.append(Paragraph("4.3 EuroSciVoc Field Analysis | 기술분야별 분석", h2_s))
story.append(tbl(
    [["Field / 분야","N","title_pure","title_smi","비고"],
     ["Social sciences / 사회과학",            "3,524","0.0022","0.3928","정책 언어 중복 → 최고"],
     ["Agricultural sciences / 농업과학",       "1,080","0.0028","0.3566","지속가능성 어휘 집중"],
     ["Natural sciences / 자연과학",            "9,526","0.0017","0.3134","중간"],
     ["Engineering & technology / 공학기술",    "4,469","0.0014","0.3578","기술어 구체적"],
     ["Medical & health sciences / 의학보건",   "3,742","0.0014","0.2689","임상 전문용어 → 낮음"],
     ["Humanities / 인문학",                    "1,425","0.0008","0.2884","최저"],],
    [4.5*cm, 1.5*cm, 2*cm, 2*cm, W-10*cm]))

story.append(Paragraph("4.4 Scheme × Field Cross-tab | 수단 × 분야 교차표 (title_pure)", h2_s))
story.append(tbl(
    [["Scheme","Natural sci.\n자연과학","Engineering\n공학기술","Medical\n의학보건","Social sci.\n사회과학"],
     ["ERC",  "0.0011","0.0007","0.0010","0.0006"],
     ["MSCA", "0.0014","0.0015","0.0015","0.0014"],
     ["RIA",  "0.0027","0.0015","0.0023","0.0037"],
     ["CSA",  "0.0080","0.0062","0.0064","0.0077"],],
    [2.5*cm,(W-2.5*cm)/4,(W-2.5*cm)/4,(W-2.5*cm)/4,(W-2.5*cm)/4]))
story.append(Paragraph(
    "핵심: 자연과학 내에서도 CSA(0.0080) vs ERC(0.0011) = 7.3배 차이. "
    "분야 효과보다 수단(scheme) 효과가 더 크다.",
    note_s))

story.append(Paragraph("4.5 BERTopic Topics | 도출 토픽", h2_s))
story.append(tbl(
    [["Topic","Label / 분야","Top words"],
     ["0","Neuroscience / 신경과학",          "brain, neural, visual, sleep, memory"],
     ["1","Battery & Energy / 배터리·에너지",  "battery, batteries, energy, storage, electrolytes"],
     ["2","Climate adaptation / 기후적응",     "climate, adaptation, nbs, change, resilience"],
     ["3","Alzheimer's / 알츠하이머",          "ad, brain, microglia, disease, neuronal"],
     ["4","Plant science / 식물과학",          "plant, plants, root, crop, crops"],
     ["5","Archaeology / 고고학",              "archaeological, ancient, human, sites, past"],
     ["6","Ecology & Evolution / 생태·진화",   "species, evolutionary, biodiversity, change, genetic"],
     ["7","Bioplastics / 바이오플라스틱",       "plastic, biobased, packaging, plastics, waste"],
     ["8","Chemistry & Catalysis / 화학·촉매", "catalysis, chemistry, synthesis, reactivity, reactions"],
     ["9","Tumour immunology / 종양면역",       "immune, tumor, cancer, cells, immunotherapy"],
     ["-1","NOISE / 노이즈",                   "~7,000건 (38%) — 토픽 미분류"],],
    [1.2*cm, 4.5*cm, W-5.7*cm]))

story.append(Paragraph("4.6 BERTopic Noise Rate by Scheme | 스킴별 노이즈 비율", h2_s))
story.append(tbl(
    [["Scheme","N","Noise rate","해석"],
     ["HORIZON-TMA-MSCA-DN",   "510",  "50.0%","박사훈련망 — 주제 극도 분산"],
     ["HORIZON-TMA-MSCA-PF-GF","596",  "47.8%","박사후 글로벌 펠로우십 — 개인연구, 주제 다양"],
     ["HORIZON-ERC-POC",       "998",  "47.2%","Proof of Concept — 상업화 직전, 내용 특수"],
     ["HORIZON-TMA-MSCA-PF-EF","5,189","41.1%","박사후 유럽 펠로우십 — 최다 건수"],
     ["HORIZON-ERC",           "4,505","40.7%","프론티어 연구 — 진정한 주제 다양성"],
     ["HORIZON-RIA",           "2,455","36.9%","중간"],
     ["HORIZON-CSA",           "1,416","36.0%","정책조정 — 어휘 일관적이라 오히려 중간"],
     ["HORIZON-IA",            "1,059","35.2%","혁신활동"],
     ["HORIZON-JU-RIA",        "462",  "29.9%","공동사업 — 분야 집중적"],
     ["EURATOM-RIA",           "28",   "14.3%","원자력 — 분야 매우 특정"],],
    [4.5*cm, 1.5*cm, 2*cm, W-8*cm]))
story.append(Paragraph(
    "※ 전체 18,618건 기준 (totalCost 필터 미적용). "
    "이전 분석은 totalCost > 0 필터로 MSCA 대부분 제외 — 수정됨.",
    note_s))
story.append(Paragraph(
    "핵심 수정: CSA 노이즈 비율은 36%로 중간 수준. "
    "같은 행정 어휘가 반복되어 오히려 클러스터링이 가능함. "
    "노이즈 최고는 MSCA 펠로우십과 ERC-POC — 주제 분산이 크거나 텍스트가 매우 특수한 경우.",
    note_s))

# ── 5. 해석 ─
story.append(Paragraph("5. Discussion | 해석", h1_s))
story.append(HR())

story.append(Paragraph("5.1 Scheme effect > Field effect | 수단 효과 > 분야 효과", h2_s))
story.append(Paragraph(
    "The most robust finding: funding scheme explains more variance in admin language "
    "density than scientific field. A natural sciences CSA project resembles a social "
    "sciences CSA project more than a natural sciences ERC project.",
    body_s))
story.append(Paragraph(
    "가장 견고한 발견: 행정어 밀도의 분산을 기술분야보다 펀딩 수단이 더 잘 설명함. "
    "자연과학 CSA 과제는 자연과학 ERC 과제보다 사회과학 CSA 과제와 더 유사함.",
    note_s))

story.append(Paragraph("5.2 Convergence with KEIT findings | KEIT 발견과의 수렴", h2_s))
story.append(Paragraph(
    "ERC &lt; MSCA &lt; RIA &lt; IA &lt; CSA gradient mirrors the Korean KEIT institution-type "
    "gradient (GRI/universities &lt; associations/promotion agencies). Both suggest "
    "proximity to government policy administration — not budget size or research field — "
    "drives administrative language overload.",
    body_s))
story.append(Paragraph(
    "ERC&lt;MSCA&lt;RIA&lt;IA&lt;CSA 기울기는 한국 KEIT 데이터의 기관 유형 기울기 "
    "(출연연·대학 &lt; 협회·진흥기관)와 일치. 행정어 과적의 주 원인은 예산 규모나 "
    "기술 분야가 아니라 정부 정책 행정과의 근접성임을 시사.",
    note_s))

story.append(Paragraph("5.3 CSA as a methodological edge case | CSA의 방법론적 특수성", h2_s))
story.append(Paragraph(
    "When filtering only projects with totalCost > 0, most MSCA projects were excluded, "
    "making CSA appear as the highest-noise scheme. With the full dataset, CSA noise rate "
    "is 36% (mid-range), while MSCA fellowship subtypes (DN, PF) and ERC-POC reach 47-50%. "
    "This revised finding changes the interpretation: high noise reflects topic diversity "
    "or text specificity, not necessarily the absence of content. "
    "CSA texts, despite high administrative language, share enough vocabulary "
    "to form clusters — raising a different question: "
    "are they semantically coherent because they all say the same thing?",
    body_s))
story.append(Paragraph(
    "totalCost > 0 필터 적용 시 MSCA 대부분이 제외되어 CSA가 노이즈 최고로 보였음. "
    "전체 데이터 기준으로는 CSA 36%(중간), MSCA 펠로우십·ERC-POC가 47~50%로 최고. "
    "수정된 해석: 높은 노이즈 = 주제 분산 또는 텍스트 특수성, 내용 부재와 동일하지 않음. "
    "CSA는 행정 어휘가 일관되어 오히려 클러스터링됨 — "
    "역설적으로 '다 같은 말을 해서' coherent한 것일 수 있음.",
    note_s))

# ── 6. 한계 ─
story.append(Paragraph("6. Limitations | 한계", h1_s))
story.append(HR())
story.append(bilingual_tbl(
    [["Limitation","Detail"],
     ["No outcome data",
      "CORDIS has no performance metrics; cannot test admin density → output link"],
     ["Funding amount incomplete",
      "totalCost present for only 5,311/18,618 records (MSCA entirely missing)"],
     ["EuroSciVoc coverage",
      "21.9% of projects untagged; tag quality depends on NLP auto-classification"],
     ["Admin word list",
      "26-word list for English policy texts; not validated against EU-specific corpus"],
     ["BERTopic noise",
      "38% noise limits topic-level analysis; results are exploratory"],],
    [["한계","내용"],
     ["성과 데이터 없음",
      "CORDIS에 성과 지표 없음 — 행정어 → 성과 저하 링크 검증 불가"],
     ["펀딩 금액 불완전",
      "18,618건 중 5,311건만 totalCost 있음 (MSCA 전체 누락)"],
     ["EuroSciVoc 커버리지",
      "21.9% 프로젝트 미태그; 태그 품질은 NLP 자동분류 의존"],
     ["행정어 리스트",
      "영문 정책 텍스트용 26개 리스트; EU 특화 코퍼스 검증 미실시"],
     ["BERTopic 노이즈",
      "38% 노이즈로 토픽 수준 분석 제한 — 탐색적 결과임"],],
    [4*cm, W-4*cm]))

# ── 7. 파일 목록 ─
story.append(Paragraph("7. Files & Reproducibility | 파일 목록", h1_s))
story.append(HR())
story.append(bilingual_tbl(
    [["File","Role"],
     ["project.xlsx",         "Primary CORDIS dataset (source)"],
     ["euroSciVoc.xlsx",      "EuroSciVoc field tags (source)"],
     ["STIPvocabulary.xlsx",  "OECD STI vocab — buzzword classification (source)"],
     ["oecd_clean.ipynb",     "Analysis notebook (BERTopic + lexical density)"],
     ["oecd_topic_bar.html",  "Figure 1 — Topic Word Scores"],
     ["oecd_topic_distance.html","Figure 2 — Topic Distance Map"],
     ["oecd_noise_by_scheme.html","Figure 3 — Noise Rate by Funding Scheme"],],
    [["파일명","역할"],
     ["project.xlsx",         "CORDIS 주 데이터셋 (원본)"],
     ["euroSciVoc.xlsx",      "EuroSciVoc 분야 태그 (원본)"],
     ["STIPvocabulary.xlsx",  "OECD STI 어휘 — 버즈워드 분류 (원본)"],
     ["oecd_clean.ipynb",     "분석 노트북 (BERTopic + 어휘 밀도)"],
     ["oecd_topic_bar.html",  "Figure 1 — 토픽 단어 점수"],
     ["oecd_topic_distance.html","Figure 2 — 토픽 거리 맵"],
     ["oecd_noise_by_scheme.html","Figure 3 — 스킴별 노이즈 비율"],],
    [4.5*cm, W-4.5*cm]))

# 푸터
story.append(SP(16))
story.append(HR())
story.append(Paragraph(
    "Prepared for interview reference — STIP Compass Lab, OECD | February 2026",
    footer_s))

doc.build(story)
print("완료")
