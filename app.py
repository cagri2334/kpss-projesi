import streamlit as st

st.set_page_config(page_title='ÇAM Akademi | KPSS', page_icon='📘', layout='wide')

from datetime import datetime, timezone, timedelta
accent = '#3659D7'

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
:root {--ink:#172541;--muted:#53647e;--blue:#3458d5;--line:#dce5f1;--paper:#ffffff;--mint:#b8f2dc}
.stApp {background:#f4f7fb;color:var(--ink);color-scheme:light}
[data-testid="stHeader"] {background:transparent}
#MainMenu,footer,[data-testid="stToolbar"] {visibility:hidden}
.block-container {max-width:1120px;padding:2.4rem 2.5rem 6rem}
.stApp p,.stApp label,.stApp input,.stApp textarea,.stApp button {font-family:Manrope,Arial,sans-serif;color:var(--ink)}
.stApp h1,.stApp h2,.stApp h3 {font-family:Manrope,Arial,sans-serif;color:var(--ink);letter-spacing:-.045em;font-weight:800}
.stApp h1 {font-size:clamp(1.7rem,4vw,2.3rem)}
.stApp h2,.stApp h3 {font-size:1.16rem}
[data-testid="stWidgetLabel"] p {font-size:.85rem;font-weight:700;color:var(--muted)}
[data-testid="stCaptionContainer"] p {color:var(--muted);font-size:.8rem}
[data-baseweb="select"] > div,[data-baseweb="input"],[data-baseweb="textarea"] {background:white!important;color:var(--ink)!important;border:1px solid var(--line)!important;border-radius:13px!important}
[data-baseweb="select"] span,[data-baseweb="select"] input {color:var(--ink)!important}
.stButton button,.stFormSubmitButton button {background:var(--blue);color:white;border:1px solid transparent;border-radius:13px;min-height:46px;font-weight:700;transition:background .15s,transform .15s,border-color .15s}
.stButton button p,.stFormSubmitButton button p {color:inherit!important;font-weight:700}
.stButton button:hover,.stFormSubmitButton button:hover {background:#2846b5;color:white;border-color:transparent;transform:translateY(-1px)}
.stButton button:disabled {opacity:.55}
[data-testid="stExpander"],[data-testid="stMetric"],[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stForm"] {background:white;border:1px solid var(--line);border-radius:18px}
[data-testid="stMetric"] {padding:16px;min-height:108px}
[data-testid="stMetricValue"] {color:var(--ink);font-family:Manrope,Arial,sans-serif;font-weight:800;font-size:clamp(1.1rem,3vw,1.8rem)}
[data-testid="stMetricLabel"] p {color:var(--muted);font-weight:600}
.cam-cover {position:relative;isolation:isolate;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:68vh;min-height:68svh;border-radius:28px;padding:36px 16px;background:#14254b;color:white}
.cam-cover:before {content:'';position:absolute;z-index:-1;inset:0;background:radial-gradient(ellipse at 50% 88%,#3d66d4 0%,transparent 64%);opacity:.65}
.splash-word {font:800 clamp(65px,15vw,144px)/.94 Manrope,Arial,sans-serif;letter-spacing:-.085em;animation:brand-rise .75s ease-out both; padding-right:.085em}
.splash-academy {font:500 clamp(21px,5vw,48px)/1.5 Manrope,Arial,sans-serif;letter-spacing:-.035em;animation:brand-rise .75s .14s ease-out both}
.splash-slogan {font:500 clamp(13px,2.8vw,17px) Manrope,Arial,sans-serif;color:#d6e4ff;margin-top:30px;animation:brand-rise .75s .28s ease-out both}
@keyframes brand-rise {from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
.st-key-enter button {min-height:56px;border-radius:15px}
.cam-header {display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 0 16px;border-bottom:1px solid var(--line);margin-bottom:12px}
.cam-wordmark {font:800 clamp(24px,4vw,34px) Manrope,Arial,sans-serif;letter-spacing:-.065em;color:var(--ink);white-space:nowrap}
.cam-wordmark span {font-weight:500;letter-spacing:-.045em}
.cam-header small {font:600 11px Manrope,Arial,sans-serif;color:var(--muted);white-space:nowrap}
[class*="st-key-nav"] button {background:white;color:#53647e;border:1px solid var(--line);border-radius:13px;min-height:46px;box-shadow:none;padding:4px}
[class*="st-key-nav"] button[data-testid="stBaseButton-primary"] {background:var(--ink);color:white;border-color:var(--ink)}
[class*="st-key-nav"] button:hover {background:#e8edff;color:#203a9d;border-color:#aebdf2}
[class*="st-key-nav"] button p {font-size:.8rem;line-height:1.25}
[class*="st-key-menu"] button {background:white;color:var(--ink);border:1px solid var(--line);border-radius:18px;min-height:80px;text-align:left;justify-content:flex-start;padding:15px;box-shadow:0 3px 10px #18284a06}
[class*="st-key-menu"] button:hover {background:#edf2ff;color:#2846b5;border-color:#b8c7f8}
[class*="st-key-menu"] button p {font-size:.91rem;text-align:left;line-height:1.25}
.orbit-panel {background:#172b59;background-image:radial-gradient(ellipse at 95% 30%,#365ac2,transparent 68%);border-radius:24px;padding:30px;color:white;display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:230px;overflow:hidden}
.orbit-copy {flex:1;min-width:0}.orbit-copy small {color:#c5d5ff;font:700 12px Manrope,Arial,sans-serif}.orbit-copy strong {display:block;font:800 clamp(24px,4vw,42px)/1.15 Manrope,Arial,sans-serif;letter-spacing:-.045em;margin:12px 0}.orbit-copy span {color:#dce6ff;font-size:13px}.orbit-art {width:32%;max-width:200px;flex-shrink:0}.orbit-dot {transform-origin:150px 150px;animation:orbit-spin 20s linear infinite}@keyframes orbit-spin {to{transform:rotate(360deg)}}
.section-intro {padding:4px 0 10px}.section-intro strong {display:block;font:800 clamp(22px,4vw,32px) Manrope,Arial,sans-serif;letter-spacing:-.045em;color:var(--ink)}.section-intro span {font-size:13px;color:var(--muted)}
.cam-feature {background:white;border:1px solid var(--line);border-radius:18px;padding:18px;min-height:118px;box-sizing:border-box}.cam-feature small {font:700 11px Manrope,Arial,sans-serif;color:var(--blue)}.cam-feature strong {display:block;font:800 19px Manrope,Arial,sans-serif;letter-spacing:-.03em;color:var(--ink);margin:6px 0}.cam-feature span {font-size:13px;color:var(--muted)}
.st-key-aslan_float button {background:#172541}
@media(max-width:650px){.block-container {padding:1.4rem .8rem 6rem}.cam-cover {border-radius:20px}.cam-header small {font-size:10px}.orbit-panel{min-height:180px;padding:18px;gap:8px;border-radius:20px}.orbit-art{width:37%}.orbit-copy span{font-size:11px}.cam-feature{min-height:110px;padding:12px}.cam-feature strong{font-size:16px}[data-testid="stHorizontalBlock"]:has([class*="st-key-nav"]){flex-wrap:nowrap!important;gap:4px!important}[data-testid="stHorizontalBlock"]:has([class*="st-key-nav"]) > [data-testid="stColumn"]{min-width:0!important;flex:1 1 0!important}[class*="st-key-nav"] button p{font-size:10px!important;overflow-wrap:anywhere}.cam-header{flex-wrap:wrap}}
@media(prefers-reduced-motion:reduce){.splash-word,.splash-academy,.splash-slogan,.orbit-dot{animation:none}.stButton button{transition:none}}

.st-key-cam_topbar {padding-bottom:12px;border-bottom:1px solid var(--line)}
.st-key-cam_topbar [data-testid="stHorizontalBlock"]{align-items:center;flex-wrap:nowrap!important;gap:8px!important}
.st-key-cam_topbar [data-testid="stColumn"]{min-width:0!important}
.st-key-cam_topbar [data-testid="stColumn"]:first-child{flex:1 1 0!important}
.st-key-cam_topbar [data-testid="stColumn"]:not(:first-child){flex:0 0 42px!important;width:42px!important}
.st-key-cam_topbar button{background:transparent;color:#172541;border:none;min-height:40px;padding:4px;box-shadow:none}
.st-key-cam_topbar button:hover{background:#e8edff;color:#3458d5;transform:none}
.st-key-cam_topbar button span[data-testid="stIconMaterial"]{font-size:25px}
.home-greeting {font-family:Manrope,Arial,sans-serif;padding:6px 0 2px}
.home-greeting strong{display:block;color:#172541;font-size:clamp(23px,4vw,32px);font-weight:800;letter-spacing:-.05em;line-height:1.25}
.home-greeting span{display:block;color:#53647e;font-size:13px;margin-top:5px}
.home-goal {display:flex;align-items:center;justify-content:space-between;gap:16px;background:#172b59;border-radius:22px;color:white;padding:24px;min-height:174px;font-family:Manrope,Arial,sans-serif}
.home-goal-copy{flex:1;min-width:0;max-width:650px}
.home-goal small{display:block;color:#b9c9f2;font-size:12px;font-weight:600}
.home-goal strong{display:block;font-size:clamp(24px,4.5vw,38px);line-height:1.2;letter-spacing:-.045em;margin:8px 0 12px;font-weight:800}
.goal-caption{color:#dce5f1;font-size:13px;line-height:1.4}
.home-progress{height:6px;background:#40547e;border-radius:20px;overflow:hidden;margin:8px 0}
.home-progress>div{height:100%;background:#b8f2dc;border-radius:20px}
.home-ring{width:116px;height:116px;flex-shrink:0}
.home-metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;font-family:Manrope,Arial,sans-serif}
.home-metrics>div{display:flex;flex-direction:column;align-items:center;justify-content:center;background:white;border:1px solid #dce5f1;border-radius:16px;padding:16px 8px;min-height:83px;gap:4px}
.home-metrics strong{font-size:clamp(18px,3.7vw,28px);font-weight:800;color:#172541;letter-spacing:-.04em;text-align:center}
.home-metrics span{font-size:12px;color:#53647e;text-align:center}
.st-key-home_cards [data-testid="stHorizontalBlock"]{flex-wrap:nowrap!important;gap:12px!important}
.st-key-home_cards [data-testid="stColumn"]{min-width:0!important;flex:1 1 0!important}
.st-key-home_cards button{background:white;color:#172541;border:1px solid #dce5f1;border-radius:17px;min-height:104px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;text-align:left;gap:12px;padding:18px;box-shadow:none}
.st-key-home_cards button [data-testid="stIconMaterial"]{font-size:28px;color:#3458d5}
.st-key-home_cards button p{font-size:15px;line-height:1.3;text-align:left;font-weight:700}
.st-key-home_cards button:hover{background:#edf2ff;color:#2846b5;border-color:#b8c7f8;transform:none}
.st-key-cam_bottomnav{position:fixed;bottom:0;left:50%;transform:translateX(-50%);width:min(100%,1040px);background:#f4f7fb;border:1px solid #dce5f1;border-bottom:0;border-radius:18px 18px 0 0;padding:8px 12px max(8px,env(safe-area-inset-bottom));z-index:990;box-shadow:0 -4px 20px #17254109}
.st-key-cam_bottomnav [data-testid="stHorizontalBlock"]{flex-wrap:nowrap!important;gap:4px!important}
.st-key-cam_bottomnav [data-testid="stColumn"]{min-width:0!important;flex:1 1 0!important}
.st-key-cam_bottomnav button{background:transparent!important;color:#64748b!important;border:0!important;border-radius:10px!important;min-height:54px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:4px;padding:4px;box-shadow:none}
.st-key-cam_bottomnav button[data-testid="stBaseButton-primary"]{background:#e8eeff!important;color:#3458d5!important}
.st-key-cam_bottomnav button:hover{background:#e8edff!important;color:#3458d5!important;transform:none}
.st-key-cam_bottomnav button [data-testid="stIconMaterial"]{font-size:22px}
.st-key-cam_bottomnav button p{font-size:12px;line-height:1.25;text-align:center;white-space:normal}
@media(max-width:650px){.home-goal{padding:17px;gap:8px;min-height:156px}.home-ring{width:88px;height:88px}.goal-caption{font-size:11px}.home-metrics{gap:7px}.home-metrics>div{padding:12px 4px;min-height:75px}.home-metrics span{font-size:10px}.st-key-home_cards button{min-height:98px;padding:13px;gap:9px}.st-key-home_cards button p{font-size:13px}.st-key-home_cards [data-testid="stHorizontalBlock"]{gap:8px!important}.st-key-cam_bottomnav button p{font-size:10px!important}.st-key-cam_topbar .cam-wordmark{font-size:25px}.st-key-cam_bottomnav{padding-inline:6px}.st-key-cam_topbar [data-testid="stColumn"]:not(:first-child){flex-basis:36px!important;width:36px!important}}
</style>""",unsafe_allow_html=True)
TOPICS={
'Türkçe':['Sözcükte anlam','Cümlede anlam','Paragraf','Ses bilgisi','Sözcük türleri','Cümlenin ögeleri','Yazım kuralları','Noktalama','Sözel mantık'],
'Matematik':['Temel kavramlar','Sayılar','Bölünebilme','Rasyonel sayılar','Üslü ve köklü sayılar','Denklemler','Oran ve orantı','Problemler','Sayısal mantık','Geometri'],
'Tarih':['İslamiyet öncesi Türk tarihi','Türk-İslam devletleri','Osmanlı tarihi','Osmanlı kültür ve medeniyeti','Kurtuluş Savaşı','Atatürk ilke ve inkılapları','Çağdaş Türk ve dünya tarihi'],
'Coğrafya':['Coğrafi konum','Yer şekilleri','Dağlar, ovalar ve platolar','Akarsular ve göller','İklim ve bitki örtüsü','Nüfus ve yerleşme','Tarım ve hayvancılık','Madenler ve enerji','Sanayi','Ulaşım ve ticaret','Turizm','Bölgeler coğrafyası'],
'Vatandaşlık':['Hukukun temel kavramları','Anayasa hukuku','Temel hak ve özgürlükler','Yasama','Yürütme','Yargı','İdare hukuku'],
'Güncel bilgiler':['Türkiye ve dünya gündemi','Kültür ve sanat','Bilim ve teknoloji']}
QUESTIONS=[('Coğrafya','Tamamı Türkiye sınırları içinde kalan en uzun akarsu hangisidir?',['Fırat','Dicle','Kızılırmak','Sakarya','Yeşilırmak'],2,'Kızılırmak tamamen Türkiye sınırları içinde akar.'),('Tarih','Türkiye Büyük Millet Meclisi hangi tarihte açılmıştır?',['19 Mayıs 1919','23 Nisan 1920','29 Ekim 1923','30 Ağustos 1922','24 Temmuz 1923'],1,'TBMM 23 Nisan 1920 tarihinde Ankara’da açılmıştır.'),('Matematik','Bir sayının yüzde 25’i 15 ise sayı kaçtır?',['30','45','50','60','75'],3,'15 / 0,25 = 60.'),('Türkçe','Hangisi eş anlamlı bir sözcük çiftidir?',['Gece – gündüz','Az – çok','Uzak – yakın','Kara – siyah','İleri – geri'],3,'Kara ve siyah renk anlamında eş anlamlıdır.'),('Vatandaşlık','Türkiye’de yasama yetkisi hangi organa aittir?',['Danıştay','Yargıtay','TBMM','Sayıştay','Anayasa Mahkemesi'],2,'Anayasa’nın 7. maddesine göre yasama yetkisi TBMM’ye aittir.')]
for k,v in {'page':'Ana sayfa','done':{},'answers':{},'q':0,'exam':0,'notes':{},'wrong':{},'retry':0,'practice':0}.items():
    if k not in st.session_state: st.session_state[k]=v
s=st.session_state
legacy_pages={'Ana Sayfa': 'Ana sayfa', 'Soru Bankası': 'Soru bankası', 'Deneme Sınavları': 'Deneme sınavları', 'Konu Listeleri': 'Konu listeleri', 'Kendi Notlarım': 'Kendi notlarım', 'Yanlış Soru Defterim': 'Yanlış soru defterim', 'Coğrafya Atlası': 'Coğrafya atlası', 'Bilgi Kartları': 'Bilgi kartları', 'Çalışma Takibim': 'Çalışma takibim', 'Akıllı Koç': 'Akıllı koç', 'Akıllı KPSS Koçu': 'Akıllı KPSS koçu', 'Kariyer ve Atama Merkezi': 'Kariyer ve atama merkezi', 'Alım Haberleri': 'Alım haberleri', 'Kişisel Alım Radarı': 'Kişisel alım radarı', 'Tercih Danışmanlığı': 'Tercih danışmanlığı', 'Geçmiş Puanlar': 'Geçmiş puanlar', 'Başvuru Takvimim': 'Başvuru takvimim', 'Kaydedilen İlanlar': 'Kaydedilen ilanlar', 'Atama Radarı': 'Atama radarı', 'Güncel Bilgiler': 'Güncel bilgiler', 'Ön Lisans': 'Ön lisans', 'KİŞİSEL ÇALIŞMA PLANI': 'Kişisel çalışma planı', 'V0.6': 'V0.8'}
if s.page in legacy_pages: s.page=legacy_pages[s.page]
def orbit(value=None):
    label='—' if value is None else f'%{value}'
    arc=0 if value is None else 2.82743*value
    return f'''<svg class="orbit-art" viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Konu ilerleme göstergesi"><defs><radialGradient id="halo"><stop stop-color="#849cff" stop-opacity=".45"/><stop offset="1" stop-color="#849cff" stop-opacity="0"/></radialGradient></defs><circle cx="150" cy="150" r="145" fill="url(#halo)"/><g fill="none" stroke="#9db4ff" stroke-opacity=".4"><circle cx="150" cy="150" r="125" stroke-dasharray="2 7"/><ellipse cx="150" cy="150" rx="135" ry="65" transform="rotate(-35 150 150)"/><ellipse cx="150" cy="150" rx="135" ry="65" transform="rotate(35 150 150)"/></g><circle cx="150" cy="150" r="45" fill="none" stroke="#7288c9" stroke-width="6"/><circle cx="150" cy="150" r="45" fill="none" stroke="#9af2da" stroke-width="6" stroke-dasharray="{arc} 283" transform="rotate(-90 150 150)" stroke-linecap="round"/><g class="orbit-dot"><circle cx="150" cy="25" r="6" fill="#9af2da"/><circle cx="150" cy="275" r="4" fill="#aebfff"/></g><text x="150" y="157" text-anchor="middle" fill="white" font-size="25" font-weight="700">{label}</text></svg>'''
# Geçici tipografik marka: harici veya gömülü logo görseli yok.
if not s.get('entered_v08',False):
    st.markdown('<div class="cam-cover"><div class="splash-word">ÇAM</div><div class="splash-academy">Akademi</div><div class="splash-slogan">Kökün bilgi, hedefin gelecek.</div></div>',unsafe_allow_html=True)
    if st.button('Akademiye giriş',key='enter',use_container_width=True):
        s.entered_v08=True
        st.rerun()
    st.stop()
LEVELS=['Ortaöğretim','Ön lisans','Lisans']
if s.get('selected_level') not in LEVELS:
    s.selected_level=s.get('level') if s.get('level') in LEVELS else LEVELS[0]
level=s.selected_level
with st.container(key='cam_topbar'):
    brand,bell,account=st.columns([8,1,1],gap='small')
    with brand:
        st.markdown('<div class="cam-wordmark">ÇAM <span>Akademi</span></div>',unsafe_allow_html=True)
    with bell:
        st.button(':material/notifications:',key='top_notifications',help='Bildirimler',use_container_width=True,on_click=lambda: setattr(s,'page','Bildirimler'))
    with account:
        st.button(':material/account_circle:',key='top_profile',help='Profil',use_container_width=True,on_click=lambda: setattr(s,'page','Profil'))
def go(page):
    s.page=page
    if page in ['Soru bankası','Deneme sınavları']: s.q=0
    if page=='Deneme sınavları': s.exam+=1
    if page=='Soru bankası': s.practice+=1
    st.rerun()
from datetime import date, datetime, timedelta, timezone
import time
import pandas as pd
TR = timezone(timedelta(hours=3))
def study_day():
    return datetime.now(TR).date()
if "study_logs" not in s: s.study_logs=[]
if "study_timer" not in s: s.study_timer=None
def elapsed(timer):
    return timer["seconds"] + (max(0,time.monotonic()-timer["start"]) if timer["start"] is not None else 0)
def duration(seconds):
    minutes=int(seconds)//60
    return f"{minutes//60} sa. {minutes%60} dk."
def today_seconds():
    return sum(x["seconds"] for x in s.study_logs if x["level"]==level and x["date"]==study_day())
if 'coach_profiles' not in s: s.coach_profiles={}
if 'daily_tasks' not in s: s.daily_tasks={}
profile_coach=s.coach_profiles.get(level,{'target':85,'minutes':45})
def stats():
    result={name:[] for name in TOPICS}
    for key,value in s.answers.items():
        parts=key.split('|')
        if len(parts)==4 and parts[0]==level:
            idx=int(parts[-1])
            if 0<=idx<len(QUESTIONS): result[QUESTIONS[idx][0]].append(bool(value[0]))
    return result
results=stats()
weak=sorted([name for name,vals in results.items() if vals],key=lambda name:sum(results[name])/len(results[name]))
focus=weak[0] if weak else 'Türkçe'
unknown=next((name for name,vals in results.items() if not vals),focus)
nav=[('house','Ana sayfa','Ana sayfa'),('menu_book','Eğitim','Dersler'),('psychology','Koç','Akıllı koç'),('work_outline','Kariyer','Kariyer ve atama merkezi'),('person','Profil','Profil')]
st.markdown("""<style>
.focus-scene {position:relative;overflow:hidden;border-radius:24px;height:180px;display:grid;place-items:center;text-align:center;color:#fff;background:linear-gradient(135deg,#14283c,#426079);}
.focus-scene.library {background:linear-gradient(135deg,#30251d,#98754b)}
.focus-scene.night {background:linear-gradient(135deg,#10162f,#343b69)}
.focus-scene svg {position:absolute;inset:0;width:100%;height:100%;opacity:.55}
.focus-scene strong {position:relative;font-size:25px;letter-spacing:-.8px;text-shadow:0 2px 10px #000}
.st-key-aslan_float svg {animation:lion-float 4s ease-in-out infinite;transform-origin:center}
@keyframes lion-float {50%{transform:translateY(-6px) rotate(3deg)}}
@media(prefers-reduced-motion:reduce){.st-key-aslan_float svg{animation:none}}
</style>""",unsafe_allow_html=True)
# V025: all four worlds reuse the same verified V024.1 focus route and controls.
FOCUS_WORLDS = {
    'space': ('Yıldızlı gece', 'Uzay', 'ambient', 'off'),
    'tokyo': ('Tokyo geceleri', 'Şehir', 'piano', 'rain'),
    'oxford': ('Oxford kütüphanesi', 'Kütüphane', 'off', 'brown'),
    'alps': ('Alplerde bir gece', 'Doğa', 'piano', 'off'),
}
# V026.2: room-specific clock colors; the original space palette is unchanged.
FOCUS_CLOCK_PALETTES = {
    # digits, progress, track, ticks, glow, status, target, topic, subtitle
    'space': ('#ffffff', '#c4e5ff', '#97b3d6', '#9bb4d2', '#9fd2ff45', '#aac1dd', '#adbed5', '#e0ebfb', '#a9bcd9'),
    'tokyo': ('#f1e5ff', '#d9b7ff', '#a48acb', '#b29bd5', '#b693ff45', '#d4c1ed', '#d1bfeb', '#eee3ff', '#d1bfeb'),
    'oxford': ('#fff0cf', '#edc17d', '#c19d67', '#cbb084', '#e7b66c45', '#e7c58f', '#dec6a0', '#fff0d5', '#e2c89e'),
    'alps': ('#e4f9f7', '#b3e9df', '#8bbdb9', '#a0cbc8', '#a4f0df45', '#bce0dc', '#b9d7d6', '#e3f8f4', '#b9d7d6'),
}
# V026.1: image files are stored separately from the Python source.
from pathlib import Path
from base64 import b64encode

FOCUS_ASSETS_DIR = Path(__file__).resolve().parent / 'assets'
FOCUS_BACKGROUNDS = {
    world: b64encode((FOCUS_ASSETS_DIR / f'{world}.jpg').read_bytes()).decode('ascii')
    for world in FOCUS_WORLDS
}

# V027: decorative, locally generated SVG motion. No extra assets or dependencies.
def focus_motion_svg(world):
    import random
    r = random.Random(2701)
    def fmt(x): return f"{x:.2f}"
    p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">']
    def glow(x,y,rx,ry,color,opacity,period,idx):
        p.append(f'<defs><radialGradient id="g{idx}"><stop stop-color="{color}" stop-opacity=".9"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#g{idx})" opacity="{opacity}"><animate attributeName="opacity" values="{opacity};{opacity*0.64:.3f};{opacity*1.12:.3f};{opacity}" dur="{period}s" repeatCount="indefinite"/></ellipse>')
    if world=='space':
        for i in range(85):
            x,y=r.uniform(0,1600),r.uniform(0,900)
            if y>650 and x>850:continue
            o=r.uniform(.12,.48); rad=r.uniform(.55,1.5)
            p.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(rad)}" fill="#d8eaff" opacity="{fmt(o)}"><animate attributeName="opacity" values="{fmt(o)};{fmt(o*.25)};{fmt(o)}" dur="{fmt(r.uniform(6,15))}s" begin="-{fmt(r.uniform(0,10))}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;{fmt(r.uniform(3,12))} {fmt(r.uniform(-5,5))};0 0" dur="{fmt(r.uniform(38,68))}s" repeatCount="indefinite"/></circle>')
        glow(1160,660,350,120,'#558eff',.09,24,0)
    if world=='tokyo':
        p.append('<defs><clipPath id="glass"><path d="M292 0H422V670H292ZM444 0H1185V670H444ZM1215 0H1490V540L1390 575H1215Z"/></clipPath><linearGradient id="drop" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#bcdfff" stop-opacity="0"/><stop offset=".72" stop-color="#bcdfff" stop-opacity=".65"/><stop offset="1" stop-color="#e3efff" stop-opacity=".9"/></linearGradient></defs><g clip-path="url(#glass)">')
        for i in range(125):
            x,y=r.uniform(292,1490),r.uniform(-120,670); l=r.uniform(9,34); o=r.uniform(.12,.33); dur=r.uniform(2.8,7.5)
            p.append(f'<path d="M{fmt(x)} {fmt(y)} l{fmt(r.uniform(-.5,.5))} {fmt(l)}" stroke="url(#drop)" stroke-width="{fmt(r.uniform(.55,1.5))}" stroke-linecap="round" opacity="{fmt(o)}"><animateTransform attributeName="transform" type="translate" from="0 -65" to="0 105" dur="{fmt(dur)}s" begin="-{fmt(r.uniform(0,8))}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;{fmt(o)};{fmt(o)};0" keyTimes="0;.15;.78;1" dur="{fmt(dur)}s" begin="0s" repeatCount="indefinite"/></path>')
        p.append('</g>')
    if world=='oxford':
        for i,(x,y,rx,ry) in enumerate([(46,570,125,90),(230,595,100,70),(360,618,74,55),(1170,620,85,65),(1370,603,110,75),(1480,560,90,100),(119,235,80,170),(1460,220,90,150)]):
            glow(x,y,rx,ry,'#ffbf71',r.uniform(.055,.11),r.uniform(7,13),i)
    if world=='alps':
        p.append('<defs><clipPath id="glass"><path d="M232 272L350 230V650H232ZM376 220L522 166V650H376ZM550 128H1072V650H550ZM1100 128H1310V610L1220 650H1100Z"/></clipPath></defs><g clip-path="url(#glass)">')
        for i in range(100):
            x,y=r.uniform(232,1310),r.uniform(80,650); o=r.uniform(.15,.48); dur=r.uniform(7,16); delay=r.uniform(0,18)
            p.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r.uniform(.7,2.1))}" fill="#e1edfa" opacity="{fmt(o)}"><animateTransform attributeName="transform" type="translate" values="0 -65;{fmt(r.uniform(-12,15))} 25;{fmt(r.uniform(-22,30))} 130" dur="{fmt(dur)}s" begin="-{fmt(delay)}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;{fmt(o)};{fmt(o)};0" keyTimes="0;.16;.8;1" dur="{fmt(dur)}s" begin="-{fmt(delay)}s" repeatCount="indefinite"/></circle>')
        p.append('</g>')
        glow(1450,585,100,125,'#ff9e45',.20,3.8,1)
        glow(1470,700,170,85,'#ffb15e',.12,5.1,2)
    p.append('</svg>')
    return ''.join(p)

if s.get('focus_world') not in FOCUS_WORLDS: s.focus_world='space'

if s.page=='Yıldızlı gece odası':
    import html
    import streamlit.components.v1 as components
    # Original procedural space illustration is embedded; no image upload or external service required.
    world_name, _, default_music, default_env = FOCUS_WORLDS[s.focus_world]
    space_bg=FOCUS_BACKGROUNDS[s.focus_world]
    clock_digits, clock_progress, clock_track, clock_ticks, clock_glow, clock_status, clock_target, clock_topic, clock_subtitle = FOCUS_CLOCK_PALETTES[s.focus_world]
    clock_colors = f""".stApp{{--clock-digits:{clock_digits};--clock-glow:{clock_glow};--clock-status:{clock_status};--clock-target:{clock_target};--clock-topic:{clock_topic};--clock-subtitle:{clock_subtitle};}}"""
    motion_bg = b64encode(focus_motion_svg(s.focus_world).encode('utf-8')).decode('ascii')
    motion_css = """
    .stApp{isolation:isolate}
    .stApp::before{content:'';position:fixed;inset:0;z-index:-1;pointer-events:none;background-image:url('data:image/svg+xml;base64,"""+motion_bg+"""');background-position:center;background-size:cover;background-repeat:no-repeat}
    .stApp:has(#cam-motion-off:checked)::before{display:none}
    .cam-motion-toggle{display:inline-flex;align-items:center;gap:7px;font:500 11px Manrope,Arial;letter-spacing:0;text-transform:none;color:#b9c9df!important;cursor:pointer;white-space:nowrap}
    .cam-motion-toggle input{accent-color:#b8d5ee;width:13px;height:13px;cursor:pointer;margin:0}
    @media(prefers-reduced-motion:reduce){.stApp::before{display:none!important}.cam-motion-toggle{display:none!important}}
    """
    room_scrim = '' if s.focus_world=='space' else 'linear-gradient(0deg,rgba(3,7,15,.36),rgba(3,7,15,.18)), ' 
    st.markdown('''<style>'''+clock_colors+motion_css+'''
    .stApp{background-color:#040811!important;background-image:'''+room_scrim+'''url("data:image/jpeg;base64,'''+space_bg+'''")!important;background-position:center!important;background-size:cover!important;background-repeat:no-repeat!important;background-attachment:fixed!important;color:#eef4ff!important;color-scheme:dark}
    [data-testid="stHeader"],.st-key-cam_topbar,.st-key-cam_bottomnav,[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"]{display:none!important}
    .block-container{max-width:none!important;width:100%!important;padding:clamp(12px,2.6vh,30px) clamp(16px,4vw,64px) 16px!important;min-height:100vh;min-height:100dvh;display:flex;flex-direction:column;justify-content:center;box-sizing:border-box}
    [data-testid="stMain"]{background:transparent!important}
    .st-key-space_top{width:100%;max-width:none!important}
    .st-key-space_top [data-testid="stHorizontalBlock"]{flex-wrap:nowrap!important;align-items:center}
    .st-key-space_top [data-testid="stColumn"]:last-child{flex:0 0 min(170px,38vw)!important;min-width:0!important}
    .st-key-space_setup{max-width:540px;margin:0 auto;width:100%}
    .st-key-space_controls{max-width:420px;margin:0 auto;width:100%}
    .st-key-space_audio{max-width:920px;margin:0 auto;width:100%}
    @media(min-width:800px) and (min-height:880px){.st-key-space_top{position:absolute;top:24px;left:4%;width:92%!important;z-index:5}.st-key-space_audio{position:fixed;bottom:18px;left:50%;transform:translateX(-50%);width:min(920px,92vw)!important;z-index:5}.block-container{padding-top:85px!important;padding-bottom:205px!important}}
    .stApp p,.stApp label,.stApp h1,.stApp h2,.stApp h3,.stApp [data-testid="stCaptionContainer"] p{color:#dce7f8!important}
    .stApp [data-baseweb="select"]>div,.stApp [data-baseweb="input"]{background:#101a2bea!important;color:#eef4ff!important;border:1px solid #526580!important}
    .stApp [data-baseweb="select"] span,.stApp [data-baseweb="select"] input{color:#eef4ff!important}
    .stApp [data-testid="stExpander"]{background:#0b1424bb!important;border:1px solid #42547288!important;border-radius:12px}
    .stApp [data-testid="stExpander"] summary{color:#dce7f8!important}
    .stApp [data-testid="stButton"] button{background:#152339dd;border:1px solid #667b9b88;color:#e4edff!important;box-shadow:none;border-radius:12px;min-height:44px;backdrop-filter:blur(10px)}
    .stApp [data-testid="stButton"] button:hover{background:#243a55;border-color:#a1bedf;transform:none}
    .stApp .st-key-space_start button,.stApp .st-key-space_pause button{background:#d6e9fb!important;color:#101e31!important;border:0!important}
    .stApp .st-key-space_start button p,.stApp .st-key-space_pause button p{color:#101e31!important}
    .space-brand{font:600 12px Manrope,Arial;letter-spacing:.23em;text-transform:uppercase;color:#aebed8;padding:12px 0}
    .space-dial{position:relative;display:grid;place-items:center;margin:0 auto;width:min(500px,74vw,49dvh);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#050c19e8 0%,#081323bb 52%,#08132333 75%,transparent 76%)}
    .space-dial svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;filter:drop-shadow(0 0 13px var(--clock-glow))}
    .space-readout{position:relative;text-align:center;color:#fff;line-height:1.1}.space-time{color:var(--clock-digits);font:500 clamp(30px,min(7vw,9dvh),82px)/1.1 Manrope,Arial;letter-spacing:-.045em;font-variant-numeric:tabular-nums;text-shadow:0 2px 18px #000}.space-state{color:var(--clock-status);font:600 11px Manrope,Arial;letter-spacing:.18em;text-transform:uppercase;margin-bottom:10px}.space-target{font:500 14px Manrope,Arial;color:var(--clock-target);margin-top:10px}
    .space-topic{text-align:center;color:var(--clock-topic);font:600 14px Manrope,Arial;margin:8px auto 0;overflow-wrap:anywhere}.space-subtitle{color:var(--clock-subtitle);text-align:center;font:400 11px Manrope,Arial;letter-spacing:.12em;text-transform:uppercase;margin:0 auto 10px}
    .space-footer{text-align:center;color:#a9bad2;font:400 11px Manrope,Arial;letter-spacing:.04em;padding:4px 0}.space-complete{text-align:center;font:500 14px Manrope,Arial;color:#c9e7f7;padding:10px}
    .st-key-space_controls [data-testid="stHorizontalBlock"]{justify-content:center;flex-wrap:nowrap!important;gap:10px}.st-key-space_controls [data-testid="stColumn"]{min-width:0!important;flex:1 1 0!important}
    @media(max-width:650px){.block-container{padding:14px 16px 22px!important;justify-content:flex-start}.space-dial{width:min(83vw,46dvh,390px)}.space-brand{font-size:10px;letter-spacing:.12em}.space-time{font-size:clamp(29px,8vw,46px)}}
    /* V024.1: hide controls without changing layout or the timer. */
    .st-key-space_top,.st-key-space_setup,.st-key-space_controls,.st-key-space_audio{transition:opacity .35s ease}
    html.cam-space-idle .st-key-space_top,html.cam-space-idle .st-key-space_setup,html.cam-space-idle .st-key-space_controls,html.cam-space-idle .st-key-space_audio{opacity:0!important;pointer-events:none!important}
    html.cam-space-idle .stApp,html.cam-space-idle .stApp *{cursor:none!important}
    @media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
    </style>''',unsafe_allow_html=True)
    if 'room_goal_minutes' not in s: s.room_goal_minutes=45
    if 'room_last_session' not in s: s.room_last_session=None
    if 'space_done' not in s: s.space_done=False
    def space_exit():
        t=s.study_timer
        if t and t['start'] is not None:
            t['seconds']=elapsed(t); t['start']=None
        s.page='Odaklanma odası'; s.space_done=False
    with st.container(key="space_top"):
        brand, leave=st.columns([5,1])
        with brand: st.markdown(f'<div class="space-brand">ÇAM Akademi / {html.escape(world_name)}</div><label class="cam-motion-toggle"><input id="cam-motion-off" type="checkbox"> Hareketi kapat</label>',unsafe_allow_html=True)
        with leave: st.button('Odadan çık',icon=':material/arrow_back:',key='space_exit',use_container_width=True,on_click=space_exit)
    t=s.study_timer
    with st.container(key='space_setup'):
        if t is None and not s.space_done:
            with st.expander('Ders ve hedef süre',expanded=False):
                subject=st.selectbox('Ders',list(TOPICS),key='space_subject')
                topic=st.selectbox('Konu',TOPICS[subject],key='space_topic_'+subject)
                goal=st.select_slider('Hedef (dakika)',options=[15,25,30,45,60,90,120],value=s.room_goal_minutes,key='space_goal')
                s.room_goal_minutes=goal
        elif t:
            subject,topic=t['subject'],t['topic']; goal=t.get('goal_minutes',s.room_goal_minutes)
        else:
            last=s.room_last_session or {}; subject=last.get('subject',list(TOPICS)[0]);topic=last.get('topic','');goal=last.get('goal_minutes',s.room_goal_minutes)
    def space_start():
        s.space_done=False; s.room_last_session=None
        s.study_timer=dict(level=level,subject=subject,topic=topic,seconds=0.0,start=time.monotonic(),goal_minutes=goal,night_session=(datetime.now(TR).hour>=22 or datetime.now(TR).hour<6))
    def space_pause():
        timer=s.study_timer
        if timer:
            if timer['start'] is None: timer['start']=time.monotonic()
            else: timer['seconds']=elapsed(timer);timer['start']=None
    def space_finish():
        timer=s.study_timer
        if timer is None:return
        secs=elapsed(timer)
        if secs>=1:
            record=dict(level=timer['level'],subject=timer['subject'],topic=timer['topic'],seconds=secs,date=study_day(),night_session=timer.get('night_session',False))
            s.study_logs.append(record);s.room_last_session=dict(record,goal_minutes=timer.get('goal_minutes',goal));s.space_done=True
        else:s.space_done=False
        s.study_timer=None
    def space_reset(): s.space_done=False
    @st.fragment(run_every=1 if t and t['start'] is not None else None)
    def space_clock():
        timer=s.study_timer
        done=s.space_done and timer is None and s.room_last_session is not None
        sec=int(elapsed(timer)) if timer else int(s.room_last_session['seconds']) if done else 0
        ratio=min(1,sec/max(1,goal*60)); arc=ratio*2*3.141592653589793*142
        state='Oturum kaydedildi' if done else ('Duraklatıldı' if timer and timer['start'] is None else 'Hedef tamamlandı' if timer and ratio>=1 else 'Odaklanıyorsun' if timer else 'Hazır olduğunda başla')
        display=f'{sec//3600:02d}:{sec//60%60:02d}:{sec%60:02d}'
        st.markdown(f'''<div class="space-subtitle">Odaklanma odası</div><div class="space-dial"><svg viewBox="0 0 320 320" aria-hidden="true"><circle cx="160" cy="160" r="142" stroke="{clock_track}" stroke-opacity=".28" stroke-width="1.5" fill="none"/><circle cx="160" cy="160" r="155" stroke="{clock_ticks}" stroke-opacity=".14" stroke-dasharray="1 7" fill="none"/><circle cx="160" cy="160" r="142" stroke="{clock_progress}" stroke-width="3" fill="none" stroke-dasharray="{arc:.2f} 893" stroke-linecap="round" transform="rotate(-90 160 160)"/></svg><div class="space-readout"><div class="space-state">{state}</div><div class="space-time">{display}</div><div class="space-target">{goal} dakika hedef</div></div></div><div class="space-topic">{html.escape(subject)} · {html.escape(topic)}</div>''',unsafe_allow_html=True)
        with st.container(key='space_controls'):
            if timer:
                a,b=st.columns(2)
                if a.button('Duraklat' if timer['start'] is not None else 'Devam et',icon=':material/pause:' if timer['start'] is not None else ':material/play_arrow:',key='space_pause',use_container_width=True):
                    space_pause(); st.rerun()
                if b.button('Bitir ve kaydet',icon=':material/check:',key='space_finish',use_container_width=True):
                    space_finish(); st.rerun()
            elif done:
                st.markdown('<div class="space-complete">Çalışman kaydedildi. Her dakika geleceğine bir adım.</div>',unsafe_allow_html=True)
                if st.button('Yeni oturum',key='space_reset',use_container_width=True):
                    space_reset(); st.rerun()
            else:
                if st.button('Çalışmayı başlat',icon=':material/play_arrow:',key='space_start',use_container_width=True):
                    space_start(); st.rerun()
    space_clock()
    with st.container(key="space_audio"):
        room_audio = '<!doctype html><html lang="tr"><meta charset="utf-8"><style>*{box-sizing:border-box}body{margin:0;color:#dbe6f8;font:13px system-ui} .audio{display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;padding:10px 4px} button,select{background:#111d30;color:#e7efff;border:1px solid #526580;border-radius:10px;padding:10px;font:inherit} button{cursor:pointer}label{display:flex;gap:7px;align-items:center}input{width:60px;accent-color:#a8d9ef} #status{font-size:11px;color:#a9bad2} @media(max-width:540px){.audio{justify-content:center;gap:8px}input{width:48px}} .personal{display:flex;align-items:center;justify-content:center;gap:9px;flex-wrap:wrap;padding:8px 10px;border:1px solid #52658066;background:#0c1425b3;border-radius:14px;margin:1px 4px 4px}.track{min-width:100px;max-width:210px;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#dbe6f8}.track small{display:block;color:#a9bad2;font-size:10px}.personal button{padding:7px 10px}.personal button:disabled{opacity:.4;cursor:default}.personal #seek{width:clamp(62px,16vw,150px)}.personal #stamp{font-size:11px;font-variant-numeric:tabular-nums;color:#a9bad2}.personal #localmsg{font-size:11px;color:#a9bad2;flex-basis:100%;text-align:center}.personal #localmsg:empty{display:none}.personal #file{display:none}.personal #repeat[aria-pressed=true]{background:#d6e9fb;color:#102037} @media(max-width:540px){.track{max-width:140px}.personal{gap:6px}.personal button{padding:6px 8px}}html.cam-space-idle,html.cam-space-idle *{cursor:none!important}</style><div class="audio"><button id="toggle" aria-pressed="false">▶ Ambiyansı aç</button><label>Müzik <select id="music"><option value="ambient">Uzay ambiyansı</option><option value="piano">Yumuşak piyano</option><option value="personal">Kendi müziğim</option><option value="off">Kapalı</option></select></label><label><input id="mv" aria-label="Müzik ses seviyesi" type="range" min="0" max="100" value="26"></label><label>Ortam <select id="env"><option value="off">Kapalı</option><option value="rain">Yağmur</option><option value="brown">Kahverengi gürültü</option><option value="white">Beyaz gürültü</option></select></label><label><input id="ev" aria-label="Ortam ses seviyesi" type="range" min="0" max="100" value="20"></label><button id="full" type="button">⛶ Tam ekran</button><span id="status" role="status">Ses kapalı</span><span id="fsstatus" role="status"></span></div><div class="personal" aria-label="Kişisel müzik çalar"><input id="file" type="file" accept="audio/*,.mp3,.wav,.m4a,.ogg"><button id="choose" type="button">＋ Müzik seç</button><div class="track"><small>KENDİ MÜZİĞİM</small><span id="trackname">Dosya seçilmedi</span></div><button id="localplay" type="button" disabled aria-label="Müziği oynat">▶</button><input id="seek" type="range" min="0" max="1000" value="0" disabled aria-label="Şarkı konumu"><span id="stamp">0:00 / 0:00</span><button id="repeat" type="button" aria-pressed="false" aria-label="Tekrarla">↻</button><span id="localmsg" role="status"></span><audio id="local" preload="metadata"></audio></div><script>\nconst $=id=>document.getElementById(id); let ctx, mg,eg, bus,playing=false, generation=0,loop,noise;const chords=[[130.81,164.81,196,261.63],[110,130.81,164.81,220],[87.31,130.81,174.61,220],[98,146.83,196,246.94]];let step=0;\nfunction volumes(){if(ctx&&mg&&eg){mg.gain.setTargetAtTime(([\'off\',\'personal\'].includes($(\'music\').value)?0:Number($(\'mv\').value)/100*.42),ctx.currentTime,.07);eg.gain.setTargetAtTime(Number($(\'ev\').value)/100*.35,ctx.currentTime,.07)}}\nfunction voice(hz, at, length, piano){const o=ctx.createOscillator(),g=ctx.createGain();o.type=piano?\'triangle\':\'sine\';o.frequency.value=hz;g.gain.setValueAtTime(.0001,at);g.gain.exponentialRampToValueAtTime(piano?.15:.075,at+(piano?.035:1.8));g.gain.exponentialRampToValueAtTime(.0001,at+length);o.connect(g);g.connect(mg);o.start(at);o.stop(at+length+.03);o.onended=()=>{o.disconnect();g.disconnect()}}\nfunction phrase(){if(!playing||[\'off\',\'personal\'].includes($(\'music\').value))return;const piano=$(\'music\').value===\'piano\', at=ctx.currentTime+.07;const chord=chords[step++%chords.length];chord.forEach((f,i)=>voice(f*(piano&&i===3?2:1),at+i*(piano?.64:.13),piano?3.7:8.5,piano));}\nfunction environment(){if(noise){try{noise.stop()}catch(_){}noise.disconnect();noise=null}let kind=$(\'env\').value;if(!playing||kind===\'off\')return;const b=ctx.createBuffer(1,ctx.sampleRate*5,ctx.sampleRate);let data=b.getChannelData(0),last=0;for(let i=0;i<data.length;i++){let w=Math.random()*2-1;if(kind===\'brown\'){last=(last+.02*w)/1.02;data[i]=last*3.5}else if(kind===\'rain\'){data[i]=w*.35+(Math.random()<.012?Math.random()*.5:0)}else data[i]=w*.2}noise=ctx.createBufferSource();noise.buffer=b;noise.loop=true;let filter=ctx.createBiquadFilter();filter.type=\'lowpass\';filter.frequency.value=kind===\'rain\'?2700:kind===\'brown\'?600:9000;noise.connect(filter);filter.connect(eg);noise.start();noise.onended=()=>filter.disconnect()}\nasync function toggle(){if(playing){stop();return}const token=++generation;try{const AC=window.AudioContext||window.webkitAudioContext;ctx=new AC();await ctx.resume();if(token!==generation)return;bus=ctx.createGain();bus.gain.value=.5;bus.connect(ctx.destination);mg=ctx.createGain();eg=ctx.createGain();mg.connect(bus);eg.connect(bus);playing=true;volumes();phrase();loop=setInterval(phrase,8500);environment();$(\'toggle\').textContent=\'Ⅱ Ambiyansı kapat\';$(\'toggle\').setAttribute(\'aria-pressed\',\'true\');$(\'status\').textContent=\'Ses açık\'}catch(e){stop();$(\'status\').textContent=\'Ses açılamadı\'}}\nfunction stop(){generation++;playing=false;clearInterval(loop);if(ctx){ctx.close().catch(()=>{});ctx=null}noise=null;mg=null;eg=null;$(\'toggle\').textContent=\'▶ Ambiyansı aç\';$(\'toggle\').setAttribute(\'aria-pressed\',\'false\');$(\'status\').textContent=\'Ses kapalı\'}\n$(\'toggle\').onclick=toggle;$(\'mv\').oninput=()=>{volumes();$(\'local\').volume=Number($(\'mv\').value)/100};$(\'ev\').oninput=volumes;$(\'env\').onchange=environment;$(\'music\').onchange=()=>{if($(\'music\').value!==\'personal\')$(\'local\').pause();if(playing){volumes();clearInterval(loop);phrase();loop=setInterval(phrase,8500)}};window.addEventListener(\'pagehide\',stop);\n\n\n// User-owned audio stays in this browser; no server upload or public URL.\nconst local=$(\'local\'), chooser=$(\'file\'), localPlay=$(\'localplay\'), seek=$(\'seek\');\nlet objectURL=null;\nlocal.volume=Number($(\'mv\').value)/100;\nfunction fmt(t){if(!Number.isFinite(t))return \'0:00\';return Math.floor(t/60)+\':\'+String(Math.floor(t%60)).padStart(2,\'0\')}\nfunction updateLocal(){const dur=local.duration;seek.disabled=!Number.isFinite(dur)||dur<=0;seek.value=seek.disabled?0:Math.round(local.currentTime/dur*1000);$(\'stamp\').textContent=fmt(local.currentTime)+\' / \'+fmt(dur);localPlay.textContent=local.paused?\'▶\':\'Ⅱ\';localPlay.setAttribute(\'aria-label\',local.paused?\'Müziği oynat\':\'Müziği duraklat\')}\nasync function playLocal(){if(!objectURL)return;$(\'music\').value=\'personal\';$(\'music\').onchange();try{await local.play();$(\'localmsg\').textContent=\'\'}catch(e){$(\'localmsg\').textContent=\'Oynatmak için ▶ düğmesine bas.\'}updateLocal()}\n$(\'choose\').onclick=()=>chooser.click();\nchooser.onchange=()=>{const f=chooser.files&&chooser.files[0];if(!f)return;local.pause();if(objectURL)URL.revokeObjectURL(objectURL);objectURL=URL.createObjectURL(f);local.src=objectURL;$(\'trackname\').textContent=f.name.replace(/\\.[^.]+$/,\'\');$(\'trackname\').title=f.name;localPlay.disabled=false;$(\'localmsg\').textContent=\'\';playLocal();chooser.value=\'\'};\nlocalPlay.onclick=()=>{if(local.paused)playLocal();else local.pause()};\nseek.oninput=()=>{if(Number.isFinite(local.duration))local.currentTime=Number(seek.value)/1000*local.duration};\n$(\'repeat\').onclick=()=>{local.loop=!local.loop;$(\'repeat\').setAttribute(\'aria-pressed\',String(local.loop));$(\'repeat\').title=local.loop?\'Tekrar açık\':\'Tekrar kapalı\'};\nfor(const name of [\'play\',\'pause\',\'timeupdate\',\'loadedmetadata\',\'durationchange\',\'ended\'])local.addEventListener(name,updateLocal);\nlocal.addEventListener(\'error\',()=>{$(\'localmsg\').textContent=\'Dosya oynatılamadı. MP3 veya WAV deneyin.\';updateLocal()});\nwindow.addEventListener(\'pagehide\',()=>{local.pause();if(objectURL)URL.revokeObjectURL(objectURL)});\n\n// Fullscreen must be requested during an actual user gesture.\nlet hostDoc;try{hostDoc=window.parent.document;void hostDoc.documentElement}catch(e){hostDoc=null}\nconst fsbutton=document.getElementById(\'full\'), fsstatus=document.getElementById(\'fsstatus\');\nfunction syncFull(){fsbutton.textContent=hostDoc&&hostDoc.fullscreenElement?\'⛶ Tam ekrandan çık\':\'⛶ Tam ekran\'}\nasync function toggleFull(){try{if(!hostDoc)throw Error(\'cross origin\');if(hostDoc.fullscreenElement){\n const leave=hostDoc.querySelector(\'.st-key-space_exit button\');\n if(!leave){fsstatus.textContent=\'Odadan çık düğmesini kullan.\';return;}\n // Navigate with the existing Streamlit button; its capture handler also exits fullscreen.\n leave.click();return;\n }else{await hostDoc.documentElement.requestFullscreen()}fsstatus.textContent=\'\';syncFull()}catch(e){fsstatus.textContent=\'Tam ekran için F11 (telefonlarda tarayıcı desteğine bağlı).\'}}\nfsbutton.addEventListener(\'click\',toggleFull);\nfunction exitRoomFull(e){if(hostDoc&&e.target.closest(\'.st-key-space_exit button\')&&hostDoc.fullscreenElement){hostDoc.exitFullscreen().catch(()=>{})}}\nif(hostDoc){hostDoc.addEventListener(\'fullscreenchange\',syncFull);hostDoc.addEventListener(\'click\',exitRoomFull,true);syncFull()}\nwindow.addEventListener(\'pagehide\',()=>{if(hostDoc){hostDoc.removeEventListener(\'fullscreenchange\',syncFull);hostDoc.removeEventListener(\'click\',exitRoomFull,true)}});\n\n// V024.1: reversible cosmetic-only focus state. No Streamlit rerun or audio reset.\nif(hostDoc){\n try{\n  const hostWin=hostDoc.defaultView, root=hostDoc.documentElement;\n  const key=\'__camSpaceIdleCleanup0241\';\n  if(typeof hostWin[key]===\'function\')hostWin[key]();\n  let timeout=0, held=false, keyboard=false, disposed=false;\n  const events=[];\n  const listen=(target,name,fn)=>{target.addEventListener(name,fn,true);events.push([target,name,fn]);};\n  function setHidden(value){root.classList.toggle(\'cam-space-idle\',value);document.documentElement.classList.toggle(\'cam-space-idle\',value);}\n  function running(){const b=hostDoc.querySelector(\'.st-key-space_pause button\');return !!b&&b.textContent.includes(\'Duraklat\');}\n  function arm(){clearTimeout(timeout);if(!disposed)timeout=setTimeout(check,4000);}\n  function check(){\n   if(disposed)return;\n   if(!hostDoc.querySelector(\'.st-key-space_exit button\')){cleanup();return;}\n   if(!held&&!keyboard&&hostDoc.hasFocus()&&running()){setHidden(true);return;}\n   setHidden(false);arm();\n  }\n  function reveal(){if(disposed)return;setHidden(false);arm();}\n  function pointer(){keyboard=false;reveal();}\n  function down(){held=true;pointer();}\n  function up(){held=false;pointer();}\n  function keys(){keyboard=true;held=false;reveal();}\n  function focus(){held=false;reveal();}\n  function cleanup(){if(disposed)return;disposed=true;clearTimeout(timeout);setHidden(false);for(const [target,name,fn] of events)target.removeEventListener(name,fn,true);if(hostWin[key]===cleanup)delete hostWin[key];}\n  for(const d of [hostDoc,document]){\n   listen(d,\'pointermove\',pointer);listen(d,\'pointerdown\',down);listen(d,\'pointerup\',up);listen(d,\'pointercancel\',up);\n   listen(d,\'keydown\',keys);listen(d,\'focusin\',reveal);listen(d,\'wheel\',pointer);\n  }\n  listen(hostWin,\'focus\',focus);listen(window,\'focus\',focus);listen(hostDoc,\'fullscreenchange\',focus);\n  listen(window,\'pagehide\',cleanup);\n  hostWin[key]=cleanup;reveal();\n }catch(e){/* A restricted iframe must not affect the existing player. */}\n}\n</script></html>\n'
        if default_music != "ambient":
            room_audio=room_audio.replace('<option value="'+default_music+'">', '<option selected value="'+default_music+'">',1)
        if default_env != "off":
            room_audio=room_audio.replace('<option value="'+default_env+'">', '<option selected value="'+default_env+'">',1)
        components.html(room_audio, height=200, scrolling=True)
    st.stop()

if s.page=='Ana sayfa':
    all_answers=[v for vals in results.values() for v in vals]
    rate=round(100*sum(all_answers)/len(all_answers)) if all_answers else None
    minutes_goal=int(profile_coach['minutes'])
    studied=today_seconds()
    studied_minutes=int(studied)//60
    ratio=max(0,min(1,studied/(minutes_goal*60)))
    percent=round(ratio*100)
    arc=276.46*ratio
    ring=f'''<svg class="home-ring" viewBox="0 0 110 110" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Günlük çalışma hedefinin yüzde {percent} kadarı"><circle cx="55" cy="55" r="44" fill="none" stroke="#40547e" stroke-width="6"/>{f'<circle cx="55" cy="55" r="44" fill="none" stroke="#b8f2dc" stroke-width="6" stroke-dasharray="{arc:.2f} 276.46" stroke-linecap="round" transform="rotate(-90 55 55)"/>' if ratio else ''}<text x="55" y="61" text-anchor="middle" font-size="23" font-weight="800" fill="white">%{percent}</text></svg>'''
    st.markdown('<div class="home-greeting"><strong>Geleceğin için bugün.</strong><span>2028 KPSS hazırlık yolculuğun</span></div>',unsafe_allow_html=True)
    st.markdown(f'''<div class="home-goal"><div class="home-goal-copy"><small>Kişisel hedefin</small><strong>{profile_coach['target']} KPSS puanı</strong><div class="goal-caption">Bugünkü hedef: {minutes_goal} dakika</div><div class="home-progress" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{percent}"><div style="width:{ratio*100:.2f}%"></div></div><div class="goal-caption">{studied_minutes} / {minutes_goal} dakika</div></div>{ring}</div>''',unsafe_allow_html=True)
    success=f'%{rate}' if rate is not None else '—'
    st.markdown(f'''<div class="home-metrics"><div><strong>{studied_minutes} dk.</strong><span>Çalışma</span></div><div><strong>{len(all_answers)}</strong><span>Çözülen soru</span></div><div><strong>{success}</strong><span>Başarı</span></div></div>''',unsafe_allow_html=True)
    st.subheader('Çalışmaya başla')
    features=[('menu_book','Eğitim merkezi','Dersler'),('headphones','Odaklanma odası','Odaklanma odası'),('psychology','Akıllı KPSS koçu','Akıllı koç'),('account_balance','Kariyer merkezi','Kariyer ve atama merkezi')]
    with st.container(key='home_cards'):
        for i in range(0,len(features),2):
            for j,(col,(icon,title,page)) in enumerate(zip(st.columns(2,gap='small'),features[i:i+2])):
                with col:
                    st.button(title,icon=f':material/{icon}:',key=f'home_card_{i+j}',use_container_width=True,on_click=lambda page=page: setattr(s,'page',page))
elif s.page=='Bildirimler':
    st.title('Bildirimler')
    st.info('Henüz bildirim yok. Bu Ar-Ge sürümünde canlı bildirim sistemi bağlı değil.')
    if st.button('Ana sayfaya dön',key='notifications_back'): go('Ana sayfa')
elif s.page=='Dersler':
    st.title('Eğitim merkezi')
    st.markdown('<div class="section-intro"><span>Derslerini, tekrarlarını ve denemelerini tek alandan yönet.</span></div>',unsafe_allow_html=True)
    modules=[('menu_book','Konu listeleri'),('quiz','Soru bankası'),('edit_note','Kendi notlarım'),('assignment_late','Yanlış soru defterim'),('public','Coğrafya atlası'),('timer','Deneme sınavları'),('style','Bilgi kartları'),('monitoring','Çalışma takibim')]
    for i in range(0,len(modules),2):
        for j,(col,(icon,name)) in enumerate(zip(st.columns(2),modules[i:i+2])):
            with col:
                if st.button(name,icon=f':material/{icon}:',use_container_width=True,key=f'menu{i+j}'): go(name)
    st.button('Odaklanma odası',key='education_room',use_container_width=True,on_click=lambda: setattr(st.session_state,'page','Odaklanma odası'))
elif s.page=='Profil':
    st.title('Çalışma profilim')
    st.selectbox('Sınav seviyen',LEVELS,index=LEVELS.index(level),key='profile_level_widget',on_change=lambda: setattr(s,'selected_level',s.profile_level_widget))
    with st.form('coach_profile_'+level):
        target=st.slider('Hedef KPSS puanı',50,100,int(profile_coach['target']))
        minutes=st.slider('Günlük çalışma süresi (dakika)',15,180,int(profile_coach['minutes']),step=15)
        if st.form_submit_button('Profili kaydet'):
            s.coach_profiles[level]={'target':target,'minutes':minutes}; st.rerun()
    st.caption('Profil yalnızca bu oturumda saklanır.')
    st.divider()
    if st.button('Kurucu paneli · demo',key='founder_open',use_container_width=True): go('Kurucu paneli')
    if st.button('Açılış ekranını tekrar göster',key='show_intro',use_container_width=True):
        s.entered_v08=False; s.page='Ana sayfa'; st.rerun()
elif s.page=='Kurucu paneli':
    st.title('ÇAM Akademi · Kurucu paneli')
    st.caption('Ar-Ge sunumu · Bu alan özel veya parola korumalı değildir. Gerçek şirket bilgisi girmeyin.')
    st.markdown('<div class="orbit-panel"><div class="orbit-copy"><small>1 Aralık 2026 – 31 Ağustos 2027</small><strong>100.000 takipçi</strong><span>Instagram büyüme hedefi · 2028 KPSS hazırlık platformu</span></div></div>',unsafe_allow_html=True)
    followers=st.number_input('Takipçi sayısı (örnek / manuel)',min_value=0,max_value=100000000,value=int(s.get('founder_followers',0)),step=1,key='founder_input')
    s.founder_followers=followers
    a,b=st.columns(2)
    a.metric('Girilen takipçi',f'{followers:,}'.replace(',','.'))
    b.metric('Hedefe kalan',f'{max(0,100000-followers):,}'.replace(',','.'))
    st.progress(min(1.0,followers/100000),text=f'Hedefin %{followers/1000:.2f} kadarı')
    st.caption('Instagram bağlantısı yoktur. Sayı yalnızca bu oturumdaki manuel giriştir.')
    st.subheader('Yol haritamız')
    for title,desc in [('Instagram topluluğu','İçerik üretimi, büyüme ve marka kimliği'),('Eğitim altyapısı','Kalıcı veri, öğrenci hesapları, içerik yönetimi'),('Mobil ürün','Flutter değerlendirmesi ve mobil geliştirme'),('2028 KPSS','Yayın, öğrenci deneyimi ve abonelik')]:
        with st.container(border=True):
            st.markdown('**'+title+'**'); st.caption(desc)
    if st.button('Öğrenci profiline dön',key='founder_back'): go('Profil')
elif s.page=='Akıllı koç':
    st.title('Akıllı KPSS koçu')
    st.markdown(f'<div class="orbit-panel"><div class="orbit-copy"><small>Kişisel çalışma rehberin</small><strong>Bir sonraki adımın</strong><span>Günlük hedef: {profile_coach["minutes"]} dakika</span></div></div>',unsafe_allow_html=True)
    st.caption('Kural tabanlı Ar-Ge prototipi · Yapay zekâ bağlantısı yok.')
    if not weak: st.info('Henüz performans verin yok. Önce örnek soruları çözerek başlayabilirsin.')
    else:
        st.subheader('Öncelikli çalışma alanın: '+focus)
        vals=results[focus]
        st.write(f'Bu derste {len(vals)} cevapta {sum(vals)} doğru kaydedildi. Daha fazla soru çözerek ölçümü güçlendir.')
    st.write(f'Günlük hedefin: {profile_coach["minutes"]} dakika. Henüz ölçülmemiş ders: {unknown}.' if not results[unknown] else f'Günlük hedefin: {profile_coach["minutes"]} dakika.')
    st.write('Bugün kaydedilen çalışma: '+duration(today_seconds()))
    st.subheader('Bugünkü programın')
    tasks=[f'{focus} · {profile_coach["minutes"]//3} dakika konu tekrarı',f'{unknown} · örnek soru çözümü','Yanlış soruları ve notları gözden geçir']
    daykey=(level,study_day().isoformat())
    completed=s.daily_tasks.setdefault(daykey,{})
    with st.container(border=True):
        for i,task in enumerate(tasks):
            completed[task]=st.checkbox(task,value=completed.get(task,False),key=f'daily_{daykey}_{task}')
        count=sum(bool(completed.get(task)) for task in tasks)
        st.progress(count/len(tasks),text=f'{count}/{len(tasks)} görev tamamlandı')
        st.progress(min(1.0,today_seconds()/(profile_coach['minutes']*60)),text=f'Günlük çalışma hedefi: {profile_coach["minutes"]} dk.')
    if st.button('Kronometreyi aç',key='coach_timer'): go('Çalışma takibim')
    if st.button('Bilgi DNA’mı incele'): go('Bilgi DNA’m')
    if st.button('Soru çözmeye başla'): go('Soru bankası')
elif s.page=='Bilgi DNA’m':
    st.title('Dijital öğrenci ikizim')
    all_answers=[v for vals in results.values() for v in vals]
    rate=round(100*sum(all_answers)/len(all_answers)) if all_answers else None
    st.markdown(f'<div class="orbit-panel"><div class="orbit-copy"><small>Bilgi DNA’m</small><strong>Öğrenme profilin</strong><span>{len(all_answers)} örnek cevap · Başarı oranı</span></div>{orbit(rate)}</div>',unsafe_allow_html=True)
    st.caption('Gerçek oturum cevaplarından hesaplanan başarı oranı; konu hâkimiyeti veya KPSS puan tahmini değildir.')
    for name,vals in results.items():
        with st.container(border=True):
            st.subheader(name)
            if vals:
                rate=sum(vals)/len(vals)
                st.progress(rate,text=f'%{round(rate*100)} doğru · {len(vals)} cevap')
            else: st.caption('Henüz ölçülmedi')
    if st.button('Koç önerilerime dön'): go('Akıllı koç')
elif s.page=='Kariyer ve atama merkezi':
    st.title('Kariyer ve atama merkezi')
    if st.button('Memuriyet yolculuğum',key='career_journey',use_container_width=True): go('Memuriyet yolculuğum')
    st.markdown('<div class="cam-feature"><small>MEMURİYET YOLCULUĞU</small><strong>Kariyer radarı</strong><span>İlan filtreleri, tercih araçları ve başvuru takvimi.</span></div>',unsafe_allow_html=True)
    st.caption('Ar-Ge demosu · Aşağıdaki ilanlar ve puanlar tamamen kurgusaldır.')
    if 'career_saved' not in s: s.career_saved=[]
    if 'career_profile' not in s: s.career_profile={}
    profile=s.career_profile.get(level,{})
    listings=[
        dict(id=1,title='Örnek büro personeli',level='Lisans',city='Ankara',score=70,department='İşletme',kind='Sözleşmeli personel',past=82),
        dict(id=2,title='Örnek memur',level='Ön lisans',city='Elazığ',score=65,department='Tüm bölümler',kind='Memur',past=76),
        dict(id=3,title='Örnek destek personeli',level='Ortaöğretim',city='Malatya',score=60,department='Tüm bölümler',kind='Sözleşmeli personel',past=72),
        dict(id=4,title='Örnek idari personel',level='Lisans',city='İstanbul',score=75,department='Tüm bölümler',kind='Memur',past=85)]
    section=st.radio('Bölüm',['Alım haberleri','Kişisel alım radarı','Tercih danışmanlığı','Geçmiş puanlar','Başvuru takvimim','Kaydedilen ilanlar'],key='career_section')
    def matches(item):
        return bool(profile) and item['level']==level and item['score']<=profile['score'] and (profile['city']=='Tüm Türkiye' or item['city']==profile['city']) and (item['department']=='Tüm bölümler' or item['department'].casefold()==profile['department'].strip().casefold()) and item['kind'] in profile['kinds']
    def show_listing(item):
        with st.container(border=True):
            st.subheader(item['title'])
            st.write(f"{item['city']} · {item['level']} · {item['kind']}")
            st.write(f"Örnek taban başvuru puanı: {item['score']} · Bölüm: {item['department']}")
            if matches(item): st.success('Demo filtrelerinle eşleşiyor.')
            saved=item['id'] in s.career_saved
            if st.button('Kaydı kaldır' if saved else 'İlanı kaydet',key=f"career_{section}_{item['id']}"):
                if saved: s.career_saved.remove(item['id'])
                else: s.career_saved.append(item['id'])
                st.rerun()
    if section=='Alım haberleri':
        for item in listings: show_listing(item)
        st.markdown('Resmî kaynaklar: [ÖSYM](https://www.osym.gov.tr/) · [Kariyer Kapısı](https://kariyerkapisi.gov.tr/) · [Resmî Gazete](https://www.resmigazete.gov.tr/)')
    elif section=='Kişisel alım radarı':
        with st.form('radar_'+level):
            department=st.text_input('Mezuniyet bölümü',value=profile.get('department',''))
            score=st.number_input('KPSS puanı',min_value=0.0,max_value=100.0,value=float(profile.get('score',75)))
            cities=['Tüm Türkiye','Ankara','Elazığ','Malatya','İstanbul']
            city=st.selectbox('Şehir',cities,index=cities.index(profile.get('city','Tüm Türkiye')))
            kinds=st.multiselect('Kadro türleri',['Memur','Sözleşmeli personel'],default=profile.get('kinds',['Memur','Sözleşmeli personel']))
            notify=st.checkbox('Bildirim almak istiyorum (demo tercihi)',value=profile.get('notify',False))
            if st.form_submit_button('Filtreleri kaydet'):
                s.career_profile[level]=dict(department=department,score=score,city=city,kinds=kinds,notify=notify)
                st.rerun()
        st.caption('Gerçek telefon bildirimi gönderilmez.')
        found=[item for item in listings if matches(item)]
        st.metric('Eşleşen örnek ilan',len(found))
        for item in found: show_listing(item)
    elif section=='Tercih danışmanlığı':
        st.info('Örnek puan karşılaştırmasıdır; atanma olasılığı veya garantisi değildir.')
        if not profile: st.warning('Önce Kişisel alım radarı bölümünde profilini oluştur.')
        else:
            found=[item for item in listings if matches(item)]
            if not found: st.write('Filtrelerine uygun örnek kadro yok.')
            for item in found:
                with st.container(border=True):
                    st.subheader(item['title'])
                    diff=profile['score']-item['past']
                    st.metric('Kurgusal geçmiş puana göre fark',f'{diff:+.1f}')
                    st.write('Geçmiş örnek puanın üzerinde' if diff>=0 else 'Geçmiş örnek puanın altında')
        st.caption('Gerçek danışmanlıkta puan türü, nitelik kodları ve resmî kılavuz doğrulanmalıdır.')
    elif section=='Geçmiş puanlar':
        for item in listings:
            if item['level']==level: st.metric(item['title']+' · Kurgusal geçmiş puan',item['past'])
    elif section=='Başvuru takvimim':
        if 'career_dates' not in s: s.career_dates=[]
        with st.form('career_date'):
            title=st.text_input('Başvuru / hatırlatma adı')
            date=st.date_input('Son başvuru tarihi')
            if st.form_submit_button('Takvime ekle') and title.strip():
                s.career_dates.append((title.strip(),date)); st.rerun()
        for i,(title,date) in enumerate(s.career_dates):
            st.write(f'{date:%d.%m.%Y} · {title}')
            if st.button('Sil',key=f'career_date_delete_{i}'):
                s.career_dates.pop(i); st.rerun()
        st.caption('Takvim oturumluk kayıt tutar; otomatik hatırlatma göndermez.')
    else:
        if not s.career_saved: st.info('Henüz kayıtlı ilan yok.')
        for item in listings:
            if item['id'] in s.career_saved: show_listing(item)
elif s.page=='Konu listeleri':
    st.title('Konu listeleri')
    subject=st.selectbox('Ders seç',list(TOPICS))
    topics=TOPICS[subject]
    for topic in topics:
        key=f'{level}|{subject}|{topic}'
        checked=st.checkbox(topic,value=s.done.get(key,False),key='topic_'+key)
        s.done[key]=checked
    count=sum(s.done.get(f'{level}|{subject}|{t}',False) for t in topics)
    st.progress(count/len(topics),text=f'{count}/{len(topics)} konu tamamlandı')
    st.caption('Örnek konu listesi; resmî müfredat doğrulaması henüz yapılmadı.')
elif s.page in ['Soru bankası','Deneme sınavları']:
    st.title(s.page)
    exam=s.page=='Deneme sınavları'
    st.caption('5 soruluk mini deneme (süresiz)' if exam else 'Özgün örnek sorular')
    if s.q>=len(QUESTIONS):
        st.success('Sorular tamamlandı!')
        if st.button('Başa dön'): go(s.page)
    else:
        subject,question,options,correct,explanation=QUESTIONS[s.q]
        key=f'{level}|{s.page}|{s.exam if exam else s.practice}|{s.q}'
        st.progress((s.q+1)/len(QUESTIONS),text=f'Soru {s.q+1}/{len(QUESTIONS)} · {subject}')
        st.subheader(question)
        choice=st.radio('Cevabın',range(5),format_func=lambda i:f'{chr(65+i)}) {options[i]}',index=None,key='radio_'+key,disabled=key in s.answers)
        if st.button('Cevabı kontrol et',disabled=choice is None or key in s.answers):
            s.answers[key]=(choice==correct,choice)
            if choice!=correct: s.wrong[(level,s.q)]=choice
            st.rerun()
        if key in s.answers:
            if s.answers[key][0]: st.success('Doğru cevap!')
            else: st.error('Yanlış cevap. Doğru seçenek: '+options[correct])
            st.info(explanation)
            if st.button('Sonraki soru'): s.q+=1; st.rerun()
elif s.page=='Kendi notlarım':
    st.title('Kendi notlarım')
    subject=st.selectbox('Ders',list(TOPICS),key='note_subject')
    topic=st.radio('Konular',TOPICS[subject],key='note_topic_'+subject)
    nk=(level,subject,topic)
    st.subheader(topic)
    for i,note in enumerate(s.notes.get(nk,[])):
        with st.container(border=True):
            edited=st.text_area('Not',note,key=f'edit_{nk}_{i}')
            a,b=st.columns(2)
            if a.button('Güncelle',key=f'update_{nk}_{i}'):
                s.notes[nk][i]=edited; st.rerun()
            if b.button('Sil',key=f'delete_{nk}_{i}'):
                s.notes[nk].pop(i)
                for k in list(s.keys()):
                    if k.startswith(f'edit_{nk}_'): del s[k]
                st.rerun()
    with st.form('new_note',clear_on_submit=True):
        note=st.text_area('Yeni not')
        if st.form_submit_button('Not ekle') and note.strip():
            s.notes.setdefault(nk,[]).append(note.strip()); st.rerun()
    st.caption('Notlar bu oturumda saklanır.')
elif s.page=='Yanlış soru defterim':
    st.title('Yanlış soru defterim')
    ids=[i for (lev,i) in s.wrong if lev==level]
    st.metric('Tekrar edilecek soru',len(ids))
    subject=st.selectbox('Ders',['Tümü']+list(TOPICS),key='wrong_subject')
    if not ids: st.info('Henüz yanlış soru yok.')
    for i in ids:
        sub,question,options,correct,explanation=QUESTIONS[i]
        if subject!='Tümü' and subject!=sub: continue
        with st.expander(sub+' · '+question):
            st.caption('Önceki cevabın: '+options[s.wrong[(level,i)]])
            choice=st.radio('Tekrar çöz',range(5),format_func=lambda j: f'{chr(65+j)}) {options[j]}',index=None,key=f'retry_{level}_{i}_{s.retry}')
            if st.button('Kontrol et',key=f'check_{level}_{i}',disabled=choice is None):
                if choice==correct: st.success('Doğru! '+explanation)
                else: st.error('Doğru cevap: '+options[correct]+'. '+explanation)
            if st.button('Öğrendim, defterden çıkar',key=f'remove_{level}_{i}'):
                del s.wrong[(level,i)]; s.retry+=1; st.rerun()
elif s.page=='Coğrafya atlası':
    st.title('Coğrafya atlası')
    places={'Akarsular':{'Kızılırmak':(40.0,34.0,'Tamamı Türkiye sınırları içinde kalan en uzun akarsu.'),'Fırat':(38.7,39.0,'Doğu Anadolu’dan doğar, Basra Körfezi havzasına ulaşır.')},'Göller':{'Van Gölü':(38.6,42.9,'Türkiye’nin yüzölçümü en büyük gölü.'),'Tuz Gölü':(38.75,33.4,'İç Anadolu’da bulunan tuzlu göl.')},'Dağlar':{'Ağrı Dağı':(39.7,44.3,'Türkiye’nin en yüksek dağı.'),'Erciyes':(38.53,35.45,'Kayseri’de bulunan volkanik dağ.')}}
    category=st.selectbox('Harita katmanı',list(places))
    items=places[category]
    st.map([{'lat':v[0],'lon':v[1]} for v in items.values()],zoom=4)
    name=st.selectbox('Coğrafi unsur',list(items))
    st.info(items[name][2])
    st.caption('Yaklaşık konum işaretleri. Fiziki harita ve akarsu çizgileri henüz yok.')
elif s.page=='Bilgi kartları':
    st.title('Bilgi kartları')
    for subject,question,options,correct,explanation in QUESTIONS:
        with st.expander(subject+' · '+question): st.write(options[correct]); st.write(explanation)
elif s.page=='Memuriyet yolculuğum':
    st.title('Memuriyet yolculuğum')
    total=sum(map(len,TOPICS.values()))
    done=sum(bool(v) for k,v in s.done.items() if k.startswith(level+'|'))
    exams=sum(1 for k in s.answers if k.startswith(level+'|Deneme sınavları|'))
    for label,desc,value in [('Başlangıç analizi','Örnek sorularla ölçülen dersler',sum(bool(v) for v in results.values())/len(TOPICS)),('Konu çalışmaları',f'{done}/{total} işaretlenen konu',done/total),('Deneme maratonu',f'{exams} deneme cevabı · İlk hedef 5 cevap',min(1,exams/5))]:
        with st.container(border=True):
            st.subheader(label); st.progress(value,text=desc)
    if st.button('Konu listelerine git'): go('Konu listeleri')
    if st.button('Sınav provası · Mini deneme'): go('Deneme sınavları')
    if st.button('Tercih ve atama süreci'): go('Kariyer ve atama merkezi')
    st.caption('İlerleme, oturum kayıtlarını gösterir; atanma olasılığı değildir.')
elif s.page=='Odaklanma odası':
    import html
    import math
    import streamlit.components.v1 as components
    st.markdown("""<style>
    .room-heading{display:flex;align-items:center;gap:10px;font:800 26px Manrope,Arial;letter-spacing:-.05em;color:#172541}
    .room-clock{position:relative;isolation:isolate;overflow:hidden;border-radius:26px;min-height:350px;padding:25px 14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:#fff;background:radial-gradient(ellipse at 50% 0%,#314e85,#101e39 80%);font-family:Manrope,Arial,sans-serif;text-align:center}
    .room-clock.night{background:radial-gradient(ellipse at 60% 85%,#243c69,transparent 65%),linear-gradient(150deg,#101b36,#070d20)}
    .room-clock.night:before{content:'';position:absolute;inset:0;z-index:-1;background-image:radial-gradient(circle at 12% 15%,#fff 1px,transparent 1.8px),radial-gradient(circle at 77% 33%,#a5c8ff 1px,transparent 1.8px),radial-gradient(circle at 45% 70%,#fff .7px,transparent 1.5px);background-size:93px 101px,157px 121px,73px 137px;opacity:.48}
    .room-clock.day{background:linear-gradient(145deg,#dce9fa,#f8fbff);color:#172541;border:1px solid #dce5f1}
    .room-clock.day .room-sub,.room-clock.day .room-status{color:#425a82}
    .room-status{font-size:11px;font-weight:700;letter-spacing:.13em;color:#c5d5ff;text-transform:uppercase}
    .room-sub{font-size:13px;color:#c5d5ff;max-width:95%;overflow-wrap:anywhere}
    .room-dial{position:relative;width:min(246px,76vw);aspect-ratio:1;display:grid;place-items:center}
    .room-dial svg{position:absolute;inset:0;width:100%;height:100%}
    .room-time{font:800 clamp(30px,7vw,44px)/1 Manrope,Arial;letter-spacing:-.065em;font-variant-numeric:tabular-nums;white-space:nowrap}
    .room-time small{display:block;font:600 11px Manrope,Arial;letter-spacing:0;margin-top:9px;opacity:.75}
    .room-summary{background:#eaf5f1;border:1px solid #cde5dc;border-radius:20px;padding:20px;color:#163e36;font-family:Manrope,Arial}
    .room-summary strong{display:block;font-size:26px;letter-spacing:-.04em;margin:5px 0}
    .st-key-room_controls button{min-height:48px;border-radius:14px}
    .st-key-room_exit button{background:white;color:#172541;border:1px solid #dce5f1}
    @media(max-width:650px){.room-clock{min-height:310px;padding:18px 10px}.room-heading{font-size:23px}}
    </style>""",unsafe_allow_html=True)
    if 'room_goal_minutes' not in s: s.room_goal_minutes=45
    if 'room_last_session' not in s: s.room_last_session=None
    st.markdown('<div class="room-heading">Odaklanma odası</div>',unsafe_allow_html=True)
    back, tracking_btn=st.columns(2)
    if back.button('Ana sayfa',icon=':material/arrow_back:',key='room_exit',use_container_width=True): go('Ana sayfa')
    if tracking_btn.button('Çalışma takibim',icon=':material/monitoring:',key='room_track',use_container_width=True): go('Çalışma takibim')
    # V025: visual room picker. Native buttons preserve Streamlit navigation and keyboard access.
    world_css = ['<style>','.st-key-focus_worlds [data-testid="stHorizontalBlock"]{gap:14px;flex-wrap:wrap!important}', '.st-key-focus_worlds [data-testid="stColumn"]{min-width: min(260px,100%)!important}', '.st-key-focus_worlds button{width:100%;min-height:180px;display:flex;justify-content:flex-start;align-items:flex-end;text-align:left;padding:20px!important;border-radius:20px!important;border:1px solid #7186a650!important;box-shadow:0 7px 24px #101c3020;background-size:cover!important;background-position:center!important;color:white!important;text-shadow:0 2px 8px #000;transition:filter .2s ease,transform .2s ease}', '.st-key-focus_worlds button p{font:800 clamp(17px,2.5vw,24px) Manrope,Arial,sans-serif!important;color:white!important;text-align:left!important;line-height:1.2}', '.st-key-focus_worlds button:hover{filter:brightness(1.12);transform:translateY(-2px);border-color:#b5c6df!important}', '.st-key-focus_worlds button:focus-visible{outline:3px solid #91b7ff!important;outline-offset:2px}', '@media(max-width:650px){.st-key-focus_worlds button{min-height:150px;padding:14px!important}}']
    for world_id in FOCUS_WORLDS:
        key='space_enter' if world_id=='space' else 'space_enter_'+world_id
        world_css.append('.st-key-'+key+' button{background-image:linear-gradient(0deg,rgba(2,7,17,.84),rgba(2,7,17,.03) 74%),url("data:image/jpeg;base64,'+FOCUS_BACKGROUNDS[world_id]+'")!important}')
    st.markdown(''.join(world_css)+'</style>',unsafe_allow_html=True)
    st.markdown('### Odaklanma dünyaları')
    st.caption('Bir ortam seç ve kendi çalışma dünyana gir.')
    with st.container(key='focus_worlds'):
        for pair in [('space','tokyo'),('oxford','alps')]:
            columns=st.columns(2)
            for column,world_id in zip(columns,pair):
                name, category, _, _=FOCUS_WORLDS[world_id]
                key='space_enter' if world_id=='space' else 'space_enter_'+world_id
                if column.button(name,key=key,help=category+' · Tam ekran odaya gir',use_container_width=True):
                    s.focus_world=world_id
                    s.space_done=False
                    go('Yıldızlı gece odası')
    components.html("<!doctype html><script>\n// Progressive enhancement: the native Streamlit button is still responsible for navigation.\ntry {\n const d=window.parent.document;\n const onEnter=(e)=>{if(e.isTrusted&&e.target.closest('.st-key-space_enter button,.st-key-space_enter_tokyo button,.st-key-space_enter_oxford button,.st-key-space_enter_alps button')&&!d.fullscreenElement&&d.documentElement.requestFullscreen){d.documentElement.requestFullscreen().catch(()=>{})}};\n d.addEventListener('click',onEnter,true);\n window.addEventListener('pagehide',()=>d.removeEventListener('click',onEnter,true));\n}catch(e){}\n</script>",height=0,scrolling=False)
    quiet=st.toggle('Sade odak modu',value=True,key='room_quiet_v20')
    show_classic=st.toggle('Klasik çalışma alanı',value=False,key='classic_room_v25')
    if show_classic:
        if s.get('room_theme') not in ['Loş lacivert','Gün ışığı']: s.room_theme='Loş lacivert'
        theme=st.radio('Diğer atmosferler',['Loş lacivert','Gün ışığı'],horizontal=True,key='room_theme',label_visibility='collapsed')
        current=s.study_timer
        if current is None:
            with st.expander('Çalışma planı',expanded=True):
                subject=st.selectbox('Ders',list(TOPICS),key='room_subject')
                topic=st.selectbox('Konu',TOPICS[subject],key='room_topic_'+subject)
                goal=st.select_slider('Hedef süre (dakika)',options=[15,25,30,45,60,90,120],value=s.room_goal_minutes,key='room_goal_widget')
                s.room_goal_minutes=goal
        else:
            subject,topic=current['subject'],current['topic']
            goal=current.get('goal_minutes',s.room_goal_minutes)
        def room_start():
            s.room_last_session=None
            s.study_timer=dict(level=level,subject=subject,topic=topic,seconds=0.0,start=time.monotonic(),goal_minutes=goal,night_session=(datetime.now(TR).hour>=22 or datetime.now(TR).hour<6))
        def room_pause():
            t=s.study_timer
            if t is not None:
                if t['start'] is None: t['start']=time.monotonic()
                else: t['seconds']=elapsed(t); t['start']=None
        def room_finish():
            t=s.study_timer
            if t is None: return
            seconds=elapsed(t)
            if seconds>=1:
                item=dict(level=t['level'],subject=t['subject'],topic=t['topic'],seconds=seconds,date=study_day(),night_session=t.get('night_session',False))
                s.study_logs.append(item)
                s.room_last_session=dict(item,goal_minutes=t.get('goal_minutes',goal))
            s.study_timer=None
        @st.fragment(run_every=1 if current else None)
        def room_clock():
            t=s.study_timer
            sec=int(elapsed(t)) if t else 0
            target=max(1,(t.get('goal_minutes',goal) if t else goal)*60)
            ratio=min(1,sec/target)
            label='Hedef tamamlandı' if t and sec>=target else ('Odaklanıyorsun' if t and t['start'] is not None else ('Duraklatıldı' if t else 'Başlamaya hazır'))
            clock=f'{sec//3600:02d}:{sec//60%60:02d}:{sec%60:02d}'
            scene={'Yıldızlı gece':'night','Loş lacivert':'dim','Gün ışığı':'day'}[theme]
            ring='#3458d5' if scene=='day' else '#b8f2dc'
            track='#b9cce6' if scene=='day' else '#3d537a'
            info=html.escape((t['subject']+' / '+t['topic']) if t else (subject+' / '+topic))
            st.markdown(f'''<div class="room-clock {scene}"><div class="room-status">{label}</div><div class="room-dial"><svg viewBox="0 0 240 240" aria-hidden="true"><circle cx="120" cy="120" r="108" fill="none" stroke="{track}" stroke-width="5"/><circle cx="120" cy="120" r="108" fill="none" stroke="{ring}" stroke-width="5" stroke-linecap="round" stroke-dasharray="{2*math.pi*108*ratio:.2f} {2*math.pi*108:.2f}" transform="rotate(-90 120 120)"/></svg><div class="room-time">{clock}<small>{target//60} dk. hedef · %{int(ratio*100)}</small></div></div><div class="room-sub">{info}</div></div>''',unsafe_allow_html=True)
            with st.container(key='room_controls'):
                if t is None:
                    if st.button('Çalışmayı başlat',icon=':material/play_arrow:',key='room_begin',use_container_width=True):
                        room_start(); st.rerun()
                else:
                    c1,c2=st.columns(2)
                    c1.button('Duraklat' if t['start'] is not None else 'Devam et',icon=':material/pause:' if t['start'] is not None else ':material/play_arrow:',key='room_pause',use_container_width=True,on_click=room_pause)
                    if c2.button('Bitir ve kaydet',icon=':material/check:',key='room_finish',use_container_width=True):
                        room_finish(); st.rerun()
        room_clock()
        # Browser audio is separate from the periodically refreshed timer fragment.
        components.html('<html lang="tr"><meta charset="utf-8"><style>body{margin:0;font:14px system-ui;color:#17243d} .panel{padding:16px;background:#eef1fb;border-radius:18px} select,button{font:inherit;padding:10px;border:1px solid #aab5d0;border-radius:9px;background:white;color:#17243d} button{cursor:pointer} label{display:block;margin:8px 0} input{width:65%;vertical-align:middle} #status{font-size:12px}</style><div class="panel"><strong>Ortam sesi</strong><label><select id="sound" aria-label="Ses seç"><option>Sessiz</option><option>Yağmur</option><option>Deniz</option><option>Şömine</option><option>Orman</option><option>Kütüphane</option><option>Lo-fi</option><option>Beyaz gürültü</option></select></label><button id="play">▶ Oynat</button> <button id="stop">■ Durdur</button><label>Ses <input id="vol" type="range" min="0" max="100" value="25"> <span id="pct">25%</span></label><div id="status" role="status">Hazır · Sesler tarayıcıda üretilir.</div></div><script>\nlet ctx,master,nodes=[],playing=false, generation=0;const $=id=>document.getElementById(id);function stop(){generation++;nodes.forEach(n=>{try{n.stop()}catch(e){}try{n.disconnect()}catch(e){}});nodes=[];if(master)master.disconnect();playing=false;$(\'status\').textContent=\'Durduruldu\';}function osc(freq,type,gain,dest){let o=ctx.createOscillator(),g=ctx.createGain();o.type=type;o.frequency.value=freq;g.gain.value=gain;o.connect(g);g.connect(dest);o.start();nodes.push(o,g);return o;}async function play(){stop();if($(\'sound\').value===\'Sessiz\'){$(\'status\').textContent=\'Sessiz mod\';return;}const token=generation;try{ctx=ctx||new (window.AudioContext||window.webkitAudioContext)();await ctx.resume();if(token!==generation)return;master=ctx.createGain();master.gain.value=Number($(\'vol\').value)/100*.5;master.connect(ctx.destination);let name=$(\'sound\').value;let b=ctx.createBuffer(1,ctx.sampleRate*12,ctx.sampleRate),d=b.getChannelData(0),last=0;for(let i=0;i<d.length;i++){let w=Math.random()*2-1;last=.96*last+.04*w;let t=i/ctx.sampleRate;d[i]=name===\'Beyaz gürültü\'?w:name===\'Şömine\'?last*.7+(Math.random()<.001?w*.8:0):name===\'Deniz\'?last*(.6+.4*Math.sin(t*Math.PI/3))*3:name===\'Yağmur\'?w*.35+last*2:last*2;}let src=ctx.createBufferSource();src.buffer=b;src.loop=true;let f=ctx.createBiquadFilter();f.type=\'lowpass\';f.frequency.value={\'Yağmur\':5500,\'Deniz\':650,\'Şömine\':1800,\'Orman\':1200,\'Kütüphane\':350,\'Lo-fi\':450,\'Beyaz gürültü\':18000}[name];src.connect(f);let g=ctx.createGain();g.gain.value=name===\'Lo-fi\'?.08:.65;f.connect(g);g.connect(master);src.start();nodes.push(src,f,g);if(name===\'Lo-fi\'){[130.81,164.81,196,246.94].forEach((hz,i)=>osc(hz,\'sine\',.055,master));}if(name===\'Orman\'){let o=osc(1800,\'sine\',.012,master);let l=ctx.createOscillator(),a=ctx.createGain();l.frequency.value=.7;a.gain.value=220;l.connect(a);a.connect(o.frequency);l.start();nodes.push(l,a);}playing=true;$(\'status\').textContent=name+\' · Oynatılıyor (sentetik ses)\';}catch(e){stop();$(\'status\').textContent=\'Ses açılamadı. Tekrar deneyin.\';}}$(\'play\').onclick=play;$(\'stop\').onclick=stop;$(\'sound\').onchange=()=>{if(playing)play()};$(\'vol\').oninput=()=>{$(\'pct\').textContent=$(\'vol\').value+\'%\';if(master)master.gain.value=Number($(\'vol\').value)/100*.5};window.addEventListener(\'pagehide\',stop);\n</script></html>',height=224,scrolling=False)
    last=s.room_last_session
    if last and (last['level']!=level or last['date']!=study_day()): last=None
    logs=[x for x in s.study_logs if x['level']==level]
    today=study_day(); monday=today-timedelta(days=today.weekday())
    week=[x for x in logs if monday<=x['date']<=today]
    today_total=sum(x['seconds'] for x in logs if x['date']==today)
    if last and last['level']==level and s.study_timer is None:
        reached=last['seconds']>=last['goal_minutes']*60
        daily_reached=today_total>=profile_coach['minutes']*60
        message='Günlük hedefini tamamladın.' if daily_reached else ('Oturum hedefini tamamladın.' if reached else 'Bugün kendine zaman ayırdın. Her dakika değerli.')
        st.markdown(f'<div class="room-summary">Aslan · Oturum tamamlandı<strong>{int(last["seconds"])//60} dk. {int(last["seconds"])%60} sn.</strong>{message}</div>',unsafe_allow_html=True)
    if not quiet or (last and s.study_timer is None):
        c1,c2=st.columns(2)
        c1.metric('Bugün',duration(today_total)); c2.metric('Bu hafta',duration(sum(x['seconds'] for x in week)))
        daily_goal=max(1,profile_coach['minutes']*60)
        st.progress(min(1,today_total/daily_goal),text=f'Günlük hedef · {profile_coach["minutes"]} dk.')
        by_subject={name:sum(x['seconds'] for x in week if x['subject']==name) for name in TOPICS}
        if any(by_subject.values()): st.caption('Bu hafta en çok çalıştığın ders: '+max(by_subject,key=by_subject.get))
        # Only days with at least one minute of recorded study count toward a streak.
        by_day={}
        for x in logs: by_day[x['date']]=by_day.get(x['date'],0)+x['seconds']
        active={day for day,secs in by_day.items() if secs>=60}
        d=today if today in active else today-timedelta(days=1)
        streak=0
        while d in active: streak+=1; d-=timedelta(days=1)
        with st.expander('Çalışma serim ve başarılarım',expanded=not quiet):
            st.metric('Günlük seri',f'{streak} gün')
            total=sum(x['seconds'] for x in logs)
            best=0; run=0; prev=None
            for day in sorted(active):
                run=run+1 if prev is not None and day-prev==timedelta(days=1) else 1
                best=max(best,run); prev=day
            badges=[('İlk 60 dakika',total>=3600),('7 gün üst üste',best>=7),('10 saat matematik',sum(x['seconds'] for x in logs if x['subject']=='Matematik')>=36000),('İlk gece seansı',any(x.get('night_session',False) and x['seconds']>=60 for x in logs))]
            for name,earned in badges: st.write(('✓ ' if earned else '○ ')+name)
            st.caption('Seri için günde en az 1 dakika; gece seansı için 22.00–06.00 arasında başlayan en az 1 dakikalık çalışma gerekir.')
            days=[monday+timedelta(days=i) for i in range(7)]
            st.bar_chart(pd.DataFrame({'Gün':[d.strftime('%d.%m') for d in days],'Dakika':[round(by_day.get(d,0)/60,2) for d in days]}),x='Gün',y='Dakika',color=accent)
    if not quiet: st.caption('Kayıtlar mevcut tarayıcı oturumunda tutulur. Sesler sentetiktir; gerçek ortam kayıtları değildir.')
elif s.page=='Çalışma takibim':
    st.title(s.page)
    timer=s.study_timer
    if timer is None:
        subject=st.selectbox('Ders',list(TOPICS),key='study_subject')
        topic=st.selectbox('Konu',TOPICS[subject],key='study_topic')
        if st.button('Çalışmayı başlat',key='study_start',use_container_width=True):
            s.study_timer=dict(level=level,subject=subject,topic=topic,seconds=0.0,start=time.monotonic())
            st.rerun()
    else:
        st.caption(timer['level']+' · '+timer['subject']+' · '+timer['topic'])
    @st.fragment(run_every=1 if timer and timer['start'] is not None else None)
    def clock():
        current=s.study_timer
        sec=int(elapsed(current)) if current else 0
        display=f'{sec//3600:02d}:{sec//60%60:02d}:{sec%60:02d}'
        status='Çalışılıyor' if current and current['start'] is not None else ('Duraklatıldı' if current else 'Başlamaya hazır')
        st.markdown(f'<div class="study-clock" style="background:radial-gradient(ellipse at top,#344c93,#101a38);border-radius:24px;padding:32px 12px;text-align:center;color:white"><div style="font-size:13px;color:#c5d2f5">{status}</div><div style="font:800 clamp(32px,8vw,58px) Manrope,Arial;letter-spacing:-1px;font-variant-numeric:tabular-nums;margin:12px 0">{display}</div><div style="color:#c5d2f5;font-size:13px">Çalışma süresi</div></div>',unsafe_allow_html=True)
        if current:
            a,b=st.columns(2)
            if a.button('Duraklat' if current['start'] is not None else 'Devam et',key='study_pause',use_container_width=True):
                if current['start'] is not None:
                    current['seconds']=elapsed(current); current['start']=None
                else: current['start']=time.monotonic()
                st.rerun()
            if b.button('Bitir ve kaydet',key='study_finish',use_container_width=True):
                seconds=elapsed(current)
                if seconds>=1:
                    s.study_logs.append(dict(level=current['level'],subject=current['subject'],topic=current['topic'],seconds=seconds,date=study_day()))
                s.study_timer=None
                st.rerun()
    clock()
    logs=[x for x in s.study_logs if x['level']==level]
    today=study_day(); monday=today-timedelta(days=today.weekday())
    week=[x for x in logs if monday<=x['date']<=today]
    a,b=st.columns(2)
    a.metric('Bugün',duration(today_seconds()))
    b.metric('Bu hafta',duration(sum(x['seconds'] for x in week)))
    target=profile_coach['minutes']*60
    st.progress(min(1.0,today_seconds()/target),text=f'Günlük hedef: {profile_coach["minutes"]} dakika')
    st.subheader('Haftalık çalışma grafiği')
    days=[monday+timedelta(days=i) for i in range(7)]
    frame=pd.DataFrame({'Gün':[d.strftime('%d.%m') for d in days],'Dakika':[round(sum(x['seconds'] for x in week if x['date']==d)/60,2) for d in days]})
    st.bar_chart(frame,x='Gün',y='Dakika',color=accent)
    st.subheader('Derslere göre çalışma süresi')
    if week:
        frame=pd.DataFrame({'Ders':list(TOPICS),'Dakika':[round(sum(x['seconds'] for x in week if x['subject']==name)/60,2) for name in TOPICS]})
        st.bar_chart(frame,x='Ders',y='Dakika',color=accent)
    else: st.info('Grafikler ilk çalışma kaydından sonra dolacak.')
    with st.expander('Çalışma geçmişim'):
        for item in reversed(logs):
            st.write(f"{item['date']:%d.%m.%Y} · {item['subject']} · {item['topic']} · {int(item['seconds'])//60} dk. {int(item['seconds'])%60} sn.")
        if not logs: st.caption('Henüz çalışma kaydı yok.')
    st.caption('Süreler bitirip kaydettiğinde grafiklere eklenir. Kayıt tarihi bitiş günüdür. Kronometre diğer sayfalarda da süre sayar; oturum kapanırsa kayıtlar kaybolabilir.')
    st.subheader('Soru ve konu istatistikleri')
    answers=[v for k,v in s.answers.items() if k.startswith(level+'|')]
    correct=sum(v[0] for v in answers)
    a,b=st.columns(2); a.metric('Doğru',correct); b.metric('Yanlış',len(answers)-correct)
    st.metric('Tamamlanan konu',sum(v for k,v in s.done.items() if k.startswith(level+'|')))
    if answers: st.progress(correct/len(answers),text=f'Başarı: %{round(100*correct/len(answers))}')
    st.caption('Veriler yalnızca mevcut oturumda tutulur.')
if s.page not in ['Ana sayfa','Odaklanma odası']:
    st.divider()
    st.caption('ÇAM Akademi · V0.21 · Ar-Ge sürümü · Veriler oturumluk')

# Aslan ve canlı koçluk: bağımsız demo bileşenleri.
st.markdown("""<style>
.block-container {padding-bottom:150px}
.st-key-aslan_float {position:fixed;right:18px;bottom:86px;width:158px;z-index:999;}
.st-key-aslan_float button {border-radius:16px!important;box-shadow:0 8px 24px #17243d26;min-height:44px;background:#172541;}
.st-key-aslan_float button p {font-size:13px;}
.st-key-aslan_float svg {display:block;margin-left:auto;width:48px;height:48px;filter:drop-shadow(0 5px 8px #17243d22)}
@media(max-width:600px){.st-key-aslan_float{right:10px;bottom:83px;width:138px}.st-key-aslan_float button p{font-size:11px}}
</style>""",unsafe_allow_html=True)
if 'aslan_messages' not in s: s.aslan_messages=[]
if 'premium_demo' not in s: s.premium_demo=False
if 'support_open' not in s: s.support_open=False
if 'aslan_open' not in s: s.aslan_open=False
if 'support_requests' not in s: s.support_requests=[]
if s.page not in ['Ana sayfa','Odaklanma odası']:
    with st.container(key='aslan_float'):
        st.markdown('<svg width="76" height="76" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-label="Aslan maskotu"><circle cx="50" cy="50" r="47" fill="#fff5df"/><path d="M50 7 Q65 2 72 18 Q94 16 91 38 Q105 52 88 65 Q90 86 68 85 Q50 103 32 85 Q10 86 12 65 Q-5 52 9 38 Q6 16 28 18 Q35 2 50 7" fill="#b97627"/><circle cx="28" cy="32" r="12" fill="#efb65d"/><circle cx="72" cy="32" r="12" fill="#efb65d"/><ellipse cx="50" cy="53" rx="30" ry="32" fill="#f6c878"/><ellipse cx="50" cy="65" rx="20" ry="14" fill="#fff1cf"/><circle cx="38" cy="48" r="4" fill="#17243d"/><circle cx="62" cy="48" r="4" fill="#17243d"/><path d="M44 59 Q50 55 56 59 L50 65Z" fill="#17243d"/><path d="M50 65 Q44 73 39 68 M50 65 Q56 73 61 68" fill="none" stroke="#17243d" stroke-width="2" stroke-linecap="round"/><path d="M30 81 Q50 90 70 81 L65 93 L35 93Z" fill="#5264df"/></svg>',unsafe_allow_html=True)
        if st.button('Aslan’a sor',key='aslan_toggle',use_container_width=True):
            s.aslan_open=True
            st.rerun()

def aslan_reply(prompt):
    q=prompt.casefold()
    if s.page in ['Soru bankası','Deneme sınavları'] and s.q<len(QUESTIONS) and any(w in q for w in ['soru','çöz','açıkla','ipucu']):
        _,question,options,correct,explanation=QUESTIONS[s.q]
        return 'Bu sorunun çözümü: '+explanation+' Doğru seçenek: '+options[correct]+'.'
    for _,question,options,correct,explanation in QUESTIONS:
        if question.casefold().rstrip('?') in q:
            return explanation+' Doğru cevap: '+options[correct]+'.'
    if 'tbmm' in q and ('açıl' in q or 'tarih' in q): return 'TBMM, 23 Nisan 1920 tarihinde Ankara’da açılmıştır.'
    if 'kızılırmak' in q: return 'Kızılırmak, tamamı Türkiye sınırları içinde kalan en uzun akarsudur.'
    if 'yasama' in q: return 'Anayasa’nın 7. maddesine göre yasama yetkisi TBMM’ye aittir.'
    if 'çalış' in q or 'program' in q: return f'Bugün {duration(today_seconds())} çalıştın. Günlük hedefin {profile_coach["minutes"]} dakika. Öncelikli tekrar alanın: {focus}.'
    return 'Bu demo sürümünde yalnızca örnek soruları, bazı temel KPSS bilgilerini ve çalışma verilerini açıklayabiliyorum. Genel yapay zekâ bağlantısı henüz kurulmadı.'

@st.dialog('Aslan · Eğitim asistanı')
def aslan_dialog():
    st.caption('Demo asistan · Hazır bilgiler ve basit kurallar kullanır.')
    if st.button('Canlı koçluk',key='aslan_support'):
        s.aslan_open=False; s.support_open=True; st.rerun()
    if st.button('Bu soruyu açıkla',key='aslan_explain',disabled=not(s.page in ['Soru bankası','Deneme sınavları'] and s.q<len(QUESTIONS))):
        s.aslan_messages.extend([('user','Bu soruyu açıkla'),('assistant',aslan_reply('Bu soruyu açıkla'))])
    for role,msg in s.aslan_messages[-20:]:
        with st.chat_message(role): st.write(msg)
    with st.form('aslan_chat',clear_on_submit=True):
        prompt=st.text_input('Aslan’a sor')
        if st.form_submit_button('Gönder') and prompt.strip():
            s.aslan_messages.extend([('user',prompt.strip()),('assistant',aslan_reply(prompt.strip()))]); st.rerun()
    if st.button('Kapat',key='aslan_close'):
        s.aslan_open=False; st.rerun()

@st.dialog('Canlı koçluk · Premium')
def support_dialog():
    st.caption('Temsili koçlar ve müsaitlik durumları · Gerçek görüşme yapılmaz.')
    s.premium_demo=st.checkbox('Premium demo erişimini aç',value=s.premium_demo,key='premium_switch')
    for name,area,online in [('Matematik koçu','Matematik ve geometri',True),('Genel kültür koçu','Tarih ve coğrafya',True),('Tercih danışmanı','Atama ve tercih süreçleri',False)]:
        with st.container(border=True):
            st.markdown('**'+name+'**')
            st.caption(area+' · '+('🟢 Müsait (demo)' if online else 'Çevrimdışı (demo)'))
            if st.button('Bağlan' if online else 'Randevu talep et',key='support_'+name,disabled=not s.premium_demo,use_container_width=True):
                s.support_requests.append(name)
                st.success('Demo talebi kaydedildi. Gerçek koça iletilmedi.')
    if st.button('Kapat',key='support_close'):
        s.support_open=False; st.rerun()

if s.page not in ['Ana sayfa','Odaklanma odası']:
    if st.button('Canlı destek · Premium',key='live_support',use_container_width=True):
        s.support_open=True; s.aslan_open=False; st.rerun()
active_page = s.page if s.page in [page for _,_,page in nav] else ('Profil' if s.page in ['Kurucu paneli','Bildirimler'] else 'Akıllı koç' if s.page=='Bilgi DNA’m' else 'Kariyer ve atama merkezi' if s.page=='Memuriyet yolculuğum' else 'Dersler')
if s.page=='Odaklanma odası' and s.get('room_quiet_v20',True):
    st.markdown('<style>.st-key-cam_bottomnav,.st-key-cam_topbar{display:none!important}.block-container{padding-bottom:24px!important}</style>',unsafe_allow_html=True)
with st.container(key='cam_bottomnav'):
    for i,(col,(icon,label,page)) in enumerate(zip(st.columns(5,gap='small'),nav)):
        with col:
            st.button(label,icon=f':material/{icon}:',key=f'nav{i}',type='primary' if active_page==page else 'secondary',use_container_width=True,on_click=lambda page=page: setattr(s,'page',page))
if s.support_open: support_dialog()
elif s.aslan_open: aslan_dialog()

