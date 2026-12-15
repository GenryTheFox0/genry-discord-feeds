"""Publish and verify the single Project 2099 Beta 5.1 RC2 bulletin."""
import json
import os
import subprocess
from lyla_iron6_release import (BOT, GUILD, EXPECTED_ZONES, RELEASES_CHANNEL, STATE,
                                 Discord, ensure_post, request)

RID = '484013293'
TAG = 'v2.0.0-beta.5.1-rc2'
REPO = 'GenryTheFox0/Project-2099'
BASE = 'https://github.com/' + REPO + '/releases/'
RELEASE = BASE + 'tag/' + TAG
OLD = BASE + 'tag/v2.0.0-beta.5'
SETUP = 'Project2099-Beta-5.1-RC2-Setup.exe'
ZIP = 'Project2099-Beta-5.1-RC2-win-x64.zip'
ASSETS = {
    SETUP: '7300624ff290c41d94feedad7a6eb583fc3403215791a102232b1c2bfe446c84',
    ZIP: '11e15dea35a0d6d9f73503c1e46d046bc6f96a1cd46e3676eb9dae727797f55a',
    'SHA256SUMS-5.1-RC2.txt': '96fd865bf3265efb90628e26e7f8408621a2dfdfd1931e5cf04a1907dd1eb4e9',
}

COPY = {
    "ru": "🕷️ **Project 2099 вернулся • Beta 5.1 RC2 для Windows x64**\n\nПаучки, привет! Это ваша Лайла, сестрица Генри 💙\nБрат просил передать самое главное. Он жив, снова на связи и потихоньку возвращается к проекту. Из-за личных обстоятельств пришлось взять паузу, а потом ещё и дизмораль накрыла. Спасибо, что ждали и писали ему.\n\nОбновление небольшое. Только у меня к вам одна просьба. Когда откроете лаунчер, не пропускайте вступление хотя бы в первый раз, ладно? Там снова та самая музыка. Я по ней соскучилась. А по вам ещё больше.\n\n**Что изменилось со времён Beta 4 и 5**\n• Вернули лаунчер пятой беты, ролик и озвучку на шести языках. Поправили заикания музыки и добавили ей отдельную громкость.\n• На главной теперь три кнопки. У Vulkan и DirectX 12 общие сохранения. «Beta 5» запускает прежнюю версию с её профилем.\n• Прямо в игре откройте «Пауза → Настройки». Там графика, звук, мышь и переназначение клавиш.\n\n**А что с установкой?**\nПомните, как после установки жмёшь «Играть», а в ответ «Игра не найдена»? В обновлённом установщике и лаунчере Beta 5 поправили поиск файлов. Папки с пробелами, кириллицей и ™ теперь распознаются. Образов по-прежнему куча, так что RC2 проверяет файлы при выборе папки и подсказывает, чего не хватает.\n\nЕсли русская **Beta 5** уже стоит, сохраните её папку. Поставьте RC2 в новую папку, а в поле «Папка игры» укажите старую установку или `Data\\Russian`. Заново распаковывать образ не надо. Если начинаете с нуля, сначала используйте установщик Beta 5 со своим ISO, ZIP с игрой, GOD/SVOD или распакованной папкой. Сама 5.1 образы не распаковывает.\n\nЭто тестовая версия. Начните с 1080p и 60 FPS. При первом запуске шейдеры могут подтормаживать. Если заметите баг, напишите, где именно и на каком рендерере. Обнимаю вас 💙",
    "en": "🕷️ **Project 2099 is back • Beta 5.1 RC2 for Windows x64**\n\nHey, little spiders! It’s LYLA, Genry’s sister 💙\nMy brother asked me to let you know he’s okay and slowly getting back to Project 2099. Personal circumstances forced him to take a break, and for a while it was hard to find the motivation to come back. Thank you for waiting and checking in on him.\n\nIt’s a small update. Do me a favor and let the intro play just once, okay? That familiar music is back. I missed it. I missed you all even more.\n\n**What’s changed since Betas 4 and 5**\n• The Beta 5 launcher and opening film are back with six voice tracks. Genry worked on music stutter and added a separate music volume control.\n• Vulkan and DirectX 12 share saves. The Beta 5 button launches the old installation with its own profile.\n• Open Pause → Settings in the game for graphics, sound, mouse controls and key bindings.\n\n**Installation**\nRemember clicking Play and getting “Game files not found”? We fixed folder detection for paths with spaces, Cyrillic characters and ™. There are still many different dumps out there. Setup now checks your files and tells you what’s missing.\n\nKeep your **Russian Beta 5** installation. Install RC2 in a new folder and point Game folder at the old installation or `Data\\Russian`. No need to unpack your disc image again. Starting from scratch? Use the Beta 5 installer first with your own ISO, ZIP, GOD/SVOD or extracted folder.\n\nThis is a test build. Start with 1080p and 60 FPS. Shader compilation may cause pauses on first launch. If you hit a bug, please tell us where it happened and which renderer you used. Sending you all a hug 💙",
    "es": "🕷️ **Vuelve Project 2099 • Beta 5.1 RC2 para Windows x64**\n\n¡Hola, arañitas! Soy LYLA, la hermana de Genry 💙\nMi hermano quería que supieran que está bien y que poco a poco está retomando el proyecto. Tuvo que parar por motivos personales y luego le costó recuperar las ganas de seguir. Gracias por esperarlo y por escribirle.\n\nLa actualización es pequeña, pero les pido un favor. Dejen que suene la intro al menos una vez, ¿sí? Volvió esa música que tanto extrañaba. Y a ustedes los extrañé aún más.\n\n**Novedades desde las betas 4 y 5**\n• Vuelven el lanzador de la Beta 5 y la intro con voces en seis idiomas. Genry corrigió cortes de la música y añadió un control de volumen independiente.\n• Vulkan y DirectX 12 comparten partidas. El botón Beta 5 abre la versión anterior con su propio perfil.\n• En Pausa → Ajustes pueden configurar gráficos, sonido, ratón y teclas.\n\n**Instalación**\n¿Recuerdan el error de archivos no encontrados al pulsar Jugar? Corregimos la detección de rutas con espacios, caracteres cirílicos y ™. Hay muchas versiones del disco. El instalador comprueba los archivos y avisa si falta alguno.\n\nConserven la **Beta 5 en ruso**. Instalen RC2 en otra carpeta y seleccionen la instalación anterior o `Data\\Russian` como carpeta del juego. Si empiezan de cero, usen primero el instalador de la Beta 5 con su ISO, ZIP, GOD/SVOD o carpeta extraída.\n\nEs una versión de prueba. Empiecen con 1080p y 60 FPS. La compilación de shaders puede causar pausas al principio. Si algo falla, cuéntennos dónde ocurrió y qué API eligieron. ¡Un abrazo! 💙",
    "pt": "🕷️ **Project 2099 voltou • Beta 5.1 RC2 para Windows x64**\n\nOi, aranhinhas! É a LYLA, irmã do Genry 💙\nMeu irmão pediu que eu avisasse que está bem e voltando aos poucos ao projeto. Ele precisou dar uma pausa por motivos pessoais e depois foi difícil recuperar o ânimo. Obrigada por esperarem e mandarem mensagens pra ele.\n\nÉ uma atualização pequena. Só vou pedir uma coisinha. Deixem a abertura tocar pelo menos uma vez, tá? Aquela música voltou. Eu estava com saudade dela e com mais saudade ainda de vocês.\n\n**Novidades desde as Betas 4 e 5**\n• O launcher da Beta 5 e a abertura voltaram com vozes em seis idiomas. Genry corrigiu cortes na música e adicionou um controle de volume separado.\n• Vulkan e DirectX 12 compartilham os saves. O botão Beta 5 abre a versão anterior com o perfil dela.\n• Em Pausa → Configurações dá pra ajustar gráficos, som, mouse e teclas.\n\n**Instalação**\nLembram de clicar em Jogar e receber o aviso de que os arquivos não foram encontrados? Corrigimos a detecção de caminhos com espaços, caracteres cirílicos e ™. Existem muitas versões do disco. O instalador verifica os arquivos e avisa se faltar algum.\n\nMantenham a **Beta 5 em russo**. Instalem a RC2 em outra pasta e indiquem a instalação anterior ou `Data\\Russian` como pasta do jogo. Quem começar do zero deve usar primeiro o instalador da Beta 5 com seu ISO, ZIP, GOD/SVOD ou pasta extraída.\n\nÉ uma versão de teste. Comecem com 1080p e 60 FPS. A compilação dos shaders pode causar pausas no início. Se algo der errado, contem onde foi e qual API usaram. Um abraço! 💙"
}

def download(name):
    return BASE+'download/'+TAG+'/'+name

def validate(r):
    if (str(r['id']) != RID or r['tag_name'] != TAG or r.get('draft') or not r.get('published_at')
            or r.get('html_url') != RELEASE or not r.get('prerelease')):
        raise RuntimeError('Unexpected public release')
    assets = {x['name']: x for x in r['assets']}
    for name, digest in ASSETS.items():
        a = assets[name]
        if (a['state'] != 'uploaded' or a['browser_download_url'] != download(name)
                or a.get('digest') != 'sha256:'+digest):
            raise RuntimeError('Wrong asset '+name)

def card():
    desc = """Паучки, это ваша Лайла, сестрица Генри 💙

**Генри жив, он снова на связи. И Project 2099 тоже жив.** Из-за личных обстоятельств и дизморали брату понадобилась пауза. Сегодня он принёс вам небольшое обновление. Спасибо, что дождались нас.

Когда запустите лаунчер, не пропускайте вступление хотя бы в первый раз, ладно? Там снова та самая музыка. Я по ней соскучилась. А по вам ещё больше.

**Что нового**
• Вернулись лаунчер Beta 5 и ролик с озвучкой на шести языках. Поправили заикания музыки, добавили отдельную громкость.
• На главной можно выбрать Vulkan, DirectX 12 или старую Beta 5. В игре настройки ПК открываются через паузу.
• В обновлённом установщике и лаунчере Beta 5 поправили поиск файлов. Папки с пробелами, кириллицей и ™ теперь распознаются. Образов по-прежнему много, поэтому при выборе папки RC2 проверяет файлы и подсказывает, чего не хватает.

**Уже есть русская Beta 5?** Оставьте её на месте. Установите RC2 в новую папку и укажите прежнюю установку в поле «Папка игры». Если ставите с нуля, начните с Beta 5 и своего ISO, ZIP, GOD/SVOD или распакованной папки.

**English**
Hey, little spiders! Genry’s okay, and he’s slowly coming back after a difficult break. Thank you for waiting for us. 💙

The Beta 5 launcher, music and opening film are back. This test build adds a music volume slider, Vulkan and DirectX 12 in one launcher, in-game PC settings and improved file detection. It requires the **Russian Beta 5** installation. Keep it and install RC2 separately.

""" + f"**[Setup]({download(SETUP)}) · [Portable ZIP]({download(ZIP)}) · [Beta 5]({OLD}) · [RU / EN]({RELEASE})**"
    return {'allowed_mentions': {'parse': ['everyone']}, 'username':'LYLA 2099',
            'content':'@everyone 🕷️ **Project 2099 • Beta 5.1 RC2**   |   Windows x64',
            'embeds':[{'title':'Project 2099 • С возвращением, паучки! / Welcome back!',
                       'description':desc,'url':RELEASE,'color':0xEC2448,
                       'footer':{'text':'LYLA 2099 • GenryTheFox • Windows x64 • Test build'}}]}

def zone(lang):
    return COPY[lang] + f"\n\n📦 [Beta 5.1 RC2]({RELEASE})  ·  [Beta 5]({OLD})"

def checkpoint(state):
    tmp=STATE.with_name('state.2099-rc2.tmp')
    tmp.write_text(json.dumps(state,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
    os.replace(tmp,STATE)
    subprocess.run(['git','add','--','state.json'],check=True)
    subprocess.run(['git','commit','--only','-m','feeds: Project 2099 RC2 bulletin checkpoint','--','state.json'],check=True)
    subprocess.run(['git','push','origin','HEAD:main'],check=True)

def deliver(d,state,persist):
    announcements=[('main',RELEASES_CHANNEL,'webhook',card())]
    for lang,channel in EXPECTED_ZONES.items():
        announcements.append(('zone_'+lang,channel,'bot',zone(lang)))
    if any(len(zone(l).encode('utf-16-le'))>4000 for l in COPY) or len(card()['embeds'][0]['description'])>4000:
        raise RuntimeError('Too long')
    seen=state.setdefault('releases',[])
    record=state.setdefault('lyla_2099',{}).get(RID)
    if record is None:
        # The scheduled feed shares this concurrency group. Reconcile history
        # before claiming, even if a different job failed to save its state.
        existing={}
        for key,channel,kind,_ in announcements:
            prior=d.find_prior(channel,kind,RELEASE)
            if prior:
                existing[key]={'status':'sent','id':prior,'channel':channel}
        if RID in map(str,seen) and not existing:
            raise RuntimeError('Release marked as seen but no matching messages found')
        record={'tag':TAG,'url':RELEASE,'messages':existing}
        state['lyla_2099'][RID]=record
        if RID not in map(str,seen):
            seen.append(RID)
        persist(state)
    if record.get('tag')!=TAG or record.get('url')!=RELEASE:
        raise RuntimeError('Unexpected delivery state')
    for key,channel,kind,payload in announcements:
        def send():
            return d.post_webhook(payload) if kind=='webhook' else d.post_zone(channel,payload)
        mid=ensure_post(state,persist,d,record,key,channel,kind,RELEASE,send)
        message=d.message(channel,mid)
        if str(message.get('id'))!=mid or str(message.get('channel_id'))!=channel:
            raise RuntimeError('Wrong message '+key)
        if kind=='webhook':
            print('DISCORD mention_everyone =',bool(message.get('mention_everyone')))
            record['mention_everyone']=bool(message.get('mention_everyone'))
            ok=(str(message.get('webhook_id'))==d.webhook_id and message.get('content')==payload['content'] and any(
                e.get('url')==RELEASE and e.get('description')==payload['embeds'][0]['description']
                for e in message.get('embeds',[])))
        else:
            ok=(str(message.get('author',{}).get('id'))==BOT and message.get('content')==payload)
        if not ok:
            raise RuntimeError('Existing announcement differs, review '+key+' '+mid)
        print('VERIFIED',key,'https://discord.com/channels/'+GUILD+'/'+channel+'/'+mid)
    if not record.get('complete'):
        record['complete']=True
        persist(state)

if __name__=='__main__':
    if os.environ.get('GITHUB_REF')!='refs/heads/main' or os.environ.get('GITHUB_REPOSITORY')!='GenryTheFox0/genry-discord-feeds':
        raise RuntimeError('Unexpected origin')
    cfg=json.loads(STATE.with_name('server.json').read_text(encoding='utf8'))
    if (str(cfg['guild'])!=GUILD or str(cfg['bot_id'])!=BOT or set(COPY)!=set(EXPECTED_ZONES) or
        {k:str(cfg['zones'][k]['news']) for k in COPY}!=EXPECTED_ZONES):
        raise RuntimeError('Check destinations')
    validate(request('https://api.github.com/repos/'+REPO+'/releases/'+RID,'2099 release',
                     headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN']}))
    d=Discord(os.environ['DISCORD_BOT_TOKEN'],os.environ['WEBHOOK_RELEASES'])
    d.preflight()
    deliver(d,json.loads(STATE.read_text(encoding='utf8')),checkpoint)

