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
    "/home/claude/Interview_Reference.pdf",
    pagesize=A4,
    leftMargin=2.2*cm, rightMargin=2.2*cm,
    topMargin=2.2*cm,  bottomMargin=2.2*cm
)
W = A4[0] - 4.4*cm

NAVY  = colors.HexColor("#1F3864")
BLUE  = colors.HexColor("#2E75B6")
GREEN = colors.HexColor("#375623")
LGRAY = colors.HexColor("#F2F2F2")
DGRAY = colors.HexColor("#555555")
ORANGE= colors.HexColor("#C55A11")

def sty(font='NG', **kw):
    return ParagraphStyle('s'+str(id(kw)), fontName=font, **kw)

# 스타일
cover_title = sty('NGB', fontSize=18, textColor=NAVY, leading=24, spaceAfter=6)
cover_sub   = sty('NG',  fontSize=11, textColor=BLUE, spaceAfter=4)
cover_meta  = sty('NG',  fontSize=9,  textColor=DGRAY, spaceAfter=0)

sec_s   = sty('NGB', fontSize=13, textColor=NAVY, spaceBefore=18, spaceAfter=4)
q_en    = sty('NGB', fontSize=10, textColor=colors.HexColor("#7F3F00"),
              spaceBefore=12, spaceAfter=2, leftIndent=0)
q_ko    = sty('NG',  fontSize=9,  textColor=ORANGE,
              spaceBefore=0,  spaceAfter=5, leftIndent=0)
a_en    = sty('NG',  fontSize=10, textColor=colors.black, leading=15,
              spaceAfter=4,  leftIndent=12, alignment=TA_JUSTIFY)
a_ko    = sty('NG',  fontSize=9,  textColor=DGRAY, leading=13,
              spaceAfter=10, leftIndent=12, alignment=TA_JUSTIFY)
tip_s   = sty('NG',  fontSize=9,  textColor=GREEN, leading=13,
              spaceAfter=8,  leftIndent=12)
body_s  = sty('NG',  fontSize=10, leading=15, spaceAfter=6, alignment=TA_JUSTIFY)
note_s  = sty('NG',  fontSize=9,  textColor=DGRAY, leading=13,
              spaceAfter=6,  leftIndent=10)
foot_s  = sty('NG',  fontSize=8,  textColor=colors.gray, alignment=TA_CENTER)

def HR(c="#CCCCCC", t=0.4): return HRFlowable(width="100%", thickness=t,
                                               color=colors.HexColor(c), spaceAfter=4)
def SP(n=6): return Spacer(1, n)

def Q(en, ko):
    return [Paragraph(f"Q. {en}", q_en), Paragraph(f"질문: {ko}", q_ko)]

def A(en, ko):
    return [Paragraph(en, a_en), Paragraph(ko, a_ko)]

def TIP(t):
    return Paragraph(f"💡 {t}", tip_s)

def SEC(en, ko):
    return [SP(6), Paragraph(f"{en}  |  {ko}", sec_s), HR(c="#2E75B6", t=0.8)]

def tbl(data, widths):
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0),(-1,0), BLUE),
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

# ═══════════════════════════════════════════════════════
story = []

# ── 표지 ───────────────────────────────────────────────
story.append(SP(24))
story.append(Paragraph("Interview Reference Document", cover_sub))
story.append(SP(4))
story.append(Paragraph(
    "STIP Compass Lab Internship\nInterview Preparation Notes",
    cover_title))
story.append(SP(6))
story.append(HR(c="#2E75B6", t=1.2))
story.append(SP(4))
story.append(Paragraph("Myeonghui Lee  |  MSc Science and Technology Policy, University of Sussex  |  February 2026", cover_meta))
story.append(SP(4))
story.append(Paragraph(
    "This document is a personal reference for use during the interview. "
    "It covers: (1) the CORDIS/STIP analysis I conducted, "
    "(2) anticipated questions about my CV, and "
    "(3) my perspective and suggestions for the lab.",
    note_s))
story.append(Paragraph(
    "이 문서는 면접 중 참고용 개인 노트입니다. "
    "(1) 내가 수행한 CORDIS/STIP 분석, "
    "(2) CV 관련 예상 질문, "
    "(3) 랩에 대한 관점과 건의사항을 담고 있습니다.",
    note_s))

# ═══════════════════════════════════════════════════════
# PART 1 — 분석 요약
# ═══════════════════════════════════════════════════════
story += SEC("PART 1. What I Did & Found",
             "이번에 한 분석과 발견")

story.append(Paragraph(
    "Before the interview, I explored OECD/EU open datasets to understand "
    "how administrative language in R&D project titles relates to research quality — "
    "extending findings from my ongoing work on Korean KEIT data (n=9,481).",
    body_s))
story.append(Paragraph(
    "면접 전 OECD/EU 오픈데이터를 탐색하여 R&D 과제명의 행정어 밀도와 "
    "연구 품질의 관계를 분석했습니다. 한국 KEIT 데이터(9,481건) 기반 연구를 "
    "국제 데이터로 확장하는 시도였습니다.",
    note_s))

story.append(SP(4))
story.append(tbl(
    [["Dataset","Source","N","Key columns used"],
     ["CORDIS Horizon Europe","EC Open Data Portal","18,618","title, objective, fundingScheme, totalCost"],
     ["EuroSciVoc","EC Open Data Portal","37,701 mappings","projectID → field path"],
     ["STIP Policy Debates","OECD STIP Compass","430 records","policy text, country, theme"],
     ["STIP Survey","OECD STIP Compass","12,564 initiatives","instrument type, text fields"],
     ["KEIT (Korean R&D)","KEIT 성과조사","9,481","과제명, 기술분야, 성과지표"],],
    [3.5*cm, 4*cm, 2.5*cm, W-10*cm]
))

story.append(SP(8))

# 주요 발견
story.append(Paragraph("Key Findings  |  핵심 발견", sty('NGB', fontSize=11, textColor=NAVY, spaceAfter=4)))
story.append(HR())

findings = [
    ("Scheme effect dominates field effect",
     "수단 효과 &gt; 분야 효과",
     "Within the same scientific field, funding scheme explains more variance in "
     "administrative language density than the field itself. "
     "Natural sciences CSA (0.0080) vs. ERC (0.0011) = 7× difference.",
     "같은 기술분야 내에서도 펀딩 수단이 행정어 밀도를 더 잘 설명함. "
     "자연과학 CSA(0.0080) vs ERC(0.0011) = 7배 차이."),
    ("Title functions as a signalling space",
     "과제명 = 보여주기 공간",
     "Project titles carry ~2× the administrative language density of objectives "
     "(0.0131 vs 0.0066). Same project, same researcher — different language by field. "
     "Titles signal to funders; objectives describe actual research.",
     "과제명은 objective보다 행정어 밀도가 약 2배 높음. "
     "같은 프로젝트임에도 필드에 따라 언어가 달라짐. "
     "과제명 = 펀더 대상 신호, objective = 실제 연구 내용."),
    ("Cross-national convergence with KEIT",
     "KEIT 발견과의 국제적 수렴",
     "The EU scheme gradient (ERC &lt; MSCA &lt; RIA &lt; IA &lt; CSA) mirrors "
     "the Korean institution-type gradient (GRI &lt; universities &lt; associations). "
     "Both point to policy-administration proximity as the driver — not budget or field.",
     "EU 수단 기울기(ERC &lt; MSCA &lt; RIA &lt; IA &lt; CSA)가 "
     "한국 기관유형 기울기(출연연 &lt; 대학 &lt; 협회)와 일치. "
     "행정어의 주 원인은 예산·분야가 아니라 정책행정과의 근접성."),
    ("BERTopic noise reveals topic diversity, not absence of content",
     "BERTopic 노이즈 = 내용 없음이 아니라 주제 분산",
     "After correcting a preprocessing error (totalCost filter excluded most MSCA), "
     "CSA noise rate is 36% (mid-range), not the highest. "
     "MSCA fellowships (47-50%) top the list — genuine topic diversity, not empty text.",
     "전처리 오류(totalCost 필터로 MSCA 대부분 제외) 수정 후: "
     "CSA 노이즈는 36%로 중간. MSCA 펠로우십(47~50%)이 최고 — "
     "내용 없음이 아니라 진정한 주제 분산."),
]

for en_title, ko_title, en_body, ko_body in findings:
    block = [
        Paragraph(f"&#x25B6; {en_title}  /  {ko_title}",
                  sty('NGB', fontSize=10, textColor=BLUE, spaceBefore=8, spaceAfter=2)),
        Paragraph(en_body, a_en),
        Paragraph(ko_body, a_ko),
    ]
    story += block

# 한계
story.append(SP(4))
story.append(Paragraph("Honest Limitations  |  솔직한 한계", sty('NGB', fontSize=11, textColor=NAVY, spaceAfter=4)))
story.append(HR())
story.append(tbl(
    [["Limitation / 한계","Impact / 영향"],
     ["No outcome data in CORDIS\nCORDIS에 성과 데이터 없음",
      "Cannot replicate KEIT's core finding (admin language → lower output)\n핵심 발견(행정어→성과 저하) 재현 불가"],
     ["Funding amount incomplete (MSCA missing)\n펀딩 금액 불완전 (MSCA 누락)",
      "Cannot test private-funding moderation effect\n민간투자 조절효과 검증 불가"],
     ["Method mismatch: overlap (KEIT) vs BERTopic (CORDIS)\n방법론 불일치",
      "Deliberate — text length and purpose differ; explainable\n의도적 선택 — 텍스트 길이·목적 차이로 설명 가능"],],
    [W/2, W/2]
))

# ═══════════════════════════════════════════════════════
# PART 2 — CV 질문 방어
# ═══════════════════════════════════════════════════════
story += SEC("PART 2. CV Questions",
             "CV 관련 예상 질문")

# Q1
story += Q("Why do you have so many RA positions for an undergraduate?",
           "학부생치고 RA 경력이 너무 많은데요?")
story += A(
    "My undergraduate years overlapped with COVID-19, which disrupted normal campus life. "
    "Fortunately, I had a professor in my department — a SPRU PhD graduate — who ran "
    "multiple national R&D projects and actively involved students in real research. "
    "I was drawn in partly by circumstance, partly because it aligned with my interest "
    "in international affairs and policy. Each project taught me something different: "
    "keyword cleaning for astronomical papers at KIOST, regulatory data pipelines at KIPA, "
    "statistical analysis with mixed open/internal data at Daejeon Institute. "
    "It was unconventional, but it gave me hands-on exposure to how Korean STI policy "
    "is actually produced.",
    "학부 시절이 코로나와 겹쳐 정상적인 캠퍼스 생활이 어려웠습니다. "
    "마침 SPRU 박사 출신 교수님이 같은 학과에 계셨고, 국가과제를 다수 수행하시면서 "
    "학생들을 실제 연구에 투입하셨습니다. 원래 국제관계·정책에 관심이 컸던 터라 "
    "좋은 기회라 생각했습니다. 프로젝트마다 배운 것이 달랐습니다 — "
    "천문학 논문 키워드 클리닝, 규제 데이터 파이프라인 설계, "
    "공공·내부 데이터 혼합 통계분석 등. 비정형적인 경력이지만 "
    "한국 STI 정책이 실제로 어떻게 만들어지는지를 체감할 수 있었습니다."
)
story.append(TIP("Key point: not just volume — each project had distinct methods and domains. Mention SPRU connection naturally.  /  핵심: 양이 아니라 각 프로젝트마다 다른 방법론과 도메인."))

# Q2
story += Q("What was your actual role in these RA positions? Were you just assisting?",
           "RA에서 실제로 어떤 역할을 했나요?")
story += A(
    "The scope varied by project, but in several I was the primary analyst. "
    "For keyword network analysis projects — including a 200-page national report — "
    "I handled the full pipeline: data collection, keyword cleaning (without any AI tools, "
    "this was 2021), VOSviewer/NodeXL visualization, and interpretation. "
    "For the RegTech reinforcement learning project, I focused on the design phase — "
    "bibliometric analysis of prior literature and mapping how legal databases "
    "could connect to patent data for an automated compliance consulting tool. "
    "For the Daejeon population strategy, I ran the statistical analysis myself, "
    "merging Statistics Korea open data with internal agency data in Excel.",
    "프로젝트마다 역할이 달랐지만, 여러 건에서 제가 주 분석가였습니다. "
    "키워드 네트워크 분석 프로젝트(200페이지 국가과제 포함)에서는 "
    "데이터 수집부터 키워드 클리닝(2021년이라 AI 도구 없이), "
    "VOSviewer/NodeXL 시각화, 해석까지 전 과정을 담당했습니다. "
    "RegTech 강화학습 프로젝트는 설계 단계에 참여 — "
    "선행연구 서지 분석과 법령DB·특허 연결 방안을 연구했습니다. "
    "대전세종연구원 인구전략 과제에서는 통계청 공개데이터와 "
    "기관 내부데이터를 결합한 통계분석을 직접 수행했습니다."
)
story.append(TIP("Be specific about which projects were hands-on vs. supporting role. Don't overclaim.  /  어느 프로젝트가 주도적이었는지 구체적으로. 과장 금지."))

# Q3
story += Q("Why did you choose Sussex for your MSc?",
           "왜 Sussex에서 석사를 선택했나요?")
story += A(
    "Working inside Korean R&D policy for several years, I noticed something that "
    "the numbers alone don't capture: friction between administration and researchers, "
    "closed communities, difficulty communicating across institutional boundaries. "
    "Fast growth wasn't the only answer. I became more interested in the governance "
    "and institutional design side of STI policy — how systems are structured, "
    "not just what outputs they produce. Sussex, as SPRU's home institution, "
    "is where a lot of that thinking originated. It also has a genuinely international "
    "student body, which matters when you're studying global innovation systems.",
    "한국 R&D 정책 현장에서 몇 년간 일하면서 숫자로 포착되지 않는 것들을 봤습니다: "
    "행정과 연구자 간의 마찰, 연구 커뮤니티의 폐쇄성, 기관 간 소통의 어려움. "
    "빠른 성장만이 답이 아니라는 생각이 들었습니다. "
    "STI 정책의 거버넌스와 제도 설계에 관심이 깊어졌고 — "
    "어떤 성과를 내는가보다 시스템이 어떻게 구조화되어 있는가로 관심이 이동했습니다. "
    "Sussex는 SPRU의 모교로서 그 논의의 출발점이 되는 곳이고, "
    "글로벌 혁신 시스템을 공부할 때 중요한 국제적 학생 구성도 갖추고 있습니다."
)

# Q4
story += Q("What are your plans after the MSc?",
           "석사 졸업 후 계획은요?")
story += A(
    "I graduate in September 2026. If this internship works out, I'd be running it "
    "alongside my dissertation — which I see as complementary rather than conflicting, "
    "since working with OECD data directly would inform my research. "
    "After graduation, I'm planning a gap period back in Korea to think through "
    "next steps carefully — whether that's a PhD, a policy role, or continuing in "
    "the international research space. I don't want to commit to a direction "
    "before I've had time to properly reflect.",
    "2026년 9월 졸업 예정입니다. 이번 인턴십이 성사된다면 "
    "디저테이션과 병행하게 됩니다 — 충돌보다는 상호보완적이라고 봅니다. "
    "OECD 데이터를 직접 다루는 경험이 논문 연구에도 도움이 되거든요. "
    "졸업 후에는 한국으로 돌아가 갭이어를 가질 계획입니다. "
    "박사 진학, 정책 기관, 국제 연구 공간 중 어느 방향이 맞는지 "
    "충분히 생각해보고 결정하고 싶습니다."
)
story.append(TIP("'Gap year to reflect' is honest and fine. Don't oversell a grand plan you don't have yet.  /  갭이어 솔직하게 말해도 됨. 없는 계획 포장하지 말 것."))

# Q5
story += Q("You list BERTopic and NLP in your CV — can you explain what you actually did?",
           "CV에 BERTopic, NLP가 있는데 실제로 뭘 했는지 설명해줄 수 있나요?")
story += A(
    "For this analysis, I ran BERTopic on 18,618 CORDIS project objectives. "
    "The model produced 10 coherent topics — neuroscience, battery technology, "
    "climate adaptation, and so on — which aligned well with EuroSciVoc classifications "
    "I'd joined separately. About 38% were classified as noise (Topic -1). "
    "I also caught a preprocessing error mid-analysis: I'd initially filtered out "
    "projects with zero totalCost, which removed most MSCA projects and made CSA "
    "appear to have the highest noise rate. After correcting that, the picture changed. "
    "For earlier work, keyword network analysis was done with VOSviewer and NodeXL — "
    "not deep learning, but it taught me the importance of cleaning before you visualise.",
    "이번 분석에서 CORDIS 과제 objective 18,618건에 BERTopic을 적용했습니다. "
    "신경과학, 배터리 기술, 기후적응 등 10개 토픽이 도출됐고 "
    "EuroSciVoc 분류와 잘 대응됐습니다. 약 38%는 노이즈(Topic -1)로 분류됐습니다. "
    "분석 중 전처리 오류도 직접 발견했습니다: totalCost=0 필터로 MSCA 대부분이 "
    "제외되어 CSA가 노이즈 최고로 보였는데, 수정 후 해석이 달라졌습니다. "
    "이전 RA 경험에서는 VOSviewer·NodeXL 기반 키워드 네트워크 분석을 했습니다 — "
    "딥러닝은 아니지만, 시각화 전 클리닝의 중요성을 배웠습니다."
)

# ═══════════════════════════════════════════════════════
# PART 3 — 관점과 건의
# ═══════════════════════════════════════════════════════
story += SEC("PART 3. My Perspective & Suggestions",
             "관점과 건의사항")

story += Q("What do you think could be improved about STIP Compass data?",
           "STIP Compass 데이터에서 개선할 점이 있다면?")
story += A(
    "I worked with both the STIP Policy Debates and Survey datasets. "
    "The main challenge for NLP was text length and structural inconsistency — "
    "policy texts vary enormously by country in style and length, "
    "which makes semantic analysis noisy. CORDIS, by contrast, has short structured titles "
    "that produce much cleaner text-based visualisations. "
    "If STIP Compass prioritises data storytelling — which it seems to — "
    "there's a case for collecting a short structured 'headline' field alongside "
    "the full policy text, or at minimum separating background, objective, and instrument "
    "into distinct sub-fields. That would make keyword-based and language-based "
    "visualisations far more legible, and I think language-in-visualisation "
    "is more intuitive for policy audiences than charts alone.",
    "STIP Policy Debates와 Survey 데이터셋 모두 작업해봤습니다. "
    "NLP 적용의 주요 어려움은 텍스트 길이와 구조적 비일관성이었습니다 — "
    "국가별로 서술 스타일과 길이가 크게 달라 의미 분석에 노이즈가 많습니다. "
    "반면 CORDIS는 짧고 구조화된 title이 있어 텍스트 기반 시각화가 훨씬 깔끔합니다. "
    "STIP Compass가 데이터 스토리텔링을 중시한다면, "
    "전문 텍스트와 별도로 짧고 구조화된 '헤드라인' 필드를 수집하거나 "
    "최소한 배경·목표·수단을 별도 서브필드로 분리하는 방안을 건의하고 싶습니다. "
    "그러면 키워드·언어 기반 시각화가 훨씬 선명해지고, "
    "정책 청중에게는 숫자 차트보다 언어가 담긴 시각화가 더 직관적이라고 생각합니다."
)
story.append(TIP(
    "Frame this as a suggestion, not a complaint. You noticed the gap by actually using the data.  /  "
    "불평이 아니라 제안으로. 직접 써봤기 때문에 알게 된 것임을 강조."
))

story += Q("Why does the method differ between Korean (overlap) and EU (BERTopic) data?",
           "왜 한국 데이터엔 overlap을, EU 데이터엔 BERTopic을 썼나요?")
story += A(
    "Two reasons. First, text length: Korean KEIT project titles average around 15 tokens — "
    "too short for embedding-based models to work reliably. "
    "Lexical overlap is more stable for short, dense text. "
    "CORDIS objectives are much longer and richer, so BERT embeddings work properly. "
    "Second, purpose: for KEIT I was measuring how many administrative words exist "
    "in a title — a counting task, best done with overlap. "
    "For CORDIS I was classifying what research topics exist across 18,000 projects — "
    "a clustering task, better suited to semantic embeddings. "
    "Also, KEIT data already includes a technology field column, "
    "so topic modelling wasn't needed at all.",
    "두 가지 이유입니다. 첫째, 텍스트 길이: KEIT 과제명은 평균 15토큰 내외로 짧아 "
    "임베딩 모델이 안정적으로 작동하지 않습니다. 짧고 밀도 높은 텍스트엔 "
    "어휘 기반 overlap이 더 안정적입니다. CORDIS objective는 훨씬 길어 "
    "BERT 임베딩이 제대로 작동합니다. "
    "둘째, 분석 목적: KEIT는 과제명에 행정어가 몇 개 있는지 세는 것 — "
    "overlap이 맞습니다. CORDIS는 18,000건의 연구 주제를 분류하는 것 — "
    "의미 임베딩이 적합합니다. "
    "또한 KEIT 데이터엔 기술분야 컬럼이 이미 있어 토픽 모델링이 불필요했습니다."
)

# 마무리 한 마디
story += SEC("One Last Thing  |  마지막으로", "")
story.append(Paragraph(
    "I came into this analysis not knowing exactly what I'd find — "
    "and that's probably the most honest thing I can say. "
    "I followed the data, caught my own mistake, revised my interpretation, "
    "and ended up with questions I think are worth asking. "
    "That's how I work.",
    body_s))
story.append(Paragraph(
    "이번 분석을 시작할 때 뭘 발견할지 정확히 알지 못했습니다 — "
    "그게 아마 가장 솔직한 말일 것 같습니다. "
    "데이터를 따라가다 내 실수를 발견하고, 해석을 수정하고, "
    "물어볼 만한 질문들이 생겼습니다. 그게 제 작업 방식입니다.",
    note_s))

story.append(SP(20))
story.append(HR())
story.append(Paragraph(
    "Personal reference only — STIP Compass Lab Interview, February 2026",
    foot_s))

doc.build(story)
print("완료")
