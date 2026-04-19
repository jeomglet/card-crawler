# ── 신한카드 크롤링 대상 카드 목록
# (카드명, URL) 튜플 리스트로 확장 가능
CARDS = [
    {
        "카드명": "신한카드 Point Plan+",
        "카드종류": "신용",
        "url": "https://www.shinhancard.com/pconts/html/card/apply/credit/1228407_2207.html",
    },
    {
        "카드명": "신한카드 Hey Young 체크",
        "카드종류": "체크",
        "url": "https://www.shinhancard.com/pconts/html/card/apply/check/1196867_2206.html",
    },
    {
        "카드명": "신한카드 SOL트래블 체크",
        "카드종류": "체크",
        "url": "https://www.shinhancard.com/pconts/html/card/apply/check/1225714_2206.html",
    },
   ]

# ── 브라우저 설정
BROWSER_HEADLESS = True
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)

# ── 출력 파일명
CARD_NAME        = "신한카드_PointPlanPlus"
OUTPUT_INFO      = f"{CARD_NAME}_기본정보.csv"
OUTPUT_BENEFITS  = f"{CARD_NAME}_혜택목록.csv"
OUTPUT_EVENTS    = f"{CARD_NAME}_이벤트.csv"

# ── 신한카드 공통 설정
BASE_URL = "https://www.shinhancard.com"

# ── 카드사 고정값
CARD_COMPANY = "신한카드"