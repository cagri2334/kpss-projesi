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
st.markdown('<div class="cam-header"><div class="cam-wordmark">ÇAM <span>Akademi</span></div><small>KPSS · Ar-Ge önizleme</small></div>',unsafe_allow_html=True)
level=st.selectbox('Sınav seviyen',['Ortaöğretim','Ön lisans','Lisans'],key='level')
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
nav=[('Ana sayfa','Ana sayfa'),('Eğitim','Dersler'),('Akıllı koç','Akıllı koç'),('Kariyer','Kariyer ve atama merkezi'),('Profil','Profil')]
active_page = 'Profil' if s.page=='Kurucu paneli' else s.page if s.page in [p for _,p in nav] else ('Akıllı koç' if s.page=='Bilgi DNA’m' else 'Dersler')
for i,(col,(label,page)) in enumerate(zip(st.columns(5),nav)):
    with col:
        if st.button(label,key=f'nav{i}',type='primary' if active_page==page else 'secondary',use_container_width=True): go(page)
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
if s.page=='Ana sayfa':
    all_answers=[v for vals in results.values() for v in vals]
    rate=round(100*sum(all_answers)/len(all_answers)) if all_answers else None
    total_topics=sum(map(len,TOPICS.values()))
    completed_topics=sum(bool(v) for k,v in s.done.items() if k.startswith(level+'|'))
    progress=round(100*completed_topics/total_topics)
    st.markdown('<div class="section-intro"><strong>Geleceğin için bugün.</strong><span>Öğrenme alanın, hedeflerin ve çalışma planın bir arada.</span></div>',unsafe_allow_html=True)
    st.markdown(f'<div class="orbit-panel"><div class="orbit-copy"><small>2028 KPSS · Kişisel hedef</small><strong>{profile_coach["target"]} puana doğru</strong><span>{completed_topics}/{total_topics} konu tamamlandı · {level}</span></div>{orbit(progress)}</div>',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.metric('Bugünkü çalışma',duration(today_seconds()))
    b.metric('Çözülen soru',len(all_answers))
    c.metric('Doğru oranı',f'%{rate}' if rate is not None else '—')
    st.subheader('Çalışmaya devam et')
    features=[('01 / Eğitim','Soru bankası','Örnek soruları çöz, açıklamaları incele.','Soru bankası'),('02 / Odak','Odaklanma odası','Kronometre ve çalışma sesleri.','Odaklanma odası'),('03 / Kişisel gelişim','Akıllı KPSS koçu','Çalışma verilerine göre öneriler.','Akıllı koç'),('04 / Gelecek','Kariyer merkezi','Atama ve tercih araçlarını keşfet.','Kariyer ve atama merkezi')]
    for i in range(0,len(features),2):
        for j,(col,(tag,title,desc,page)) in enumerate(zip(st.columns(2),features[i:i+2])):
            with col:
                st.markdown(f'<div class="cam-feature"><small>{tag}</small><strong>{title}</strong><span>{desc}</span></div>',unsafe_allow_html=True)
                if st.button('Aç',key=f'menu_home_{i}_{j}',use_container_width=True): go(page)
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
    a,b=st.columns(2)
    if a.button('Kronometreyi aç',use_container_width=True): go('Çalışma takibim')
    if b.button('Öğrenme profilim',use_container_width=True): go('Bilgi DNA’m')
    if st.button('Memuriyet yolculuğum',use_container_width=True): go('Memuriyet yolculuğum')
    st.caption('Ar-Ge önizlemesi · Öğrenci verileri bu oturumdan hesaplanır.')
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
elif s.page in ['Çalışma takibim','Odaklanma odası']:
    room=s.page=='Odaklanma odası'
    st.title(s.page)
    if room:
        st.caption('Dersini seç, kronometreni başlat ve çalışmaya odaklan.')
        if st.button('Ana sayfaya dön',key='room_home'): go('Ana sayfa')
        if st.button('Çalışma takibine dön',key='room_tracking'): go('Çalışma takibim')
        quiet=st.checkbox('Grafikleri gizle',key='room_quiet',value=True)
        night=st.toggle('Yıldızlı gece atmosferi',key='room_night',value=False)
        if night:
            st.markdown("""<style>
.stApp {background:radial-gradient(ellipse at 50% 10%,#23365d,#080f21 75%) !important;color-scheme:dark}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label,.cam-wordmark,.cam-header small {color:#e5edff!important}
.cam-header {border-color:#405276!important}
[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stForm"] {background:#17243d!important;border-color:#405276!important}
.stApp button p {color:inherit!important}
[data-testid="stMetricValue"] {color:#e5edff!important}
[data-baseweb="select"] > div {background:#17243d!important;border-color:#52658a!important}
[data-baseweb="select"] span,[data-baseweb="select"] input {color:#e5edff!important}
[class*="st-key-nav"] button {background:#192842!important;color:#e5edff!important;border-color:#405276!important}
[data-testid="stMetric"],[data-testid="stExpander"] {background:#17243d!important;border-color:#405276!important}
.study-clock {background:radial-gradient(circle at 12% 20%,white 1px,transparent 2px),radial-gradient(circle at 77% 33%,#dbeafe 1px,transparent 2px),radial-gradient(circle at 45% 70%,#a5b4fc 1px,transparent 2px),linear-gradient(145deg,#15284b,#070d1c)!important;background-size:79px 83px,113px 97px,151px 121px,100% 100%!important;box-shadow:0 0 35px #8295ef22}
</style>""",unsafe_allow_html=True)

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
    if room:
        import streamlit.components.v1 as components
        components.html('<html lang="tr"><meta charset="utf-8"><style>body{margin:0;font:14px system-ui;color:#17243d} .panel{padding:16px;background:#eef1fb;border-radius:18px} select,button{font:inherit;padding:10px;border:1px solid #aab5d0;border-radius:9px;background:white;color:#17243d} button{cursor:pointer} label{display:block;margin:12px 0} input{width:65%;vertical-align:middle} #status{font-size:12px}</style><div class="panel"><strong>🎧 Odaklanma sesleri</strong><label><select id="sound" aria-label="Ses seç"><option>Yağmur</option><option>Deniz</option><option>Şömine</option><option>Orman</option><option>Kütüphane</option><option>Lo-fi</option><option>Beyaz gürültü</option></select></label><button id="play">▶ Oynat</button> <button id="stop">■ Durdur</button><label>Ses <input id="vol" type="range" min="0" max="100" value="25"> <span id="pct">25%</span></label><div id="status" role="status">Hazır · Sesler tarayıcıda üretilir.</div></div><script>\nlet ctx,master,nodes=[],playing=false;const $=id=>document.getElementById(id);function stop(){nodes.forEach(n=>{try{n.stop()}catch(e){}try{n.disconnect()}catch(e){}});nodes=[];if(master)master.disconnect();playing=false;$(\'status\').textContent=\'Durduruldu\';}function osc(freq,type,gain,dest){let o=ctx.createOscillator(),g=ctx.createGain();o.type=type;o.frequency.value=freq;g.gain.value=gain;o.connect(g);g.connect(dest);o.start();nodes.push(o,g);return o;}async function play(){stop();try{ctx=ctx||new (window.AudioContext||window.webkitAudioContext)();await ctx.resume();master=ctx.createGain();master.gain.value=Number($(\'vol\').value)/100*.5;master.connect(ctx.destination);let name=$(\'sound\').value;let b=ctx.createBuffer(1,ctx.sampleRate*12,ctx.sampleRate),d=b.getChannelData(0),last=0;for(let i=0;i<d.length;i++){let w=Math.random()*2-1;last=.96*last+.04*w;let t=i/ctx.sampleRate;d[i]=name===\'Beyaz gürültü\'?w:name===\'Şömine\'?last*.7+(Math.random()<.001?w*.8:0):name===\'Deniz\'?last*(.6+.4*Math.sin(t*Math.PI/3))*3:name===\'Yağmur\'?w*.35+last*2:last*2;}let src=ctx.createBufferSource();src.buffer=b;src.loop=true;let f=ctx.createBiquadFilter();f.type=\'lowpass\';f.frequency.value={\'Yağmur\':5500,\'Deniz\':650,\'Şömine\':1800,\'Orman\':1200,\'Kütüphane\':350,\'Lo-fi\':450,\'Beyaz gürültü\':18000}[name];src.connect(f);let g=ctx.createGain();g.gain.value=name===\'Lo-fi\'?.08:.65;f.connect(g);g.connect(master);src.start();nodes.push(src,f,g);if(name===\'Lo-fi\'){[130.81,164.81,196,246.94].forEach((hz,i)=>osc(hz,\'sine\',.055,master));}if(name===\'Orman\'){let o=osc(1800,\'sine\',.012,master);let l=ctx.createOscillator(),a=ctx.createGain();l.frequency.value=.7;a.gain.value=220;l.connect(a);a.connect(o.frequency);l.start();nodes.push(l,a);}playing=true;$(\'status\').textContent=name+\' · Oynatılıyor (sentetik ses)\';}catch(e){stop();$(\'status\').textContent=\'Ses açılamadı. Tekrar deneyin.\';}}$(\'play\').onclick=play;$(\'stop\').onclick=stop;$(\'sound\').onchange=()=>{if(playing)play()};$(\'vol\').oninput=()=>{$(\'pct\').textContent=$(\'vol\').value+\'%\';if(master)master.gain.value=Number($(\'vol\').value)/100*.5};window.addEventListener(\'pagehide\',stop);\n</script></html>',height=245,scrolling=False)
    if room and quiet: st.caption('Grafikleri görmek için Çalışma takibine dön veya kutunun işaretini kaldır.')
    if not (room and quiet):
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
st.divider()
st.caption('ÇAM Akademi · V0.18 · Ar-Ge sürümü · Veriler oturumluk')

# Aslan ve canlı koçluk: bağımsız demo bileşenleri.
st.markdown("""<style>
.block-container {padding-bottom:120px}
.st-key-aslan_float {position:fixed;right:18px;bottom:18px;width:158px;z-index:999;}
.st-key-aslan_float button {border-radius:16px!important;box-shadow:0 8px 24px #17243d26;min-height:44px;background:#172541;}
.st-key-aslan_float button p {font-size:13px;}
.st-key-aslan_float svg {display:block;margin-left:auto;width:48px;height:48px;filter:drop-shadow(0 5px 8px #17243d22)}
@media(max-width:600px){.st-key-aslan_float{right:10px;bottom:10px;width:138px}.st-key-aslan_float button p{font-size:11px}}
</style>""",unsafe_allow_html=True)
if 'aslan_messages' not in s: s.aslan_messages=[]
if 'premium_demo' not in s: s.premium_demo=False
if 'support_open' not in s: s.support_open=False
if 'aslan_open' not in s: s.aslan_open=False
if 'support_requests' not in s: s.support_requests=[]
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

if st.button('Canlı destek · Premium',key='live_support',use_container_width=True):
    s.support_open=True; s.aslan_open=False; st.rerun()
if s.support_open: support_dialog()
elif s.aslan_open: aslan_dialog()

