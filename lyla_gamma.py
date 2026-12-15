"""One idempotent bilingual release card and four localized LYLA bulletins."""
import json
import os
import subprocess
import time
from lyla_iron6_release import (BOT, GUILD, EXPECTED_ZONES, RELEASES_CHANNEL, STATE,
                                 Discord, RequestError, ensure_post, request)

REPO = "GenryTheFox0/Project-Gamma"
TAG = "v0.2.0"
RELEASE = "https://github.com/" + REPO + "/releases/tag/" + TAG
SETUP = "Project-Gamma-Beta-2-Setup.exe"
INSTALL = "https://github.com/" + REPO + "/releases/download/" + TAG + "/" + SETUP
SPIDER = "https://github.com/GenryTheFox0/Project-2099"
COPY = {
    "ru": """💚 **На связи LYLA. Project GAMMA Beta 2 вышла!**

В 2008-м Халк крушил Нью-Йорк. Теперь можно менять и сам город. В Gamma World уже можно выбрать объект на карте и перенести его, а в Gamma Studio — собрать свою подборку модов. Для первого эксперимента в установщике есть скин Эггмана от DeathCold.

На выбор — 1440p при 30 кадрах/с или тестовый режим 60 кадров/с с восстановлением до 1080p. Исправили сетку на огне и дыме, добавили русский текст и настройки ПК прямо в меню игры. Редактура перевода продолжается.

Для игры нужна ваша копия Xbox 360 USA GameStop. Установите бету в новую папку. Если что-то пошло не так, напишите в канал ошибок, где это случилось, и укажите видеокарту и режим.

🕷️ **Project 2099 тоже на связи.** Готовим следующий релиз. Дату объявим отдельно.""",
    "en": """💚 **LYLA here. Project GAMMA Beta 2 is live!**

Back in 2008, Hulk got to smash New York. Now you can move pieces of the city yourself. Pick an object on the map in Gamma World, then manage your mods in Gamma Studio. Want a quick test? The installer includes an optional Eggman skin by DeathCold.

Choose 1440p at 30 FPS or try the experimental 60 FPS profile with reconstructed 1080p. We fixed the grid on fire and smoke and added in-game PC settings and a Russian translation that's still being edited.

Bring your USA GameStop Xbox 360 copy and install into a fresh folder. If you hit a bug, please tell us the mission, GPU and graphics profile in the bug channel.

🕷️ **Project 2099 is on the way too.** We're preparing the next release. We'll share the date separately.""",
    "es": """💚 **¡Aquí LYLA! Ya salió Project GAMMA Beta 2.**

En 2008 Hulk podía destrozar Nueva York. Ahora puedes mover objetos de la ciudad con el editor experimental Gamma World y organizar tus mods en Gamma Studio. El instalador incluye el aspecto opcional de Eggman creado por DeathCold.

Elige 1440p a 30 FPS o prueba el modo experimental de 60 FPS con reconstrucción a 1080p. Corregimos la cuadrícula del fuego y el humo, e incorporamos los ajustes de PC al menú del juego. La traducción al ruso sigue en revisión.

Necesitas tu copia de Xbox 360 de la edición USA GameStop. Instala la beta en una carpeta nueva. Si encuentras un error, indica la misión, la tarjeta gráfica y el perfil en el canal de errores.

🕷️ **También estamos preparando la próxima versión de Project 2099.** Anunciaremos la fecha por separado.""",
    "pt": """💚 **Aqui é a LYLA! Project GAMMA Beta 2 já está disponível.**

Em 2008, o Hulk podia destruir Nova York. Agora dá para mover objetos da cidade no editor experimental Gamma World e organizar os mods no Gamma Studio. O instalador inclui a skin opcional do Eggman criada por DeathCold.

Escolha 1440p a 30 FPS ou teste o modo experimental de 60 FPS com reconstrução para 1080p. Corrigimos a grade no fogo e na fumaça e colocamos as opções de PC no menu do jogo. A tradução para o russo ainda está em revisão.

Use sua cópia de Xbox 360 da edição USA GameStop e instale a beta em uma pasta nova. Ao relatar um erro, indique a missão, a placa de vídeo e o perfil no canal de bugs.

🕷️ **A próxima versão de Project 2099 também está em preparação.** Vamos anunciar a data separadamente.""",
}

def zone(lang):
    return COPY[lang] + "\n\n🥊 GAMMA — " + RELEASE + "\n🕷️ 2099 — <" + SPIDER + ">"

def card():
    return {"allowed_mentions":{"parse":[]}, "username":"LYLA 2099",
            "content":"💚 **Project GAMMA Beta 2**  ·  Windows x64  ·  GenryTheFox",
            "embeds":[{"title":"The Incredible Hulk (2008)  /  Beta 2", "url":RELEASE,
             "color":0xbafa38,
             "description":"**[Download setup / Скачать установщик](" + INSTALL + ")**\n"
              "1440p · 30 FPS / 1080p upscale · 60 FPS (experimental)\n"
              "Gamma Studio · Gamma World · Mod SDK · Eggman by DeathCold\n\n"
              "Requires your Xbox 360 USA GameStop copy. Install into a new folder.\n"
              "Нужна своя копия Xbox 360 USA GameStop. Выберите новую папку.\n\n"
              "🕷️ [Project 2099](" + SPIDER + ") — next release in progress. Следующий релиз готовится.",
             "footer":{"text":"LYLA 2099 • Project GAMMA " + TAG}}]}

def checkpoint(state):
    tmp=STATE.with_name("state.json.gamma.tmp")
    tmp.write_text(json.dumps(state,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    os.replace(tmp,STATE)
    for command in (["git","add","--","state.json"],
                    ["git","commit","--only","-m","feeds: record Gamma Beta 2 delivery","--","state.json"],
                    ["git","push","origin","HEAD:main"]):
        if subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE).returncode:
            raise RuntimeError("Checkpoint failed during "+command[1])

def published(token):
    for attempt in range(50):
        try:
            r=request("https://api.github.com/repos/"+REPO+"/releases/tags/"+TAG,"Gamma release",
                      headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json"})
        except RequestError as ex:
            if ex.status!=404:raise
            r={}
        if r.get("published_at") and not r.get("draft"):
            assets={a["name"]:a for a in r["assets"]}
            if (r.get("html_url")!=RELEASE or r.get("tag_name")!=TAG or
                assets.get(SETUP,{}).get("browser_download_url")!=INSTALL or
                not all(assets.get(name,{}).get("state")=="uploaded" and assets[name]["size"]>0
                        for name in (SETUP,"SHA256SUMS.txt")) or not str(r.get("id","")).isdigit()):
                raise RuntimeError("Unexpected release metadata")
            return str(r["id"])
        if not attempt:print("Waiting for the published Gamma release")
        time.sleep(8)
    raise RuntimeError("Gamma release not published")

def deliver(d,state,rid,persist):
    records=state.setdefault("lyla_gamma",{})
    seen=state.setdefault("releases",[])
    if rid not in records:
        if rid in map(str,seen):
            print("Already handled by scheduled feed. Check the announcements before retrying.")
            return
        records[rid]={"url":RELEASE,"tag":TAG,"messages":{}}
        seen.append(rid)
        persist(state)
    record=records[rid]
    if record.get("url")!=RELEASE:raise RuntimeError("Unexpected checkpoint")
    jobs=[("main",RELEASES_CHANNEL,"webhook",lambda:d.post_webhook(card()))]
    for lang,channel in EXPECTED_ZONES.items():
        jobs.append(("zone_"+lang,channel,"bot",lambda c=channel,l=lang:d.post_zone(c,zone(l))))
    for key,channel,kind,send in jobs:
        msg=ensure_post(state,persist,d,record,key,channel,kind,RELEASE,send)
        if key=="main" and d.types[channel]==5 and not record.get("crossposted"):
            prior=d.message(channel,msg)
            if not int(prior.get("flags",0))&1:d.crosspost(channel,msg)
            record["crossposted"]=True
            persist(state)
    if not record.get("complete"):
        record["complete"]=True
        persist(state)
    print("LYLA Gamma delivered",rid,len(record["messages"]))

if __name__=="__main__":
    if os.environ.get("GITHUB_REF")!="refs/heads/main":raise RuntimeError("Wrong branch")
    cfg=json.loads(STATE.with_name("server.json").read_text(encoding="utf8"))
    if (str(cfg["guild"])!=GUILD or str(cfg["bot_id"])!=BOT or
        {k:str(cfg["zones"][k]["news"]) for k in EXPECTED_ZONES}!=EXPECTED_ZONES or
        set(EXPECTED_ZONES)!=set(COPY) or max(len(zone(l)) for l in COPY)>1950):
        raise RuntimeError("Check published destinations or messages")
    discord=Discord(os.environ["DISCORD_BOT_TOKEN"],os.environ["WEBHOOK_RELEASES"])
    discord.preflight()
    rid=published(os.environ["GITHUB_TOKEN"])
    deliver(discord,json.loads(STATE.read_text(encoding="utf8")),rid,checkpoint)
