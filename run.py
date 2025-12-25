from main import TradingBot
import asyncio

bot=TradingBot()
try:
    bot.start_bot()
except KeyboardInterrupt:
    print("Остановка бота...")
    if bot.loop:
        bot.loop.run_until_complete(bot.shutdown())
