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

/* V030: mobile layout, scoped to the normal application shell. */
@media (max-width: 768px) {
  .stApp { --cam-cloud-clearance: 66px; }
  .stApp:has(.st-key-cam_bottomnav) .block-container {
    padding-top: max(1rem, env(safe-area-inset-top, 0px));
    padding-inline: max(12px, env(safe-area-inset-left, 0px)) max(12px, env(safe-area-inset-right, 0px));
    padding-bottom: calc(156px + env(safe-area-inset-bottom, 0px)) !important;
    box-sizing:border-box; min-width:0;
  }
  .st-key-cam_bottomnav {
    bottom:calc(var(--cam-cloud-clearance) + env(safe-area-inset-bottom, 0px));
    width:calc(100% - 16px); max-width:520px; padding:5px 5px!important;
    border:1px solid #dce5f1; border-radius:17px; background:#f4f7fb;
    box-sizing:border-box;
  }
  .st-key-cam_bottomnav [data-testid="stHorizontalBlock"] {gap:2px!important; flex-wrap:nowrap!important;}
  .st-key-cam_bottomnav [data-testid="stColumn"] {width:0!important; min-width:0!important; flex:1 1 0!important;}
  .st-key-cam_bottomnav button {min-height:57px; width:100%; padding:4px 1px!important; gap:3px!important; flex-direction:column!important; align-items:center!important; justify-content:center!important;}
  .st-key-cam_bottomnav button > div {min-width:0; max-width:100%; flex-direction:column!important; align-items:center!important; justify-content:center!important; gap:3px!important;}
  .st-key-cam_bottomnav button [data-testid="stIconMaterial"] {font-size:22px!important; line-height:1!important; flex-shrink:0;}
  .st-key-cam_bottomnav button p {font-size:11px!important; line-height:1.15!important; white-space:nowrap!important; margin:0!important; text-align:center!important;}
  .stApp .st-key-aslan_float {position:static!important; width:100%!important; margin:10px 0;}
  .stApp .st-key-aslan_float svg {width:38px;height:38px;margin:0 auto;}
  .st-key-cam_topbar .cam-wordmark {font-size:clamp(20px,6vw,27px);}
  .st-key-cam_topbar [data-testid="stHorizontalBlock"] {gap:4px!important;}
  .st-key-home_cards [data-testid="stColumn"] {min-width:0!important;}
  .st-key-home_cards button {min-height:98px; padding:12px 9px!important;}
  .st-key-home_cards button p {overflow-wrap:anywhere;}
  /* Light form controls even when the device uses dark mode. */
  .stApp:not(:has(.st-key-space_top)) [data-baseweb="input"],
  .stApp:not(:has(.st-key-space_top)) [data-baseweb="input"] > div,
  .stApp:not(:has(.st-key-space_top)) [data-baseweb="textarea"],
  .stApp:not(:has(.st-key-space_top)) input:not([type="checkbox"]):not([type="radio"]),
  .stApp:not(:has(.st-key-space_top)) textarea {background:#fff!important;color:#172541!important;caret-color:#172541!important;-webkit-text-fill-color:#172541!important;}
  .stApp:not(:has(.st-key-space_top)) [data-baseweb="input"] button {background:#fff!important;color:#53647e!important;}
  .stApp:not(:has(.st-key-space_top)) input::placeholder,
  .stApp:not(:has(.st-key-space_top)) textarea::placeholder {color:#64748b!important;-webkit-text-fill-color:#64748b!important;opacity:1;}
  .stApp:not(:has(.st-key-space_top)) input:-webkit-autofill {box-shadow:0 0 0 1000px #fff inset!important;-webkit-text-fill-color:#172541!important;}
  .stApp input:not([type="checkbox"]):not([type="radio"]),.stApp textarea {font-size:16px!important;}
  .stApp [data-testid="stForm"] {padding:14px!important; min-width:0;}
  .stApp:not(:has(.st-key-space_top)) [data-testid="stAlert"] [data-baseweb="notification"] {background:#f0f5ff!important;color:#172541!important;}
  .stApp:not(:has(.st-key-space_top)) [data-testid="stAlert"] p {color:#172541!important;overflow-wrap:anywhere;}
  .st-key-focus_worlds [data-testid="stHorizontalBlock"] {flex-wrap:wrap!important;gap:10px!important;}
  .st-key-focus_worlds [data-testid="stColumn"] {min-width: min(100%, 260px)!important; flex:1 1 260px!important;}
  .st-key-focus_worlds button {min-height:175px!important;}
}
@media(max-width:360px){.st-key-cam_bottomnav button p{font-size:10px!important}.st-key-cam_bottomnav button [data-testid="stIconMaterial"]{font-size:20px!important}}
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

# V028: room-specific original synthesized ambience, one on/off control.
def focus_audio_html(world, fullscreen=True):
    import json
    dark = fullscreen
    palette = FOCUS_CLOCK_PALETTES.get(world, FOCUS_CLOCK_PALETTES['space'])
    template = '<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>\n*{box-sizing:border-box}body{margin:0;font:13px system-ui;color:__TEXT__}.audio{display:flex;justify-content:center;align-items:center;gap:10px;padding:5px 4px;flex-wrap:wrap}button{font:500 13px system-ui;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:42px;padding:9px 17px;border:1px solid __BORDER__;border-radius:24px;background:__BG__;color:__TEXT__;cursor:pointer;white-space:nowrap;transition:background .2s,border-color .2s}button:hover{border-color:__ACCENT__}button:focus-visible{outline:2px solid __ACCENT__;outline-offset:2px}button[aria-pressed=true]{background:__ON__;border-color:__ACCENT__;color:__ON_TEXT__}button:disabled{opacity:.7}svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}#full{width:44px;padding:9px;min-width:44px}#status,#fsstatus{font-size:11px;flex-basis:100%;text-align:center}#status:empty,#fsstatus:empty{display:none}html.cam-space-idle,html.cam-space-idle *{cursor:none!important}\n</style><div class="audio"><button id="toggle" type="button" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/><path id="waves" d="M15 9a4 4 0 0 1 0 6m3-9a8 8 0 0 1 0 12"/></svg><span id="label">Ambiyansı aç</span></button>__FULL__<span id="status" role="status"></span><span id="fsstatus" role="status"></span></div><script>\nconst $=id=>document.getElementById(id);\nconst world=__WORLD__;\nlet ctx=null,master=null,active=false,starting=false,ending=false,ticket=0,disposed=false;\nconst profiles={space:{type:\'lowpass\',hz:380,gain:.19},tokyo:{type:\'lowpass\',hz:3200,gain:.21},oxford:{type:\'lowpass\',hz:680,gain:.14},alps:{type:\'lowpass\',hz:1900,gain:.22}};\nfunction update(on){$(\'label\').textContent=on?\'Ambiyansı kapat\':\'Ambiyansı aç\';$(\'toggle\').setAttribute(\'aria-pressed\',String(on));}\nfunction createNoise(ac,room){\n const len=ac.sampleRate*12,b=ac.createBuffer(1,len,ac.sampleRate),d=b.getChannelData(0);let slow=0,crackle=0;\n for(let i=0;i<len;i++){const w=Math.random()*2-1;slow=(slow+.025*w)/1.025;\n if(room===\'tokyo\'){d[i]=w*.23+slow*.4+(Math.random()<.004?w*.35:0);}\n else if(room===\'alps\'){if(Math.random()<.00045)crackle=Math.random()*.65;crackle*=.985;d[i]=slow*2.3+w*.045+w*crackle;}\n else{d[i]=slow*(room===\'oxford\'?2.4:2.0)+w*.015;}}\n const fade=Math.floor(ac.sampleRate*.04);for(let i=0;i<fade;i++){const f=i/fade;d[i]*=f;d[len-1-i]*=f;}\n const n=ac.createBufferSource();n.buffer=b;n.loop=true;return n;\n}\nasync function start(){if(starting||ending||active||disposed)return;starting=true;const token=++ticket;let ac;\n $(\'status\').textContent=\'\';$(\'toggle\').disabled=true;\n try{const AC=window.AudioContext||window.webkitAudioContext;if(!AC)throw Error(\'audio unavailable\');ac=new AC();ctx=ac;await ac.resume();if(token!==ticket||disposed){await ac.close().catch(()=>{});return;}\n const profile=profiles[world]||profiles.space;\n master=ac.createGain();master.gain.value=0;master.connect(ac.destination);\n const n=createNoise(ac,world),filter=ac.createBiquadFilter(),g=ac.createGain();filter.type=profile.type;filter.frequency.value=profile.hz;filter.Q.value=.25;g.gain.value=profile.gain;n.connect(filter);filter.connect(g);g.connect(master);n.start();\n if(world===\'space\'){for(const [hz,volume] of [[55,.018],[82.5,.011],[110,.008]]){const o=ac.createOscillator(),v=ac.createGain();o.type=\'sine\';o.frequency.value=hz;v.gain.value=volume;o.connect(v);v.connect(master);o.start();}}\n master.gain.linearRampToValueAtTime(.65,ac.currentTime+.6);active=true;update(true);\n }catch(e){if(ac&&ac.state!==\'closed\')ac.close().catch(()=>{});ctx=null;master=null;active=false;update(false);$(\'status\').textContent=\'Ses açılamadı. Tekrar deneyebilirsin.\';}\n finally{starting=false;$(\'toggle\').disabled=disposed;}}\nasync function stop(immediate=false){++ticket;const ac=ctx,g=master;ctx=null;master=null;active=false;update(false);if(!ac)return;ending=true;$(\'toggle\').disabled=true;\n try{if(!immediate&&g&&ac.state===\'running\'){g.gain.cancelScheduledValues(ac.currentTime);g.gain.setTargetAtTime(0,ac.currentTime,.045);await new Promise(r=>setTimeout(r,200));}if(ac.state!==\'closed\')await ac.close();}catch(e){}finally{ending=false;$(\'toggle\').disabled=disposed;}}\n$(\'toggle\').onclick=()=>active?stop():start();window.addEventListener(\'pagehide\',()=>{disposed=true;stop(true);});\n__TAIL__\n</script></html>'
    full = '<button id="full" type="button" aria-label="Tam ekran" title="Tam ekran"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 4H4v4m12-4h4v4m0 8v4h-4m-8 0H4v-4"/></svg></button>'
    behavior = "// Fullscreen must be requested during an actual user gesture.\nlet hostDoc;try{hostDoc=window.parent.document;void hostDoc.documentElement}catch(e){hostDoc=null}\nconst fsbutton=document.getElementById('full'), fsstatus=document.getElementById('fsstatus');\nfunction syncFull(){const label=hostDoc&&hostDoc.fullscreenElement?'Tam ekrandan çık':'Tam ekran';fsbutton.title=label;fsbutton.setAttribute('aria-label',label)}\nasync function toggleFull(){try{if(!hostDoc)throw Error('cross origin');if(hostDoc.fullscreenElement){\n const leave=hostDoc.querySelector('.st-key-space_exit button');\n if(!leave){fsstatus.textContent='Odadan çık düğmesini kullan.';return;}\n // Navigate with the existing Streamlit button; its capture handler also exits fullscreen.\n leave.click();return;\n }else{await hostDoc.documentElement.requestFullscreen()}fsstatus.textContent='';syncFull()}catch(e){fsstatus.textContent='Tam ekran için F11 (telefonlarda tarayıcı desteğine bağlı).'}}\nfsbutton.addEventListener('click',toggleFull);\nfunction exitRoomFull(e){if(hostDoc&&e.target.closest('.st-key-space_exit button')&&hostDoc.fullscreenElement){hostDoc.exitFullscreen().catch(()=>{})}}\nif(hostDoc){hostDoc.addEventListener('fullscreenchange',syncFull);hostDoc.addEventListener('click',exitRoomFull,true);syncFull()}\nwindow.addEventListener('pagehide',()=>{if(hostDoc){hostDoc.removeEventListener('fullscreenchange',syncFull);hostDoc.removeEventListener('click',exitRoomFull,true)}});\n\n// V024.1: reversible cosmetic-only focus state. No Streamlit rerun or audio reset.\nif(hostDoc){\n try{\n  const hostWin=hostDoc.defaultView, root=hostDoc.documentElement;\n  const key='__camSpaceIdleCleanup0241';\n  if(typeof hostWin[key]==='function')hostWin[key]();\n  let timeout=0, held=false, keyboard=false, disposed=false;\n  const events=[];\n  const listen=(target,name,fn)=>{target.addEventListener(name,fn,true);events.push([target,name,fn]);};\n  function setHidden(value){root.classList.toggle('cam-space-idle',value);document.documentElement.classList.toggle('cam-space-idle',value);}\n  function running(){const b=hostDoc.querySelector('.st-key-space_pause button');return !!b&&b.textContent.includes('Duraklat');}\n  function arm(){clearTimeout(timeout);if(!disposed)timeout=setTimeout(check,4000);}\n  function check(){\n   if(disposed)return;\n   if(!hostDoc.querySelector('.st-key-space_exit button')){cleanup();return;}\n   if(!held&&!keyboard&&hostDoc.hasFocus()&&running()){setHidden(true);return;}\n   setHidden(false);arm();\n  }\n  function reveal(){if(disposed)return;setHidden(false);arm();}\n  function pointer(){keyboard=false;reveal();}\n  function down(){held=true;pointer();}\n  function up(){held=false;pointer();}\n  function keys(){keyboard=true;held=false;reveal();}\n  function focus(){held=false;reveal();}\n  function cleanup(){if(disposed)return;disposed=true;clearTimeout(timeout);setHidden(false);for(const [target,name,fn] of events)target.removeEventListener(name,fn,true);if(hostWin[key]===cleanup)delete hostWin[key];}\n  for(const d of [hostDoc,document]){\n   listen(d,'pointermove',pointer);listen(d,'pointerdown',down);listen(d,'pointerup',up);listen(d,'pointercancel',up);\n   listen(d,'keydown',keys);listen(d,'focusin',reveal);listen(d,'wheel',pointer);\n  }\n  listen(hostWin,'focus',focus);listen(window,'focus',focus);listen(hostDoc,'fullscreenchange',focus);\n  listen(window,'pagehide',cleanup);\n  hostWin[key]=cleanup;reveal();\n }catch(e){/* A restricted iframe must not affect the existing player. */}\n}\n"
    colors = {'__TEXT__': palette[0] if dark else '#172541', '__BORDER__': '#aabbd45e' if dark else '#dce5f1', '__BG__': '#111b2bd9' if dark else '#ffffff', '__ACCENT__': palette[1] if dark else '#3458d5', '__ON__': palette[1] if dark else '#dce8ff', '__ON_TEXT__': '#152033'}
    for key, color in colors.items(): template = template.replace(key, color)
    return template.replace('__WORLD__', json.dumps(world)).replace('__FULL__', full if fullscreen else '').replace('__TAIL__', behavior if fullscreen else '')

if s.get('focus_world') not in FOCUS_WORLDS: s.focus_world='space'

# V029: authenticated, per-browser-session Supabase REST integration.
# No service role, no shared auth cache and no new package dependency.
import json as _json
import uuid as _uuid
from urllib.request import Request as _Request, urlopen as _urlopen
from urllib.parse import urlencode as _urlencode, urlsplit as _urlsplit
from urllib.error import HTTPError as _HTTPError, URLError as _URLError
import html as _group_html

class GroupError(Exception):
    pass

class GroupHTTPError(GroupError):
    def __init__(self, status, auth_code=None):
        self.status = status
        self.auth_code = auth_code
        super().__init__(f'Sunucu isteği tamamlanamadı (HTTP {status}).')

def group_config():
    try:
        url = str(st.secrets['SUPABASE_URL']).strip().rstrip('/')
        key = str(st.secrets['SUPABASE_KEY']).strip()
        p = _urlsplit(url)
        if (p.scheme != 'https' or not (p.hostname or '').endswith('.supabase.co')
                or p.path or p.query or p.fragment or p.username or p.password or p.port
                or not key.startswith('sb_publishable_')):
            raise ValueError('config')
        return url, key
    except Exception:
        raise GroupError('Streamlit Secrets bölümündeki SUPABASE_URL ve SUPABASE_KEY ayarlarını kontrol et.') from None

def group_request(path, *, method='GET', body=None, token=None, minimal=False):
    url, key = group_config()
    headers = {'apikey': key, 'Accept': 'application/json'}
    if token: headers['Authorization'] = 'Bearer ' + token
    if minimal: headers['Prefer'] = 'return=minimal'
    data = None
    if body is not None:
        data = _json.dumps(body).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    req = _Request(url + path, data=data, headers=headers, method=method)
    try:
        with _urlopen(req, timeout=8) as response:
            raw = response.read()
            return _json.loads(raw) if raw else None
    except _HTTPError as exc:
        auth_code = None
        if path.startswith('/auth/v1/'):
            try:
                payload = _json.loads(exc.read(8192))
                candidate = payload.get('error_code') or payload.get('code')
                if isinstance(candidate, str):
                    auth_code = candidate
            except (ValueError, TypeError, AttributeError, OSError):
                pass
        raise GroupHTTPError(exc.code, auth_code) from None
    except (_URLError, TimeoutError, OSError, ValueError):
        raise GroupError('Veri tabanına ulaşılamadı. Bağlantıyı kontrol edip tekrar dene.') from None

def group_set_auth(data):
    if not isinstance(data, dict) or not data.get('access_token') or not data.get('refresh_token') or not data.get('user', {}).get('id'):
        raise GroupError('Giriş oturumu alınamadı.')
    s.group_auth = dict(access=data['access_token'], refresh=data['refresh_token'],
                        uid=data['user']['id'], expiry=time.time()+int(data.get('expires_in',3600)))

def group_token():
    auth = s.get('group_auth')
    if not auth: raise GroupError('Önce hesabına giriş yap.')
    if time.time() >= auth['expiry']-60:
        try:
            data=group_request('/auth/v1/token?grant_type=refresh_token', method='POST', body={'refresh_token':auth['refresh']})
            group_set_auth(data)
        except GroupHTTPError as exc:
            if exc.status in (400,401,403):
                s.pop('group_auth',None)
                raise GroupError('Giriş oturumun sona erdi. Lobiye dönüp yeniden giriş yap.') from None
            raise
    return s.group_auth['access']

def group_api(path, *, method='GET', body=None, minimal=False):
    return group_request('/rest/v1/'+path,method=method,body=body,token=group_token(),minimal=minimal)

def group_rpc(name, body):
    return group_api('rpc/'+name,method='POST',body=body)

def group_room_id(value):
    try: return str(_uuid.UUID(str(value).strip()))
    except (ValueError,TypeError,AttributeError): raise GroupError('Davet kodunu eksiksiz gir.') from None

def group_rooms():
    return group_api('study_rooms?'+_urlencode({'select':'id,name,invite_code,atmosphere,is_active','is_active':'eq.true','order':'created_at.desc'})) or []

def group_enter(room_id):
    if s.study_timer is not None:
        raise GroupError('Önce mevcut bireysel çalışma oturumunu bitir ve kaydet.')
    room_id=group_room_id(room_id)
    rows=group_api('study_rooms?'+_urlencode({'select':'id,name,invite_code,atmosphere','id':'eq.'+room_id,'is_active':'eq.true'})) or []
    if not rows: raise GroupError('Oda bulunamadı veya bu odaya erişimin yok.')
    room=rows[0]
    if room['atmosphere'] not in FOCUS_WORLDS: raise GroupError('Bu odanın atmosferi desteklenmiyor.')
    group_rpc('update_study_status',{'p_room_id':room_id,'p_status':'waiting','p_elapsed_seconds':0})
    s.group_active_room=room
    s.focus_world=room['atmosphere']; s.space_done=False
    go('Yıldızlı gece odası')

def group_sync(room, timer=None):
    status='waiting' if timer is None else ('studying' if timer['start'] is not None else 'paused')
    sec=max(0,int(elapsed(timer))) if timer else 0
    group_rpc('update_study_status',{'p_room_id':room['id'],'p_status':status,'p_elapsed_seconds':sec})

def group_save_session(room, record):
    try:
        group_api('study_sessions',method='POST',minimal=True,body={
            'room_id':room['id'],'user_id':s.group_auth['uid'],'subject':record['subject'],
            'topic':record['topic'],'duration_seconds':int(record['seconds'])})
        s.group_notice='Çalışma süren ortak veri tabanına kaydedildi.'
    except (GroupError,KeyError):
        s.group_notice='Çalışman bu oturuma kaydedildi; veri tabanı kaydı doğrulanamadı.'

def group_presence(member, now=None):
    try:
        seen=datetime.fromisoformat(str(member['last_seen']).replace('Z','+00:00'))
        age=((now or datetime.now(timezone.utc))-seen).total_seconds()
        return -60 <= age <= 40
    except (ValueError,TypeError,KeyError): return False

def group_clock_label(seconds):
    sec=max(0,int(seconds or 0))
    return f'{sec//3600:02d}:{sec//60%60:02d}:{sec%60:02d}'

def group_members_view(room):
    try:
        group_sync(room,s.study_timer)
        rows=group_api('room_members?'+_urlencode({'select':'user_id,display_name,status,elapsed_seconds,last_seen','room_id':'eq.'+room['id'],'order':'joined_at.asc'})) or []
        visible=[m for m in rows if group_presence(m)]
        labels={'waiting':'Hazır','studying':'Çalışıyor','paused':'Duraklatıldı','break':'Molada'}
        chips=[]
        for m in visible:
            name=_group_html.escape(str(m['display_name']))
            if m['user_id']==s.group_auth['uid']: name+=' (sen)'
            status=labels.get(m['status'],'Hazır')
            chips.append(f'<span class="cam-group-chip"><strong>{name}</strong> <small>{status} · {group_clock_label(m["elapsed_seconds"])}</small></span>')
        title=_group_html.escape(str(room['name']))
        st.markdown('<div class="cam-group-live"><div class="cam-group-title">'+title+' · '+str(len(visible))+' aktif</div><div class="cam-group-chips">'+''.join(chips)+'</div></div>',unsafe_allow_html=True)
        if s.get('group_notice'): st.caption(s.group_notice)
    except GroupError as exc:
        st.caption('Ortak oda: '+str(exc))

def group_login_error(exc):
    # Never expose raw server responses, credentials or tokens to the browser.
    if exc.status == 429 or exc.auth_code in ('over_request_rate_limit', 'over_email_send_rate_limit'):
        return 'Çok fazla giriş denemesi yapıldı. Birkaç dakika sonra tekrar dene.'
    if exc.auth_code == 'invalid_credentials':
        return 'Giriş bilgileri kabul edilmedi. Supabase’de oluşturulan e-posta ve şifreyi kontrol et.'
    if exc.auth_code == 'email_not_confirmed':
        return 'Giriş yapılamadı. Hesabın e-posta onayını yöneticiyle kontrol et.'
    if exc.auth_code == 'user_banned':
        return 'Girişe izin verilmedi. Hesap durumunu yöneticiyle kontrol et.'
    if exc.auth_code in ('email_provider_disabled', 'provider_disabled'):
        return 'E-posta ile giriş şu anda kullanılamıyor. Yönetici giriş ayarlarını kontrol etmeli.'
    if exc.status in (401, 403):
        return f'Giriş yetkilendirmesi başarısız (HTTP {exc.status}). Yönetici bağlantı ve hesap ayarlarını kontrol etmeli.'
    if exc.status >= 500:
        return 'Giriş sunucusu geçici olarak yanıt veremiyor. Daha sonra tekrar dene.'
    return f'Giriş tamamlanamadı (HTTP {exc.status}). Yönetici giriş kayıtlarını kontrol etmeli.'


def group_lobby():
    # Local styling only: the individual and shared full-screen rooms are untouched.
    st.markdown("""<style>
    .stApp [data-testid="stTextInput"] [data-baseweb="input"],
    .stApp [data-testid="stTextInput"] [data-baseweb="input"] > div,
    .stApp [data-testid="stTextInput"] input {
        background-color:#ffffff!important;color:#172541!important;
        color-scheme:light!important;
    }
    .stApp [data-testid="stTextInput"] input {
        -webkit-text-fill-color:#172541!important;caret-color:#172541!important;
        font-size:16px!important;min-height:44px;
    }
    .stApp [data-testid="stTextInput"] input::placeholder {
        color:#64748b!important;-webkit-text-fill-color:#64748b!important;opacity:1;
    }
    .stApp [data-testid="stTextInput"] input:-webkit-autofill {
        -webkit-box-shadow:0 0 0 1000px #ffffff inset!important;
        -webkit-text-fill-color:#172541!important;
    }
    .stApp [data-testid="stTextInput"] [data-baseweb="input"] button {
        background:#ffffff!important;color:#53647e!important;
    }
    .stApp [data-testid="stTextInput"] [data-baseweb="input"] button svg {color:#53647e!important;}
    .stApp [data-testid="stAlert"] [data-baseweb="notification"],
    .stApp [data-testid="stAlert"] [data-testid="stAlertContainer"] {
        background:#ffffff!important;color:#172541!important;
        border:1px solid #dce5f1!important;border-radius:12px;
    }
    .stApp [data-testid="stAlert"] p {color:#172541!important;}
    .stApp [data-testid="stAlert"]:has([data-testid="stAlertContentError"]),
    .stApp [data-testid="stAlert"]:has([data-testid="stAlertContentError"]) [data-baseweb="notification"] {
        background:#fff1f2!important;color:#9f1239!important;
    }
    .stApp [data-testid="stAlert"]:has([data-testid="stAlertContentError"]) p {color:#9f1239!important;}
    </style>""",unsafe_allow_html=True)
    st.markdown('### Birlikte çalış')
    st.caption('Arkadaşlarınla aynı dünyada, kendi ritminde çalış.')
    if st.button('Odaklanma dünyalarına dön',key='group_back',icon=':material/arrow_back:'): go('Odaklanma odası')
    try: group_config()
    except GroupError as exc:
        st.warning(str(exc)); return
    if not s.get('group_auth'):
        with st.form('group_login',clear_on_submit=True):
            st.markdown('**ÇAM Akademi hesabın**')
            email=st.text_input('E-posta',max_chars=254,placeholder='E-posta adresin')
            password=st.text_input('Şifre',type='password',placeholder='ÇAM Akademi şifren')
            submitted=st.form_submit_button('Giriş yap',use_container_width=True,type='primary')
        if submitted:
            try:
                if not email.strip() or not password: raise GroupError('E-posta ve şifreni gir.')
                group_set_auth(group_request('/auth/v1/token?grant_type=password',method='POST',body={'email':email.strip(),'password':password}))
                st.rerun()
            except GroupHTTPError as exc:
                st.error(group_login_error(exc))
            except GroupError as exc: st.error(str(exc))
        return
    if st.button('Hesaptan çık',key='group_logout'):
        try: group_request('/auth/v1/logout?scope=local',method='POST',token=group_token())
        except GroupError: pass
        for key in ('group_auth','group_active_room','group_notice','group_display_name','group_room_name','group_invite'):
            s.pop(key,None)
        st.rerun()
    if s.get('group_notice'): st.info(s.pop('group_notice'))
    if s.study_timer is not None: st.warning('Ortak odaya girmeden önce bireysel çalışma oturumunu bitir ve kaydet.')
    display=st.text_input('Odada görünen adın',key='group_display_name',max_chars=40,placeholder='Adın')
    worlds=list(FOCUS_WORLDS)
    with st.container(border=True):
        st.markdown('**Özel oda oluştur**')
        with st.form('group_create'):
            name=st.text_input('Oda adı',key='group_room_name',max_chars=80,placeholder='Örneğin Gece ekibi')
            world=st.selectbox('Atmosfer',worlds,format_func=lambda x:FOCUS_WORLDS[x][0])
            create=st.form_submit_button('Oda oluştur',use_container_width=True,type='primary',disabled=s.study_timer is not None)
        if create:
            try:
                if not display.strip() or not name.strip(): raise GroupError('Görünen adını ve oda adını gir.')
                room_id=group_rpc('create_study_room',{'p_name':name.strip(),'p_atmosphere':world,'p_display_name':display.strip()})
                s.group_notice='Odan oluşturuldu. Aşağıdaki davet kodunu arkadaşlarına gönderebilirsin.'
                st.rerun()
            except GroupError as exc: st.error(str(exc))
    with st.container(border=True):
        st.markdown('**Arkadaşının odasına katıl**')
        with st.form('group_join'):
            code=st.text_input('Davet kodu',key='group_invite',max_chars=64)
            join=st.form_submit_button('Katıl',use_container_width=True,disabled=s.study_timer is not None)
        if join:
            try:
                if not display.strip(): raise GroupError('Önce görünen adını yaz.')
                room_id=group_rpc('join_study_room',{'p_invite_code':group_room_id(code),'p_display_name':display.strip()})
                s.group_notice='Odaya katıldın. Aşağıdan çalışma odasına girebilirsin.'
                st.rerun()
            except GroupHTTPError as exc: st.error('Davet kodunu ve oda durumunu kontrol et. '+str(exc))
            except GroupError as exc: st.error(str(exc))
    st.markdown('**Odalarım**')
    try:
        rooms=group_rooms()
        if not rooms: st.caption('Henüz bir odan yok.')
        for room in rooms:
            with st.container(border=True):
                st.text(room['name'])
                st.caption(FOCUS_WORLDS.get(room['atmosphere'],('Bilinmeyen ortam',))[0]+' · Özel oda')
                st.caption('Davet kodu (kopyala ve arkadaşına gönder)')
                st.code(str(room['invite_code']),language=None)
                if st.button('Odaya gir',key='group_enter_'+room['id'],use_container_width=True,disabled=s.study_timer is not None):
                    group_enter(room['id'])
    except GroupError as exc: st.error(str(exc))
    st.caption('İlk ortak oda denemesi · Durumlar yaklaşık 10 saniyede bir yenilenir. Lobiye dönmek oda üyeliğini silmez.')


EXAM_SIMULATION_HTML = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>\n:root{color-scheme:dark;--ink:#e8eef7;--muted:#aab9cc;--line:#ffffff19;--mint:#b7e7d2;--paper:#f7f5ef;--dark:#14263b}*{box-sizing:border-box}html,body{margin:0;min-height:100%;font-family:Manrope,system-ui,-apple-system,sans-serif;background:#0c1420;color:var(--ink)}body{padding:0}button,select{font:inherit}button{cursor:pointer;touch-action:manipulation}button:disabled{cursor:default;opacity:.4}button:focus-visible,select:focus-visible{outline:3px solid #8fb9fa;outline-offset:3px}.shell:fullscreen{overflow:auto;width:100%;height:100%;border-radius:0;max-width:none}.shell{min-height:100vh;min-height:100dvh;padding:clamp(14px,3vw,36px);background:radial-gradient(ellipse at 86% 0%,#2b4154 0%,transparent 44%),linear-gradient(140deg,#101f2f,#0b111b 70%);border-radius:22px;max-width:1600px;margin:auto}.top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:22px}.brand{font-size:13px;font-weight:800;letter-spacing:.15em;color:#b4c8da}.brand span{font-weight:400;letter-spacing:.08em;color:#aab9cc}.quiet{color:var(--muted);font-size:12px}.btn{border:1px solid #8194ac55;color:var(--ink);background:#1b2a3c;border-radius:11px;padding:11px 15px;min-height:44px;font-weight:650;font-size:13px}.btn:hover:not(:disabled){background:#2a4056}.primary{background:var(--mint);border-color:var(--mint);color:#133227}.primary:hover:not(:disabled){background:#d5f5e7;color:#133227}.danger{border-color:#a46969;color:#ffd9d7}.hero{padding:clamp(24px,5vw,65px);border:1px solid var(--line);border-radius:24px;background:linear-gradient(120deg,#1c3446,#152334 70%);position:relative;overflow:hidden;min-height:270px}.hero:after{content:\'\';position:absolute;right:-45px;top:-75px;width:360px;height:360px;border:1px solid #9bbfd829;border-radius:50%;box-shadow:0 0 0 30px #9bbfd809,0 0 0 70px #9bbfd806;pointer-events:none}.hero>*{position:relative;z-index:1}.eyebrow{font-size:11px;letter-spacing:.19em;font-weight:750;color:#addacb;text-transform:uppercase}.hero h1{font-size:clamp(34px,7vw,66px);line-height:1.03;letter-spacing:-.065em;margin:15px 0}.hero p{color:#d0dce8;max-width:480px;line-height:1.6;font-size:15px}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:16px 0}.card{background:#142233;border:1px solid var(--line);border-radius:15px;padding:17px;min-width:0}.card b{font-size:22px;display:block;letter-spacing:-.04em}.card small{color:var(--muted);font-size:12px}.setup{display:flex;gap:12px;align-items:end;flex-wrap:wrap;margin-top:20px}.setup label{display:grid;gap:8px;flex:1;min-width:180px;color:#b9c7d8;font-size:12px}select{min-height:46px;background:#182b3e;border:1px solid #627d9166;border-radius:11px;color:#edf3fa;padding:10px}.setup .btn{min-height:46px;padding-inline:24px}.note{font-size:12px;color:var(--muted);line-height:1.6}.examtop{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:6px 0 16px}.clock{font-variant-numeric:tabular-nums;font-size:clamp(26px,4vw,40px);font-weight:700;letter-spacing:-.04em;color:#e8f3fa}.clock.warn{color:#ffb7a5}.clocklabel{font-size:10px;color:var(--muted);letter-spacing:.14em;text-transform:uppercase}.tools{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.bar{height:3px;background:#53677b45;border-radius:9px;overflow:hidden;margin:0 0 20px}.bar div{height:100%;background:#b7e7d2;transition:width .3s}.layout{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:18px;align-items:start}.book{background:var(--paper);color:#243342;border-radius:7px 15px 15px 7px;box-shadow:inset 5px 0 0 #d8d6cd,0 14px 50px #0004;padding:clamp(18px,3.5vw,44px);min-height:450px}.bookhead{display:flex;justify-content:space-between;gap:10px;border-bottom:1px solid #c8cbd0;padding-bottom:13px;align-items:center;color:#52606e;font-size:11px;letter-spacing:.11em;font-weight:700}.book h2{font-size:clamp(19px,2.6vw,25px);line-height:1.5;margin:24px 0 20px;font-weight:700;letter-spacing:-.02em;white-space:pre-wrap}.option{display:flex;gap:12px;align-items:center;width:100%;background:transparent;border:1px solid #c9cdd0;color:#223344;text-align:left;padding:11px 13px;border-radius:8px;margin:9px 0;min-height:48px;font-size:15px;line-height:1.45}.option:hover,.option[aria-pressed=true]{background:#e0eae4;border-color:#6b9480}.option[aria-pressed=true]{box-shadow:inset 0 0 0 1px #6b9480;font-weight:650}.letter{width:28px;height:28px;display:grid;place-items:center;border:1px solid #9fa9ad;border-radius:50%;flex-shrink:0;font-size:12px;font-weight:750}.option[aria-pressed=true] .letter{background:#355f4b;color:white;border-color:#355f4b}.booknav{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;margin-top:24px}.booknav .btn{background:#e5e7e3;color:#253c48;border-color:#b6c3c4}.booknav .btn:hover:not(:disabled){background:#ceded3}.optical{background:#142233;border:1px solid var(--line);border-radius:15px;padding:16px}.optical h3{margin:0 0 6px;font-size:16px}.legend{font-size:11px;color:var(--muted);line-height:1.6}.optrow{display:grid;grid-template-columns:28px repeat(5,1fr);gap:3px;align-items:center;padding:4px 0;border-bottom:1px solid #ffffff0b}.optrow.current{background:#829fb01a;border-radius:6px}.num,.bubble{min-height:33px;border:1px solid transparent;background:none;color:#c3d0de;padding:2px;font-size:11px;border-radius:6px}.num{font-weight:750}.num.flagged{color:#ffc77e}.num.current{background:#3b5368;color:#fff}.bubble{min-width:0;border-color:#73869b55;border-radius:50%;aspect-ratio:1;min-height:26px}.bubble.on{background:#b7e7d2;color:#17372a;border-color:#b7e7d2;font-weight:750}.bubble:hover,.num:hover{border-color:#b7e7d2}.finish{margin-top:16px;width:100%}.hidden{display:none!important}.report{max-width:1000px;margin:auto}.report h1{font-size:clamp(28px,5vw,46px);letter-spacing:-.055em;margin:14px 0}.report .cards{grid-template-columns:repeat(4,1fr)}.detail{background:#142233;border:1px solid var(--line);border-radius:13px;padding:14px;margin:10px 0;line-height:1.6}.detail summary{cursor:pointer;color:#e3ebf3;font-weight:650;font-size:14px}.detail p{color:#c2d0de;font-size:13px}.ok{color:#b7e7d2}.bad{color:#ffb7a5}.neutral{color:#b2c0d0}.reportbar{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0}.modal{border:1px solid #8095a955;border-radius:20px;background:#182b3e;color:#eef4fb;width:min(90vw,440px);padding:24px;box-shadow:0 25px 90px #0008}.modal::backdrop{background:#000a;backdrop-filter:blur(4px)}.modal h2{margin-top:0}.modal p{color:#c6d3e1;line-height:1.5}.modal div{display:flex;justify-content:flex-end;gap:8px;flex-wrap:wrap}.soundstate{font-size:11px;color:var(--muted);min-height:16px;margin:5px 0 0}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}@media(max-width:680px){.shell{padding:13px;border-radius:14px}.top{margin-bottom:15px}.hero{min-height:230px}.cards{gap:6px}.card{padding:12px 9px}.card b{font-size:19px}.card small{font-size:11px}.layout{grid-template-columns:1fr;gap:12px}.book{min-height:0;padding:19px 15px 21px}.book h2{margin:18px 0 16px}.optical{padding:12px}.optrow{grid-template-columns:36px repeat(5,minmax(0,1fr));gap:7px}.bubble{aspect-ratio:auto;height:36px;border-radius:8px}.num{min-height:36px}.report .cards{grid-template-columns:repeat(2,1fr)}.examtop{gap:8px}.tools .btn{padding:8px 10px;font-size:12px}.setup label{min-width:100%}.setup .btn{width:100%}.top .btn{font-size:12px}.booknav .btn{flex:1;padding:9px}.quiet{font-size:11px}}@media(prefers-reduced-motion:reduce){*{transition:none!important}}\n\n/* V031.1 — classroom photography, readable paper, continuous exam timer. */\n.shell{position:relative;isolation:isolate;background:linear-gradient(180deg,#0b152352 0%,#0b152318 23%,#0b15234a 43%,#0b1523e6 88%),var(--classroom-image,linear-gradient(120deg,#3e494c,#192b32));background-size:cover;background-position:center top;background-attachment:fixed;max-width:none;min-height:100vh;min-height:100dvh;border-radius:16px}\n.shell:fullscreen{background-attachment:local;background-position:center top;background-size:cover;}\n.top{background:#0e1c2ad9;border:1px solid #ffffff20;border-radius:14px;padding:10px 15px;margin-bottom:16px;backdrop-filter:blur(12px)}\n.hero{min-height:clamp(320px,47vh,550px);display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-end;background:linear-gradient(90deg,#0c1826e8 0%,#0c1826a3 34%,#0c18261a 75%),var(--classroom-image,linear-gradient(120deg,#3e494c,#192b32));background-size:cover;background-position:center;border:1px solid #ffffff28;box-shadow:0 18px 55px #0004}\n.hero:after{display:none}.hero p{margin-bottom:0;text-shadow:0 1px 5px #0009}.hero h1{color:#fff;text-shadow:0 2px 16px #0006}.hero .eyebrow{color:#d9e8de}\n#lobby .cards .card,.setup,.note,.soundstate{color:#e1e9ef}.setup{padding:15px;background:#101f2ce0;border:1px solid #ffffff18;border-radius:16px;backdrop-filter:blur(12px)}\n#lobby .note,.soundstate:not(:empty){background:#101f2cdb;padding:9px 13px;border-radius:10px}.soundstate:empty{display:none}\n.examtop{background:#102030e8;border:1px solid #ffffff26;padding:10px 16px;border-radius:14px;backdrop-filter:blur(14px);margin:0 0 10px}.bar{margin-bottom:12px;background:#132438a0}.scene-window{height:clamp(140px,22vh,240px);border-radius:14px;margin-bottom:14px;display:flex;align-items:flex-end;padding:14px;background:linear-gradient(0deg,#0b152367,transparent 38%),var(--classroom-image,linear-gradient(120deg,#3e494c,#192b32));background-size:cover;background-position:50% 44%;box-shadow:inset 0 0 0 1px #ffffff25}.scene-tag{background:#14232cbf;color:#fff;border:1px solid #ffffff25;border-radius:100px;padding:7px 12px;font-size:11px;letter-spacing:.09em;font-weight:650;backdrop-filter:blur(8px)}\n.layout{max-width:1200px;margin:auto;grid-template-columns:minmax(0,1fr) 260px;gap:14px}.book{min-height:0;background:#f9f7f0;box-shadow:inset 5px 0 0 #d8d6cd,0 18px 45px #0006}.optical{background:#142233f5;box-shadow:0 12px 35px #0005}.shell[data-phase="result"]{background:linear-gradient(145deg,#14263b,#0c1420)}\n.shell.view-room .scene-window{height:clamp(300px,66vh,900px);background-position:center;}.shell.view-room .layout{display:none}.shell.view-room .scene-tag{letter-spacing:.04em}.view-room .examtop{position:sticky;top:0;z-index:5}\n@media(max-width:680px){.shell{padding:10px;background-attachment:scroll;background-position:50% 0;background-size:auto 100vh}.top{padding:8px 10px;margin-bottom:10px}.hero{min-height:330px;padding:22px 17px;background-position:60% center;background-image:linear-gradient(0deg,#0c1826ec 0%,#0c18269c 34%,transparent 95%),var(--classroom-image,linear-gradient(120deg,#3e494c,#192b32))}.hero h1{font-size:38px}.hero p{font-size:13px}.setup{padding:12px}.examtop{padding:10px}.scene-window{height:154px;margin-bottom:12px;background-position:50% 38%;padding:9px}.layout{grid-template-columns:1fr}.shell.view-room .scene-window{height:clamp(260px,62vh,650px);background-position:55% center}.book{padding:19px 15px}.tools{gap:5px}.tools .btn{min-height:44px}.shell.view-room .examtop{position:sticky;top:0}}\n</style></head><body><main class="shell" id="shell" data-phase="lobby" style="--classroom-image:url(\'__CAM_CLASSROOM__\')"><header class="top"><div class="brand">ÇAM <span> / SİMÜLASYON</span></div><button class="btn" id="fullscreen" type="button">Tam ekran</button></header>\n<section id="lobby"><div class="hero"><div class="eyebrow">Sınav provası · 01</div><h1>Sınav günü<br>bugün.</h1><p>Kitapçığını aç. Optik formunu doldur. Sınav salonunun doğal sesleri eşliğinde kendi ritmini bul.</p></div><div class="cards"><div class="card"><b>10</b><small>Özgün demo soru</small></div><div class="card"><b>15 dk.</b><small>Kesintisiz süre</small></div><div class="card"><b>5</b><small>Ders alanı</small></div></div><div class="setup"><label>Salon atmosferi<select id="atmosphere"><option value="room">Gerçek sınav salonu</option><option value="quiet">Sessiz salon</option><option value="off">Tam sessizlik</option></select></label><button class="btn" id="preview">Sesi önizle</button><button class="btn primary" id="start">Sınavı başlat</button></div><p class="soundstate" id="previewStatus" role="status"></p><p class="note">Bu bir mini prova, resmî KPSS denemesi değildir. Süre durdurulamaz. Ses düzeyini cihazından ayarlayabilirsin. Sonuçlar bu ekranın oturumunda kalır; sayfayı yenileme.</p></section>\n<section id="exam" class="hidden"><div class="examtop"><div><div class="clocklabel">Kalan süre</div><div id="clock" class="clock" role="timer">15:00</div></div><div class="tools"><button id="roomView" class="btn" aria-pressed="false">Salona bak</button><button id="sound" class="btn" aria-pressed="false">Ses kapalı</button><button id="finishTop" class="btn danger">Sınavı bitir</button></div></div><div class="bar"><div id="timebar" style="width:100%"></div></div><div class="scene-window" role="img" aria-label="Sıraların arasından görülen sınav salonu"><span class="scene-tag">KLASİK SINAV SALONU · 01</span></div><div class="layout"><article class="book"><div class="bookhead"><span id="subject"></span><span id="questionNo"></span></div><h2 id="question"></h2><div id="options" role="group" aria-label="Cevap seçenekleri"></div><div class="booknav"><button id="prev" class="btn">← Önceki</button><button id="clear" class="btn">Temizle</button><button id="flag" class="btn" aria-pressed="false">İşaretle</button><button id="next" class="btn">Sonraki →</button></div></article><aside class="optical"><h3>Optik cevap formu</h3><div class="legend" id="progressText"></div><p class="legend">Yeşil: cevap · Sarı numara: tekrar bak</p><div id="optical"></div><button class="btn finish danger" id="finishBottom">Sınavı bitir</button></aside></div><p class="soundstate" id="soundStatus" role="status"></p></section>\n<section id="result" class="hidden report"><div class="eyebrow">Sınav raporu</div><h1>Provan tamamlandı.</h1><p id="reportIntro" class="note"></p><div class="cards" id="metrics"></div><div class="card" id="timing"></div><h3>Ders performansı</h3><div id="subjects"></div><h3>Soru incelemesi</h3><div id="review"></div><div class="reportbar"><button id="restart" class="btn primary">Yeni prova</button><button id="leaveFull" class="btn">Tam ekrandan çık</button></div><p class="note">Net hesabı: doğru − yanlış / 4. Bu mini deneme bir KPSS puanı tahmini üretmez.</p></section>\n<dialog class="modal" id="confirm"><h2>Sınavı bitirmek istiyor musun?</h2><p id="confirmText"></p><div><button id="cancel" class="btn">Devam et</button><button id="confirmEnd" class="btn primary">Bitir ve raporu gör</button></div></dialog></main>\n<script>\nconst questions=[["Türkçe", "“Kitap okumak, insanın yalnızca kelime dağarcığını değil, olaylara farklı açılardan bakma becerisini de geliştirir.” Bu cümlede vurgulanan düşünce hangisidir?", ["Kitap okumak yalnızca sözcük öğrenmeyi sağlar.", "Okuma, dil becerisi yanında düşünme biçimini de geliştirir.", "Farklı düşünceler okumayı gereksiz kılar.", "Kitaplar sadece bilgi aktarmak için yazılır.", "Her kitap aynı bakış açısını kazandırır."], 1, "Cümlede okumanın hem sözcük dağarcığına hem de bakış açısına katkısı belirtilir."], ["Türkçe", "Aşağıdaki cümlelerin hangisinde neden-sonuç ilişkisi vardır?", ["Erken kalkmak için alarm kurdu.", "Sınavı kazanırsa taşınacak.", "Yağmur şiddetlendiği için maç ertelendi.", "Ders çalışmak üzere odasına geçti.", "Akşam yürüyüşe çıkmayı düşünüyor."], 2, "Maçın ertelenmesinin nedeni yağmurun şiddetlenmesidir."], ["Matematik", "Bir ürünün fiyatı önce %20 artırılıyor, ardından yeni fiyat üzerinden %20 indiriliyor. Başlangıç fiyatı 500 TL ise son fiyat kaç TL olur?", ["460", "480", "500", "520", "540"], 1, "500 × 1,20 × 0,80 = 480 TL."], ["Matematik", "Üç ardışık pozitif tam sayının toplamı 72’dir. Bu sayılardan en büyüğü kaçtır?", ["22", "23", "24", "25", "26"], 3, "Ortanca sayı 72 / 3 = 24, en büyük sayı 25’tir."], ["Tarih", "Erzurum Kongresi’nde alınan kararlardan hangisi ulusal bağımsızlık anlayışını doğrudan yansıtır?", ["Manda ve himaye kabul edilemez.", "Saltanat kaldırılmıştır.", "Cumhuriyet ilan edilmiştir.", "Türk Medeni Kanunu kabul edilmiştir.", "Halifelik kaldırılmıştır."], 0, "Manda ve himayenin reddi ulusal bağımsızlık ilkesini gösterir. Diğerleri sonraki dönem gelişmeleridir."], ["Tarih", "Aşağıdaki gelişmelerden hangisi diğerlerinden önce gerçekleşmiştir?", ["Cumhuriyetin ilanı", "Saltanatın kaldırılması", "TBMM’nin açılması", "Halifeliğin kaldırılması", "Türk Medeni Kanunu’nun kabulü"], 2, "TBMM 23 Nisan 1920’de açılmış; diğer gelişmeler 1922 ve sonrasında gerçekleşmiştir."], ["Coğrafya", "Karadeniz kıyılarında yıllık yağışın yüksek olmasında aşağıdakilerden hangisi önemli rol oynar?", ["Çöllerin geniş yer kaplaması", "Denizden gelen nemli havanın kıyıya paralel dağlar boyunca yükselmesi", "Yıllık sıcaklık farkının çok yüksek olması", "Yazların tamamen kurak geçmesi", "Deniz etkisinin kıyıda hiç hissedilmemesi"], 1, "Nemli hava yamaç boyunca yükselip soğur; orografik yağış oluşur."], ["Coğrafya", "Aşağıdaki illerden hangisi Ege Denizi’ne kıyısı olan illerden biridir?", ["Konya", "Sivas", "Kayseri", "İzmir", "Erzurum"], 3, "İzmir, Ege Denizi kıyısında yer alır."], ["Vatandaşlık", "Türkiye Cumhuriyeti Anayasası’nın 9. maddesine göre yargı yetkisi kim tarafından kullanılır?", ["Bakanlıklar", "Siyasi partiler", "Belediyeler", "TBMM komisyonları", "Bağımsız ve tarafsız mahkemeler"], 4, "Yargı yetkisi Türk Milleti adına bağımsız ve tarafsız mahkemelerce kullanılır."], ["Vatandaşlık", "Aşağıdakilerden hangisi Türkiye Cumhuriyeti Anayasası’nda yer alan temel haklardan biridir?", ["Konut dokunulmazlığı", "Sınırsız kamu harcaması yetkisi", "Her kanunu tek başına çıkarma yetkisi", "Her mahkeme kararını kaldırma yetkisi", "Vergi oranlarını tek başına belirleme yetkisi"], 0, "Konut dokunulmazlığı Anayasa’nın 21. maddesinde düzenlenmiştir."]];\nconst $=id=>document.getElementById(id);const letters=\'ABCDE\';const duration=900000;let state=null,interval=null,phase=\'lobby\';\n// Original stereo sound design: filtered room tone, diffuse reflections and sparse spatial foley.\nclass RoomSound{\n constructor(){this.ctx=null;this.master=null;this.eventTimer=null;this.sources=[];this.mode=\'off\';this.generation=0;this.noises={};}\n noise(seconds){const c=this.ctx,b=c.createBuffer(1,Math.floor(c.sampleRate*seconds),c.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;return b;}\n filter(type,f,q=.7){let n=this.ctx.createBiquadFilter();n.type=type;n.frequency.value=f;n.Q.value=q;return n;}\n pan(value){if(this.ctx.createStereoPanner){let p=this.ctx.createStereoPanner();p.pan.value=value;return p;}return this.ctx.createGain();}\n async start(mode){await this.stop();if(mode===\'off\')return;const generation=++this.generation;const C=window.AudioContext||window.webkitAudioContext;if(!C)throw Error(\'Ses desteği yok\');const c=this.ctx=new C();this.mode=mode;try{await c.resume();}catch(e){await this.stop();throw e;}if(generation!==this.generation||c!==this.ctx)return;if(c.state!==\'running\'){await this.stop();throw Error(\'Ses başlatılamadı\');}\n let master=this.master=c.createGain(),comp=c.createDynamicsCompressor();comp.threshold.value=-22;comp.knee.value=20;comp.ratio.value=3;master.gain.setValueAtTime(0,c.currentTime);master.gain.linearRampToValueAtTime(.52,c.currentTime+1.5);master.connect(comp);comp.connect(c.destination);\n // Natural, low-level HVAC/room tone without a musical pitch or repetitive pulse.\n for(const [hz,p,g] of [[140,-.45,.037],[340,.48,.019]]){let src=c.createBufferSource();src.buffer=this.noise(13.7+Math.random()*5);src.loop=true;let lo=this.filter(\'lowpass\',hz),hi=this.filter(\'highpass\',45),gain=c.createGain(),pan=this.pan(p);gain.gain.value=g;src.connect(lo).connect(hi).connect(gain).connect(pan).connect(master);src.start();this.sources.push(src);}\n // Soft, diffuse room reflections, stereo impulse response generated from scratch.\n let ir=c.createBuffer(2,Math.floor(c.sampleRate*.85),c.sampleRate);for(let ch=0;ch<2;ch++){let d=ir.getChannelData(ch),last=0;for(let i=0;i<d.length;i++){last=.73*last+.27*(Math.random()*2-1);d[i]=last*Math.pow(1-i/d.length,3)*.19;}}this.reverb=c.createConvolver();this.reverb.buffer=ir;let wet=c.createGain();wet.gain.value=.19;this.reverb.connect(wet).connect(master);\n this.noises={paper:this.noise(3),pencil:this.noise(3),chair:this.noise(2)};if(mode===\'room\')this.schedule(generation,1.6);\n }\n schedule(generation,seconds){this.eventTimer=setTimeout(()=>{if(generation!==this.generation||!this.ctx||this.mode!==\'room\')return;let r=Math.random();this.foley(r<.48?\'paper\':r<.85?\'pencil\':\'chair\');this.schedule(generation,7+Math.random()*13);},seconds*1000);}\n foley(kind){const c=this.ctx;if(!c||c.state!==\'running\')return;let t=c.currentTime+.025,d=kind===\'paper\'?.55+Math.random()*.65:kind===\'pencil\'?.75+Math.random()*.95:.38+Math.random()*.3;let src=c.createBufferSource();src.buffer=this.noises[kind];let bp=this.filter(\'bandpass\',kind===\'paper\'?1350:kind===\'pencil\'?2400:340,kind===\'chair\'?1.25:.8),low=this.filter(\'lowpass\',kind===\'chair\'?900:3100),g=c.createGain(),p=this.pan((Math.random()-.5)*1.55);let peak=(kind===\'paper\'?.075:kind===\'pencil\'?.045:.060)*(.55+Math.random()*.45);g.gain.setValueAtTime(0,t);for(let i=1;i<=14;i++){let x=i/15;let shape=Math.sin(Math.PI*x)**1.3*(.25+.75*Math.random());g.gain.linearRampToValueAtTime(peak*shape,t+d*x);}g.gain.linearRampToValueAtTime(0,t+d);src.connect(bp).connect(low).connect(g).connect(p);p.connect(this.master);g.connect(this.reverb);src.start(t,Math.random()*.25,d);src.onended=()=>{try{src.disconnect();bp.disconnect();low.disconnect();g.disconnect();p.disconnect();}catch(e){}};}\n async stop(){this.generation++;clearTimeout(this.eventTimer);this.eventTimer=null;let c=this.ctx;this.ctx=null;this.mode=\'off\';this.sources=[];if(c&&c.state!==\'closed\'){try{await c.close();}catch(e){}}}\n}\nconst audio=new RoomSound();let audioBusy=false;async function toggleAudio(mode,status,button){if(audioBusy)return;audioBusy=true;button.disabled=true;try{if(audio.ctx||mode===\'off\'){await audio.stop();status.textContent=\'\';}else{await audio.start(mode);status.textContent=mode===\'room\'?\'Salon atmosferi açık · düşük ses düzeyi önerilir.\':\'Hafif salon ambiyansı açık.\';}}catch(e){status.textContent=\'Ses başlatılamadı. Cihazın ses ayarını kontrol edip yeniden dene.\';}finally{audioBusy=false;button.disabled=false;syncSound();}}\nfunction syncSound(){const on=!!audio.ctx&&audio.ctx.state===\'running\';$(\'sound\').textContent=on?\'Ses açık\':\'Ses kapalı\';$(\'sound\').setAttribute(\'aria-pressed\',String(on));$(\'preview\').textContent=on?\'Sesi durdur\':\'Sesi önizle\';}\n$(\'preview\').onclick=()=>toggleAudio($(\'atmosphere\').value,$(\'previewStatus\'),$(\'preview\'));$(\'atmosphere\').onchange=async()=>{await audio.stop();syncSound();$(\'previewStatus\').textContent=\'\';};$(\'sound\').onclick=()=>toggleAudio(state.mode===\'off\'?\'room\':state.mode,$(\'soundStatus\'),$(\'sound\'));\nfunction setRoomView(on){$(\'shell\').classList.toggle(\'view-room\',on);$(\'roomView\').textContent=on?\'Kitapçığa dön\':\'Salona bak\';$(\'roomView\').setAttribute(\'aria-pressed\',String(on));if(on)window.scrollTo(0,0);}\n$(\'roomView\').onclick=()=>{if(guard())setRoomView(!$(\'shell\').classList.contains(\'view-room\'));};\nfunction screen(name){phase=name;$(\'shell\').dataset.phase=name;setRoomView(false);for(const id of [\'lobby\',\'exam\',\'result\'])$(id).classList.toggle(\'hidden\',id!==name);window.scrollTo(0,0);}\nfunction now(){return Date.now();}function remaining(){return Math.max(0,state.deadline-now());}function clockText(ms){let sec=Math.max(0,Math.ceil(ms/1000));return `${Math.floor(sec/60).toString().padStart(2,\'0\')}:${(sec%60).toString().padStart(2,\'0\')}`;}\nfunction tick(){if(phase!==\'exam\')return;let left=remaining();$(\'clock\').textContent=clockText(left);$(\'clock\').classList.toggle(\'warn\',left<=120000);$(\'timebar\').style.width=100*left/duration+\'%\';if(left<=0)finish(true);}\nfunction accrue(){if(!state||phase!==\'exam\')return;let end=Math.min(now(),state.deadline);state.spent[state.index]+=Math.max(0,end-state.entered);state.entered=end;}\nfunction guard(){if(phase!==\'exam\')return false;if(remaining()<=0){finish(true);return false;}return true;}\nfunction select(i,a){if(!guard())return;state.answers[i]=a;render();}\nfunction move(i){if(!guard()||i<0||i>=questions.length)return;accrue();state.index=i;state.entered=now();render();}\nfunction make(tag,text,cls){let e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;}\nfunction render(){let i=state.index,q=questions[i];$(\'subject\').textContent=q[0].toLocaleUpperCase(\'tr\');$(\'questionNo\').textContent=`SORU ${i+1} / ${questions.length}`;$(\'question\').textContent=q[1];$(\'options\').replaceChildren();q[2].forEach((v,j)=>{let b=make(\'button\',undefined,\'option\');b.type=\'button\';b.setAttribute(\'aria-pressed\',String(state.answers[i]===j));b.append(make(\'span\',letters[j],\'letter\'),make(\'span\',v));b.onclick=()=>select(i,j);$(\'options\').append(b);});$(\'prev\').disabled=i===0;$(\'next\').disabled=i===questions.length-1;$(\'clear\').disabled=state.answers[i]===null;$(\'flag\').textContent=state.flags[i]?\'İşareti kaldır\':\'İşaretle\';$(\'flag\').setAttribute(\'aria-pressed\',String(state.flags[i]));$(\'progressText\').textContent=`${state.answers.filter(v=>v!==null).length}/${questions.length} cevaplandı · ${state.flags.filter(Boolean).length} işaretli`;$(\'optical\').replaceChildren();questions.forEach((_,k)=>{let row=make(\'div\',undefined,\'optrow\'+(i===k?\' current\':\'\'));let n=make(\'button\',String(k+1)+(state.flags[k]?\' ⚑\':\'\'),\'num\'+(state.flags[k]?\' flagged\':\'\')+(i===k?\' current\':\'\'));n.setAttribute(\'aria-label\',`${k+1}. soruya git${state.flags[k]?\', işaretli\':\'\'}`);n.onclick=()=>move(k);row.append(n);for(let j=0;j<5;j++){let b=make(\'button\',letters[j],\'bubble\'+(state.answers[k]===j?\' on\':\'\'));b.setAttribute(\'aria-label\',`${k+1}. soru ${letters[j]} seçeneği`);b.setAttribute(\'aria-pressed\',String(state.answers[k]===j));b.onclick=()=>select(k,j);row.append(b);}$(\'optical\').append(row);});}\n$(\'prev\').onclick=()=>move(state.index-1);$(\'next\').onclick=()=>move(state.index+1);$(\'clear\').onclick=()=>select(state.index,null);$(\'flag\').onclick=()=>{if(guard()){state.flags[state.index]=!state.flags[state.index];render();}};\n$(\'start\').onclick=async()=>{if(phase!==\'lobby\'||audioBusy)return;$(\'start\').disabled=true;let mode=$(\'atmosphere\').value,t=now();state={index:0,answers:questions.map(()=>null),flags:questions.map(()=>false),spent:questions.map(()=>0),started:t,deadline:t+duration,entered:t,mode};screen(\'exam\');render();tick();interval=setInterval(tick,250);try{if(audio.mode!==mode||!audio.ctx){if(mode===\'off\')await audio.stop();else await audio.start(mode);}}catch(e){$(\'soundStatus\').textContent=\'Ses başlatılamadı; Ses kapalı düğmesinden tekrar deneyebilirsin.\';}finally{syncSound();$(\'start\').disabled=false;}};\nfunction askFinish(){if(!guard())return;$(\'confirmText\').textContent=`${state.answers.filter(v=>v===null).length} boş sorunuz var. Bitirdiğinizde cevaplar değiştirilemez.`;$(\'confirm\').showModal();}$(\'finishTop\').onclick=askFinish;$(\'finishBottom\').onclick=askFinish;$(\'cancel\').onclick=()=>$(\'confirm\').close();$(\'confirmEnd\').onclick=()=>finish(false);\nfunction finish(expired){if(phase!==\'exam\')return;accrue();clearInterval(interval);interval=null;if($(\'confirm\').open)$(\'confirm\').close();audio.stop();syncSound();let correct=0,wrong=0,blank=0,subjects={};questions.forEach((q,i)=>{let sub=subjects[q[0]]??={c:0,w:0,b:0};if(state.answers[i]===null){blank++;sub.b++;}else if(state.answers[i]===q[3]){correct++;sub.c++;}else{wrong++;sub.w++;}});screen(\'result\');$(\'reportIntro\').textContent=expired?\'Süren doldu. Cevapların otomatik olarak değerlendirildi.\':\'Sınavı kendi isteğinle tamamladın.\';$(\'metrics\').replaceChildren();for(const [label,value] of [[\'Doğru\',correct],[\'Yanlış\',wrong],[\'Boş\',blank],[\'Net\',(correct-wrong/4).toLocaleString(\'tr-TR\',{maximumFractionDigits:2})]]){let c=make(\'div\',undefined,\'card\');c.append(make(\'b\',String(value)),make(\'small\',label));$(\'metrics\').append(c);}let used=Math.min(duration,Math.max(0,now()-state.started));let slow=state.spent.map((v,i)=>[v,i]).sort((a,b)=>b[0]-a[0]).slice(0,3);$(\'timing\').replaceChildren(make(\'b\',`Kullanılan süre: ${clockText(used)}`),make(\'p\',`En uzun süre açık kalan sorular: ${slow.filter(v=>v[0]>0).map(v=>`${v[1]+1}. soru (${Math.round(v[0]/1000)} sn)`).join(\' · \')||\'—\'}`,\'note\'),make(\'small\',\'Soru ekranında geçirilen süre; düşünme süresinin yaklaşık göstergesidir.\'));$(\'subjects\').replaceChildren();for(const [name,v] of Object.entries(subjects))$(\'subjects\').append(make(\'div\',`${name} · ${v.c} doğru / ${v.w} yanlış / ${v.b} boş`,\'detail\'));$(\'review\').replaceChildren();questions.forEach((q,i)=>{let a=state.answers[i],status=a===null?\'Boş\':a===q[3]?\'Doğru\':\'Yanlış\',d=make(\'details\',undefined,\'detail\');d.append(make(\'summary\',`${i+1}. ${q[0]} · ${status}`,a===null?\'neutral\':a===q[3]?\'ok\':\'bad\'),make(\'p\',q[1]),make(\'p\',`Cevabın: ${a===null?\'—\':letters[a]+\') \'+q[2][a]}`),make(\'p\',`Doğru cevap: ${letters[q[3]]}) ${q[2][q[3]]}`),make(\'p\',q[4]));$(\'review\').append(d);});}\n$(\'restart\').onclick=()=>{audio.stop();state=null;syncSound();$(\'previewStatus\').textContent=\'\';$(\'soundStatus\').textContent=\'\';screen(\'lobby\');};\nasync function toggleFull(){try{if(document.fullscreenElement){await document.exitFullscreen();}else if($(\'shell\').requestFullscreen){await $(\'shell\').requestFullscreen();}else{throw Error(\'unsupported\');}}catch(e){const text=\'Tarayıcı tam ekranı desteklemiyor. Bu görünümde devam edebilirsin.\';if(phase===\'lobby\')$(\'previewStatus\').textContent=text;else if(phase===\'exam\')$(\'soundStatus\').textContent=text;else $(\'reportIntro\').textContent=text;}}\n$(\'fullscreen\').onclick=toggleFull;$(\'leaveFull\').onclick=()=>{if(document.fullscreenElement)document.exitFullscreen();};document.addEventListener(\'fullscreenchange\',()=>{$(\'fullscreen\').textContent=document.fullscreenElement?\'Tam ekrandan çık\':\'Tam ekran\';});document.addEventListener(\'visibilitychange\',()=>{if(phase===\'exam\')tick();});window.addEventListener(\'pagehide\',()=>{audio.stop();clearInterval(interval);});\n</script></body></html>\n'

# V031.1 — classroom scene; exam, Supabase and focus timers preserved.
# V032 — ÇAM Zaman Makinesi. Independent cinematic history prototype.
HISTORY_HTML = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>ÇAM Zaman Makinesi</title><style>\n:root{color-scheme:dark;--gold:#e9c89b;--muted:#c6c2b9;--line:#ffffff25;--dark:#111713}*{box-sizing:border-box}html,body{margin:0;background:#121715;color:#f8f3e8;font-family:Manrope,system-ui,sans-serif}button,input{font:inherit}button{cursor:pointer;touch-action:manipulation;color:inherit;min-height:44px}button:focus-visible,a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}button:disabled{opacity:.4;cursor:default}.stage{isolation:isolate;position:relative;min-height:740px;display:flex;flex-direction:column;overflow:hidden;border-radius:20px;background:#182220}.stage:fullscreen{width:100%;height:100%;min-height:0;border-radius:0;overflow:auto}.visual{position:absolute;z-index:-2;inset:0;background-size:cover;background-position:center;transition:opacity .65s ease;opacity:1}.visual:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#101613c7 0%,#11181412 30%,#11181408 43%,#111814cf 74%,#111814 100%),linear-gradient(90deg,#0b100f55,transparent 75%)}.top{padding:20px 24px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:9px}.mark{font-weight:750;letter-spacing:.19em;font-size:11px;text-transform:uppercase;color:#f4e7d4}.mark b{color:var(--gold);font-size:15px;letter-spacing:.03em}.actions{display:flex;gap:7px;flex-wrap:wrap}.ghost,.main,.choice{border:1px solid var(--line);border-radius:9px;background:#141a17cc;padding:10px 14px;backdrop-filter:blur(12px);font-size:13px;font-weight:600}.ghost:hover,.choice:hover{background:#38433a}.main{background:#ebd3ae;color:#252419;border:1px solid #ebd3ae;font-weight:750}.main:hover{background:#f7e4c7}.hero{display:flex;flex:1;flex-direction:column;justify-content:flex-end;max-width:900px;padding:clamp(24px,5vw,72px);padding-bottom:26px;min-height:490px}.eyebrow{color:var(--gold);letter-spacing:.22em;font-size:11px;font-weight:800;text-transform:uppercase}.hero h1{font:500 clamp(43px,7.5vw,88px)/1.04 Georgia,serif;letter-spacing:-.045em;margin:15px 0}.hero p{font-size:clamp(15px,2vw,18px);line-height:1.6;max-width:570px;color:#efeadf}.badges{display:flex;gap:12px;flex-wrap:wrap;font-size:12px;color:var(--muted);margin:12px 0 22px}.hero .main{align-self:flex-start;padding:15px 24px}.bottom{padding:10px clamp(20px,4vw,48px) 25px;color:#d0c9bd;font-size:11px;line-height:1.6}.scene{display:flex;flex:1;flex-direction:column;justify-content:flex-end;padding:20px clamp(20px,4vw,56px) 26px;min-height:570px}.space{flex:1;min-height:205px}.scene h2{font:500 clamp(32px,5.5vw,62px)/1.08 Georgia,serif;margin:9px 0;letter-spacing:-.04em}.subtitle{background:#101612c9;backdrop-filter:blur(10px);border:1px solid var(--line);padding:14px 17px;border-radius:12px;line-height:1.55;font-size:clamp(14px,1.8vw,17px);max-width:900px;margin:8px 0 14px;min-height:77px}.note{border-left:2px solid var(--gold);padding:5px 11px;color:#f0d7b7;font-size:13px;line-height:1.5;margin:0 0 17px}.timeline{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;margin:4px 0 15px}.chapter{padding:10px 8px;text-align:left;background:#121914d9;border:1px solid #fff2;border-radius:8px;font-size:12px;min-height:62px}.chapter span{display:block;color:#bcb9ae;font-size:10px;margin-bottom:4px}.chapter[aria-current=true]{border-color:#e9c89b;background:#3e3929}.control{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}.controls{display:flex;gap:7px;flex-wrap:wrap}.status{font-size:11px;color:#e3cfae;margin:6px 0;min-height:15px}.hidden{display:none!important}.quiz{padding:20px clamp(20px,4vw,56px) 40px;max-width:900px;width:100%;margin:auto;background:#151c16eb;border:1px solid var(--line);border-radius:18px}.quiz h2{font:500 clamp(30px,5vw,50px) Georgia,serif;margin:8px 0}.quiz h3{font-size:19px;line-height:1.5}.choice{display:block;width:100%;text-align:left;margin:9px 0;line-height:1.45}.choice.correct{border-color:#a4d9aa;background:#284733}.choice.wrong{border-color:#df9c88;background:#502e29}.feedback{font-size:14px;line-height:1.6;color:#e9d7b8}.sources a{color:#e9c89b;display:inline-block;margin:6px 12px 0 0}.sources{font-size:12px}.switches{display:flex;gap:8px;flex-wrap:wrap}.switches button[aria-pressed=true]{border-color:#e9c89b;color:#f9d6a1}.dim{font-size:12px;color:#d5cbbd}.stage:fullscreen .scene{flex:1;min-height:0}.stage:fullscreen .hero{min-height:0}.stage:fullscreen .quiz{margin:auto}.stage:fullscreen .bottom{padding-bottom:max(20px,env(safe-area-inset-bottom))}@media(max-width:600px){.stage{min-height:690px;border-radius:12px}.top{padding:12px;align-items:flex-start}.mark{font-size:10px;line-height:1.8}.actions{gap:5px}.ghost,.main{padding:9px 11px;font-size:12px}.hero{min-height:470px;padding:18px}.hero h1{font-size:45px}.scene{min-height:550px;padding:12px}.space{min-height:150px}.subtitle{min-height:0;padding:12px}.timeline{gap:4px}.chapter{font-size:11px;padding:7px 6px;min-height:57px}.controls{gap:5px}.bottom{padding:10px 12px 18px}.control{gap:6px}.quiz{padding:18px 14px}.visual{background-position:53% center}.stage:fullscreen .space{min-height:100px}.stage:fullscreen .scene{min-height:520px}}@media(prefers-reduced-motion:reduce){.visual{transition:none}} \n</style></head><body><main class="stage" id="stage"><div class="visual" id="visual" aria-hidden="true"></div><header class="top"><div class="mark"><b>ÇAM</b> / ZAMAN MAKİNESİ</div><div class="actions"><button class="ghost" id="full">Tam ekran</button><button class="ghost hidden" id="exit">Yolculuktan çık</button></div></header>\n<section class="hero" id="lobby"><div class="eyebrow">Tarih arşivi · Bölüm 01</div><h1>İstanbul\'un<br>Fethi</h1><p>1452\'den 29 Mayıs 1453\'e. Boğazın kıyılarından tarihi surlara uzanan, sesli ve görsel bir tarih yolculuğu.</p><div class="badges"><span>3 sahne</span><span>Türkçe anlatım</span><span>Mini sınav</span></div><button class="main" id="start">Yolculuğu başlat →</button><p class="dim">Anlatım cihazının Türkçe sesine bağlıdır. Altyazılar her zaman kullanılabilir.</p></section>\n<section class="scene hidden" id="scene"><div class="space"></div><div class="eyebrow" id="date"></div><h2 id="title"></h2><p class="subtitle" id="caption" aria-live="polite"></p><p class="note" id="note"></p><div class="timeline" id="timeline" aria-label="Tarih çizelgesi"></div><div class="control"><div class="switches"><button class="ghost" id="voice" aria-pressed="true">Anlatım: Açık</button><button class="ghost" id="amb" aria-pressed="false">Ambiyans: Kapalı</button><button class="ghost" id="sub" aria-pressed="true">Altyazı: Açık</button><button class="ghost" id="replay">Yeniden dinle</button></div><div class="controls"><button class="ghost" id="prev">← Önceki</button><button class="main" id="next">Sonraki →</button></div></div><div class="status" id="status" role="status"></div></section>\n<section class="quiz hidden" id="quiz"><div class="eyebrow">Yolculuk sonu · Bilgini sına</div><h2 id="quizTitle">Kısa bir tekrar</h2><p class="dim" id="qCount"></p><h3 id="question"></h3><div id="choices"></div><p class="feedback" id="feedback" aria-live="polite"></p><button class="main hidden" id="qNext">Devam →</button><button class="ghost" id="restart">Sahnelere dön</button></section>\n<footer class="bottom"><div>Görseller yapay zekâ ile üretilmiş temsili tarihsel canlandırmalardır; arşiv fotoğrafı veya kesin mimari rekonstrüksiyon değildir.</div><details class="sources"><summary>Bilgi kaynakları</summary><a target="_blank" rel="noopener noreferrer" href="https://ttk.gov.tr/istanbulun-fethi/">Türk Tarih Kurumu</a><a target="_blank" rel="noopener noreferrer" href="https://islamansiklopedisi.org.tr/rumelihisari">TDV · Rumelihisarı</a><a target="_blank" rel="noopener noreferrer" href="https://islamansiklopedisi.org.tr/istanbul">TDV · İstanbul</a><a target="_blank" rel="noopener noreferrer" href="https://ogmmateryal.eba.gov.tr/panel/upload/etkilesimli/kitap/defterim/10/tarih/files/basic-html/page209.html">MEB · Tarih 10</a></details></footer></main>\n<script>\n\'use strict\';const $=id=>document.getElementById(id);const scenes=[{date:\'1452 · Boğaz\',title:\'Fethe hazırlık\',short:\'Rumeli Hisarı\',image:\'__CAM_HISAR__\',text:\'İstanbul, Osmanlı Devleti’nin Anadolu ve Rumeli toprakları arasında önemli bir konumdaydı. Sultan İkinci Mehmed, fetih hazırlıkları kapsamında 1452 yılında Boğaz’ın Avrupa yakasına Rumeli Hisarı’nı yaptırdı. Hisar, Boğaz’dan geçişleri denetlemek ve Bizans’a kuzeyden ulaşabilecek yardımı sınırlamak için önemliydi.\',note:\'KPSS notu: Rumeli Hisarı — 1452, II. Mehmed.\'},{date:\'6–22 Nisan 1453 · İstanbul\',title:\'Kuşatma günleri\',short:\'Surlar ve Haliç\',image:\'__CAM_WALLS__\',text:\'İstanbul kuşatması 6 Nisan 1453’te başladı. Şehrin güçlü surları ve Haliç’in savunması kuşatmanın seyrini belirleyen başlıca unsurlardı. 21 Nisan’ı 22 Nisan’a bağlayan gece Osmanlı gemilerinin karadan Haliç’e geçirilmesi, kuşatmanın dikkat çekici gelişmelerinden biri oldu.\',note:\'KPSS notu: 6 Nisan kuşatmanın başlangıcı; 21–22 Nisan gemilerin Haliç’e geçirilmesi.\'},{date:\'29 Mayıs 1453 · İstanbul\',title:\'Bir dönemin sonu\',short:\'Fetih ve sonuçları\',image:\'__CAM_CITY__\',text:\'29 Mayıs 1453’te İstanbul Osmanlı hâkimiyetine girdi. Bizans İmparatorluğu sona erdi. Şehir, Osmanlı Devleti’nin başkenti hâline geldi ve sonraki yüzyıllarda siyasi, ticari ve kültürel bir merkez olarak gelişti. Fetih, geleneksel tarih çağları sınıflandırmasında Orta Çağ’ın sonu ve Yeni Çağ’ın başlangıcı kabul edilir.\',note:\'KPSS notu: 29 Mayıs 1453 — Bizans’ın sonu ve Osmanlı’nın yeni başkenti.\'}];\nconst questions=[{q:\'Rumeli Hisarı hangi yılda yaptırıldı?\',a:[\'1451\',\'1452\',\'1453\',\'1454\'],ok:1,why:\'Rumeli Hisarı 1452’de II. Mehmed tarafından yaptırıldı.\'},{q:\'İstanbul kuşatması hangi tarihte başladı?\',a:[\'6 Nisan 1453\',\'23 Nisan 1453\',\'29 Mayıs 1453\',\'6 Nisan 1452\'],ok:0,why:\'Kuşatmanın başlangıcı 6 Nisan 1453’tür.\'},{q:\'İstanbul’un fethi hangi devletin sona ermesine yol açtı?\',a:[\'Memlük Devleti\',\'Anadolu Selçuklu Devleti\',\'Bizans İmparatorluğu\',\'Safevî Devleti\'],ok:2,why:\'29 Mayıs 1453’te Bizans İmparatorluğu sona erdi.\'}];\nlet index=0,mode=\'lobby\',voiceOn=true,ambOn=false,subOn=true,token=0,utterance=null,ctx=null,source=null,mod=null,vol=null,qi=0,score=0,answered=false;\nfunction setImage(uri){$(\'visual\').style.backgroundImage=\'url("\'+uri+\'")\';}setImage(scenes[2].image);\nfunction show(m){mode=m;for(const id of [\'lobby\',\'scene\',\'quiz\'])$(id).classList.toggle(\'hidden\',id!==m);$(\'exit\').classList.toggle(\'hidden\',m===\'lobby\');}\nfunction updateFull(){$(\'full\').textContent=document.fullscreenElement?\'Tam ekrandan çık\':\'Tam ekran\';}function fullscreen(){if(document.fullscreenElement){document.exitFullscreen?.().catch(()=>{});return;}if($(\'stage\').requestFullscreen){$(\'stage\').requestFullscreen().catch(()=>{$(\'status\').textContent=\'Tam ekran tarayıcı tarafından engellendi; normal görünümde devam edebilirsin.\';});}else{$(\'status\').textContent=\'Bu cihazda tarayıcı tam ekranı desteklemiyor.\';}}document.addEventListener(\'fullscreenchange\',updateFull);$(\'full\').onclick=fullscreen;\nfunction stopVoice(){token++;if(\'speechSynthesis\'in window)window.speechSynthesis.cancel();utterance=null;}\nfunction narrate(){stopVoice();if(!voiceOn||mode!==\'scene\')return;const my=token;if(!(\'speechSynthesis\'in window)||!(\'SpeechSynthesisUtterance\'in window)){$(\'status\').textContent=\'Sesli anlatım bu tarayıcıda desteklenmiyor. Altyazı ile devam edebilirsin.\';return;}const synth=window.speechSynthesis;const voices=synth.getVoices().filter(v=>/^tr(?:[-_]|$)/i.test(v.lang));const u=new SpeechSynthesisUtterance(scenes[index].text);u.lang=\'tr-TR\';u.rate=.88;u.pitch=.92;u.volume=1;if(voices.length)u.voice=voices.find(v=>/natural|neural|premium|enhanced/i.test(v.name))||voices.find(v=>v.default)||voices[0];else{$(\'status\').textContent=\'Türkçe ses bulunamadı; cihaz varsayılan sesini deneyebilir. Altyazı her zaman hazır.\';}u.onstart=()=>{if(my===token)$(\'status\').textContent=\'Anlatılıyor…\';};u.onend=()=>{if(my===token){$(\'status\').textContent=\'Anlatım tamamlandı.\';utterance=null;}};u.onerror=()=>{if(my===token)$(\'status\').textContent=\'Ses başlatılamadı. Türkçe cihaz sesini kontrol et veya altyazıyı kullan.\';};utterance=u;try{synth.speak(u);}catch(e){$(\'status\').textContent=\'Ses başlatılamadı. Altyazı ile devam edebilirsin.\';}}\nasync function startAmb(){if(ctx)return;try{const AC=window.AudioContext||window.webkitAudioContext;if(!AC)throw Error(\'unsupported\');ctx=new AC();await ctx.resume();if(!ambOn||mode!==\'scene\'){stopAmb();return;}const seconds=8,len=ctx.sampleRate*seconds,buf=ctx.createBuffer(2,len,ctx.sampleRate);for(let c=0;c<2;c++){const data=buf.getChannelData(c);let last=0;for(let i=0;i<len;i++){last=(last+.021*(Math.random()*2-1))/1.021;data[i]=last*3.2;}}source=ctx.createBufferSource();source.buffer=buf;source.loop=true;const low=ctx.createBiquadFilter();low.type=\'lowpass\';low.frequency.value=650;const high=ctx.createBiquadFilter();high.type=\'highpass\';high.frequency.value=85;vol=ctx.createGain();vol.gain.value=.055;mod=ctx.createOscillator();mod.frequency.value=.17;const mg=ctx.createGain();mg.gain.value=.018;mod.connect(mg).connect(vol.gain);source.connect(high).connect(low).connect(vol).connect(ctx.destination);source.start();mod.start();}catch(e){stopAmb();ambOn=false;setButtons();$(\'status\').textContent=\'Ambiyans bu cihazda başlatılamadı.\';}}\nfunction stopAmb(){if(source)try{source.stop();}catch(e){}if(mod)try{mod.stop();}catch(e){}if(ctx)ctx.close().catch(()=>{});ctx=null;source=null;mod=null;vol=null;}\nfunction setButtons(){$(\'voice\').textContent=\'Anlatım: \'+(voiceOn?\'Açık\':\'Kapalı\');$(\'voice\').setAttribute(\'aria-pressed\',voiceOn);$(\'amb\').textContent=\'Ambiyans: \'+(ambOn?\'Açık\':\'Kapalı\');$(\'amb\').setAttribute(\'aria-pressed\',ambOn);$(\'sub\').textContent=\'Altyazı: \'+(subOn?\'Açık\':\'Kapalı\');$(\'sub\').setAttribute(\'aria-pressed\',subOn);$(\'caption\').classList.toggle(\'hidden\',!subOn);$(\'replay\').disabled=!voiceOn;}\nfunction render(i){index=i;show(\'scene\');const s=scenes[i];setImage(s.image);$(\'date\').textContent=s.date;$(\'title\').textContent=s.title;$(\'caption\').textContent=s.text;$(\'note\').textContent=s.note;$(\'status\').textContent=\'\';$(\'prev\').disabled=i===0;$(\'next\').textContent=i===scenes.length-1?\'Mini sınav →\':\'Sonraki →\';$(\'timeline\').replaceChildren();scenes.forEach((a,n)=>{const b=document.createElement(\'button\');b.className=\'chapter\';b.setAttribute(\'aria-current\',String(n===i));const t=document.createElement(\'span\');t.textContent=a.date.split(\' · \')[0];b.append(t,document.createTextNode(a.short));b.onclick=()=>render(n);$(\'timeline\').append(b);});setButtons();narrate();if(ambOn)startAmb();}\n$(\'start\').onclick=()=>{if(!document.fullscreenElement)fullscreen();render(0);};$(\'prev\').onclick=()=>render(Math.max(0,index-1));$(\'next\').onclick=()=>index===scenes.length-1?startQuiz():render(index+1);$(\'voice\').onclick=()=>{voiceOn=!voiceOn;setButtons();if(voiceOn)narrate();else{stopVoice();$(\'status\').textContent=\'Anlatım kapalı.\';}};$(\'amb\').onclick=()=>{ambOn=!ambOn;setButtons();if(ambOn)startAmb();else stopAmb();};$(\'sub\').onclick=()=>{subOn=!subOn;setButtons();};$(\'replay\').onclick=narrate;\nfunction closeJourney(){stopVoice();stopAmb();ambOn=false;show(\'lobby\');setImage(scenes[2].image);if(document.fullscreenElement)document.exitFullscreen?.().catch(()=>{});}$(\'exit\').onclick=closeJourney;\nfunction startQuiz(){stopVoice();stopAmb();show(\'quiz\');setImage(scenes[2].image);qi=0;score=0;drawQuiz();}function drawQuiz(){answered=false;$(\'quizTitle\').textContent=\'Kısa bir tekrar\';$(\'qCount\').textContent=(qi+1)+\' / \'+questions.length;$(\'question\').textContent=questions[qi].q;$(\'feedback\').textContent=\'\';$(\'choices\').replaceChildren();$(\'qNext\').classList.add(\'hidden\');questions[qi].a.forEach((a,n)=>{const b=document.createElement(\'button\');b.className=\'choice\';b.textContent=String.fromCharCode(65+n)+\') \'+a;b.onclick=()=>{if(answered)return;answered=true;const q=questions[qi];if(n===q.ok)score++;for(const [i,x] of [...$(\'choices\').children].entries()){x.disabled=true;if(i===q.ok)x.classList.add(\'correct\');else if(i===n)x.classList.add(\'wrong\');}$(\'feedback\').textContent=(n===q.ok?\'Doğru! \':\'\')+q.why;$(\'qNext\').textContent=qi===questions.length-1?\'Sonucu gör →\':\'Sonraki soru →\';$(\'qNext\').classList.remove(\'hidden\');};$(\'choices\').append(b);});}$(\'qNext\').onclick=()=>{if(!answered)return;if(qi<questions.length-1){qi++;drawQuiz();}else{$(\'quizTitle\').textContent=\'Yolculuk tamamlandı\';$(\'qCount\').textContent=\'Mini sınav sonucu\';$(\'question\').textContent=score+\' / \'+questions.length+\' doğru\';$(\'choices\').replaceChildren();$(\'feedback\').textContent=\'İstersen sahnelere dönüp önemli bilgileri yeniden dinleyebilirsin.\';$(\'qNext\').classList.add(\'hidden\');}};$(\'restart\').onclick=()=>render(0);\nwindow.addEventListener(\'pagehide\',()=>{stopVoice();stopAmb();});document.addEventListener(\'visibilitychange\',()=>{if(document.hidden){stopVoice();stopAmb();ambOn=false;setButtons();}});setButtons();\n</script></body></html>\n'
# V033 — ÇAM Atlas. Self-contained interactive geography prototype.
ATLAS_HTML = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>ÇAM Atlas</title><style>\n:root{color-scheme:dark;--bg:#071724;--ink:#f3f5f3;--gold:#efcf9f;--muted:#a8c0cd;--edge:#a8c0cd35}*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,\'Segoe UI\',sans-serif}button{font:inherit;cursor:pointer;color:inherit;touch-action:manipulation;min-height:44px}button:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--gold);outline-offset:3px}button:disabled{cursor:default;opacity:.45}.stage{position:relative;isolation:isolate;min-height:760px;overflow:hidden;display:flex;flex-direction:column;border-radius:24px;background:radial-gradient(ellipse at 50% -25%,#315c73,#102c42 32%,#071724 72%)}.stage:fullscreen{height:100%;width:100%;min-height:0;overflow:auto;border-radius:0}.top{position:relative;z-index:5;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:22px 26px}.brand{font-size:11px;font-weight:700;letter-spacing:.23em;color:var(--muted)}.brand b{font-size:18px;letter-spacing:-.04em;color:var(--ink)}.ghost,.primary{background:#142b3dc9;border:1px solid var(--edge);border-radius:12px;padding:10px 17px;font-size:13px;font-weight:650;backdrop-filter:blur(12px)}.ghost:hover{background:#29485d}.primary{background:#f2d5a9;color:#192a32;border-color:#f2d5a9;box-shadow:0 6px 24px #ffce8324}.primary:hover{background:#ffe8c4}.header{position:relative;z-index:2;padding:10px clamp(16px,4vw,48px) 18px;display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap}.eyebrow{font-size:11px;letter-spacing:.23em;color:var(--gold);font-weight:750;text-transform:uppercase}.header h1{font-size:clamp(36px,6vw,64px);line-height:1;margin:12px 0;letter-spacing:-.065em;font-weight:650}.header p{color:var(--muted);font-size:14px;line-height:1.5;margin:0}.tabs{display:flex;gap:7px;flex-wrap:wrap;margin-top:17px}.tabs button{font-size:12px;min-height:42px;padding:9px 12px}.tabs [aria-pressed=true]{color:var(--gold);background:#e9c78c19;border-color:#e9c78c8a}.mapview{position:relative;display:flex;flex-direction:column;flex:1;transition:opacity .5s ease}.mapbox{position:relative;overflow:hidden;min-height:230px;border-top:1px solid var(--edge);border-bottom:1px solid var(--edge);background:#102c42;display:flex;align-items:center;justify-content:center;flex:1}.mapbox svg{display:block;width:100%;height:auto;max-height:560px}.mapbox #marker{cursor:pointer}.mapbox #marker:hover>rect{fill:#385a6c}.pulse{animation:pulse 2.5s ease-out infinite;transform-box:fill-box;transform-origin:center}@keyframes pulse{0%{transform:scale(.7);opacity:.9}100%{transform:scale(2.2);opacity:0}}.maplabel{position:absolute;top:13px;left:14px;border-radius:8px;background:#071724a8;padding:7px 9px;color:#d1e2e6;font-size:10px;letter-spacing:.13em;pointer-events:none}.mapcredit{position:absolute;right:10px;bottom:8px;font-size:10px;background:#071724a8;padding:4px 6px;color:#c5d5d9;pointer-events:none}.compass{position:absolute;right:15px;top:14px;font-size:11px;line-height:1.7;color:var(--gold);text-align:center;pointer-events:none}.cardrow{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:18px clamp(16px,4vw,48px);padding:15px 18px;border:1px solid var(--edge);border-radius:17px;background:#122b3d;box-shadow:0 16px 35px #0002}.cardrow .info{display:flex;gap:14px;align-items:center;flex:1}.thumb{width:80px;height:64px;border-radius:9px;object-fit:cover;flex-shrink:0}.cardrow h3{margin:0 0 4px;font-size:18px;letter-spacing:-.025em}.caption{font-size:12px;color:var(--muted);line-height:1.5}.landscape{position:absolute;inset:0;z-index:1;pointer-events:none;opacity:0;background:#0d2030;transition:opacity .65s ease;overflow:hidden}.landscape img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 40%;transform:scale(1.1);transition:transform 2.1s cubic-bezier(.18,.65,.24,1)}.landscape:after{content:\'\';position:absolute;inset:0;background:linear-gradient(180deg,#071724b5 0%,transparent 22%,transparent 34%,#07172475 56%,#071724f5 87%,#071724 100%)}.landscape .mist{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 65%,#d7ecff55,transparent 60%);opacity:0;transition:opacity .8s}.journey .landscape{opacity:1}.journey .landscape img{transform:scale(1)}.journey .mapview{opacity:0;pointer-events:none}.arrival{position:absolute;z-index:4;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column;pointer-events:none;opacity:0;transition:opacity .3s ease;background:radial-gradient(ellipse,#0b26342b,transparent 65%)}.arrival.active{opacity:1}.orbit{width:126px;height:126px;border-radius:50%;border:1px solid #f3d1a8a0;box-shadow:0 0 45px #ffce8260,inset 0 0 28px #ffce8225;position:relative;display:grid;place-items:center;animation:orbit 2s linear infinite}.orbit:before{content:\'\';position:absolute;inset:10px;border-radius:50%;border:1px dashed #f2d5a98a}.orbit:after{content:\'\';position:absolute;width:8px;height:8px;border-radius:50%;background:#fff6dc;top:-4px;left:calc(50% - 4px);box-shadow:0 0 15px #ffce82}.orbit span{font-size:28px;animation:orbit 2s linear infinite reverse}@keyframes orbit{to{transform:rotate(360deg)}}.arrival h2{font-size:clamp(27px,5vw,46px);letter-spacing:-.045em;text-shadow:0 3px 20px #000;margin:15px 0 5px}.arrival p{font-size:12px;color:#ffefd5;text-shadow:0 2px 10px #000;letter-spacing:.16em}.detail{position:relative;z-index:3;display:flex;flex-direction:column;justify-content:flex-end;flex:1;padding:20px clamp(18px,5vw,66px) 26px;min-height:660px;animation:appear .7s cubic-bezier(.2,.7,.2,1) both}.detail h2{font-size:clamp(40px,7vw,78px);line-height:1;letter-spacing:-.06em;margin:10px 0 12px;font-weight:650;text-shadow:0 3px 18px #07172475}.facts{display:flex;gap:9px;flex-wrap:wrap;margin:10px 0 15px}.fact{padding:8px 12px;border:1px solid var(--edge);background:#132c3dba;backdrop-filter:blur(12px);border-radius:11px;font-size:13px}.fact b{color:var(--gold);font-weight:700}.detail p{max-width:720px;font-size:15px;line-height:1.65;margin:0 0 14px;color:#e0eaf0}.detail .source{font-size:11px;color:#b5c5ce;line-height:1.6;margin-top:13px}.detail a{color:var(--gold)}.buttons{display:flex;gap:8px;flex-wrap:wrap}.learn{max-width:720px;background:#0b2030ed;border:1px solid var(--edge);border-radius:14px;padding:15px;margin-top:14px;backdrop-filter:blur(12px)}.learn h3{font-size:17px;margin:0 0 9px}.learn p{font-size:14px;margin:8px 0}.learn .choice{display:block;width:100%;text-align:left;margin:6px 0}.correct{border-color:#98d6ae!important;background:#28513b!important}.wrong{border-color:#d49a90!important;background:#512d32!important}.hidden{display:none!important}.status{font-size:12px;color:#eed4af;margin:8px 0 0;min-height:14px}.footer{position:relative;z-index:2;font-size:10px;color:#a8bfcc;padding:0 24px 18px;line-height:1.6}@keyframes appear{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}@media(max-width:600px){.stage{min-height:690px;border-radius:14px}.top{padding:12px 14px}.header{padding:12px 16px 16px}.header h1{font-size:42px}.mapbox{min-height:245px}.mapbox svg{width:100%;max-height:none}.maplabel{font-size:9px;top:8px;left:8px}.mapcredit{font-size:8px}.compass{right:8px;top:8px}.cardrow{margin:13px 12px;padding:13px;gap:10px}.cardrow .primary{width:100%}.thumb{width:65px;height:55px}.detail{min-height:620px;padding:16px 15px 25px}.detail h2{font-size:42px}.detail p{font-size:14px}.landscape img{object-position:52% center}.footer{padding:0 14px 13px}.buttons .ghost,.buttons .primary{flex:1 1 110px;padding:9px 10px}.stage:fullscreen .detail{min-height:580px}}@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}\n</style></head><body><main class="stage" id="stage"><header class="top"><div class="brand"><b>ÇAM Atlas</b> &nbsp; / &nbsp; KEŞİF</div><button class="ghost" id="full">Tam ekran</button></header><section class="mapview" id="mapview"><div class="header"><div><div class="eyebrow">Türkiye · Coğrafya laboratuvarı</div><h1>Türkiye\'yi keşfet.</h1><p>Haritadaki bir noktaya dokun. Yolculuğun başlasın.</p><div class="tabs"><button class="ghost" aria-pressed="true" id="mountains">Dağlar</button><button class="ghost" disabled title="Sonraki sürümlerde">Akarsular</button><button class="ghost" disabled title="Sonraki sürümlerde">İklim</button><button class="ghost" disabled title="Sonraki sürümlerde">Madenler</button></div></div><div class="caption">01 / İLK KEŞİF<br>Volkanik dağlar</div></div><div class="mapbox"><span class="maplabel">ANADOLU · GENEL GÖRÜNÜM</span><svg id="geo" viewBox="0 0 960 510" xmlns="http://www.w3.org/2000/svg" aria-label="Türkiye haritası"><defs><linearGradient id="land" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#426e60"/><stop offset=".48" stop-color="#697c65"/><stop offset="1" stop-color="#b09a6f"/></linearGradient><filter id="halo"><feGaussianBlur stdDeviation="5"/></filter><clipPath id="landclip"><path d="M872.5,358.0 L852.3,367.1 L837.6,353.4 L788.7,346.4 L770.7,354.8 L722.9,363.2 L700.3,362.3 L651.9,382.5 L617.4,382.7 L595.0,372.5 L548.8,387.6 L535.1,377.1 L532.8,407.2 L521.5,419.0 L510.3,430.8 L494.8,406.4 L510.8,386.1 L485.1,390.7 L450.0,378.2 L421.1,409.3 L357.4,415.4 L323.4,386.4 L278.1,384.6 L268.4,407.0 L239.4,413.4 L198.8,384.7 L152.9,385.6 L128.0,331.9 L97.4,302.0 L117.8,260.0 L91.2,234.2 L137.8,182.5 L202.4,180.4 L220.1,139.3 L300.1,146.5 L350.6,111.4 L399.6,96.2 L469.0,95.0 L542.4,133.1 L602.6,154.0 L651.5,145.7 L687.7,150.5 L737.3,122.3 L782.0,119.7 L822.5,146.2 L829.6,165.2 L825.6,191.5 L856.8,204.9 L873.3,220.7 L844.6,236.1 L857.7,298.0 L849.5,314.7 L872.5,358.0 L872.5,358.0 Z M88.9,106.5 L131.7,89.6 L167.9,96.8 L172.9,117.6 L209.5,135.0 L201.9,148.2 L152.0,151.2 L134.1,167.9 L99.0,197.0 L85.8,171.8 L86.4,160.7 L96.4,154.6 L109.4,120.8 L88.9,106.5 Z"/></clipPath><radialGradient id="focus"><stop stop-color="#f3c883" stop-opacity=".5"/><stop offset="1" stop-color="#f3c883" stop-opacity="0"/></radialGradient></defs><rect width="960" height="510" fill="#102c42"/><path d="M0 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M84 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M168 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M252 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M336 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M420 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M504 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M588 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M672 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M756 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M840 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M924 0V510" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 0H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 54H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 108H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 162H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 216H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 270H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 324H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 378H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 432H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M0 486H960" stroke="#87b4c2" stroke-opacity=".09"/><path d="M6498.5,-1474.1 L6552.0,-1496.6 L6552.0,-1459.7 L6505.9,-1457.0 L6498.5,-1474.1 Z M1054.2,-140.4 L1035.1,-108.3 L994.4,-99.4 L952.6,-43.7 L990.8,7.6 L986.7,43.9 L1032.5,107.5 L1032.5,107.5 L1007.5,129.3 L1000.3,143.0 L981.7,139.3 L952.8,106.5 L941.0,104.7 L914.6,92.2 L901.8,70.0 L862.6,58.8 L837.1,67.2 L829.8,57.2 L772.6,31.3 L710.7,22.6 L675.2,13.3 L670.1,19.7 L616.6,-25.9 L568.6,-46.3 L532.4,-78.0 L562.9,-86.6 L597.8,-131.8 L574.3,-153.2 L636.2,-175.2 L635.1,-187.0 L597.4,-178.3 L598.7,-202.3 L620.4,-217.4 L661.0,-221.3 L667.6,-239.4 L658.3,-269.1 L675.4,-297.4 L674.9,-313.3 L613.0,-330.8 L588.4,-330.2 L562.5,-355.5 L530.3,-347.0 L477.0,-366.0 L477.9,-376.6 L462.9,-400.0 L429.4,-402.6 L426.0,-419.4 L436.5,-430.3 L409.6,-460.9 L366.1,-455.7 L353.3,-458.4 L342.7,-446.1 L327.0,-448.3 L327.0,-448.3 L316.7,-482.9 L306.8,-500.8 L314.9,-505.8 L348.8,-504.0 L365.1,-515.8 L353.0,-530.2 L324.7,-539.7 L327.2,-549.4 L310.1,-559.3 L283.8,-594.6 L292.8,-609.2 L288.7,-634.6 L247.6,-647.4 L225.6,-641.0 L219.6,-654.4 L175.4,-667.9 L161.9,-699.8 L158.3,-726.0 L138.1,-738.4 L156.1,-755.6 L143.6,-805.9 L173.5,-837.0 L167.2,-846.5 L167.2,-846.5 L214.9,-876.3 L170.9,-902.0 L170.9,-902.0 L260.9,-970.9 L299.9,-1002.1 L315.7,-1029.7 L253.5,-1066.7 L270.7,-1101.8 L232.9,-1142.0 L261.1,-1188.3 L212.3,-1249.8 L251.1,-1290.5 L186.7,-1326.5 L192.9,-1364.3 L226.8,-1369.3 L298.2,-1390.9 L298.2,-1390.9 L341.6,-1409.7 L410.6,-1377.1 L525.6,-1364.2 L684.3,-1303.1 L716.5,-1277.5 L719.3,-1241.5 L672.7,-1213.2 L604.1,-1198.8 L416.6,-1239.8 L385.7,-1233.0 L454.2,-1193.4 L456.9,-1168.4 L459.6,-1113.2 L513.7,-1096.7 L546.5,-1082.7 L552.0,-1108.9 L526.7,-1132.1 L553.4,-1152.5 L654.9,-1118.9 L690.3,-1132.1 L662.0,-1171.6 L759.9,-1224.5 L798.7,-1221.4 L837.9,-1202.5 L862.4,-1239.6 L827.3,-1271.8 L847.9,-1304.1 L817.0,-1337.6 L934.5,-1320.3 L958.5,-1290.1 L905.3,-1283.4 L905.6,-1253.3 L938.7,-1234.9 L1003.6,-1246.6 L1013.8,-1281.0 L1101.6,-1306.7 L1248.1,-1353.1 L1279.8,-1350.4 L1238.4,-1317.7 L1290.5,-1312.0 L1320.6,-1330.5 L1399.3,-1332.0 L1461.7,-1354.4 L1509.5,-1321.8 L1557.3,-1357.6 L1513.3,-1388.9 L1535.1,-1406.7 L1659.2,-1390.4 L1717.3,-1373.5 L1869.5,-1311.8 L1897.6,-1340.0 L1854.9,-1368.6 L1853.7,-1380.1 L1803.1,-1385.3 L1816.9,-1411.0 L1794.4,-1453.1 L1793.2,-1470.4 L1870.7,-1519.3 L1898.2,-1568.3 L1929.5,-1579.0 L2040.7,-1564.7 L2049.4,-1534.7 L2009.6,-1490.9 L2035.7,-1473.7 L2049.3,-1435.9 L2039.7,-1361.9 L2086.1,-1328.8 L2068.0,-1292.8 L1985.8,-1216.1 L2033.8,-1208.1 L2050.5,-1227.6 L2096.7,-1241.4 L2107.8,-1268.2 L2144.2,-1293.9 L2119.7,-1324.6 L2139.3,-1360.2 L2093.4,-1364.7 L2083.3,-1394.7 L2116.8,-1448.9 L2062.2,-1492.9 L2137.4,-1529.3 L2127.7,-1567.7 L2148.6,-1569.0 L2170.7,-1539.0 L2154.1,-1486.9 L2199.1,-1477.1 L2179.9,-1516.0 L2250.2,-1537.2 L2337.4,-1540.1 L2415.0,-1509.3 L2377.6,-1554.3 L2373.5,-1611.8 L2446.5,-1622.7 L2547.5,-1620.3 L2638.5,-1627.4 L2604.4,-1655.6 L2653.0,-1691.1 L2701.3,-1692.6 L2782.9,-1719.4 L2893.8,-1726.6 L2907.8,-1741.3 L3018.1,-1746.4 L3052.5,-1734.2 L3146.7,-1762.9 L3223.9,-1762.0 L3235.5,-1785.3 L3275.6,-1808.3 L3374.8,-1830.5 L3446.8,-1813.0 L3389.6,-1799.7 L3484.7,-1791.4 L3496.1,-1764.7 L3534.5,-1777.9 L3657.2,-1777.1 L3751.9,-1750.8 L3785.6,-1730.6 L3775.2,-1702.5 L3728.7,-1686.5 L3618.4,-1656.5 L3586.8,-1640.5 L3638.9,-1633.0 L3701.0,-1619.3 L3738.8,-1629.6 L3760.2,-1594.9 L3778.7,-1608.9 L3845.8,-1617.5 L3980.6,-1608.5 L3990.8,-1583.3 L4166.4,-1575.2 L4168.8,-1616.5 L4258.0,-1607.0 L4325.0,-1607.3 L4392.8,-1578.9 L4412.2,-1544.3 L4387.3,-1521.7 L4440.1,-1479.2 L4506.1,-1457.3 L4546.6,-1514.0 L4614.0,-1489.7 L4685.6,-1504.2 L4766.9,-1487.6 L4797.8,-1502.7 L4866.5,-1495.1 L4836.2,-1545.3 L4891.7,-1568.7 L5271.0,-1533.6 L5306.7,-1501.5 L5416.7,-1460.3 L5586.3,-1470.5 L5669.9,-1461.6 L5704.9,-1439.3 L5699.8,-1399.8 L5751.5,-1384.4 L5807.7,-1395.5 L5882.2,-1396.9 L5961.5,-1386.3 L6041.1,-1392.3 L6114.3,-1344.3 L6166.3,-1361.5 L6132.3,-1396.0 L6151.0,-1420.0 L6285.0,-1404.9 L6372.4,-1408.2 L6493.2,-1382.4 L6552.0,-1358.8 L6552.0,-1143.7 L6551.7,-1143.4 L6497.7,-1119.7 L6443.3,-1123.6 L6481.1,-1094.9 L6506.1,-1050.4 L6525.6,-1035.9 L6530.4,-1013.5 L6519.6,-999.2 L6441.3,-1011.0 L6323.9,-970.3 L6286.6,-964.0 L6222.3,-926.1 L6161.3,-893.0 L6145.9,-868.4 L6085.8,-905.8 L5976.4,-863.4 L5957.3,-883.4 L5916.8,-860.3 L5860.7,-867.7 L5847.1,-832.2 L5796.7,-779.9 L5798.2,-758.1 L5846.1,-746.0 L5840.4,-667.4 L5801.4,-665.4 L5783.5,-620.2 L5800.9,-597.0 L5727.5,-569.4 L5712.9,-507.7 L5650.3,-494.6 L5637.7,-439.7 L5577.2,-389.4 L5561.6,-426.6 L5543.7,-505.4 L5520.2,-625.4 L5540.4,-700.3 L5575.8,-732.5 L5578.0,-757.7 L5643.3,-769.8 L5718.3,-837.8 L5790.6,-893.3 L5866.1,-936.4 L5899.9,-1012.5 L5848.9,-1008.0 L5823.6,-963.5 L5717.1,-904.2 L5682.7,-970.6 L5574.3,-952.3 L5469.2,-861.7 L5503.8,-828.6 L5410.1,-814.5 L5345.2,-809.0 L5348.2,-848.0 L5282.9,-856.2 L5230.9,-829.7 L5102.5,-839.0 L4964.3,-823.0 L4828.3,-717.6 L4667.3,-590.2 L4733.5,-583.4 L4754.1,-549.6 L4794.9,-537.6 L4821.8,-564.5 L4867.9,-561.0 L4928.5,-501.6 L4929.9,-455.7 L4897.1,-401.7 L4893.5,-337.3 L4874.6,-250.9 L4811.3,-172.8 L4797.2,-135.4 L4740.2,-72.5 L4683.6,-10.2 L4656.5,21.7 L4600.5,53.4 L4574.1,54.1 L4547.7,27.8 L4491.3,67.4 L4484.8,85.3 L4484.8,85.3 L4484.8,85.3 L4484.8,85.3 L4478.9,75.9 L4478.9,75.9 L4478.6,48.4 L4500.1,47.0 L4506.1,-16.8 L4495.1,-63.1 L4531.1,-82.1 L4582.1,-72.6 L4610.3,-125.1 L4624.7,-184.3 L4641.0,-204.0 L4663.1,-252.6 L4593.7,-236.7 L4557.3,-215.4 L4493.5,-215.5 L4476.5,-266.2 L4426.7,-304.6 L4353.6,-321.9 L4338.1,-374.7 L4323.4,-407.9 L4307.7,-431.1 L4281.7,-485.6 L4244.9,-505.5 L4182.0,-521.6 L4126.3,-520.1 L4074.1,-510.4 L4039.4,-483.5 L4062.5,-470.7 L4063.0,-440.9 L4039.6,-423.6 L4001.7,-366.3 L4002.1,-342.5 L3942.9,-308.4 L3892.5,-328.8 L3842.4,-324.3 L3820.4,-342.4 L3795.2,-348.2 L3733.7,-310.2 L3678.4,-301.2 L3639.8,-287.8 L3586.9,-296.6 L3548.0,-296.1 L3522.5,-323.7 L3481.3,-349.6 L3439.2,-356.7 L3386.1,-349.7 L3346.4,-339.7 L3286.7,-362.4 L3278.7,-402.8 L3229.4,-416.7 L3191.2,-423.0 L3144.2,-445.4 L3100.7,-389.4 L3117.7,-357.6 L3076.9,-320.0 L3016.2,-333.6 L2974.3,-335.5 L2946.2,-360.7 L2902.4,-361.5 L2865.9,-378.1 L2802.0,-352.7 L2721.8,-306.2 L2677.6,-296.8 L2661.1,-292.4 L2638.8,-325.4 L2584.7,-318.2 L2566.9,-341.1 L2537.5,-351.6 L2517.3,-382.8 L2494.1,-392.5 L2433.7,-378.7 L2375.9,-409.8 L2353.5,-381.5 L2259.6,-518.6 L2206.1,-560.4 L2221.4,-577.3 L2116.2,-526.3 L2075.9,-523.2 L2079.4,-552.7 L2025.4,-571.1 L1981.6,-558.0 L1968.3,-614.0 L1892.9,-625.6 L1855.1,-603.2 L1750.0,-583.3 L1729.5,-569.9 L1572.3,-551.1 L1553.1,-532.7 L1583.4,-495.7 L1543.1,-481.7 L1550.9,-467.0 L1510.6,-440.7 L1578.7,-403.5 L1568.2,-377.9 L1509.2,-380.3 L1497.0,-364.3 L1443.3,-392.2 L1376.7,-391.2 L1332.1,-368.4 L1282.4,-390.2 L1189.8,-427.6 L1124.2,-426.2 L1037.5,-367.5 L1032.3,-328.0 L989.1,-359.4 L955.6,-300.0 L967.8,-289.0 L943.6,-248.1 L979.2,-211.5 L1010.4,-213.0 L1037.2,-176.9 L1032.9,-149.1 L1054.2,-140.4 Z M2930.7,-2010.1 L3021.5,-2022.3 L3103.1,-1995.1 L3199.8,-1942.9 L3189.5,-1894.4 L3097.8,-1887.6 L2980.8,-1903.2 L2911.1,-1923.8 L2878.9,-1962.6 L2821.6,-1973.2 L2930.7,-2010.1 Z M3311.2,-1916.0 L3417.6,-1885.3 L3405.2,-1863.4 L3168.4,-1842.5 L3245.1,-1913.4 L3279.6,-1919.5 L3311.2,-1916.0 Z M4822.9,-1746.2 L4933.8,-1743.8 L5085.6,-1715.2 L5052.6,-1675.1 L4897.8,-1676.6 L4828.1,-1663.8 L4744.9,-1698.9 L4767.5,-1736.1 L4822.9,-1746.2 Z M5217.3,-1703.5 L5322.7,-1689.3 L5274.2,-1668.0 L5207.1,-1672.8 L5129.0,-1694.1 L5139.1,-1711.6 L5217.3,-1703.5 Z M4866.3,-1596.8 L4906.1,-1618.1 L4958.6,-1623.1 L5018.3,-1602.5 L5023.4,-1588.3 L4959.7,-1587.9 L4873.6,-1593.9 L4866.3,-1596.8 Z M875.6,-1986.6 L957.6,-1996.5 L1021.4,-1997.1 L1030.0,-1982.6 L1054.1,-1995.5 L1093.7,-2004.4 L1156.0,-1992.6 L1139.7,-1984.4 L1083.3,-1977.2 L1045.6,-1973.1 L1039.7,-1964.3 L990.6,-1955.3 L945.1,-1968.2 L969.0,-1985.0 L875.6,-1986.6 Z M-53.3,-568.5 L-130.5,-567.7 L-182.3,-573.8 L-172.7,-597.6 L-114.7,-615.1 L-70.7,-605.6 L-52.2,-597.1 L-56.7,-582.3 L-53.3,-568.5 Z M1239.3,-1617.3 L1339.9,-1664.7 L1328.5,-1689.2 L1422.5,-1717.7 L1561.1,-1752.4 L1700.9,-1762.5 L1772.9,-1782.5 L1854.6,-1789.5 L1883.8,-1768.2 L1855.6,-1751.4 L1706.8,-1724.6 L1578.5,-1698.9 L1448.0,-1647.5 L1385.4,-1594.8 L1319.6,-1542.8 L1328.2,-1498.0 L1408.5,-1453.7 L1383.7,-1449.0 L1246.4,-1456.0 L1235.3,-1480.0 L1159.3,-1494.4 L1153.1,-1523.6 L1196.1,-1535.2 L1194.7,-1564.6 L1278.0,-1610.7 L1239.3,-1617.3 Z M4994.4,-534.8 L5009.0,-482.8 L5007.9,-429.7 L5025.2,-375.2 L5067.5,-279.5 L5005.3,-297.4 L4979.5,-219.3 L5020.4,-164.0 L5019.2,-126.2 L4987.4,-158.8 L4959.9,-117.0 L4952.1,-162.3 L4956.8,-214.9 L4952.0,-273.2 L4961.7,-314.0 L4963.6,-386.2 L4939.0,-439.3 L4942.7,-513.1 L4981.5,-538.0 L4964.8,-563.0 L4983.5,-570.6 L4994.4,-534.8 Z M-8355.0,-1263.9 L-8358.6,-1230.4 L-8330.3,-1216.9 L-8340.0,-1256.2 L-8226.0,-1248.1 L-8143.8,-1197.6 L-8185.4,-1174.0 L-8254.3,-1168.4 L-8255.3,-1115.7 L-8272.1,-1104.4 L-8311.5,-1106.1 L-8343.5,-1124.9 L-8399.3,-1140.6 L-8408.7,-1164.1 L-8451.4,-1172.9 L-8499.1,-1165.9 L-8521.9,-1184.8 L-8512.8,-1204.9 L-8563.1,-1192.0 L-8544.2,-1166.6 L-8568.0,-1143.7 L-8568.0,-1358.8 L-8465.1,-1317.6 L-8355.0,-1263.9 Z M-8513.1,-1463.0 L-8568.0,-1459.7 L-8568.0,-1496.6 L-8562.6,-1498.9 L-8527.0,-1498.8 L-8466.3,-1483.4 L-8469.9,-1476.0 L-8513.1,-1463.0 Z M396.3,-117.3 L407.4,-130.7 L437.2,-119.1 L450.7,-116.9 L456.2,-106.3 L462.5,-104.6 L462.9,-100.0 L483.4,-86.9 L526.3,-90.2 L518.1,-70.9 L472.1,-61.6 L415.1,-30.3 L391.7,-41.3 L401.0,-66.7 L355.1,-82.5 L362.5,-92.8 L402.7,-110.8 L396.3,-117.3 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M638.2,628.5 L621.3,562.8 L714.3,506.6 L730.1,441.3 L726.2,401.8 L749.2,388.5 L770.7,354.8 L788.7,346.4 L837.6,353.4 L852.3,367.1 L872.5,358.0 L899.7,422.4 L927.2,438.6 L930.4,470.2 L909.2,488.8 L899.5,530.9 L928.6,582.3 L980.1,611.9 L1001.7,652.9 L994.8,692.0 L1008.2,692.0 L1008.6,720.8 L1031.9,749.2 L1006.9,746.5 L978.7,742.0 L947.9,793.9 L869.8,789.5 L751.4,680.9 L688.8,643.1 L638.2,628.5 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M1031.9,749.2 L1008.6,720.8 L1008.2,692.0 L994.8,692.0 L1001.7,652.9 L980.1,611.9 L928.6,582.3 L899.5,530.9 L909.2,488.8 L930.4,470.2 L927.2,438.6 L899.7,422.4 L872.5,358.0 L872.5,358.0 L849.5,314.7 L857.7,298.0 L844.6,236.1 L873.3,220.7 L880.0,241.1 L901.2,266.0 L930.0,273.2 L945.2,271.6 L994.8,231.7 L1010.5,227.8 L1022.9,243.6 L1008.5,270.3 L1034.6,298.6 L1045.1,295.9 L1058.4,335.7 L1098.2,347.0 L1127.4,374.1 L1187.1,383.4 L1252.7,369.1 L1256.7,356.5 L1293.6,346.0 L1323.5,315.1 L1351.6,316.7 L1370.0,306.6 L1399.9,311.6 L1446.3,339.0 L1479.9,344.9 L1527.9,392.7 L1559.2,394.7 L1562.9,440.1 L1545.7,507.4 L1534.2,546.7 L1552.5,554.6 L1534.5,584.2 L1548.3,627.3 L1551.6,661.6 L1583.4,670.7 L1586.8,705.5 L1548.7,754.4 L1569.5,782.8 L1586.4,815.4 L1626.6,839.2 L1627.7,886.7 L1647.8,895.5 L1651.3,920.3 L1590.7,948.2 L1574.9,1011.0 L1495.9,994.7 L1450.1,982.3 L1402.7,975.2 L1384.8,909.0 L1364.7,899.5 L1332.4,909.1 L1290.0,935.2 L1238.7,917.3 L1196.3,875.8 L1155.9,860.5 L1127.8,809.2 L1096.8,737.2 L1074.2,746.0 L1047.5,728.1 L1031.9,749.2 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M492.2,598.9 L491.4,598.5 L497.1,590.3 L496.5,568.2 L506.8,538.7 L529.7,518.3 L522.8,497.1 L503.9,494.4 L500.0,453.1 L510.3,430.8 L521.5,419.0 L532.8,407.2 L535.1,377.1 L548.8,387.6 L595.0,372.5 L617.4,382.7 L651.9,382.5 L700.3,362.3 L722.9,363.2 L770.7,354.8 L749.2,388.5 L726.2,401.8 L730.1,441.3 L714.3,506.6 L621.3,562.8 L539.0,620.3 L492.2,598.9 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M945.2,271.6 L930.0,273.2 L912.9,241.9 L913.1,233.6 L894.5,233.7 L882.1,219.2 L873.3,220.7 L856.8,204.9 L825.6,191.5 L829.6,165.2 L822.5,146.2 L880.8,137.8 L889.5,152.0 L905.5,161.3 L897.1,174.9 L919.5,193.4 L907.6,210.6 L925.5,225.3 L944.3,234.1 L945.2,271.6 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M327.0,-448.3 L342.7,-446.1 L353.3,-458.4 L366.1,-455.7 L409.6,-460.9 L436.5,-430.3 L426.0,-419.4 L429.4,-402.6 L462.9,-400.0 L477.9,-376.6 L477.0,-366.0 L530.3,-347.0 L562.5,-355.5 L588.4,-330.2 L613.0,-330.8 L674.9,-313.3 L675.4,-297.4 L658.3,-269.1 L667.6,-239.4 L661.0,-221.3 L620.4,-217.4 L598.7,-202.3 L597.4,-178.3 L563.9,-174.0 L535.9,-156.5 L496.6,-153.7 L460.4,-133.6 L462.5,-104.6 L456.2,-106.3 L450.7,-116.9 L437.2,-119.1 L407.4,-130.7 L396.3,-117.3 L390.5,-123.2 L325.3,-136.8 L322.4,-156.9 L283.4,-150.3 L267.9,-120.6 L235.3,-80.6 L216.3,-89.9 L196.6,-81.2 L177.8,-91.2 L188.4,-97.0 L195.7,-115.6 L207.2,-132.8 L204.2,-142.4 L213.0,-146.8 L217.2,-139.3 L241.9,-137.7 L253.0,-141.7 L245.2,-147.2 L248.2,-155.2 L233.5,-168.9 L227.4,-191.5 L212.1,-200.4 L215.2,-218.7 L196.2,-233.2 L178.9,-235.2 L147.9,-252.0 L120.0,-246.7 L110.0,-238.7 L92.3,-238.7 L81.7,-226.1 L50.7,-220.9 L36.4,-212.6 L16.9,-225.8 L-10.0,-226.0 L-36.0,-232.0 L-54.2,-220.4 L-57.1,-234.9 L-80.4,-249.6 L-72.2,-271.4 L-60.6,-285.4 L-51.4,-282.3 L-62.2,-306.5 L-24.1,-351.5 L-3.2,-357.7 L1.3,-372.9 L-19.9,-420.0 L0.2,-422.1 L23.2,-436.8 L55.8,-438.0 L98.2,-433.7 L145.1,-420.8 L178.1,-419.7 L193.9,-411.9 L209.7,-421.3 L220.7,-408.7 L258.6,-411.3 L275.3,-406.1 L278.0,-433.2 L291.0,-445.1 L327.0,-448.3 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M110.0,-238.7 L120.0,-246.7 L147.9,-252.0 L178.9,-235.2 L196.2,-233.2 L215.2,-218.7 L212.1,-200.4 L227.4,-191.5 L233.5,-168.9 L248.2,-155.2 L245.2,-147.2 L253.0,-141.7 L241.9,-137.7 L217.2,-139.3 L213.0,-146.8 L204.2,-142.4 L207.2,-132.8 L195.7,-115.6 L188.4,-97.0 L177.8,-91.2 L170.3,-115.8 L174.7,-138.9 L173.4,-162.6 L149.1,-194.7 L135.8,-217.4 L122.8,-233.5 L110.0,-238.7 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M177.8,-91.2 L196.6,-81.2 L216.3,-89.9 L235.3,-80.6 L236.3,-66.7 L215.9,-55.1 L203.2,-60.1 L191.4,5.0 L166.7,-0.7 L136.2,-20.3 L86.7,-7.7 L65.9,6.0 L4.2,3.2 L-28.0,-5.2 L-44.3,-1.3 L-56.4,-23.5 L-64.1,-32.9 L-54.4,-42.0 L-64.7,-48.7 L-77.9,-36.6 L-102.4,-52.3 L-105.7,-74.6 L-131.3,-87.3 L-136.0,-104.5 L-158.8,-125.7 L-125.1,-135.9 L-99.7,-172.5 L-79.8,-209.1 L-54.2,-220.4 L-36.0,-232.0 L-10.0,-226.0 L16.9,-225.8 L36.4,-212.6 L50.7,-220.9 L81.7,-226.1 L92.3,-238.7 L110.0,-238.7 L122.8,-233.5 L135.8,-217.4 L149.1,-194.7 L173.4,-162.6 L174.7,-138.9 L170.3,-115.8 L177.8,-91.2 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M-56.4,-23.5 L-44.3,-1.3 L-28.0,-5.2 L4.2,3.2 L65.9,6.0 L86.7,-7.7 L136.2,-20.3 L166.7,-0.7 L191.4,5.0 L169.6,27.4 L154.3,66.0 L167.9,96.8 L131.7,89.6 L88.9,106.5 L88.5,133.4 L50.3,138.5 L20.7,119.7 L-12.9,134.5 L-44.0,132.9 L-47.0,97.2 L-68.0,79.9 L-61.1,72.3 L-65.7,65.9 L-58.6,48.7 L-42.6,31.8 L-63.0,8.5 L-66.8,-11.2 L-56.4,-23.5 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M96.2,459.0 L90.9,474.9 L30.4,479.5 L30.9,470.6 L-20.4,460.1 L-12.6,437.1 L10.4,455.3 L43.1,452.3 L74.3,456.1 L73.3,465.5 L96.2,459.0 Z M-44.0,132.9 L-12.9,134.5 L20.7,119.7 L50.3,138.5 L88.5,133.4 L88.9,106.5 L109.4,120.8 L96.4,154.6 L86.4,160.7 L60.8,159.2 L38.9,154.1 L-12.0,168.1 L17.1,198.5 L-4.2,207.3 L-27.6,207.3 L-49.8,179.5 L-57.7,191.3 L-48.3,223.6 L-27.3,248.9 L-43.1,260.8 L-19.7,285.7 L1.1,301.3 L1.7,331.8 L-37.2,317.5 L-24.8,345.1 L-51.5,350.7 L-35.5,398.4 L-63.4,399.1 L-97.9,375.6 L-113.6,332.4 L-121.0,296.4 L-137.3,271.6 L-158.9,240.8 L-161.7,225.5 L-142.2,199.3 L-139.7,181.7 L-126.0,173.9 L-125.2,159.7 L-97.7,154.9 L-81.7,143.1 L-58.9,144.2 L-52.0,134.7 L-44.0,132.9 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M941.0,104.7 L952.8,106.5 L981.7,139.3 L1000.3,143.0 L1007.5,129.3 L1032.5,107.5 L1054.6,136.0 L1076.0,174.3 L1095.6,176.8 L1108.5,191.3 L1073.9,195.7 L1066.6,237.6 L1059.4,256.5 L1044.0,269.2 L1045.1,295.9 L1034.6,298.6 L1008.5,270.3 L1022.9,243.6 L1010.5,227.8 L994.8,231.7 L945.2,271.6 L944.3,234.1 L925.5,225.3 L907.6,210.6 L919.5,193.4 L897.1,174.9 L905.5,161.3 L889.5,152.0 L880.8,137.8 L891.1,129.0 L922.4,144.5 L945.1,147.7 L950.8,141.4 L930.1,112.2 L941.0,104.7 Z M930.0,273.2 L901.2,266.0 L880.0,241.1 L873.3,220.7 L882.1,219.2 L894.5,233.7 L913.1,233.6 L912.9,241.9 L930.0,273.2 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M670.1,19.7 L675.2,13.3 L710.7,22.6 L772.6,31.3 L829.8,57.2 L837.1,67.2 L862.6,58.8 L901.8,70.0 L914.6,92.2 L941.0,104.7 L930.1,112.2 L950.8,141.4 L945.1,147.7 L922.4,144.5 L891.1,129.0 L880.8,137.8 L822.5,146.2 L782.0,119.7 L737.3,122.3 L743.5,99.2 L733.0,62.4 L708.8,42.5 L685.5,36.3 L670.1,19.7 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M366.7,467.6 L374.6,470.5 L386.0,465.9 L394.1,466.4 L397.1,469.7 L398.0,475.2 L400.1,473.1 L406.4,474.2 L414.4,470.1 L418.9,472.0 L420.2,476.4 L377.2,498.3 L356.6,491.3 L346.8,469.6 L366.7,467.6 Z" fill="#263e45" stroke="#829a91" stroke-opacity=".24" stroke-width="1"/><path d="M872.5,358.0 L852.3,367.1 L837.6,353.4 L788.7,346.4 L770.7,354.8 L722.9,363.2 L700.3,362.3 L651.9,382.5 L617.4,382.7 L595.0,372.5 L548.8,387.6 L535.1,377.1 L532.8,407.2 L521.5,419.0 L510.3,430.8 L494.8,406.4 L510.8,386.1 L485.1,390.7 L450.0,378.2 L421.1,409.3 L357.4,415.4 L323.4,386.4 L278.1,384.6 L268.4,407.0 L239.4,413.4 L198.8,384.7 L152.9,385.6 L128.0,331.9 L97.4,302.0 L117.8,260.0 L91.2,234.2 L137.8,182.5 L202.4,180.4 L220.1,139.3 L300.1,146.5 L350.6,111.4 L399.6,96.2 L469.0,95.0 L542.4,133.1 L602.6,154.0 L651.5,145.7 L687.7,150.5 L737.3,122.3 L782.0,119.7 L822.5,146.2 L829.6,165.2 L825.6,191.5 L856.8,204.9 L873.3,220.7 L844.6,236.1 L857.7,298.0 L849.5,314.7 L872.5,358.0 L872.5,358.0 Z M88.9,106.5 L131.7,89.6 L167.9,96.8 L172.9,117.6 L209.5,135.0 L201.9,148.2 L152.0,151.2 L134.1,167.9 L99.0,197.0 L85.8,171.8 L86.4,160.7 L96.4,154.6 L109.4,120.8 L88.9,106.5 Z" fill="none" stroke="#f5c984" stroke-width="8" opacity=".28" filter="url(#halo)"/><path d="M872.5,358.0 L852.3,367.1 L837.6,353.4 L788.7,346.4 L770.7,354.8 L722.9,363.2 L700.3,362.3 L651.9,382.5 L617.4,382.7 L595.0,372.5 L548.8,387.6 L535.1,377.1 L532.8,407.2 L521.5,419.0 L510.3,430.8 L494.8,406.4 L510.8,386.1 L485.1,390.7 L450.0,378.2 L421.1,409.3 L357.4,415.4 L323.4,386.4 L278.1,384.6 L268.4,407.0 L239.4,413.4 L198.8,384.7 L152.9,385.6 L128.0,331.9 L97.4,302.0 L117.8,260.0 L91.2,234.2 L137.8,182.5 L202.4,180.4 L220.1,139.3 L300.1,146.5 L350.6,111.4 L399.6,96.2 L469.0,95.0 L542.4,133.1 L602.6,154.0 L651.5,145.7 L687.7,150.5 L737.3,122.3 L782.0,119.7 L822.5,146.2 L829.6,165.2 L825.6,191.5 L856.8,204.9 L873.3,220.7 L844.6,236.1 L857.7,298.0 L849.5,314.7 L872.5,358.0 L872.5,358.0 Z M88.9,106.5 L131.7,89.6 L167.9,96.8 L172.9,117.6 L209.5,135.0 L201.9,148.2 L152.0,151.2 L134.1,167.9 L99.0,197.0 L85.8,171.8 L86.4,160.7 L96.4,154.6 L109.4,120.8 L88.9,106.5 Z" fill="url(#land)" stroke="#e5cf9f" stroke-width="1.5" stroke-linejoin="round"/><g clip-path="url(#landclip)" opacity=".15" stroke="#d9e5c4" fill="none"><path d="M0 -80 Q240 -135 470 -71 T960 -89"/><path d="M0 -67 Q240 -122 470 -58 T960 -76"/><path d="M0 -54 Q240 -109 470 -45 T960 -63"/><path d="M0 -41 Q240 -96 470 -32 T960 -50"/><path d="M0 -28 Q240 -83 470 -19 T960 -37"/><path d="M0 -15 Q240 -70 470 -6 T960 -24"/><path d="M0 -2 Q240 -57 470 7 T960 -11"/><path d="M0 11 Q240 -44 470 20 T960 2"/><path d="M0 24 Q240 -31 470 33 T960 15"/><path d="M0 37 Q240 -18 470 46 T960 28"/><path d="M0 50 Q240 -5 470 59 T960 41"/><path d="M0 63 Q240 8 470 72 T960 54"/><path d="M0 76 Q240 21 470 85 T960 67"/><path d="M0 89 Q240 34 470 98 T960 80"/><path d="M0 102 Q240 47 470 111 T960 93"/><path d="M0 115 Q240 60 470 124 T960 106"/><path d="M0 128 Q240 73 470 137 T960 119"/><path d="M0 141 Q240 86 470 150 T960 132"/><path d="M0 154 Q240 99 470 163 T960 145"/><path d="M0 167 Q240 112 470 176 T960 158"/><path d="M0 180 Q240 125 470 189 T960 171"/><path d="M0 193 Q240 138 470 202 T960 184"/><path d="M0 206 Q240 151 470 215 T960 197"/><path d="M0 219 Q240 164 470 228 T960 210"/><path d="M0 232 Q240 177 470 241 T960 223"/><path d="M0 245 Q240 190 470 254 T960 236"/><path d="M0 258 Q240 203 470 267 T960 249"/><path d="M0 271 Q240 216 470 280 T960 262"/><path d="M0 284 Q240 229 470 293 T960 275"/><path d="M0 297 Q240 242 470 306 T960 288"/><path d="M0 310 Q240 255 470 319 T960 301"/><path d="M0 323 Q240 268 470 332 T960 314"/><path d="M0 336 Q240 281 470 345 T960 327"/><path d="M0 349 Q240 294 470 358 T960 340"/><path d="M0 362 Q240 307 470 371 T960 353"/><path d="M0 375 Q240 320 470 384 T960 366"/><path d="M0 388 Q240 333 470 397 T960 379"/><path d="M0 401 Q240 346 470 410 T960 392"/><path d="M0 414 Q240 359 470 423 T960 405"/><path d="M0 427 Q240 372 470 436 T960 418"/><path d="M0 440 Q240 385 470 449 T960 431"/><path d="M0 453 Q240 398 470 462 T960 444"/><path d="M0 466 Q240 411 470 475 T960 457"/><path d="M0 479 Q240 424 470 488 T960 470"/><path d="M0 492 Q240 437 470 501 T960 483"/><path d="M0 505 Q240 450 470 514 T960 496"/><path d="M0 518 Q240 463 470 527 T960 509"/><path d="M0 531 Q240 476 470 540 T960 522"/></g><text x="478.79999999999995" y="45.89999999999969" fill="#9bb5c4" opacity=".7" font-size="11" letter-spacing="3" text-anchor="middle">KARADENİZ</text><text x="378" y="475.1999999999998" fill="#9bb5c4" opacity=".7" font-size="11" letter-spacing="3" text-anchor="middle">AKDENİZ</text><text x="75.60000000000002" y="291.5999999999999" fill="#9bb5c4" opacity=".7" font-size="11" letter-spacing="3" text-anchor="middle">EGE</text><text x="382.20000000000005" y="224.0999999999999" fill="#fff4d6" font-size="18" font-weight="600" letter-spacing="8" text-anchor="middle">TÜRKİYE</text><g id="marker" role="button" tabindex="0" aria-label="Erciyes Dağı keşfet" transform="translate(480.9 284.6)"><circle r="60" fill="url(#focus)"/><circle class="pulse" r="24" fill="none" stroke="#ffd99b" stroke-width="1.4"/><circle r="14" fill="#efc48a" stroke="#fff3db" stroke-width="2"/><path d="M-7 4L0 -6 7 4Z" fill="#172a35"/><rect x="-67" y="24" width="134" height="33" rx="12" fill="#102637" stroke="#f4ce94" stroke-opacity=".6"/><text x="0" y="45" text-anchor="middle" fill="#fff4df" font-size="13" font-weight="700">Erciyes Dağı</text></g></svg><span class="compass">N<br>↑</span><span class="mapcredit">Natural Earth · temsili renkler</span></div><div class="cardrow"><div class="info"><img class="thumb" src="__CAM_ERCIYES__" alt="Temsili Erciyes manzarası"><div><h3>Erciyes Dağı</h3><div class="caption">Kayseri · İç Anadolu · 3.917 m</div></div></div><button id="explore" class="primary">Erciyes\'e yolculuk →</button></div><footer class="footer">Ar-Ge önizlemesi · Diğer katmanlar sonraki sürümlerde açılacak. Harita, yükseklik verisi değil stilize ülke sınırlarını gösterir.</footer></section><div class="landscape" id="landscape" aria-hidden="true"><img id="mountainImage" src="__CAM_ERCIYES__" alt=""><div class="mist"></div></div><div class="arrival" id="arrival" aria-hidden="true"><div class="orbit"><span>△</span></div><h2>Erciyes Dağı</h2><p>İÇ ANADOLU · KAYSERİ</p></div><section class="detail hidden" id="detail"><div class="eyebrow">01 / Volkanik dağlar</div><h2>Erciyes Dağı</h2><div class="facts"><div class="fact">Konum <b>Kayseri</b></div><div class="fact">Zirve <b>3.917 m</b></div><div class="fact">Tür <b>Volkanik dağ</b></div></div><p>İç Anadolu\'nun en yüksek dağı olan Erciyes, Kayseri\'nin güneyinde yükselir. Volkanik kökenli arazisi ve yüksek zirvesiyle bölgenin karakteristik yer şekillerinden biridir. Kış turizmi ve dağcılık açısından da önem taşır.</p><div class="buttons"><button class="primary" id="speak">▶ Sesli anlatım</button><button class="ghost" id="wind" aria-pressed="false">Rüzgâr: Kapalı</button><button class="ghost" id="kp">KPSS notu</button><button class="ghost" id="quizBtn">Bilgini sına</button><button class="ghost" id="back">← Haritaya dön</button></div><p class="status" id="status" role="status"></p><div class="learn hidden" id="note"><h3>KPSS için aklında kalsın</h3><p>Erciyes — Kayseri — İç Anadolu — volkanik dağ. Bölgedeki volkanik tüfler, Kapadokya\'nın aşınımla şekillenen yer şekilleriyle ilişkilidir.</p></div><div class="learn hidden" id="quiz"><h3>Erciyes Dağı hangi bölgede yer alır?</h3><div id="choices"></div><p id="feedback" aria-live="polite"></p></div><div class="source">Manzara yapay zekâ ile oluşturulmuş temsili canlandırmadır. Bilgi: <a href="https://www.kayseri.bel.tr/erciyes-dagi" target="_blank" rel="noopener">Kayseri Büyükşehir Belediyesi</a> · <a href="https://kayseri.ktb.gov.tr/TR-54968/erciyes-dagi.html" target="_blank" rel="noopener">İl Kültür ve Turizm Müdürlüğü</a>. Kaynaklarda yükseklik 3.916–3.917 m olarak geçer.</div></section></main><script>\n\'use strict\';const $=id=>document.getElementById(id);const stage=$(\'stage\'),geo=$(\'geo\'),map=$(\'mapview\'),detail=$(\'detail\'),arrival=$(\'arrival\');let mode=\'map\',raf=0,seq=0,speaking=false,utterance=null,ctx=null,source=null,gain=null,lfo=null;const reduced=matchMedia(\'(prefers-reduced-motion: reduce)\').matches;const base=[0,0,960,510],target=[365.9,223.6,230,122];function setView(v){geo.setAttribute(\'viewBox\',v.join(\' \'))}function animateView(a,b,d){cancelAnimationFrame(raf);return new Promise(resolve=>{if(reduced||!d){setView(b);resolve();return}let start;function step(t){start??=t;const p=Math.min(1,(t-start)/d),e=p*p*(3-2*p);setView(a.map((v,i)=>v+(b[i]-v)*e));if(p<1)raf=requestAnimationFrame(step);else resolve()}raf=requestAnimationFrame(step)})}function sleep(n){return new Promise(r=>setTimeout(r,reduced?0:n))}async function explore(){if(mode!==\'map\')return;mode=\'travel\';const token=++seq;arrival.classList.add(\'active\');await animateView(base,target,1250);if(token!==seq)return;stage.classList.add(\'journey\');await sleep(500);if(token!==seq)return;map.classList.add(\'hidden\');detail.classList.remove(\'hidden\');arrival.classList.remove(\'active\');mode=\'detail\';detail.scrollIntoView({block:\'nearest\'});$(\'back\').focus({preventScroll:true})}async function back(){if(mode!==\'detail\')return;mode=\'return\';++seq;stopSpeech();stopWind();$(\'note\').classList.add(\'hidden\');$(\'quiz\').classList.add(\'hidden\');detail.classList.add(\'hidden\');map.classList.remove(\'hidden\');stage.classList.remove(\'journey\');await animateView(target,base,850);mode=\'map\';$(\'explore\').focus({preventScroll:true})} $(\'explore\').onclick=explore;$(\'marker\').onclick=explore;$(\'marker\').onkeydown=e=>{if(e.key===\'Enter\'||e.key===\' \'){e.preventDefault();explore()}};$(\'back\').onclick=back;$(\'full\').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else if(stage.requestFullscreen)await stage.requestFullscreen();else throw Error()}catch(e){$(\'full\').textContent=\'Tarayıcı tam ekranı desteklemiyor\'}};document.addEventListener(\'fullscreenchange\',()=>{$(\'full\').textContent=document.fullscreenElement?\'Tam ekrandan çık\':\'Tam ekran\'});function stopSpeech(){if(\'speechSynthesis\'in window)window.speechSynthesis.cancel();utterance=null;speaking=false;$(\'speak\').textContent=\'▶ Sesli anlatım\'}$(\'speak\').onclick=()=>{if(speaking){stopSpeech();$(\'status\').textContent=\'Anlatım durduruldu.\';return}if(!(\'speechSynthesis\'in window)||!(\'SpeechSynthesisUtterance\'in window)){$(\'status\').textContent=\'Bu cihazda sesli anlatım desteklenmiyor.\';return}const voices=speechSynthesis.getVoices().filter(v=>/^tr[-_]?/i.test(v.lang));const u=new SpeechSynthesisUtterance(\'Erciyes Dağı, Kayseri ilinde yer alır. Üç bin dokuz yüz on yedi metre yüksekliğiyle İç Anadolu Bölgesinin en yüksek dağıdır. Volkanik kökenli olan Erciyes, çevresindeki yer şekillerinin oluşumunda önemli rol oynamıştır. Kayak ve dağcılık açısından da önemli bir merkezdir. KPSS için Erciyes, Kayseri, İç Anadolu ve volkanik dağ eşleştirmesini hatırla.\');u.lang=\'tr-TR\';u.rate=.88;if(voices.length)u.voice=voices.find(v=>/natural|neural|premium/i.test(v.name))||voices[0];speaking=true;utterance=u;$(\'speak\').textContent=\'■ Anlatımı durdur\';$(\'status\').textContent=voices.length?\'Anlatım başlıyor…\':\'Cihazda Türkçe ses bulunamayabilir.\';u.onend=()=>{if(utterance===u){stopSpeech();$(\'status\').textContent=\'Anlatım tamamlandı.\'}};u.onerror=()=>{if(utterance===u){stopSpeech();$(\'status\').textContent=\'Anlatım başlatılamadı.\'}};speechSynthesis.speak(u)};function stopWind(){const c=ctx;ctx=null;if(source)try{source.stop()}catch(e){}if(lfo)try{lfo.stop()}catch(e){}if(c)c.close().catch(()=>{});source=lfo=gain=null;$(\'wind\').textContent=\'Rüzgâr: Kapalı\';$(\'wind\').setAttribute(\'aria-pressed\',\'false\')} $(\'wind\').onclick=async()=>{if(ctx){stopWind();return}try{const AC=window.AudioContext||window.webkitAudioContext;if(!AC)throw Error();const c=new AC();ctx=c;await c.resume();if(ctx!==c||mode!==\'detail\'){if(ctx===c)stopWind();return}const len=c.sampleRate*6,buf=c.createBuffer(2,len,c.sampleRate);for(let ch=0;ch<2;ch++){let prev=0;const d=buf.getChannelData(ch);for(let i=0;i<len;i++){prev=.965*prev+.035*(Math.random()*2-1);d[i]=prev*2*Math.min(1,i/500,(len-i)/500)}}source=c.createBufferSource();source.buffer=buf;source.loop=true;const low=c.createBiquadFilter();low.type=\'lowpass\';low.frequency.value=850;const high=c.createBiquadFilter();high.type=\'highpass\';high.frequency.value=100;gain=c.createGain();gain.gain.value=.11;lfo=c.createOscillator();lfo.frequency.value=.13;const m=c.createGain();m.gain.value=.035;lfo.connect(m).connect(gain.gain);source.connect(low).connect(high).connect(gain).connect(c.destination);source.start();lfo.start();$(\'wind\').textContent=\'Rüzgâr: Açık\';$(\'wind\').setAttribute(\'aria-pressed\',\'true\')}catch(e){stopWind();$(\'status\').textContent=\'Ortam sesi başlatılamadı.\'}};$(\'kp\').onclick=()=>{$(\'note\').classList.toggle(\'hidden\');$(\'quiz\').classList.add(\'hidden\')};$(\'quizBtn\').onclick=()=>{$(\'quiz\').classList.toggle(\'hidden\');$(\'note\').classList.add(\'hidden\');$(\'choices\').replaceChildren();$(\'feedback\').textContent=\'\';[\'Marmara\',\'İç Anadolu\',\'Karadeniz\',\'Doğu Anadolu\'].forEach((a,i)=>{const b=document.createElement(\'button\');b.className=\'ghost choice\';b.textContent=a;b.onclick=()=>{[...$(\'choices\').children].forEach((el,n)=>{el.disabled=true;if(n===1)el.classList.add(\'correct\');else if(n===i)el.classList.add(\'wrong\')});$(\'feedback\').textContent=i===1?\'Doğru! Erciyes, Kayseri ilinde, İç Anadolu Bölgesindedir.\':\'Doğru cevap İç Anadolu. Erciyes, Kayseri ilindedir.\'};$(\'choices\').append(b)})};window.addEventListener(\'pagehide\',()=>{stopSpeech();stopWind()});document.addEventListener(\'visibilitychange\',()=>{if(document.hidden){stopSpeech();stopWind()}});\n</script></body></html>\n'
# V034 — DNA and career prototype; demo values are separate from actual session data.
DNA_HTML = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>\n:root{color-scheme:dark;--bg:#080f20;--panel:#121e34;--line:#a0b7ef26;--muted:#9caecb;--ink:#eff5ff;--mint:#81e6cd;--blue:#a5b9ff;--gold:#f2d4a3}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.5 system-ui,-apple-system,\'Segoe UI\',sans-serif}button,input,select{font:inherit}button{cursor:pointer;color:inherit;min-height:44px;border:1px solid var(--line);background:#172640;border-radius:12px;padding:9px 15px}button:hover{background:#263a60}button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--mint);outline-offset:2px}button[aria-pressed=true]{color:var(--mint);background:#173a42;border-color:#81e6cd85}button:disabled{opacity:.5;cursor:default}main{padding:clamp(14px,3vw,38px);max-width:1300px;margin:auto}.top{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}.brand{font-weight:650;font-size:16px;letter-spacing:-.02em}.brand small{color:var(--muted);font-size:10px;letter-spacing:.16em;margin-left:8px}.tabs{display:flex;gap:6px;flex-wrap:wrap}.tabs button{font-size:12px}.hero{position:relative;isolation:isolate;overflow:hidden;border:1px solid var(--line);border-radius:24px;margin:20px 0;background:radial-gradient(ellipse at 90% 25%,#243e71,#14243e 35%,#101a30 78%);padding:clamp(20px,4vw,42px);min-height:240px;display:flex;align-items:center}.hero .copy{z-index:1;max-width:62%}.hero h1{font-size:clamp(32px,5vw,62px);line-height:1.03;letter-spacing:-.06em;margin:10px 0 14px;font-weight:650}.hero p{max-width:530px;color:#becde5;margin:0}.eyebrow{letter-spacing:.18em;text-transform:uppercase;color:var(--mint);font-weight:700;font-size:10px}.helix{position:absolute;right:0;top:0;width:48%;height:100%;opacity:.9;filter:drop-shadow(0 0 10px #7fe5df40)}.hero.career{background:radial-gradient(ellipse at 92% 12%,#405269,#192c42 40%,#101a30 78%)}.hero.career .eyebrow{color:var(--gold)}.timeline{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 16px}.timeline button{flex:1;min-width:90px}.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:14px 0}.tile,.panel{border:1px solid var(--line);background:linear-gradient(145deg,#17243b,#101b2e);border-radius:18px;padding:18px;min-width:0}.tile small,.muted,small{color:var(--muted)}.tile strong{display:block;font-size:clamp(23px,3vw,34px);letter-spacing:-.055em;font-weight:650;margin:6px 0;font-variant-numeric:tabular-nums}.tile small{font-size:11px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0}.panel h2{font-size:18px;letter-spacing:-.025em;margin:0 0 12px}.panel h3{font-size:14px;margin:0 0 7px}.panel p{color:#bdcce2;margin:6px 0}.section{margin:22px 0 10px;font-size:17px;letter-spacing:-.02em}.row{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}.bar{height:7px;background:#ffffff0c;border-radius:99px;overflow:hidden;margin:7px 0 12px}.bar i{height:100%;display:block;border-radius:99px;background:linear-gradient(90deg,#6989e9,#81e6cd);transition:width .55s cubic-bezier(.2,.7,.2,1)}.sub{font-size:12px;color:var(--muted)}.viz{width:100%;display:block;max-height:275px}.viz text{font:11px system-ui;fill:#aabbd5}.insight{border-left:2px solid var(--mint);padding:4px 0 4px 12px;margin:15px 0}.insight b{display:block}.insight p{font-size:13px}.tag{font-size:11px;border:1px solid #81e6cd48;color:var(--mint);background:#81e6cd0b;padding:5px 9px;border-radius:20px;display:inline-block}.notice{border:1px solid #e8c59345;color:#e7d1b4;background:#e8c5930a;padding:12px 14px;border-radius:12px;font-size:12px;line-height:1.65;margin:13px 0}.empty{border:1px dashed var(--line);padding:22px;color:var(--muted);border-radius:14px;text-align:center}.formgrid{display:grid;grid-template-columns:1fr 1fr;gap:12px}.formgrid label,label.field{display:flex;flex-direction:column;gap:5px;color:#c4d1e5;font-size:12px}input:not([type=range]),select{width:100%;min-width:0;min-height:44px;border:1px solid var(--line);border-radius:9px;background:#0e182b;color:var(--ink);padding:10px}input[type=range]{width:100%;accent-color:#83d9cc;min-height:24px;margin:3px 0}input::placeholder{color:#8699b7}.sliderrow{padding:7px 0}.sliderrow label{display:block}.score{font-size:37px;letter-spacing:-.05em;font-weight:650;font-variant-numeric:tabular-nums;color:var(--mint)}.scenario{padding:12px 0;border-bottom:1px solid var(--line)}.scenario:last-child{border-bottom:0}.scenario strong{font-size:21px}.primary{background:#a7efd9;color:#102b32;border-color:#a7efd9;font-weight:700}.primary:hover{background:#c9f7e9}.goal{padding:12px;border:1px solid var(--line);border-radius:12px;margin:8px 0;display:flex;gap:8px;align-items:center;justify-content:space-between;flex-wrap:wrap}.goal.selected{border-color:#81e6cd90}.goal span{overflow-wrap:anywhere}.goal button{min-height:36px;font-size:12px}.fade{animation:appear .42s ease both}@keyframes appear{from{opacity:.3;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}@media(max-width:700px){main{padding:12px}.hero{min-height:215px;padding:20px}.hero .copy{max-width:75%}.helix{width:56%;opacity:.5}.grid{grid-template-columns:1fr 1fr;gap:8px}.pair{grid-template-columns:1fr;gap:10px}.panel,.tile{padding:14px}.formgrid{grid-template-columns:1fr}.hero h1{font-size:34px}.top{gap:8px}.tabs{width:100%}.tabs button{flex:1}.timeline button{min-width:65px;padding:8px;font-size:12px}}@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}}\n</style></head><body><main><header class="top"><div class="brand">ÇAM Akademi <small> / ÖĞRENME ZEKÂSI</small></div><div class="tabs"><button id="real" aria-pressed="false">Benim profilim</button><button id="demo" aria-pressed="true">Öğrenci simülasyonu</button></div></header><section id="hero" class="hero"><div class="copy"><div id="eyebrow" class="eyebrow"></div><h1 id="title"></h1><p id="intro"></p></div><svg class="helix" id="helix" viewBox="0 0 440 260" aria-hidden="true"></svg></section><div id="timeline" class="timeline"></div><div id="content"></div><p class="sub" style="margin-top:18px">ÇAM Akademi · Ar-Ge prototipi · Kişisel veriler oturumluk; demo veriler gerçek kayıtlarla birleştirilmez.</p></main><script>\n\'use strict\';const REAL=__CAM_DNA_DATA__,PAGE=__CAM_DNA_PAGE__;const $=id=>document.getElementById(id);const names=[\'Türkçe\',\'Matematik\',\'Tarih\',\'Coğrafya\',\'Vatandaşlık\',\'Güncel bilgiler\'],maxima=[30,30,27,18,9,6],coeff=[.52,.52,.43,.43,.43,.43];const demoRows=[{day:0,h:0,q:0,rate:null,ex:0,skills:[null,null,null,null,null,null],nets:[13,6,11,7,3,2],score:63.6},{day:30,h:55,q:1390,rate:58,ex:4,skills:[65,40,56,54,53,50],nets:[16,8,13,8,3,2],score:67.5},{day:90,h:188,q:4740,rate:72,ex:15,skills:[79,53,74,70,66,67],nets:[19,10,16,10,5,3],score:74.1},{day:150,h:342,q:8420,rate:83,ex:28,skills:[92,63,88,83,76,79],nets:[20,12,17,11,5,3],score:76.45}];let demo=true,idx=3;const defaultGoal={org:\'Orman Genel Müdürlüğü\',city:\'Elazığ\',role:\'Destek personeli\',target:82.3};let demoGoals=[defaultGoal],realGoals=[],chosen={demo:0,real:0};let realInput={score:\'\',nets:Array(6).fill(\'\')};let adjusted=null;const tr=(n,d=0)=>Number(n).toLocaleString(\'tr-TR\',{minimumFractionDigits:d,maximumFractionDigits:d});const esc=s=>String(s).replace(/[&<>"\']/g,c=>({\'&\':\'&amp;\',\'<\':\'&lt;\',\'>\':\'&gt;\',\'"\':\'&quot;\',"\'":\'&#39;\'}[c]));const sum=a=>a.reduce((s,n)=>s+n,0);const clamp=(n,a,b)=>Math.max(a,Math.min(b,n));const tile=(k,v,n=\'\')=>`<div class="tile"><small>${k}</small><strong>${v}</strong><small>${n}</small></div>`;const bar=v=>`<div class="bar"><i style="width:${clamp(v||0,0,100)}%"></i></div>`;const row=()=>demoRows[idx];const isCareer=PAGE===\'career\';let t=0;const reduced=matchMedia(\'(prefers-reduced-motion: reduce)\').matches;function helix(){let a=[],b=[],rungs=\'\';for(let i=0;i<=55;i++){let x=20+i*7.6,y=130+56*Math.sin(i*.23+t);a.push(`${x},${y}`);b.push(`${x},${260-y}`);if(i%3===0)rungs+=`<line x1="${x}" x2="${x}" y1="${y}" y2="${260-y}" stroke="#96c7ec" stroke-opacity=".31" stroke-width="1.8"/>`;} $(\'helix\').innerHTML=`<g transform="rotate(-24 220 130)">${rungs}<polyline points="${a.join(\' \')}" fill="none" stroke="#8de5d0" stroke-width="3"/><polyline points="${b.join(\' \')}" fill="none" stroke="#a5b9ff" stroke-width="3"/>${a.filter((_,i)=>i%3===0).map(p=>`<circle cx="${p.split(\',\')[0]}" cy="${p.split(\',\')[1]}" r="3" fill="#bdf9e5"/>`).join(\'\')}</g>`;if(!reduced){t+=.021;requestAnimationFrame(helix)}}helix();\nfunction radar(values){const n=6,cx=170,cy=133,R=88;const point=(i,v)=>[cx+R*v*Math.sin(i*2*Math.PI/n),cy-R*v*Math.cos(i*2*Math.PI/n)];const poly=v=>v.map((x,i)=>point(i,(x||0)/100).join(\',\')).join(\' \');return `<svg class="viz" viewBox="0 0 340 270" role="img" aria-label="Ders başarı oranları">${[20,40,60,80,100].map(v=>`<polygon points="${poly(Array(6).fill(v))}" fill="none" stroke="#9ab3e0" stroke-opacity=".2"/>`).join(\'\')}${names.map((s,i)=>{let p=point(i,1),l=point(i,1.30);return `<line x1="${cx}" y1="${cy}" x2="${p[0]}" y2="${p[1]}" stroke="#9ab3e0" stroke-opacity=".2"/><text x="${l[0]}" y="${l[1]+4}" text-anchor="middle">${i===5?\'Güncel\':s}</text>`}).join(\'\')}${values.some(v=>v!==null)?`<polygon points="${poly(values)}" fill="#81e6cd" fill-opacity=".16" stroke="#81e6cd" stroke-width="2"/>`:\'\'}${values.map((v,i)=>v===null?\'\':`<circle cx="${point(i,v/100)[0]}" cy="${point(i,v/100)[1]}" r="4" fill="#b6f5df"/>`).join(\'\')}</svg>`}\nfunction trend(){const v=demoRows.slice(0,idx+1).map(r=>sum(r.nets));let pts=v.map((n,i)=>`${28+i*88},${142-n/90*122}`);return `<svg class="viz" viewBox="0 0 340 168" role="img" aria-label="Örnek net gelişimi">${[0,30,60,90].map(n=>`<line x1="28" y1="${142-n/90*122}" x2="308" y2="${142-n/90*122}" stroke="#a0b7ef25"/><text x="3" y="${146-n/90*122}">${n}</text>`).join(\'\')}<polyline points="${pts.join(\' \')}" fill="none" stroke="#81e6cd" stroke-width="3" stroke-linejoin="round"/>${pts.map((p,i)=>`<circle cx="${p.split(\',\')[0]}" cy="${p.split(\',\')[1]}" r="4" fill="#81e6cd"/><text x="${p.split(\',\')[0]}" y="${Number(p.split(\',\')[1])-10}" text-anchor="middle">${tr(v[i])}</text>`).join(\'\')}${[\'İlk gün\',\'1. ay\',\'3. ay\',\'5. ay\'].map((s,i)=>`<text x="${28+i*88}" y="160" text-anchor="middle">${s}</text>`).join(\'\')}</svg>`}\nfunction renderDNA(){const d=row(),skills=demo?d.skills:REAL.skills;let count=demo?d.q:REAL.q,rate=demo?d.rate:REAL.rate,h=demo?d.h:REAL.hours,weak=skills.map((v,i)=>({v,i})).filter(x=>x.v!==null).sort((a,b)=>a.v-b.v)[0];$(\'content\').innerHTML=`<div class="fade"><div class="grid">${tile(\'Toplam çalışma\',tr(h, demo?0:1)+\' sa.\',\'Kaydedilen süre\')}${tile(\'Çözülen soru\',tr(count),\'Cevap kayıtları\')}${tile(\'Doğru oranı\',rate===null?\'—\':\'%\'+tr(rate),\'Yanıtlanan sorularda\')}${tile(demo?\'Sınav provası\':\'Tamamlanan konu\',tr(demo?d.ex:REAL.done),demo?\'Örnek geçmiş\':\'Konu listelerinden\')}</div><div class="pair"><section class="panel"><div class="row"><h2>Öğrenme haritan</h2><span class="tag">${demo?\'Örnek profil\':\'Oturum verisi\'}</span></div>${skills.every(v=>v===null)?\'<div class="empty">Henüz cevap kaydın yok. Soru bankasında çalıştıkça haritan oluşacak.</div>\':radar(skills)}<p class="sub">${demo?\'Örnek ders başarı oranları.\':\'Cevap doğruluk oranı; genel bilgi seviyesi veya gelecekteki başarı tahmini değildir. Verisi olmayan dersler çizimde sıfır konumunda, aşağıda — olarak gösterilir.\'}</p>${names.map((n,i)=>`<div class="row"><span>${n}</span><b>${skills[i]===null?\'—\':\'%\'+tr(skills[i])}</b></div>${bar(skills[i])}`).join(\'\')}</section><section class="panel"><h2>Gelişim yolculuğun</h2>${demo?`<div class="score">${tr(sum(d.nets))} <small style="font-size:14px">net</small></div>${trend()}<p class="sub">Örnek tam deneme netleri · gerçekleşmiş öğrenci performansı değildir.</p>`:\'<div class="empty">Gerçek tam deneme geçmişi henüz DNA’ya bağlı değil. Oturumdaki kısa testlerden tam sınav neti hesaplamıyoruz.</div>\'}<h2 style="margin-top:22px">Bugünkü pusulan</h2>${weak?`<div class="insight"><b>${names[weak.i]} · öncelikli inceleme</b><p>${demo?\'Örnek profilde doğruluk oranı diğer derslere göre daha düşük.\':\'Mevcut cevaplarda en düşük doğruluk bu derste. Az sayıda soru ile kesin değerlendirme yapılamaz.\'}</p></div>`:\'<div class="insight"><b>İlk adım</b><p>Soru çöz ve çalışma oturumlarını kaydet.</p></div>\'}${demo&&idx===3?\'<div class="insight"><b>Tekrar zamanı · örnek</b><p>Osmanlı yenileşme dönemi 18 gündür tekrar edilmedi. Kısa bir tekrar planla.</p></div><div class="insight"><b>Çalışma ritmi · örnek</b><p>19.00–21.00 arasında daha düzenli çalışma.</p></div>\':\'\'}<div class="insight"><b>Hedefe bağlan</b><p>Kariyer Pusulası kutucuğunda hedef kadronu ve deneme netlerini karşılaştır.</p></div></section></div>${demo?\'<div class="notice">150 günlük simülasyon tamamen kurgusaldır. Öğrenme artışı veya atama sonucu vaat etmez.</div>\':\'<div class="notice">Yalnızca bu tarayıcı oturumunda kaydedilen soru bankası / kısa deneme cevapları, çalışma süreleri ve konu işaretleri kullanılıyor. Atlas, tarih ve tam ekran sınav verileri henüz bağlı değil.</div>\'}</div>`}\nfunction goals(){return demo?demoGoals:realGoals}function selected(){return goals()[chosen[demo?\'demo\':\'real\']]||null}function baseline(){if(demo)return {score:row().score,nets:row().nets.slice()};if(realInput.score===\'\'||realInput.nets.some(n=>n===\'\'))return null;return {score:Number(realInput.score),nets:realInput.nets.map(Number)}}function renderCareer(){let g=selected(),b=baseline();if(b&&!adjusted)adjusted=b.nets.slice();$(\'content\').innerHTML=`<div class="fade"><div class="notice">${demo?\'Örnek öğrenci ve kadro · 82,30 puan kullanıcı tarafından verilen varsayımsal örnektir; resmî OGM taban puanı değildir.\':\'Kendi hedefini gir. Geçmiş taban puanını resmî kaynaktan kontrol et; burada otomatik atama verisi yok.\'} Puan senaryoları kalibre edilmemiş gösterim modelidir; gerçek KPSS puanı ve atanma olasılığı değildir.</div><div class="pair"><section class="panel"><div class="row"><h2>Hedef kadrolarım</h2><span class="tag">${esc(REAL.level)} · ${demo?\'Demo\':\'Kişisel\'}</span></div><div id="goalList"></div><form id="goalForm"><div class="formgrid"><label>Kurum<input id="org" required maxlength="90" placeholder="Kurum adı"></label><label>İl<input id="city" required maxlength="50" placeholder="Elazığ"></label><label>Kadro<input id="role" required maxlength="90" placeholder="Destek personeli"></label><label>Karşılaştırma puanı<input id="target" required type="number" min="0" max="100" step=".01" placeholder="82,30"></label></div><button class="primary" style="margin-top:12px" type="submit">Hedef ekle</button></form><p class="sub">Hedefler bu ekranda tutulur; sayfadan çıkıldığında sıfırlanır. Uygunluk şartları henüz kontrol edilmez.</p></section><section class="panel"><h2>Mevcut deneme profilin</h2>${demo?`<div class="score">${tr(b.score,2)}</div><p>Örnek başlangıç puanı · ${tr(sum(b.nets))} net</p>${names.map((n,i)=>`<div class="row"><span>${n}</span><b>${tr(b.nets[i])} / ${maxima[i]}</b></div>`).join(\'\')}`:`<form id="baseForm"><label class="field">Bilinen son KPSS / deneme puanın (0–100)<input id="baseScore" type="number" required min="0" max="100" step=".01" value="${esc(realInput.score)}" placeholder="Ölçülmüş puan"></label><div class="formgrid" style="margin-top:10px">${names.map((n,i)=>`<label>${n}<input id="base${i}" type="number" required min="${-maxima[i]/4}" max="${maxima[i]}" step=".25" value="${esc(realInput.nets[i])}" placeholder="Net"></label>`).join(\'\')}</div><button class="primary" style="margin-top:12px" type="submit">Netleri kullan</button></form><p class="sub">DNA kısa test sonuçlarından resmî KPSS puanı üretmez; tam deneme netlerini sen giriyorsun.</p>`}</section></div><section class="panel" id="sim"></section></div>`;renderGoals();renderSim();$(\'goalForm\').onsubmit=e=>{e.preventDefault();let a={org:$(\'org\').value.trim(),city:$(\'city\').value.trim(),role:$(\'role\').value.trim(),target:Number($(\'target\').value)};if(!a.org||!a.city||!a.role)return;goals().push(a);chosen[demo?\'demo\':\'real\']=goals().length-1;$(\'goalForm\').reset();renderGoals();renderSim()};if(!demo)$(\'baseForm\').onsubmit=e=>{e.preventDefault();realInput={score:$(\'baseScore\').value,nets:names.map((_,i)=>$(\'base\'+i).value)};adjusted=baseline().nets.slice();renderSim()}}\nfunction renderGoals(){$(\'goalList\').innerHTML=goals().length?goals().map((g,i)=>`<div class="goal ${g===selected()?\'selected\':\'\'}"><span><b>${esc(g.org)}</b><br><small>${esc(g.city)} · ${esc(g.role)} · ${tr(g.target,2)} puan</small></span><div><button type="button" data-pick="${i}" aria-pressed="${g===selected()}">Seç</button> <button type="button" data-del="${i}" aria-label="Hedefi sil">Sil</button></div></div>`).join(\'\'):\'<div class="empty">Henüz hedef eklenmedi.</div>\';$(\'goalList\').querySelectorAll(\'[data-pick]\').forEach(e=>e.onclick=()=>{chosen[demo?\'demo\':\'real\']=Number(e.dataset.pick);renderGoals();renderSim()});$(\'goalList\').querySelectorAll(\'[data-del]\').forEach(e=>e.onclick=()=>{goals().splice(Number(e.dataset.del),1);chosen[demo?\'demo\':\'real\']=Math.min(chosen[demo?\'demo\':\'real\'],Math.max(0,goals().length-1));renderGoals();renderSim()})}\nfunction estimate(b,n){return clamp(b.score+sum(n.map((v,i)=>(v-b.nets[i])*coeff[i])),0,100)}function renderSim(){const b=baseline(),g=selected();if(!b||!g){$(\'sim\').innerHTML=\'<h2>Net senaryosu</h2><div class="empty">Bir hedef seç ve geçerli deneme puanını/netlerini gir. Ardından senaryolar açılacak.</div>\';return}if(!adjusted)adjusted=b.nets.slice();$(\'sim\').innerHTML=`<div class="row"><h2>Hedefe giden yol</h2><span class="tag">Varsayımsal model</span></div><div class="grid" style="grid-template-columns:repeat(2,minmax(0,1fr))">${tile(\'Hedef puan\',tr(g.target,2),esc(g.city)+\' · \'+esc(g.role))}${tile(\'Başlangıç farkı\',tr(Math.max(0,g.target-b.score),2),\'Hedefe kalan puan\')}</div><div class="pair"><div><h3>Netlerini değiştir</h3>${names.map((n,i)=>`<div class="sliderrow"><div class="row"><label for="net${i}">${n}</label><b id="v${i}"></b></div><input type="range" id="net${i}" min="${-maxima[i]/4}" max="${maxima[i]}" step=".25" value="${adjusted[i]}"></div>`).join(\'\')}<button id="reset" type="button">Başlangıç netlerine dön</button></div><div><h3>Örnek puan aralığı</h3><div id="projection"></div><h3 style="margin-top:16px">Temkinli senaryo için net planı</h3><div id="plan"></div></div></div><div class="notice">Model: başlangıç puanı + Genel Yetenek net farkı × 0,52 + Genel Kültür net farkı × 0,43. Temkinli / iyimser değerler ±2,2 puanlık örnek farktır; istatistiksel güven aralığı veya en kötü durum garantisi değildir. Ders kapasiteleri prototip dağılımıdır. Resmî puan hesaplaması yıl, puan türü ve standardizasyona bağlıdır.</div>`;names.forEach((_,i)=>$(\'net\'+i).oninput=e=>{adjusted[i]=Number(e.target.value);updateProjection()});$(\'reset\').onclick=()=>{adjusted=b.nets.slice();renderSim()};updateProjection()}\nfunction updateProjection(){const b=baseline(),g=selected(),n=adjusted,mid=estimate(b,n),low=clamp(mid-2.2,0,100),high=clamp(mid+2.2,0,100);names.forEach((_,i)=>$(\'v\'+i).textContent=tr(n[i],2)+\' / \'+maxima[i]);$(\'projection\').innerHTML=`<div class="score">${tr(sum(n),2)} <small style="font-size:14px">net</small></div><p>Başlangıca göre ${tr(sum(n)-sum(b.nets),2)} net değişim</p>${[[\'Temkinli\',low],[\'Ortalama\',mid],[\'İyimser\',high]].map(([k,v])=>`<div class="scenario"><div class="row"><span>${k}</span><strong style="color:${v>=g.target?\'#81e6cd\':\'#f2d4a3\'}">${tr(v,2)}</strong></div>${bar(v)}<small>${v>=g.target?\'Örnek hedefin üzerinde\':tr(g.target-v,2)+\' puan eksik\'}</small></div>`).join(\'\')}`;let p=b.nets.slice();let order=[0,1,2,3,4,5].sort((i,j)=>((demo?row().skills[i]:REAL.skills[i])??101)-((demo?row().skills[j]:REAL.skills[j])??101));let guard=0;while(clamp(estimate(b,p)-2.2,0,100)+1e-9<g.target&&guard++<800){let i=order.find(i=>p[i]+.25<=maxima[i]+1e-9);if(i===undefined)break;p[i]+=.25}let feasible=clamp(estimate(b,p)-2.2,0,100)+1e-9>=g.target;$(\'plan\').innerHTML=feasible?`<div class="score" style="font-size:28px">+${tr(sum(p)-sum(b.nets),2)} net</div>${p.map((v,i)=>v>b.nets[i]?`<div class="row"><span>${names[i]}</span><b>${tr(b.nets[i],2)} → ${tr(v,2)}</b></div>`:\'\').join(\'\')}<p class="sub">Mevcut başlangıçtan, örnek katsayılarla ve ders kapasitesi sınırlarıyla yapılan otomatik senaryo. Öğrenme başarısı garantisi değil.</p><button id="apply" class="primary" style="margin-top:8px">Bu senaryoyu dene</button>`:\'<div class="empty">Bu varsayımsal temkinli modelde mevcut sınırlar içinde hedefe ulaşan plan bulunamadı.</div>\';if(feasible)$(\'apply\').onclick=()=>{adjusted=p.slice();renderSim()}}\nfunction render(){ $(\'real\').setAttribute(\'aria-pressed\',!demo);$(\'demo\').setAttribute(\'aria-pressed\',demo);$(\'hero\').classList.toggle(\'career\',isCareer);$(\'eyebrow\').textContent=demo?\'AR-GE / 150 GÜNLÜK ÖĞRENCİ SİMÜLASYONU\':\'KİŞİSEL PROFİL / OTURUM VERİSİ\';$(\'title\').textContent=isCareer?\'Kariyer Pusulası\':\'ÇAM DNA\';$(\'intro\').textContent=isCareer?\'Hayalindeki kadroyu seç. Netlerini değiştir, hedefinle arandaki farkı keşfet.\':\'Çalışmaların, öğrenme haritan ve gelişim yolculuğun. Kendi eğitim profilini keşfet.\';$(\'timeline\').innerHTML=demo?[\'İlk gün\',\'1. ay\',\'3. ay\',\'5. ay\'].map((n,i)=>`<button data-time="${i}" aria-pressed="${i===idx}">${n}</button>`).join(\'\'):\'\';$(\'timeline\').querySelectorAll(\'button\').forEach(e=>e.onclick=()=>{idx=Number(e.dataset.time);adjusted=null;render()});isCareer?renderCareer():renderDNA()}\n$(\'real\').onclick=()=>{if(demo){demo=false;adjusted=null;render()}};$(\'demo\').onclick=()=>{if(!demo){demo=true;adjusted=null;render()}};render();\n</script></body></html>\n'
# V035 — independent oral-learning prototype; no model or persistence.
SOZLU_HTML = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>ÇAM Sözlü</title><style>\n:root{color-scheme:dark;--ink:#f4f6fc;--muted:#a4b5d0;--mint:#a7ead9;--line:#b2c7f025;--gold:#e8cba0}*{box-sizing:border-box}body{margin:0;background:#080e1b;color:var(--ink);font:14px/1.55 system-ui,-apple-system,\'Segoe UI\',sans-serif}button,textarea{font:inherit}button{cursor:pointer;border:1px solid var(--line);border-radius:13px;background:#18263c;color:var(--ink);min-height:44px;padding:10px 16px;transition:background .2s,transform .2s,border-color .2s}button:hover{background:#263c57;border-color:#a7ead976}button:active{transform:scale(.98)}button:disabled{opacity:.4;cursor:default}button:focus-visible,textarea:focus-visible{outline:2px solid var(--mint);outline-offset:3px}.primary{background:var(--mint);border-color:var(--mint);color:#102c32;font-weight:700}.primary:hover{background:#cef6ea}.quiet{background:#101b2b}.shell{max-width:1180px;margin:auto;padding:clamp(12px,3vw,32px)}header{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:16px}.brand{font-size:18px;font-weight:720;letter-spacing:-.035em}.brand span{font-size:10px;letter-spacing:.2em;color:var(--mint);margin-left:9px;font-weight:650}.top-actions{display:flex;gap:8px;flex-wrap:wrap}.top-actions button{font-size:12px}.studio{position:relative;isolation:isolate;overflow:hidden;border:1px solid var(--line);border-radius:26px;background:radial-gradient(ellipse at 50% 28%,#263b61 0%,#17263f 28%,#0c1527 64%,#090f1d 100%);text-align:center;padding:clamp(22px,4vw,44px) clamp(14px,4vw,44px) 26px;min-height:350px}.studio:before{content:\'\';position:absolute;inset:0;z-index:-1;opacity:.22;background:linear-gradient(115deg,transparent 45%,#a6baff24 50%,transparent 55%),repeating-linear-gradient(90deg,transparent 0 79px,#bbcbf016 80px),repeating-linear-gradient(0deg,transparent 0 79px,#bbcbf016 80px);mask-image:radial-gradient(ellipse at center,#000,transparent 75%)}.eyebrow{color:var(--mint);font-size:10px;letter-spacing:.21em;font-weight:700;text-transform:uppercase}.studio h1{font-size:clamp(32px,5vw,55px);line-height:1.08;letter-spacing:-.055em;margin:8px 0 10px;font-weight:660}.studio p{color:#c3d1e5;max-width:550px;margin:0 auto}.orb{position:relative;width:clamp(148px,23vw,216px);aspect-ratio:1;margin:20px auto 14px;display:grid;place-items:center}.orb:before,.orb:after,.orbit{content:\'\';position:absolute;inset:0;border-radius:50%;border:1px solid #a9caff45;box-shadow:0 0 34px #7cbaff12;pointer-events:none}.orb:before{inset:8%;border-color:#a7ead96c;animation:breathe 4s ease-in-out infinite}.orb:after{inset:-5%;border-color:#a7ead921;animation:breathe 4s ease-in-out infinite reverse}.orbit{border-top:2px solid #b4f9e5;animation:spin 9s linear infinite}.core{width:76%;aspect-ratio:1;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 34% 24%,#42668a,#1b304d 53%,#0c1729 100%);box-shadow:inset 0 0 28px #c2e0f92a,0 0 45px #87cbff28;border:1px solid #d3e7ff48}.core svg{width:62%;filter:drop-shadow(0 3px 18px #f9d8a23b)}@keyframes spin{to{transform:rotate(360deg)}}@keyframes breathe{50%{transform:scale(1.07);opacity:.65}}.wave{display:flex;align-items:center;justify-content:center;gap:4px;height:34px;margin:6px auto}.wave i{width:3px;height:8px;border-radius:6px;background:linear-gradient(#e7fffa,#73b8c6);opacity:.65;transition:height .3s}.studio.speaking .wave i,.studio.listening .wave i{animation:wave .85s ease-in-out infinite alternate;animation-delay:calc(var(--i)*-91ms)}@keyframes wave{to{height:calc(12px + var(--h)*1px);opacity:1}}.status{color:var(--mint);font-size:12px;letter-spacing:.04em;min-height:20px}.choices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:16px 0}.choice{text-align:left;display:flex;flex-direction:column;gap:6px;padding:18px;background:linear-gradient(135deg,#17263e,#101a2c);min-width:0}.choice[aria-pressed=true]{border-color:var(--mint);background:linear-gradient(135deg,#203e4e,#142637)}.choice small{color:var(--gold);font-size:10px;letter-spacing:.12em}.choice strong{font-size:16px}.choice span{font-size:12px;color:var(--muted)}.section-head{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin:20px 0 9px}.section-head h2,.panel h2{font-size:18px;letter-spacing:-.03em;margin:0}.panel{background:linear-gradient(145deg,#152238,#101a2b);border:1px solid var(--line);border-radius:18px;padding:clamp(15px,3vw,24px);margin:12px 0}.panel p{color:#becde0;margin:7px 0}.sub,small{font-size:12px;color:var(--muted)}.row{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}.controls{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}.controls button{flex:1;min-width:120px}.notice{color:#dbcbaf;font-size:12px;border-left:2px solid #cbb48a;padding:2px 10px;margin:14px 0;line-height:1.6}.question{font-size:clamp(19px,3vw,29px)!important;font-weight:620;letter-spacing:-.035em;color:var(--ink)!important;line-height:1.35}.progress{height:5px;background:#ffffff15;border-radius:9px;margin:12px 0;overflow:hidden}.progress i{display:block;height:100%;background:linear-gradient(90deg,#809ff0,#a7ead9);border-radius:9px;transition:width .4s}.mic{display:flex;align-items:center;justify-content:center;gap:9px}.mic svg{width:20px;height:20px}.mic[aria-pressed=true]{background:#733d50;color:#fff;border-color:#e7a3a3}.field{display:block;color:#c6d2e6;font-size:13px;margin:10px 0 7px}textarea{width:100%;min-height:124px;resize:vertical;padding:14px;background:#0a1425;color:var(--ink);border:1px solid var(--line);border-radius:12px;line-height:1.6}textarea::placeholder{color:#8396b5}.feedback-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}.feedback-grid .panel{margin:0}.result-item{padding:10px 0;border-bottom:1px solid var(--line);overflow-wrap:anywhere}.result-item:last-child{border:0}.hit{color:var(--mint)}.miss{color:var(--gold)}.big{font-size:clamp(28px,5vw,44px);font-weight:650;letter-spacing:-.05em}.chip{display:inline-block;color:var(--mint);border:1px solid #a7ead947;padding:5px 9px;border-radius:30px;font-size:11px}.fade{animation:enter .45s cubic-bezier(.2,.7,.2,1) both}@keyframes enter{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:translateY(0)}}[hidden]{display:none!important}footer{font-size:11px;color:var(--muted);margin-top:20px}.fullscreen{min-height:100dvh;overflow:auto;background:#080e1b} @media(max-width:650px){.shell{padding:12px}.studio{min-height:310px;border-radius:19px;padding:25px 14px 18px}.choices,.feedback-grid{grid-template-columns:1fr}.choice{min-height:85px;padding:13px;gap:3px}.brand span{display:block;margin-left:0;margin-top:2px}.controls button{min-width:100px}.top-actions button{padding:8px 10px}.panel{padding:14px}.orb{margin:16px auto 8px}}@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}}\n</style></head><body><main class="shell" id="shell"><header><div class="brand">ÇAM Akademi <span> / SÖZLÜ STÜDYO</span></div><div class="top-actions"><button id="full">Tam ekran</button><button id="home" hidden>Stüdyoya dön</button></div></header><section class="studio" id="studio"><div class="eyebrow" id="eyebrow">ANLATTIKÇA ÖĞREN</div><h1 id="heroTitle">Bilgin senin sesin.</h1><p id="heroText">Aslan\'a bir konuyu kendi cümlelerinle anlat. Hatırladığın ana fikirleri birlikte inceleyelim.</p><div class="orb" aria-hidden="true"><div class="orbit"></div><div class="core"><svg viewBox="0 0 100 100" fill="none"><path d="M50 6 65 15 82 17 83 35 94 48 85 63 83 82 64 84 50 95 35 84 17 82 15 63 6 48 17 35 18 17 35 15Z" fill="#d5a968" fill-opacity=".15" stroke="#efd3a0" stroke-width="1.5"/><path d="M50 19 68 28 75 45 67 66 50 81 33 66 25 45 32 28Z" stroke="#f4deb8" stroke-width="2.2"/><path d="m32 28 8 16-11 2m39-18-8 16 11 2M40 44l10 10 10-10M44 58h12l-6 7-6-7Zm6 7v7m-10-1 10 3 10-3" stroke="#f4deb8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="39" cy="47" r="2.2" fill="#a7ead9"/><circle cx="61" cy="47" r="2.2" fill="#a7ead9"/></svg></div></div><div class="wave" id="wave" aria-hidden="true"></div><div class="status" id="status" role="status" aria-live="polite">Aslan · Hazır</div></section><section id="lobby" class="fade"><div class="section-head"><h2>Bugün ne anlatmak istersin?</h2><span class="sub">2 soru · Konu başına</span></div><div class="choices" id="choices"></div><div class="controls"><button class="primary" id="start">Sözlüye başla</button><button id="demo">Örnek öğrenci deneyimi</button></div><div class="notice">Ar-Ge modu: değerlendirme yapay zekâ değil, önceden belirlenmiş anahtar ifadelerle çalışır. Mikrofon kullanırsan tarayıcının konuşma tanıma hizmeti sesi işleyebilir. ÇAM bu prototipte ses veya metni kendi sunucusuna kaydetmez. Yazılı cevap da verebilirsin.</div></section><section id="session" hidden><div class="panel fade"><div class="row"><span class="chip" id="topicLabel"></span><span class="sub" id="stepLabel"></span></div><div class="progress"><i id="progress"></i></div><p class="question" id="question"></p><div class="controls"><button id="listen">Soruyu sesli dinle</button><button id="stopVoice" class="quiet">Sesi durdur</button></div><label class="field" for="answer">Kendi cümlelerinle anlat</label><textarea id="answer" maxlength="3000" placeholder="Mikrofonu aç veya cevabını buraya yaz…"></textarea><p class="sub" id="speechNote" role="status"></p><div class="controls"><button id="mic" class="mic" aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="9" y="2" width="6" height="13" rx="3"/><path d="M5 11v1a7 7 0 0 0 14 0v-1M12 19v3m-4 0h8"/></svg><span id="micLabel">Mikrofonu aç</span></button><button id="submit" class="primary" disabled>Cevabı incele</button></div><p class="sub">Sesli cevap metne dönüştürülür. Değerlendirmeden önce metni düzenleyebilirsin.</p></div></section><section id="report" hidden><div class="panel fade"><div class="row"><span class="chip" id="reportLabel">İfade analizi</span><span class="sub" id="reportStep"></span></div><div class="big" id="coverage"></div><p id="reportIntro"></p></div><div class="feedback-grid"><div class="panel"><h2 class="hit">Metinde bulunan ifadeler</h2><div id="found"></div></div><div class="panel"><h2 class="miss">Tekrar gözden geçir</h2><div id="missing"></div></div></div><div class="panel"><h2>Örnek anlatım</h2><p id="model"></p><div class="controls"><button id="readModel">Örnek anlatımı dinle</button><button id="retry">Cevabımı geliştir</button><button id="next" class="primary">Sonraki soru</button></div><p class="sub">Bir ifadenin bulunması onun doğru kullanıldığını kanıtlamaz. Bu rapor bilgi doğruluğunu, anlamı veya konuşma kalitesini ölçmez.</p></div></section><section id="finish" hidden><div class="panel fade"><div class="eyebrow">OTURUM ÖZETİ</div><div class="big">Yolculuk tamamlandı.</div><p id="summary"></p><div id="summaryItems"></div><div class="controls"><button id="again" class="primary">Yeni sözlü çalışması</button></div><p class="sub">Sonuçlar sadece bu ekranın oturumunda tutulur. ÇAM DNA entegrasyonu sonraki aşamada yapılacak.</p></div></section><footer>ÇAM Akademi · V035 · Ar-Ge prototipi · Ses ve değerlendirme bağımsız demo bileşenleridir.</footer></main><script>\n\'use strict\';const $=id=>document.getElementById(id);const topics=[{name:\'İstanbul’un Fethi\',subject:\'TARİH\',desc:\'1453 · Hazırlıklar ve sonuçlar\',qs:[{q:\'İstanbul’un fethine giden hazırlıkları ve fetih tarihini kendi cümlelerinle anlatır mısın?\',points:[[\'1453 / 29 Mayıs\',[\'1453\',\'29 mayis\']],[\'II. Mehmet (Fatih)\',[\'fatih\',\'ikinci mehmet\',\'ii mehmet\',\'2 mehmet\']],[\'Rumeli Hisarı\',[\'rumeli hisar\']],[\'Boğazın kontrolü\',[\'bogaz\',\'karadeniz\']],[\'Toplar\',[\'toplar\',\'top dok\',\'sahi\',\'top kullan\']]],model:\'II. Mehmet, İstanbul’un fethi için hazırlıklar yaptı. Rumeli Hisarı ile Boğaz üzerindeki denetim güçlendirildi; kuşatmada toplar kullanıldı. İstanbul 29 Mayıs 1453’te fethedildi.\',sample:\'Fatih Sultan Mehmet, Rumeli Hisarı yaptırdı. Boğazı kontrol altına aldı ve İstanbul 1453 yılında fethedildi.\'},{q:\'İstanbul’un fethinin Osmanlı Devleti ve Bizans açısından sonuçlarını anlat.\',points:[[\'Bizans İmparatorluğu’nun sona ermesi\',[\'bizans\',\'dogu roma\']],[\'İstanbul’un başkent olması\',[\'baskent\']],[\'Osmanlı egemenliğinin güçlenmesi\',[\'egemen\',\'guclen\',\'guc\']],[\'Klasik çağ ayrımında Orta Çağ’ın sonu\',[\'orta cag\',\'yeni cag\']]],model:\'Fetihle Bizans İmparatorluğu sona erdi. İstanbul Osmanlı Devleti’nin başkenti oldu ve devletin bölgedeki egemenliği güçlendi. Geleneksel tarih dönemlendirmesinde bu olay Orta Çağ’ın sonu ve Yeni Çağ’ın başlangıcı kabul edilir.\',sample:\'Bizans sona erdi ve İstanbul Osmanlı başkenti oldu. Osmanlı güçlendi.\'}]},{name:\'Millî Mücadele\',subject:\'TARİH\',desc:\'TBMM · Millî egemenlik\',qs:[{q:\'TBMM ne zaman, nerede ve hangi amaçla açıldı?\',points:[[\'23 Nisan 1920\',[\'23 nisan 1920\']],[\'Ankara\',[\'ankara\']],[\'Millî egemenlik\',[\'milli egemen\',\'ulusal egemen\']],[\'Millî Mücadele\',[\'milli mucadele\',\'kurtulus savasi\']]],model:\'TBMM, 23 Nisan 1920’de Ankara’da açıldı. Millî egemenlik ilkesine dayanan Meclis, Millî Mücadele’nin yönetiminde temel rol üstlendi.\',sample:\'TBMM 23 Nisan 1920 tarihinde Ankara’da açıldı. Millî egemenliği amaçladı.\'},{q:\'Millî egemenlik kavramını kendi cümlelerinle açıkla.\',points:[[\'Egemenlik\',[\'egemen\']],[\'Millete ait olması\',[\'millet\',\'halk\',\'ulus\']],[\'Temsil / seçim\',[\'temsil\',\'secim\',\'secil\']],[\'TBMM\',[\'tbmm\',\'meclis\']]],model:\'Millî egemenlik, egemenliğin millete ait olmasıdır. Millet, anayasal düzen içinde seçtiği temsilciler aracılığıyla bu yetkiyi kullanır. TBMM, millî egemenliğin temel kurumlarından biridir.\',sample:\'Egemenlik halka aittir. Halk temsilcilerini seçer.\'}]},{name:\'Erciyes Dağı\',subject:\'COĞRAFYA\',desc:\'Kayseri · Volkanik dağlar\',qs:[{q:\'Erciyes Dağı’nın konumunu ve oluşum türünü anlatır mısın?\',points:[[\'Kayseri\',[\'kayseri\']],[\'İç Anadolu\',[\'ic anadolu\']],[\'Volkanik dağ\',[\'volkan\',\'yanardag\']]],model:\'Erciyes Dağı, Kayseri’de, İç Anadolu Bölgesi’nde yer alan volkanik kökenli bir dağdır.\',sample:\'Erciyes Kayseri’dedir. Volkanik bir dağdır.\'},{q:\'Erciyes gibi yüksek dağların iklim ve turizm üzerindeki etkilerine örnek ver.\',points:[[\'Yükselti ve sıcaklık ilişkisi\',[\'sicaklik\',\'soguk\']],[\'Kar örtüsü\',[\'kar ort\',\'kar yag\',\'karli\',\'kar tut\']],[\'Kış turizmi / kayak\',[\'kayak\',\'kis turizmi\']]],model:\'Yükselti arttıkça sıcaklık genel olarak azalır. Yüksek kesimlerde kar örtüsü daha uzun süre kalabilir. Erciyes’te bu koşullar kış turizmi ve kayak için elverişli ortam sağlar.\',sample:\'Yükselti arttıkça sıcaklık azalır. Kayak turizmi gelişir.\'}]}];let selected=0,step=0,mode=\'real\',records=[],currentReport=null,recognition=null,listenActive=false,voiceSeq=0,speechActive=false,activeView=\'lobby\';const normal=s=>s.toLocaleLowerCase(\'tr-TR\').normalize(\'NFD\').replace(/[\\u0300-\\u036f]/g,\'\').replace(/ı/g,\'i\').replace(/[^a-z0-9]+/g,\' \').trim();const contains=(text,term)=>(\' \'+text).includes(\' \'+normal(term));const SR=window.SpeechRecognition||window.webkitSpeechRecognition;const canSpeak=!!(window.speechSynthesis&&window.SpeechSynthesisUtterance);const Q=()=>topics[selected].qs[step];\nfor(let i=0;i<23;i++){let e=document.createElement(\'i\');e.style.setProperty(\'--i\',i);e.style.setProperty(\'--h\',Math.round(17*Math.sin(Math.PI*i/22)));$(\'wave\').append(e)}\nfunction status(text,kind=\'\'){ $(\'status\').textContent=text;$(\'studio\').classList.toggle(\'speaking\',kind===\'speaking\');$(\'studio\').classList.toggle(\'listening\',kind===\'listening\') }\nfunction stopVoice(){voiceSeq++;speechActive=false;if(canSpeak)window.speechSynthesis.cancel();status(listenActive?\'Seni dinliyorum…\':\'Aslan · Hazır\',listenActive?\'listening\':\'\')}\nfunction speak(text){stopMic(true);stopVoice();if(!canSpeak){status(\'Seslendirme bu cihazda desteklenmiyor.\');return}let seq=voiceSeq;const u=new SpeechSynthesisUtterance(text);u.lang=\'tr-TR\';u.rate=.92;const voices=speechSynthesis.getVoices();const tr=voices.find(v=>v.lang.toLowerCase().startsWith(\'tr\'));if(tr)u.voice=tr;else{status(\'Türkçe ses bulunamadı; cihazın varsayılan sesi kullanılabilir.\')}u.onstart=()=>{if(seq===voiceSeq){speechActive=true;status(\'Aslan anlatıyor…\',\'speaking\')}};u.onend=()=>{if(seq===voiceSeq){speechActive=false;status(\'Aslan · Hazır\')}};u.onerror=()=>{if(seq===voiceSeq){speechActive=false;status(\'Seslendirme kullanılamadı. Metinden devam edebilirsin.\')}};try{speechSynthesis.speak(u)}catch(e){status(\'Seslendirme başlatılamadı.\')}}\nfunction syncAnswer(){ $(\'submit\').disabled=!$(\'answer\').value.trim()||listenActive }\nfunction micUI(active){listenActive=active;$(\'mic\').setAttribute(\'aria-pressed\',String(active));$(\'micLabel\').textContent=active?\'Dinlemeyi bitir\':\'Mikrofonu aç\';$(\'answer\').readOnly=active;syncAnswer()}\nfunction stopMic(abort=false){const r=recognition;if(!r)return;if(abort){recognition=null;micUI(false);try{r.abort()}catch(e){};return}try{r.stop();$(\'speechNote\').textContent=\'Konuşma metni tamamlanıyor…\';}catch(e){recognition=null;micUI(false)}}\nfunction startMic(){if(!SR){$(\'speechNote\').textContent=\'Bu tarayıcı ses tanımayı desteklemiyor. Cevabını yazabilirsin.\';return}stopVoice();let r;try{r=new SR()}catch(e){$(\'speechNote\').textContent=\'Mikrofon başlatılamadı. Yazılı devam et.\';return}recognition=r;const prefix=$(\'answer\').value.trim();r.lang=\'tr-TR\';r.continuous=true;r.interimResults=true;r.onstart=()=>{if(recognition!==r)return;status(\'Seni dinliyorum…\',\'listening\');$(\'speechNote\').textContent=\'Konuşman metne dönüştürülüyor.\'};r.onresult=e=>{if(recognition!==r)return;let words=[];for(let i=0;i<e.results.length;i++)words.push(e.results[i][0].transcript);$(\'answer\').value=[prefix,words.join(\' \')].filter(Boolean).join(\' \').slice(0,3000);syncAnswer()};r.onerror=e=>{if(recognition!==r)return;$(\'speechNote\').textContent=\'Ses tanıma tamamlanamadı (\'+e.error+\'). Mikrofon iznini kontrol et veya yazılı devam et.\';recognition=null;micUI(false);status(\'Yazılı cevap verebilirsin.\');try{r.abort()}catch(_){}};r.onend=()=>{if(recognition!==r)return;recognition=null;micUI(false);status(\'Aslan · Hazır\');$(\'speechNote\').textContent=\'Metni kontrol edip değerlendirmeye geçebilirsin.\'};try{micUI(true);$(\'speechNote\').textContent=\'Mikrofon izni bekleniyor…\';r.start()}catch(e){recognition=null;micUI(false);$(\'speechNote\').textContent=\'Mikrofon başlatılamadı. Yazılı devam et.\'}}\nfunction show(id){activeView=id;for(let name of [\'lobby\',\'session\',\'report\',\'finish\'])$(name).hidden=name!==id;$(\'home\').hidden=id===\'lobby\';if(id===\'lobby\'){ $(\'heroTitle\').textContent=\'Bilgin senin sesin.\';$(\'heroText\').textContent=\'Aslan’a bir konuyu kendi cümlelerinle anlat. Hatırladığın ana fikirleri birlikte inceleyelim.\';$(\'eyebrow\').textContent=\'ANLATTIKÇA ÖĞREN\'}else{$(\'eyebrow\').textContent=mode===\'demo\'?\'ÖRNEK ÖĞRENCİ DENEYİMİ\':\'KİŞİSEL SÖZLÜ ÇALIŞMASI\';$(\'heroTitle\').textContent=id===\'finish\'?\'Her anlatım bir adım.\':\'Aslan ile sözlü.\';$(\'heroText\').textContent=id===\'report\'?\'Anlatımını gözden geçir. Eksik kalan ifadeleri yeniden çalış.\':id===\'finish\'?\'Bir konuyu kendi cümlelerinle ifade ettin.\':\'Hazırsan kendi cümlelerinle anlat.\'}$(id).classList.remove(\'fade\');void $(id).offsetWidth;$(id).classList.add(\'fade\')}\nfunction choose(i){selected=i;[...$(\'choices\').children].forEach((b,j)=>b.setAttribute(\'aria-pressed\',String(i===j)))}topics.forEach((t,i)=>{const b=document.createElement(\'button\');b.className=\'choice\';b.innerHTML=`<small>${t.subject}</small><strong>${t.name}</strong><span>${t.desc}</span>`;b.onclick=()=>choose(i);$(\'choices\').append(b)});choose(0);\nfunction renderQuestion(value=\'\'){stopMic(true);stopVoice();show(\'session\');$(\'topicLabel\').textContent=topics[selected].name;$(\'stepLabel\').textContent=`Soru ${step+1} / ${topics[selected].qs.length}`;$(\'progress\').style.width=((step+1)/topics[selected].qs.length*100)+\'%\';$(\'question\').textContent=Q().q;$(\'answer\').value=value;$(\'speechNote\').textContent=SR?\'Mikrofon yalnızca sen açtığında çalışır.\':\'Ses tanıma desteklenmiyor; yazılı cevap verebilirsin.\';$(\'mic\').disabled=!SR;$(\'listen\').disabled=!canSpeak;$(\'stopVoice\').disabled=!canSpeak;syncAnswer()}\nfunction start(m){mode=m;step=0;records=[];renderQuestion(m===\'demo\'?Q().sample:\'\');if(m===\'demo\'){evaluate()}else speak(Q().q)}\nfunction fillItems(id,items,empty){const el=$(id);el.replaceChildren();for(const val of items.length?items:[empty]){let d=document.createElement(\'div\');d.className=\'result-item\';d.textContent=val;el.append(d)}}\nfunction evaluate(){let text=$(\'answer\').value.trim();if(!text||listenActive)return;stopMic(true);stopVoice();let norm=normal(text),found=[],missing=[];for(let [label,terms] of Q().points)(terms.some(t=>contains(norm,t))?found:missing).push(label);currentReport={text,found,missing,total:Q().points.length};show(\'report\');$(\'reportLabel\').textContent=mode===\'demo\'?\'Örnek veri · İfade analizi\':\'Kural tabanlı ifade analizi\';$(\'reportStep\').textContent=`Soru ${step+1} / ${topics[selected].qs.length}`;$(\'coverage\').textContent=`${found.length} / ${Q().points.length} ana fikir ifadesi`;$(\'reportIntro\').textContent=\'Metinde eşleşen anahtar ifadeler. Bu bir sınav notu veya doğruluk puanı değildir.\';fillItems(\'found\',found,\'Henüz eşleşme bulunamadı.\');fillItems(\'missing\',missing,\'Belirlenen bütün ifadeler metinde geçiyor.\');$(\'model\').textContent=Q().model;$(\'next\').textContent=step===topics[selected].qs.length-1?\'Oturumu tamamla\':\'Sonraki soru\';$(\'readModel\').disabled=!canSpeak}\nfunction toLobby(){if(activeView!==\'lobby\'&&mode===\'real\'&&($(\'answer\').value.trim()||records.length)&&activeView!==\'finish\'&&!confirm(\'Bu oturumdaki cevaplar silinecek. Stüdyoya dönülsün mü?\'))return;stopMic(true);stopVoice();records=[];currentReport=null;$(\'answer\').value=\'\';show(\'lobby\')}\nfunction next(){stopVoice();records[step]=currentReport;if(step+1<topics[selected].qs.length){step++;renderQuestion(mode===\'demo\'?Q().sample:\'\');if(mode===\'demo\')evaluate();else speak(Q().q)}else{show(\'finish\');let n=records.reduce((s,r)=>s+r.found.length,0),all=records.reduce((s,r)=>s+r.total,0);$(\'summary\').textContent=`${mode===\'demo\'?\'Örnek öğrenci: \':\'\'}${records.length} soru tamamlandı. ${n}/${all} anahtar ifade eşleşti. Bu bir başarı puanı değildir.`;fillItems(\'summaryItems\',records.map((r,i)=>`Soru ${i+1} · ${r.found.length}/${r.total} ifade eşleşti`),\'\');}}\n$(\'start\').onclick=()=>start(\'real\');$(\'demo\').onclick=()=>start(\'demo\');$(\'listen\').onclick=()=>speak(Q().q);$(\'stopVoice\').onclick=stopVoice;$(\'mic\').onclick=()=>listenActive?stopMic():startMic();$(\'answer\').oninput=syncAnswer;$(\'submit\').onclick=evaluate;$(\'readModel\').onclick=()=>speak(Q().model);$(\'retry\').onclick=()=>{let v=currentReport.text;renderQuestion(v)};$(\'next\').onclick=next;$(\'home\').onclick=toLobby;$(\'again\').onclick=toLobby;$(\'full\').onclick=async()=>{try{if(document.fullscreenElement){await document.exitFullscreen()}else if(document.documentElement.requestFullscreen){await document.documentElement.requestFullscreen()}else status(\'Bu cihazda tam ekran desteklenmiyor.\')}catch(e){status(\'Tam ekran kullanılamıyor; tarayıcı görünümünde devam edebilirsin.\')}};document.addEventListener(\'fullscreenchange\',()=>{$(\'full\').textContent=document.fullscreenElement?\'Tam ekrandan çık\':\'Tam ekran\'});window.addEventListener(\'pagehide\',()=>{stopMic(true);stopVoice()});\n</script></body></html>\n'
if s.page=='ÇAM Sözlü':
    import streamlit.components.v1 as _sozlu_components
    st.markdown("""<style>
    .stApp{background:#080e1b!important}
    .block-container{max-width:1280px!important;padding-top:1rem!important;padding-bottom:1rem!important}
    .st-key-cam_topbar{display:none!important}
    .st-key-sozlu_home button{background:#18263c!important;color:#f4f6fc!important;border:1px solid #b2c7f025!important;min-height:44px!important}
    .st-key-sozlu_home button p{color:#f4f6fc!important}
    </style>""",unsafe_allow_html=True)
    if st.button('← Ana sayfa',key='sozlu_home'): go('Ana sayfa')
    _sozlu_components.html(SOZLU_HTML,height=1320,scrolling=True)
    st.stop()

if s.page in ('ÇAM DNA','ÇAM Kariyer Pusulası'):
    import json as _dna_json
    import streamlit.components.v1 as _dna_components
    st.markdown('''<style>
    .stApp{background:#080f20!important;color-scheme:dark}
    .st-key-cam_topbar,[data-testid="stHeader"]{display:none!important}
    .block-container{max-width:1350px!important;padding:12px 10px 60px!important}
    .st-key-dna_home button{background:#172640!important;color:#eff5ff!important;border:1px solid #a0b7ef26!important;min-height:44px!important}
    .st-key-dna_home button p{color:#eff5ff!important}
    @media(max-width:680px){.block-container{padding:8px 4px 80px!important}}
    </style>''',unsafe_allow_html=True)
    if st.button('← Ana sayfa',key='dna_home'): go('Ana sayfa')
    _dna_subjects=['Türkçe','Matematik','Tarih','Coğrafya','Vatandaşlık','Güncel bilgiler']
    _dna_answers=[v for name in _dna_subjects for v in results.get(name,[])]
    _dna_data=dict(level=level, skills=[round(100*sum(results[name])/len(results[name])) if results.get(name) else None for name in _dna_subjects], q=len(_dna_answers),rate=round(100*sum(_dna_answers)/len(_dna_answers)) if _dna_answers else None,hours=round(sum(x['seconds'] for x in s.study_logs if x['level']==level)/3600,1),done=sum(bool(v) for k,v in s.done.items() if k.startswith(level+'|')))
    _dna_payload=_dna_json.dumps(_dna_data,ensure_ascii=False).replace('<','\\u003c')
    _dna_page=_dna_json.dumps('career' if s.page=='ÇAM Kariyer Pusulası' else 'dna')
    _dna_components.html(DNA_HTML.replace('__CAM_DNA_DATA__',_dna_payload).replace('__CAM_DNA_PAGE__',_dna_page),height=1350,scrolling=True)
    st.stop()

if s.page=='ÇAM Atlas':
    import streamlit.components.v1 as _atlas_components
    from pathlib import Path as _AtlasPath
    from base64 import b64encode as _atlas_b64
    st.markdown('''<style>
    .stApp{background:#071724!important;color-scheme:dark}
    .st-key-cam_topbar,[data-testid="stHeader"]{display:none!important}
    .block-container{max-width:1500px!important;padding:12px 12px 60px!important}
    .st-key-atlas_home button{background:#142b3d!important;color:#f3f5f3!important;border:1px solid #a8c0cd35!important;min-height:44px!important}
    .st-key-atlas_home button p{color:#f3f5f3!important}
    @media(max-width:680px){.block-container{padding:8px 5px 80px!important}}
    </style>''',unsafe_allow_html=True)
    if st.button('← Ana sayfa · ÇAM Atlas',key='atlas_home'):
        go('Ana sayfa')
    try:
        _atlas_uri='data:image/jpeg;base64,'+_atlas_b64((_AtlasPath(__file__).resolve().parent/'assets'/'atlas_erciyes.jpg').read_bytes()).decode('ascii')
    except OSError:
        st.warning('Atlas görseli eksik: assets/atlas_erciyes.jpg')
        _atlas_uri=''
    _atlas_components.html(ATLAS_HTML.replace('__CAM_ERCIYES__',_atlas_uri),height=850,scrolling=True)
    st.stop()

if s.page=='ÇAM Zaman Makinesi':
    import streamlit.components.v1 as _history_components
    from pathlib import Path as _HistoryPath
    from base64 import b64encode as _history_b64
    st.markdown('''<style>
    .stApp{background:#121715!important;color-scheme:dark}
    .st-key-cam_topbar,[data-testid="stHeader"]{display:none!important}
    .block-container{max-width:1500px!important;padding:12px 12px 60px!important}
    .st-key-history_home button{background:#222c23!important;color:#f8f3e8!important;border:1px solid #ffffff33!important;min-height:44px!important}
    .st-key-history_home button p{color:#f8f3e8!important}
    @media(max-width:680px){.block-container{padding:8px 5px 80px!important}}
    </style>''',unsafe_allow_html=True)
    if st.button('← Ana sayfa · Zaman Makinesi',key='history_home'):
        go('Ana sayfa')
    _history_html=HISTORY_HTML
    for _history_key,_history_name in [('__CAM_HISAR__','history_hisar.jpg'),('__CAM_WALLS__','history_walls.jpg'),('__CAM_CITY__','history_city.jpg')]:
        try:
            _history_uri='data:image/jpeg;base64,'+_history_b64((_HistoryPath(__file__).resolve().parent/'assets'/_history_name).read_bytes()).decode('ascii')
        except OSError:
            st.warning('Tarih sahnesi eksik: assets/'+_history_name)
            _history_uri=''
        _history_html=_history_html.replace(_history_key,_history_uri)
    _history_components.html(_history_html,height=820,scrolling=True)
    st.stop()

if s.page=='ÇAM Simülasyon':
    import streamlit.components.v1 as _exam_components
    st.markdown('''<style>
    .stApp{background:#0c1420!important;color-scheme:dark}
    .st-key-cam_topbar,[data-testid="stHeader"]{display:none!important}
    .block-container{max-width:1500px!important;padding:12px 16px 84px!important}
    .st-key-sim_home button{background:#192b40!important;color:#e8eef7!important;border:1px solid #53677b!important;min-height:44px!important}
    .st-key-sim_home button p{color:#e8eef7!important}
    @media(max-width:680px){.block-container{padding:8px 6px 90px!important}}
    </style>''',unsafe_allow_html=True)
    if st.button('← Ana sayfa · Provayı kapat',key='sim_home',help='Bu ekrandaki sınav ve sonuçlar kaybolur.'):
        go('Ana sayfa')
    import base64 as _exam_b64
    from pathlib import Path as _ExamPath
    _classroom_file = _ExamPath(__file__).resolve().parent / 'assets' / 'exam_classroom.jpg'
    try:
        _classroom_uri = 'data:image/jpeg;base64,' + _exam_b64.b64encode(_classroom_file.read_bytes()).decode('ascii')
        _exam_html = EXAM_SIMULATION_HTML.replace('__CAM_CLASSROOM__', _classroom_uri)
    except OSError:
        st.warning('Sınav salonu görseli eksik. assets/exam_classroom.jpg dosyasını GitHub’a ekle. Prova görselsiz çalışmaya devam eder.')
        _exam_html = EXAM_SIMULATION_HTML.replace("url('__CAM_CLASSROOM__')", 'linear-gradient(120deg,#3e494c,#192b32)')
    _exam_components.html(_exam_html, height=1200, scrolling=True)
    st.stop()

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
    if s.focus_world=='space': motion_css = ''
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
    .st-key-space_audio{max-width:420px;margin:0 auto;width:100%}
    @media(min-width:800px) and (min-height:880px){.st-key-space_top{position:absolute;top:24px;left:4%;width:92%!important;z-index:5}.st-key-space_audio{position:fixed;bottom:18px;left:50%;transform:translateX(-50%);width:min(420px,92vw)!important;z-index:5}.block-container{padding-top:85px!important;padding-bottom:100px!important}}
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

    /* V030: portrait-safe room layout. Keep the background, timer and audio logic. */
    @media(max-width:768px){
      .stApp{background-attachment:scroll!important;}
      .stApp .block-container{padding: max(12px,env(safe-area-inset-top,0px)) 14px calc(80px + env(safe-area-inset-bottom,0px))!important;min-height:100vh;min-height:100dvh;justify-content:flex-start;}
      .st-key-space_top [data-testid="stHorizontalBlock"]{gap:8px!important;}
      .st-key-space_top [data-testid="stColumn"]:first-child{min-width:0!important;flex:1 1 0!important;}
      .st-key-space_top [data-testid="stColumn"]:last-child{flex:0 0 112px!important;width:112px!important;}
      .st-key-space_exit button{padding:5px!important;min-height:44px!important;}
      .st-key-space_exit button p{font-size:12px!important;white-space:nowrap;}
      .space-brand{font-size:10px;letter-spacing:.08em;overflow-wrap:anywhere;}
      .space-dial{width:min(84vw,42dvh,340px);}
      .space-time{font-size:clamp(28px,9vw,49px);}
      .space-state{font-size:9px;letter-spacing:.1em;margin-bottom:6px;}
      .space-target{font-size:12px;margin-top:6px;}
      .space-topic{font-size:13px;}
      .st-key-space_controls [data-testid="stHorizontalBlock"]{gap:6px!important;}
      .st-key-space_controls button{padding:7px 4px!important;min-height:44px!important;}
      .st-key-space_controls button p{font-size:12px!important;}
      .st-key-space_setup,.st-key-space_audio{max-width:100%!important;}
      .stApp [data-baseweb="select"]>div,.stApp [data-baseweb="input"]>div{background:#101a2bea!important;color:#eef4ff!important;}
      .stApp [data-baseweb="select"] svg,.stApp [data-testid="stExpander"] svg{color:#dce7f8!important;}
      .cam-group-chip{max-width:100%;overflow-wrap:anywhere;}
      .cam-group-title{overflow-wrap:anywhere;}
    }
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
        group=s.get('group_active_room')
        if group:
            if t: space_finish()
            try: group_sync(group,None)
            except GroupError: pass
            s.pop('group_active_room',None)
            s.page='Birlikte çalış'; s.space_done=False
            return
        if t and t['start'] is not None:
            t['seconds']=elapsed(t); t['start']=None
        s.page='Odaklanma odası'; s.space_done=False
    with st.container(key="space_top"):
        brand, leave=st.columns([5,1])
        motion_toggle = '' if s.focus_world=='space' else '<label class="cam-motion-toggle"><input id="cam-motion-off" type="checkbox"> Hareketi kapat</label>'
        with brand: st.markdown(f'<div class="space-brand">ÇAM Akademi / {html.escape(world_name)}</div>'+motion_toggle,unsafe_allow_html=True)
        with leave: st.button('Odadan çık',icon=':material/arrow_back:',key='space_exit',use_container_width=True,on_click=space_exit)
    group_room=s.get('group_active_room')
    if group_room:
        st.markdown("""<style>
        .cam-group-live{max-width:800px;margin:0 auto;text-align:center;color:#dce7f8;font-family:Manrope,Arial}
        .cam-group-title{font-size:12px;letter-spacing:.07em;margin-bottom:7px;text-shadow:0 1px 8px #000}
        .cam-group-chips{display:flex;justify-content:center;gap:6px;flex-wrap:wrap}
        .cam-group-chip{background:#081323b8;border:1px solid #8298b54d;border-radius:20px;padding:5px 11px;font-size:12px}
        .cam-group-chip small{color:#c4d5e6;font-size:10px}
        .st-key-group_live{transition:opacity .35s ease}
        html.cam-space-idle .st-key-group_live{opacity:0!important;pointer-events:none!important}
        </style>""",unsafe_allow_html=True)
        @st.fragment(run_every=10)
        def group_live_fragment():
            with st.container(key='group_live'):
                group_members_view(group_room)
        group_live_fragment()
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
            if s.get('group_active_room'): group_save_session(s.group_active_room,record)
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
        components.html(focus_audio_html(s.focus_world), height=76, scrolling=False)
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
    features=[('menu_book','Eğitim merkezi','Dersler'),('headphones','Odaklanma odası','Odaklanma odası'),('psychology','Akıllı KPSS koçu','Akıllı koç'),('account_balance','Kariyer merkezi','Kariyer ve atama merkezi'),('assignment','ÇAM Simülasyon','ÇAM Simülasyon'),('history','ÇAM Zaman Makinesi','ÇAM Zaman Makinesi'),('public','ÇAM Atlas','ÇAM Atlas'),('fingerprint','ÇAM DNA','ÇAM DNA'),('explore','Kariyer Pusulası','ÇAM Kariyer Pusulası'),('mic','ÇAM Sözlü','ÇAM Sözlü')]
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
    if st.button('Sınav provası · ÇAM Simülasyon'): go('ÇAM Simülasyon')
    if st.button('Tercih ve atama süreci'): go('Kariyer ve atama merkezi')
    st.caption('İlerleme, oturum kayıtlarını gösterir; atanma olasılığı değildir.')
elif s.page=='Birlikte çalış':
    group_lobby()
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
    if st.button('Birlikte çalış',key='open_group_lobby',icon=':material/group:',use_container_width=True): go('Birlikte çalış')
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
                    s.pop('group_active_room',None)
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
        components.html(focus_audio_html('space' if theme=='Loş lacivert' else 'oxford', fullscreen=False), height=76, scrolling=False)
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
if s.page not in ['Ana sayfa','Odaklanma odası','Birlikte çalış']:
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
if s.page not in ['Ana sayfa','Odaklanma odası','Birlikte çalış']:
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

if s.page not in ['Ana sayfa','Odaklanma odası','Birlikte çalış']:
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

