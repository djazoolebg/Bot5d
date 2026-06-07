import discord
from discord.ext import commands
from discord.ui import Button, View
import os

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot connecté : {bot.user}")

@bot.command()
async def raid(ctx):
    user = ctx.author
    try:
        embed = discord.Embed(
            title="⚙️ Configuration du Raid",
            description="Choisis une option ci‑dessous pour configurer ton raid.",
            color=discord.Color.orange()
        )
        embed.set_footer(text="RaidBot • Panel interactif")

        # Création des boutons
        btn_server = Button(label="🧩 ID du serveur", style=discord.ButtonStyle.primary)
        btn_amount = Button(label="📨 Nombre de messages", style=discord.ButtonStyle.primary)
        btn_message = Button(label="✏️ Message à spam", style=discord.ButtonStyle.primary)
        btn_channels = Button(label="📌 Choix des salons", style=discord.ButtonStyle.primary)

        async def server_callback(interaction):
            await interaction.response.send_message("🔗 Envoie l’ID du serveur :", ephemeral=True)

        async def amount_callback(interaction):
            await interaction.response.send_message("📨 Combien de messages veux‑tu envoyer ?", ephemeral=True)

        async def message_callback(interaction):
            await interaction.response.send_message("✏️ Quel message veux‑tu envoyer ?", ephemeral=True)

        async def channels_callback(interaction):
            await interaction.response.send_message("📌 Choisis : `1` un salon / `2` tous les salons", ephemeral=True)

        # Lier les callbacks
        btn_server.callback = server_callback
        btn_amount.callback = amount_callback
        btn_message.callback = message_callback
        btn_channels.callback = channels_callback

        view = View()
        view.add_item(btn_server)
        view.add_item(btn_amount)
        view.add_item(btn_message)
        view.add_item(btn_channels)

        await user.send(embed=embed, view=view)

    except:
        await ctx.send("❌ Je ne peux pas t’envoyer de DM.")

