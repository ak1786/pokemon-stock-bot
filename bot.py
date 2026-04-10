import discord
import requests
import time
import os
from discord.ext import tasks

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)

PRODUCTS = {
    "argos": [
        "https://www.argos.co.uk/product/7149627",
        "https://www.argos.co.uk/product/7745526",
        "https://www.argos.co.uk/product/8668475",
        "https://www.argos.co.uk/product/8568874",
        "https://www.argos.co.uk/product/3907980",
        "https://www.argos.co.uk/product/7807433",
        "https://www.argos.co.uk/product/2205542",
        "https://www.argos.co.uk/product/7794876",
        "https://www.argos.co.uk/product/7716933",
        "https://www.argos.co.uk/product/3345779",
        "https://www.argos.co.uk/product/8028204",
        "https://www.argos.co.uk/product/7898930",
        "https://www.argos.co.uk/product/7898923",
        "https://www.argos.co.uk/product/7710441"
    ],
    "smyths": [
        "https://www.smythstoys.com/uk/en-gb/product/249473",
        "https://www.smythstoys.com/uk/en-gb/product/255815",
        "https://www.smythstoys.com/uk/en-gb/product/256300",
        "https://www.smythstoys.com/uk/en-gb/product/256561",
        "https://www.smythstoys.com/uk/en-gb/product/257185",
        "https://www.smythstoys.com/uk/en-gb/product/257987",
        "https://www.smythstoys.com/uk/en-gb/product/258032",
        "https://www.smythstoys.com/uk/en-gb/product/258033",
        "https://www.smythstoys.com/uk/en-gb/product/258711",
        "https://www.smythstoys.com/uk/en-gb/product/259975",
        "https://www.smythstoys.com/uk/en-gb/product/259993",
        "https://www.smythstoys.com/uk/en-gb/product/260004",
        "https://www.smythstoys.com/uk/en-gb/product/260005",
        "https://www.smythstoys.com/uk/en-gb/product/260587",
        "https://www.smythstoys.com/uk/en-gb/product/260606",
        "https://www.smythstoys.com/uk/en-gb/product/260614",
        "https://www.smythstoys.com/uk/en-gb/product/260620"
    ]
}

last_status = {}

def check_stock(url):
    try:
        r = requests.get(url, timeout=10)
        html = r.text.lower()

        if "out of stock" in html or "unavailable" in html:
            return False
        return True
    except:
        return False

@tasks.loop(minutes=2)
async def monitor():
    for store, urls in PRODUCTS.items():
        channel = discord.utils.get(client.get_all_channels(), name=f"{store}-stock")

        for url in urls:
            in_stock = check_stock(url)

            if url in last_status:
                if last_status[url] == False and in_stock == True:
                    if channel:
                        await channel.send(f"🚨 **IN STOCK ALERT ({store.upper()})** 🚨\n{url}")

            last_status[url] = in_stock

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    monitor.start()

client.run(TOKEN)