import requests
from core.logger import logger


class CryptoNews:
    BASE = "https://cryptopanic.com/api/v1/posts/"

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key

    def get_news(self) -> list:
        if not self.api_key:
            return []

        try:
            r = requests.get(
                self.BASE,
                params={
                    "auth_token": self.api_key,
                    "kind": "news",
                    "filter": "important"
                },
                timeout=5
            )

            if r.status_code != 200:
                logger.warning(f"News API status {r.status_code}")
                return []

            if not r.text or r.text.strip() == "":
                logger.warning("News API empty response")
                return []

            data = r.json()
            return data.get("results", [])

        except requests.exceptions.JSONDecodeError:
            logger.warning("News API returned non-JSON")
            return []

        except requests.RequestException as e:
            logger.warning(f"News API error: {e}")
            return []

        except Exception as e:
            logger.warning(f"Unexpected news error: {e}")
            return []

    def sentiment_score(self, news: list) -> float:
        if not news:
            return 0.0

        score = 0
        for item in news:
            if item.get("positive"):
                score += 1
            elif item.get("negative"):
                score -= 1

        return score / max(len(news), 1)
