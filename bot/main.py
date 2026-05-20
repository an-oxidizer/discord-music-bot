import asyncio
import discord
from discord.ext import commands
from bot.Core.config import settings


class MusicBot(commands.Bot):
    
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(command_prefix="!", intents=intents)

    async def on_ready(self) -> None:
        print(f"Logged in as {self.user.name} (ID: {self.user.id})")
        print("Bot is ready to cut down some music!")
    

async def main() -> None:
    if not settings.is_valid:
        print("Error: DISCORD_TOKEN is not set in enviroment variable!")
        return
    
    bot = MusicBot()

    async with bot:
        await bot.start(settings.DISCORD_TOKEN)


if __name__ == "__main__":
    asyncio.run(main())