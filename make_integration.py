from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, HRFlowable, KeepTogether)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

os.system("apt-get install -y fonts-nanum > /dev/null 2>&1")
pdfmetrics.registerFont(TTFont('NG',  '/usr/share/fonts/truetype/nanum/NanumGothic.ttf'))
pdfmetrics.registerFont(TTFont('NGB', '/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf'))

doc = SimpleDocTemplate(
    "/home/claude/Cross_Dataset_Integration.pdf",
    pagesize=A4,
    leftMargin=2.2*cm, rightMargin=2.2*cm,
    topMargin=2.2*cm,  bottomMargin=2.2*cm
)
W = A4[0] - 4.4*cm

NAVY  = colors.HexColor("#1F3864")
BLUE  = colors.HexColor("#2E75B6")
GREEN = colors.HexColor("#375623")
RED   = colors.HexColor("#C00000")
LGRAY = colors.HexColor("#F2F2F2")
DGRAY = colors.HexColor("#555555")
KEIT_C  = colors.HexColor("#D6E4F0")
CORD_C  = colors.HexColor("#E2EFDA")
STIP_C  = colors.HexColor("#FFF2CC")

def sty(font='NG', **kw):
    return ParagraphStyle('s'+str(id(kw)), fontName=font, **kw)

cover_title = sty('NGB', fontSize=17, textColor=NAVY, leading=24, spaceAfter=4)
cover_sub   = sty('NG',  fontSize=10, textColor=BLUE, spaceAfter=16)
sec_s   = sty('NGB', fontSize=12, textColor=NAVY, spaceBefore=16, spaceAfter=4)
h2_s    = sty('NGB', fontSize=10, textColor=BLUE, spaceBefore=10, spaceAfter=3)
body_s  = sty('NG',  fontSize=10, leading=15, spaceAfter=5, alignment=TA_JUSTIFY)
note_s  = sty('NG',  fontSize=9,  textColor=DGRAY, leading=13,
              spaceAfter=5, leftIndent=10, alignment=TA_JUSTIFY)
find_en = sty('NGB', fontSize=10, textColor=NAVY, spaceBefore=8, spaceAfter=2)
find_ko = sty('NG',  fontSize=9,  textColor=DGRAY, spaceAfter=6)
foot_s  = sty('NG',  fontSize=8,  textColor=colors.gray, alignment=TA_CENTER)
label_s = sty('NGB', fontSize=8,  textColor=colors.white)

def HR(c="#CCCCCC", t=0.4):
    return HRFlowable(width="100%", thickness=t, color=colors.HexColor(c), spaceAfter=4)
def SP(n=6): return Spacer(1, n)
def SEC(en, ko):
    return [SP(4),
            Paragraph(f"{en}  |  {ko}", sec_s),
            HR(c="#2E75B6", t=0.8)]

def tbl(data, widths, hbg=BLUE):
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0),(-1,0), hbg),
        ('TEXTCOLOR',     (0,0),(-1,0), colors.white),
        ('FONTNAME',      (0,0),(-1,0), 'NGB'),
        ('FONTNAME',      (0,1),(-1,-1),'NG'),
        ('FONTSIZE',      (0,0),(-1,-1), 8),
        ('ALIGN',         (0,0),(-1,-1),'CENTER'),
        ('VALIGN',        (0,0),(-1,-1),'MIDDLE'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white, LGRAY]),
        ('GRID',          (0,0),(-1,-1), 0.3, colors.HexColor("#CCCCCC")),
        ('TOPPADDING',    (0,0),(-1,-1), 4),
        ('BOTTOMPADDING', (0,0),(-1,-1), 4),
        ('LEFTPADDING',   (0,0),(-1,-1), 5),
        ('RIGHTPADDING',  (0,0),(-1,-1), 5),
    ]))
    return t

def ltbl(data, widths, hbg=BLUE):
    """Left-aligned table"""
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0),(-1,0), hbg),
        ('TEXTCOLOR',     (0,0),(-1,0), colors.white),
        ('FONTNAME',      (0,0),(-1,0), 'NGB'),
        ('FONTNAME',      (0,1),(-1,-1),'NG'),
        ('FONTSIZE',      (0,0),(-1,-1), 8),
        ('ALIGN',         (0,0),(-1,-1),'LEFT'),
        ('VALIGN',        (0,0),(-1,-1),'TOP'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white, LGRAY]),
        ('GRID',          (0,0),(-1,-1), 0.3, colors.HexColor("#CCCCCC")),
        ('TOPPADDING',    (0,0),(-1,-1), 4),
        ('BOTTOMPADDING', (0,0),(-1,-1), 4),
        ('LEFTPADDING',   (0,0),(-1,-1), 5),
        ('RIGHTPADDING',  (0,0),(-1,-1), 5),
    ]))
    return t

def finding_block(num, en_title, ko_title, en_body, ko_body,
                  keit=True, cordis=True, stip=False):
    tags = []
    if keit:  tags.append(("KEIT", BLUE))
    if cordis: tags.append(("CORDIS", GREEN))
    if stip:  tags.append(("STIP", colors.HexColor("#BF8F00")))

    tag_data = [[Paragraph(t, sty('NGB', fontSize=7, textColor=colors.white))
                 for t,c in tags]]
    tag_widths = [1.2*cm]*len(tags)
    tag_tbl = Table(tag_data, colWidths=tag_widths)
    tag_tbl.setStyle(TableStyle([
        ('BACKGROUND', (i,0),(i,0), c) for i,(t,c) in enumerate(tags)
    ] + [
        ('ALIGN',   (0,0),(-1,-1),'CENTER'),
        ('VALIGN',  (0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',   (0,0),(-1,-1), 2),
        ('BOTTOMPADDING',(0,0),(-1,-1), 2),
        ('LEFTPADDING',  (0,0),(-1,-1), 3),
        ('RIGHTPADDING', (0,0),(-1,-1), 3),
    ]))

    return KeepTogether([
        SP(6),
        Paragraph(f"Finding {num}. {en_title}  /  {ko_title}", find_en),
        tag_tbl,
        SP(3),
        Paragraph(en_body, body_s),
        Paragraph(ko_body, note_s),
    ])

# ════════════════════════════════════════════════════════
story = []

# ── 표지 ──────────────────────────────────────────────
story.append(SP(20))
story.append(Paragraph("Cross-Dataset Integration Report  |  통합 비교 분석 보고서", cover_sub))
story.append(SP(4))
story.append(Paragraph(
    "Administrative Language in R&D Policy:\nKEIT × CORDIS × STIP Comparative Analysis",
    cover_title))
story.append(Paragraph(
    "R&D 정책의 행정어: 한국 KEIT · EU CORDIS · OECD STIP 비교 분석",
    sty('NG', fontSize=12, textColor=NAVY, spaceAfter=10)))
story.append(HR(c="#2E75B6", t=1.0))
story.append(Paragraph(
    "Myeonghui Lee  |  MSc Science and Technology Policy, University of Sussex  |  February 2026",
    sty('NG', fontSize=9, textColor=DGRAY, spaceAfter=6)))
story.append(Paragraph(
    "This report synthesises findings from three datasets. "
    "The KEIT analysis forms the core research; CORDIS and STIP serve as "
    "cross-national validation. Updated with corrected BERTopic noise analysis "
    "(full dataset, totalCost filter removed).",
    note_s))
story.append(Paragraph(
    "세 데이터셋의 발견을 종합한 보고서입니다. "
    "KEIT 분석이 핵심 연구이며, CORDIS·STIP은 국제적 검증으로 활용됩니다. "
    "BERTopic 노이즈 분석 수정 반영 (전체 데이터셋, totalCost 필터 제거).",
    note_s))

# ── 섹션 1: 데이터셋 개요 ────────────────────────────
story += SEC("1. Dataset Overview", "데이터셋 개요")
story.append(ltbl(
    [["Dataset","Source","N","Core variables","Role / 역할"],
     ["KEIT\n(한국 산업기술)",
      "KEIT 성과조사\n2021-2024",
      "9,481",
      "과제명, OV, SMI\n기술분야, 성과지표\n기관유형, 예산",
      "Core research\n핵심 연구"],
     ["CORDIS\n(EU 호라이즌)",
      "EC Open Data\n2021-2027",
      "18,618",
      "title, objective\nfundingScheme\nEuroSciVoc field",
      "Cross-national validation\n국제 검증"],
     ["STIP Debates\n(OECD 정책토론)",
      "OECD STIP Compass\n2025",
      "430",
      "policy text\ncountry, theme\nadmin density",
      "Policy language baseline\n정책언어 기준선"],
     ["STIP Survey\n(OECD 정책수단)",
      "OECD STIP Compass\n2025",
      "12,564",
      "instrument type\ntext fields\ncountry",
      "Instrument-type pattern\n수단유형 패턴"],],
    [2.2*cm, 2.8*cm, 1.3*cm, 4*cm, W-10.3*cm]
))

# ── 섹션 2: 공통 지표 ────────────────────────────────
story += SEC("2. Common Metrics", "공통 지표")
story.append(Paragraph(
    "The same core metrics were applied across all datasets to enable comparison.",
    body_s))
story.append(Paragraph(
    "비교를 위해 동일한 핵심 지표를 모든 데이터셋에 적용했습니다.", note_s))
story.append(SP(4))
story.append(tbl(
    [["Metric","Definition","KEIT","CORDIS","STIP"],
     ["OV / density_admin",
      "Admin word count\n행정어 개수/밀도",
      "OV: 0~6개\n(15개 한국어 목록)",
      "title & obj\n(26개 영어 목록)",
      "density\n(26개 영어 목록)"],
     ["density_pure",
      "Pure buzzwords only\n순수 버즈워드만",
      "—\n(한국어 미분리)",
      "7개 순수 버즈워드\nmechanism, ecosystem...",
      "7개 순수 버즈워드\n동일 목록"],
     ["SMI / smi",
      "Technical specificity\n기술어 고유성",
      "SMI: 0~1\nKEIT 키워드 기반",
      "title_smi, obj_smi\nSTIP vocab 기반",
      "content_density\nSTIP vocab 기반"],],
    [2.5*cm, 3.5*cm, (W-6*cm)/3, (W-6*cm)/3, (W-6*cm)/3]
))

# ── 섹션 3: 핵심 발견 (통합) ─────────────────────────
story += SEC("3. Integrated Findings", "통합 핵심 발견")

# Finding 1
story.append(finding_block(
    1,
    "Policy-administration proximity drives admin language — not budget or field",
    "행정어의 주 원인 = 정책행정 근접성 (예산·분야 아님)",
    "Across all three datasets, the strongest predictor of administrative language density "
    "is the degree of government policy involvement — not research budget size or scientific field. "
    "KEIT: government funding ratio correlates with OV (ρ=+0.090); "
    "private-led projects show effect disappearance. "
    "CORDIS: CSA (policy coordination) shows 7× higher pure buzzword density than ERC "
    "within the same scientific field. "
    "STIP: high-dependency countries (Eastern Europe, smaller states) rank highest in admin density.",
    "세 데이터셋 모두에서 행정어 밀도의 가장 강한 예측변수는 "
    "정부 정책 개입 정도입니다 — 연구 예산이나 기술분야가 아닙니다. "
    "KEIT: 정부지원비율과 OV 상관 (ρ=+0.090), 민간주도 과제에서 효과 소멸. "
    "CORDIS: 같은 기술분야 내 CSA가 ERC보다 순수 버즈워드 밀도 7배. "
    "STIP: 정책 의존도 높은 국가(동유럽·소국)가 행정어 밀도 상위.",
    keit=True, cordis=True, stip=True
))

# Finding 2
story.append(finding_block(
    2,
    "Institutional type mirrors funding scheme gradient (Korea ↔ EU)",
    "기관유형 기울기 = 펀딩 수단 기울기 (한국 ↔ EU)",
    "KEIT institution-type gradient: GRI/universities (low OV) → associations (high OV). "
    "CORDIS scheme gradient: ERC (0.0008) → MSCA → RIA → IA → CSA (0.0070). "
    "The structural parallel is striking: in both systems, entities closest to "
    "policy administration produce the most administrative language, "
    "regardless of their actual research content.",
    "KEIT 기관유형 기울기: 출연연·대학(낮은 OV) → 협회(높은 OV). "
    "CORDIS 수단 기울기: ERC(0.0008) → MSCA → RIA → IA → CSA(0.0070). "
    "구조적 평행이 두드러집니다: 두 시스템 모두에서 "
    "정책행정에 가장 가까운 주체가 실제 연구 내용과 무관하게 "
    "가장 많은 행정어를 생산합니다.",
    keit=True, cordis=True, stip=False
))

# Finding 3
story.append(finding_block(
    3,
    "Admin language displaces technical content — but only in short texts",
    "행정어가 기술어를 잠식 — 단, 짧은 텍스트에서만",
    "KEIT: OV and SMI are negatively correlated (ρ=−0.069) — "
    "in ~15-token project titles, admin words directly crowd out technical terms. "
    "CORDIS: OV and SMI are positively correlated (ρ=+0.020) — "
    "in longer objectives, admin and technical language can coexist. "
    "This explains why the Korean structural problem is more acute: "
    "short title + forced admin language = zero-sum.",
    "KEIT: OV와 SMI 음의 상관(ρ=−0.069) — "
    "약 15토큰의 짧은 과제명에서 행정어가 기술어 자리를 직접 잠식. "
    "CORDIS: OV와 SMI 양의 상관(ρ=+0.020) — "
    "긴 objective에서는 행정어와 기술어가 공존 가능. "
    "이것이 한국 구조적 문제가 더 심각한 이유: "
    "짧은 과제명 + 행정어 강제 = 제로섬.",
    keit=True, cordis=True, stip=False
))

# Finding 4
story.append(finding_block(
    4,
    "Title functions as signalling space, objective as research description",
    "과제명 = 신호 공간, objective = 연구 내용 공간",
    "CORDIS only (KEIT has title only): project titles carry ~2× the admin language "
    "density of objectives (title_admin 0.0131 vs obj_admin 0.0066). "
    "Same project, same researcher — but title language is systematically more "
    "administrative. This suggests titles are written for funders, not for peers. "
    "KEIT's high OV problem may be partly explained by this same dynamic: "
    "titles are inherently a signalling space.",
    "CORDIS 단독 발견 (KEIT는 과제명만 있음): 과제명의 행정어 밀도가 "
    "objective의 약 2배(title 0.0131 vs obj 0.0066). "
    "같은 프로젝트, 같은 연구자 — 그러나 과제명 언어가 체계적으로 더 행정적. "
    "과제명은 동료가 아니라 펀더를 위해 쓰인다는 것을 시사합니다. "
    "KEIT의 높은 OV 문제도 이 역학으로 부분 설명 가능.",
    keit=False, cordis=True, stip=False
))

# Finding 5
story.append(finding_block(
    5,
    "Technical vocabulary has a natural ceiling — convergent across systems",
    "기술어 밀도의 자연한계치 — 시스템 간 수렴",
    "KEIT SMI mean: 0.660 | CORDIS obj_smi mean: ~0.315–0.418 (by scheme) | "
    "STIP content_density: 0.526. "
    "Despite different languages, institutions, and policy contexts, "
    "the density of genuine technical vocabulary converges within a similar range. "
    "This suggests there is a natural ceiling to how much technical language "
    "a project description can carry — and admin language competes for that space.",
    "KEIT SMI 평균: 0.660 | CORDIS obj_smi 평균: 0.315~0.418(수단별) | "
    "STIP content_density: 0.526. "
    "언어·기관·정책 맥락이 달라도 진정한 기술어 밀도는 비슷한 범위로 수렴합니다. "
    "프로젝트 설명이 담을 수 있는 기술어에 자연한계치가 있으며, "
    "행정어가 그 공간을 두고 경쟁한다는 것을 시사합니다.",
    keit=True, cordis=True, stip=True
))

# Finding 6 — 수정된 BERTopic
story.append(finding_block(
    6,
    "BERTopic noise = topic diversity, not content absence (corrected finding)",
    "BERTopic 노이즈 = 주제 분산 (내용 부재 아님) — 수정된 발견",
    "Initial analysis (with totalCost > 0 filter) incorrectly identified CSA as "
    "highest-noise scheme (46%). After removing the filter, which had excluded "
    "most MSCA projects, the corrected picture: "
    "MSCA fellowships (DN 50%, PF-GF 48%) and ERC-POC (47%) lead — "
    "because their topics are genuinely diverse or highly specialised. "
    "CSA sits at 36% (mid-range): its administrative vocabulary is consistent enough "
    "to form clusters — which raises a different question: "
    "are CSA texts coherent because they all say the same thing?",
    "초기 분석(totalCost > 0 필터)에서 CSA가 노이즈 최고(46%)로 잘못 도출됨. "
    "필터 제거(MSCA 대부분 제외하던 오류 수정) 후 수정된 결과: "
    "MSCA 펠로우십(DN 50%, PF-GF 48%)과 ERC-POC(47%)가 최고 — "
    "주제가 진정으로 다양하거나 매우 특수하기 때문. "
    "CSA는 36%(중간): 행정 어휘가 일관되어 오히려 클러스터링 가능 — "
    "다른 질문을 제기합니다: CSA 텍스트는 다 같은 말을 하기 때문에 응집적인 것인가?",
    keit=False, cordis=True, stip=False
))

# ── 섹션 4: 한계 비교 ────────────────────────────────
story += SEC("4. What Each Dataset Can and Cannot Do", "각 데이터셋의 가능·불가능")
story.append(ltbl(
    [["","KEIT","CORDIS","STIP"],
     ["Admin language\n행정어 측정","✓ (Korean, OV/SMI)","✓ (English)","✓ (English)"],
     ["Performance outcome\n성과 연결","✓ 기술수준향상\n논문밀도","✗ 없음","✗ 없음"],
     ["Private funding effect\n민간투자 효과","✓ 민간주도 효과소멸","✗ 금액 불완전","✗ 공공만"],
     ["Tech field breakdown\n기술분야별","✓ 내장 컬럼","✓ EuroSciVoc\n(78% 커버)","✗ 없음"],
     ["Temporal trend\n시계열","✓ 2001~2025","△ 2021~2027\n(짧음)","△ 제한적"],
     ["Text depth\n텍스트 깊이","과제명만\n(15토큰)","title+objective\n(길고 구조화)","긴 정책문서\n(비구조화)"],],
    [3*cm, (W-3*cm)/3, (W-3*cm)/3, (W-3*cm)/3]
))

# ── 섹션 5: 방법론 선택 근거 ─────────────────────────
story += SEC("5. Why Different Methods?", "왜 방법론이 달랐나?")
story.append(ltbl(
    [["Dataset","Method","Why / 이유"],
     ["KEIT",
      "Lexical overlap\n(어휘 기반)",
      "Short titles (~15 tokens): embedding unstable.\n"
      "Goal = count admin words: overlap is exact.\n"
      "Tech field already in data: topic modelling unnecessary.\n"
      "과제명 짧음 → 임베딩 불안정. 행정어 세기 → overlap이 정확. 기술분야 컬럼 이미 있음."],
     ["CORDIS",
      "BERTopic (objectives)\n+ lexical overlap (titles)",
      "Long objectives: BERT embeddings work well.\n"
      "Goal = classify 18k topics: semantic clustering needed.\n"
      "EuroSciVoc incomplete (22% untagged): text-based supplement.\n"
      "긴 objective → BERT 유효. 18,000건 주제 분류 → 의미 클러스터링 필요. EuroSciVoc 불완전."],
     ["STIP",
      "Lexical overlap\n(어휘 기반)",
      "Structural inconsistency across countries makes semantic analysis noisy.\n"
      "No short structured field: keyword-level analysis is the ceiling.\n"
      "국가별 서술 이질성 → 의미 분석 노이즈. 구조화 필드 없음 → 어휘 분석이 한계."],],
    [2*cm, 3.5*cm, W-5.5*cm]
))

# ── 섹션 6: 건의 ────────────────────────────────────
story += SEC("6. Suggestion for STIP Compass", "STIP Compass에 대한 건의")
story.append(Paragraph(
    "Based on working directly with the data, one structural improvement "
    "would significantly enhance both NLP analysis and data storytelling:",
    body_s))
story.append(Paragraph(
    "데이터를 직접 작업한 경험에서, 한 가지 구조적 개선이 "
    "NLP 분석과 데이터 스토리텔링 모두를 크게 향상시킬 것입니다:",
    note_s))
story.append(SP(4))
story.append(ltbl(
    [["Current structure\n현재 구조","Problem\n문제","Suggested change\n제안"],
     ["Long unstructured policy text\n긴 비구조화 정책 텍스트",
      "Country style varies enormously;\nSemantic NLP noisy;\nKeyword viz unreadable\n"
      "국가별 서술 이질성;\n의미 NLP 노이즈;\n키워드 시각화 불명확",
      "Add short structured 'headline' field\n(50 words max: background, objective, instrument)\n"
      "짧은 구조화 헤드라인 필드 추가\n(50단어 이내: 배경·목표·수단)"],
     ["No tech field tag\n기술분야 태그 없음",
      "Cannot break down by domain;\nCross-dataset comparison limited\n"
      "분야별 분석 불가;\n데이터셋 간 비교 제한",
      "Link to EuroSciVoc or OECD FoRD taxonomy\n"
      "EuroSciVoc 또는 OECD FoRD 분류체계 연결"],],
    [3.5*cm, 4*cm, W-7.5*cm]
))
story.append(Paragraph(
    "Language-in-visualisation is more intuitive for policy audiences than charts alone. "
    "Structured short fields would make word-cloud, topic-flow, and keyword-network "
    "visualisations far more legible — directly supporting the lab's data storytelling mission.",
    body_s))
story.append(Paragraph(
    "정책 청중에게는 언어가 담긴 시각화가 숫자 차트보다 더 직관적입니다. "
    "구조화된 짧은 필드는 워드클라우드·토픽 흐름·키워드 네트워크 시각화를 "
    "훨씬 선명하게 만들어 — 랩의 데이터 스토리텔링 미션을 직접 지원합니다.",
    note_s))

# ── 마무리 ───────────────────────────────────────────
story.append(SP(16))
story.append(HR(c="#2E75B6"))
story.append(Paragraph(
    "The three datasets do not replicate each other — they are complementary. "
    "KEIT provides the causal story (admin language → lower output). "
    "CORDIS provides structural validation (same gradient, cross-nationally). "
    "STIP provides the policy-language baseline (where the words come from). "
    "Together they suggest the pattern is not Korean-specific, "
    "but structural to how governments talk about R&D.",
    body_s))
story.append(Paragraph(
    "세 데이터셋은 서로를 복제하지 않습니다 — 상호보완적입니다. "
    "KEIT는 인과 스토리를 제공합니다(행정어 → 성과 저하). "
    "CORDIS는 구조적 검증을 제공합니다(같은 기울기, 국제적으로). "
    "STIP는 정책언어 기준선을 제공합니다(그 단어들이 어디서 오는지). "
    "종합하면, 이 패턴은 한국 특수적인 것이 아니라 "
    "정부가 R&D를 말하는 방식의 구조적 속성임을 시사합니다.",
    note_s))

story.append(SP(12))
story.append(HR())
story.append(Paragraph(
    "Myeonghui Lee  |  Cross-Dataset Integration Report  |  February 2026  |  Personal research",
    foot_s))

doc.build(story)
print("완료")
