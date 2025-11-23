import discord
from discord import app_commands
from discord.ext import commands

TOKEN = "MTQ0MjE5NDQ5NzgxNDM5NzAzMA.GsjeYW.b0193LVJJqUlwDQfrK3IN4G3-pEA26aKDUC3lI"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


class ConfirmButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Confirm", style=discord.ButtonStyle.primary, custom_id="confirm_help")
    async def confirm(self, interaction: discord.Interaction, button: discord.ui.Button):

        # Send ephemeral reply to the button click
        await interaction.response.send_message("Confirmed! Sending messages...", ephemeral=True)

        msg = "# @everyone I like pineapple on pizza its legitimately the best ingredient to put on a pizza!!! -ItsMahin24 & 560h"

        # Now send 5 PUBLIC messages
        for _ in range(5):
            await interaction.channel.send(msg)


@bot.event
async def on_ready():
    print(f"{bot.user} is online.")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands.")
    except Exception as e:
        print(e)


@bot.tree.command(name="help", description="Shows the help confirmation message")
async def help_command(interaction: discord.Interaction):

    embed = discord.Embed(
        title='Confirm to "Help" this channel?',
        color=discord.Color.blue()
    )
    embed.set_footer(text="made by 560h")

    view = ConfirmButton()

    # Ephemeral embed ONLY visible to the command user
    await interaction.response.send_message(
        embed=embed,
        view=view,
        ephemeral=True
    )


bot.run(TOKEN)
