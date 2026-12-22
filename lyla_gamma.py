"""One idempotent bilingual release card and four localized LYLA bulletins."""
import json
import os
import subprocess
import time
from lyla_iron6_release import (BOT, GUILD, EXPECTED_ZONES, RELEASES_CHANNEL, STATE,
                                 Discord, RequestError, ensure_post, request)

REPO = "GenryTheFox0/Project-Gamma"
TAG = "v0.3.3"
RELEASE = "https://github.com/" + REPO + "/releases/tag/" + TAG
SETUP = "Project-Gamma-Beta-3-Preview-Setup.exe"
INSTALL = "https://github.com/" + REPO + "/releases/download/" + TAG + "/" + SETUP
SPIDER = "https://github.com/GenryTheFox0/Project-2099"
COPY = {
    "ru": """💚 **На связи LYLA. Project GAMMA Beta 3 вышла!**

У игры теперь свой рантайм для Windows — никаких эмуляторных DLL, только твоя копия диска. Завод снова в порядке: сквозь отсветы огня видно бетон, а удары Халка снова оставляют зелёный след.

Управление — мышью и клавиатурой. Курсор прячется во время игры и возвращается в «Настройках ПК». Выбирай 720p, 1080p или 1440p с лимитом 30 или 60 кадров/с — по умолчанию 1080p до 60. Текст английский или русский, озвучка оригинальная. Gamma Studio, Gamma World, мод-SDK и скин Эггмана от DeathCold — опции в установщике.

**Перенос прогресса.** Установи Beta 3 в новую папку. Когда установщик скажет «Всё готово», нажми **«Перенести сохранение»** и выбери файл `HULK.SAV` из копии старой папки `Gamma/Saves`. Импорт работает только с пустым профилем.

Нужна своя копия игры для Xbox 360 USA GameStop: ISO, XISO, ZIP или папка. Это публичная бета — проверены вступление и бои на заводе, полное прохождение пока нет. О багах пишите в канал ошибок: задание, видеокарта и режим.

🕷️ **Project 2099.** Из-за лимита использования переносим обновление на следующую неделю. Для Android тоже готовим обновления.""",
    "en": """💚 **LYLA here. Project GAMMA Beta 3 is live!**

The game now runs on its own Windows runtime — no emulator DLLs, just your own disc copy. The factory is back in balance: you can see the concrete through the glow of the fire, and Hulk's punches leave a green trail again.

Play with mouse and keyboard. The cursor stays out of gameplay and comes back in PC Settings. Pick 720p, 1080p or 1440p with a 30 or 60 FPS cap — the default is 1080p at up to 60. English or Russian text with the original voices. Gamma Studio, Gamma World, the mod SDK and DeathCold's Eggman skin are installer options.

**Keep your progress.** Install Beta 3 into a new folder. When setup says **Ready to play**, choose **Import save** and pick `HULK.SAV` inside a backup of your old `Gamma/Saves` folder. Only an empty profile accepts an import.

You need your own Xbox 360 USA GameStop copy: ISO, XISO, ZIP or extracted folder. This is a public beta — the opening and factory combat are tested, a full playthrough is not. Bug reports: mission, GPU and settings in the bug channel.

🕷️ **Project 2099.** We hit a usage limit, so the update is moving to next week. Android updates are also on the way.""",
    "es": """💚 **¡Aquí LYLA! Ya salió Project GAMMA Beta 3.**

El juego ahora corre sobre su propio runtime para Windows, sin DLL de emulador: solo hace falta tu copia del disco. La fábrica volvió a su sitio: se ve el hormigón entre el resplandor del fuego y los golpes de Hulk dejan estela verde otra vez.

Juega con ratón y teclado. El cursor desaparece durante el juego y regresa en los ajustes de PC. Elige 720p, 1080p o 1440p con límite de 30 o 60 FPS; por defecto, 1080p hasta 60. Texto en inglés o ruso con las voces originales. Gamma Studio, Gamma World, el SDK de mods y el Eggman de DeathCold son opciones del instalador.

**Conserva tu progreso.** Instala la Beta 3 en una carpeta nueva. Cuando el instalador diga **Listo para jugar**, elige **Import save** y selecciona `HULK.SAV` dentro de una copia de tu vieja carpeta `Gamma/Saves`. La importación solo funciona con un perfil vacío.

Necesitas tu copia de Xbox 360 USA GameStop: ISO, XISO, ZIP o carpeta extraída. Es una beta pública: probamos el inicio y los combates en la fábrica; una partida completa, aún no. Si ves un error, indica la misión, la GPU y el perfil en el canal de bugs.

🕷️ **Project 2099.** Alcanzamos el límite de uso y la actualización pasa a la semana que viene. También estamos preparando actualizaciones para Android.""",
    "pt": """💚 **Aqui é a LYLA! Project GAMMA Beta 3 chegou.**

O jogo agora roda no próprio runtime para Windows, sem DLLs de emulador: basta a sua cópia do disco. A fábrica voltou ao equilíbrio: dá pra ver o concreto entre o brilho do fogo, e os socos do Hulk deixam rastro verde de novo.

Jogue com mouse e teclado. O cursor some durante o jogo e volta nas configurações do PC. Escolha 720p, 1080p ou 1440p com limite de 30 ou 60 FPS — o padrão é 1080p até 60. Texto em inglês ou russo com as vozes originais. Gamma Studio, Gamma World, o SDK de mods e a skin do Eggman do DeathCold são opções do instalador.

**Guarde seu progresso.** Instale a Beta 3 numa pasta nova. Quando o instalador disser **Pronto para jogar**, escolha **Import save** e selecione `HULK.SAV` dentro de uma cópia da sua pasta antiga `Gamma/Saves`. A importação só funciona com um perfil vazio.

Precisa da sua cópia de Xbox 360 USA GameStop: ISO, XISO, ZIP ou pasta extraída. É uma beta pública: testamos a abertura e os combates na fábrica; uma campanha completa, ainda não. Se achar um bug, indique a missão, a GPU e o perfil no canal de bugs.

🕷️ **Project 2099.** Atingimos o limite de uso e a atualização ficou para a próxima semana. Também estamos preparando atualizações para Android.""",
}

def zone(lang):
    return COPY[lang] + "\n\n🥊 GAMMA — " + RELEASE + "\n🕷️ 2099 — <" + SPIDER + ">"

def card():
    return {"allowed_mentions":{"parse":[]}, "username":"LYLA 2099",
            "content":"💚 **Project GAMMA Beta 3**  ·  Windows x64  ·  GenryTheFox",
            "embeds":[{"title":"The Incredible Hulk (2008)  /  Beta 3", "url":RELEASE,
             "color":0xbafa38,
             "description":"**[Download setup / Скачать установщик](" + INSTALL + ")**\n"
              "720p · 1080p · 1440p · 30 or 60 FPS cap · default 1080p up to 60\n"
              "Mouse + keyboard · English or Russian text · original voices · save import\n"
              "Gamma Studio · Gamma World · Mod SDK · Eggman by DeathCold (optional)\n\n"
              "Requires your Xbox 360 USA GameStop copy. Install into a new folder.\n"
              "Нужна своя копия Xbox 360 USA GameStop. Выберите новую папку.\n\n"
              "🕷️ [Project 2099](" + SPIDER + ") — update postponed to next week due to a usage limit. Из-за лимита переносим обновление на следующую неделю.\n"
              "🤖 Android updates are coming. Апдейты для Android — скоро.",
             "footer":{"text":"LYLA 2099 • Project GAMMA " + TAG}}]}

def checkpoint(state):
    tmp=STATE.with_name("state.json.gamma.tmp")
    tmp.write_text(json.dumps(state,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    os.replace(tmp,STATE)
    for command in (["git","add","--","state.json"],
                    ["git","commit","--only","-m","feeds: record Gamma Beta 3 delivery","--","state.json"],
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
