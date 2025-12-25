import httpx
import asyncio
from core.logger import logger

class FundingFilter:
    def __init__(self,symbols):
        self.symbols=symbols
        self.api_base="https://fapi.binance.com/fapi/v1"
        self.cache={s:None for s in symbols}

    async def check(self,symbol):
        url=f"{self.api_base}/openInterest"
        params={"symbol":symbol}
        try:
            async with httpx.AsyncClient(timeout=2.0) as client:
                r=await client.get(url,params=params)
                r.raise_for_status()
                oi=float(r.json().get("openInterest",0))
                self.cache[symbol]=oi
                if oi>1e9:
                    logger.info(f"Funding/OI фильтр: {symbol} блокирован, OI={oi}")
                    return False
                return True
        except Exception as e:
            logger.info(f"Funding/OI фильтр ошибка: {e}")
            return True
