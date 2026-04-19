import asyncio
import json

from config import CARDS
from crawler import fetch_all_cards, fetch_event_page
from parser import parse_card_info, parse_benefits, parse_notices, parse_events
from saver import save_card_info, save_benefits, save_notices, save_events

async def main():
    print("=" * 55)
    print("  신한카드 크롤링 시작")
    print("=" * 55)

    results = await fetch_all_cards(CARDS)

    all_info     = []
    all_benefits = []
    all_notices  = []
    all_events   = []

    for r in results:
        card_name = r["카드명"]
        res = r.get("result")

        if res is None:
            print(f"\n❌ [{card_name}] 크롤링 실패 - 스킵")
            continue

        print(f"\n✅ [{card_name}] 파싱 시작")

        # raw 파일 저장
        with open(f"raw_{card_name}.html", "w", encoding="utf-8") as f:
            f.write(res["html"])
        with open(f"raw_{card_name}_api.json", "w", encoding="utf-8") as f:
            json.dump(res["api_data"], f, ensure_ascii=False, indent=2)

        # 이벤트 상세 크롤링
        event_details = {}
        if res["event_links"]:
            print(f"\n  [이벤트 상세 크롤링] {len(res['event_links'])}건")
            for ev in res["event_links"]:
                ev_url = ev["url"]
                try:
                    detail = await fetch_event_page(ev_url)
                    event_details[ev_url] = detail
                    print(f"    → 제목: {detail['title']}")
                    print(f"    → 기간: {detail['period']}")
                except Exception as e:
                    print(f"    → 실패: {e}")
                    event_details[ev_url] = {}

        # 파싱
        card_info    = parse_card_info(r, res)
        benefit_rows = parse_benefits(r, res)
        notice_rows  = parse_notices(r, res)
        event_rows   = parse_events(r, res, event_details)

        print(f"\n  기본정보 파싱 완료")
        print(f"  혜택목록: {len(benefit_rows)}행")
        print(f"  유의사항: {len(notice_rows)}행")
        print(f"  이벤트  : {len(event_rows)}건")

        # 카드별 CSV 저장
        card_name_clean = card_name.replace(" ", "_").replace("+", "Plus")
        save_card_info(card_info, f"신한카드_{card_name_clean}_기본정보.csv")
        save_benefits(benefit_rows, f"신한카드_{card_name_clean}_혜택목록.csv")
        save_notices(notice_rows, f"신한카드_{card_name_clean}_유의사항.csv")
        save_events(event_rows, f"신한카드_{card_name_clean}_이벤트.csv")

        all_info.append(card_info)
        all_benefits.extend(benefit_rows)
        all_notices.extend(notice_rows)
        all_events.extend(event_rows)

    # 전체 합본 CSV 저장
    print(f"\n{'='*55}")
    print("  전체 합본 CSV 저장 중...")

    if all_info:
        import pandas as pd
        pd.DataFrame(all_info).to_csv("신한카드_전체_기본정보.csv", index=False, encoding="utf-8-sig")
        print(f"  저장 완료: 신한카드_전체_기본정보.csv")
    if all_benefits:
        save_benefits(all_benefits, "신한카드_전체_혜택목록.csv")
    if all_notices:
        save_notices(all_notices, "신한카드_전체_유의사항.csv")
    if all_events:
        save_events(all_events, "신한카드_전체_이벤트.csv")

    print("\n✅ 전체 완료!")

if __name__ == "__main__":
    asyncio.run(main())