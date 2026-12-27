import base64
from playwright.sync_api import sync_playwright
u='data:image/png;base64,'+base64.b64encode(open('brand/logo-dark.png','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':630})
    pg.set_content(f'<body style="margin:0;width:1200px;height:630px;background:linear-gradient(#96c83e,#faed0a);color:#000;font-family:sans-serif;display:flex;flex-direction:column;align-items:center;justify-content:center"><img src="{u}" style="width:900px"><div style="font-size:30px;font-weight:700;letter-spacing:.3em;margin:30px 0 18px">Full Line Pet Supplies</div><div style="font-size:30px">6744 Brockton Ave, Riverside, CA 92506 • (951) 222-2137</div></body>')
    pg.screenshot(path='share.png'); b.close()
