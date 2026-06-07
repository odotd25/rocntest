import discord
import os
from discord.ext import commands

TOKEN = os.environ["DISCORD_TOKEN"]

# 키워드 → 반응할 이모지
# 유니코드 이모지는 문자열, 커스텀 이모지는 ID(int)
REACTION_RULES = {
    "추": 1456579237145350209,  
    "밈하": "1219179645703032832",
}
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"로그인 완료: {bot.user}")


@bot.event
async def on_message(message):
    # 봇 메시지 무시
    if message.author.bot:
        return

    content = message.content.lower()

    for keyword, reaction in REACTION_RULES.items():
        if keyword.lower() in content:
            try:
                if isinstance(reaction, int):
                    emoji = bot.get_emoji(reaction)
                    if emoji:
                        await message.add_reaction(emoji)
                else:
                    await message.add_reaction(reaction)
            except discord.HTTPException:
                pass

    await bot.process_commands(message)

TARGET_CHANNEL_ID = 1361014984167002243
TARGET_CHANNEL_ID = 1360994587266650134

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.id != TARGET_CHANNEL_ID:
        return



bot.run(TOKEN)