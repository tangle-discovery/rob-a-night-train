# A player that knows only what the screen says: go to the arrow, stop on green, send in the next you.
import time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
import os; W=os.getcwd()  # f2.html is one sealed frame around index.html
how=sys.argv[1]; w,h,t=(350,640,True) if how=='finger' else (598,640,False) if how=='mouse' else (1280,800,False)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); c=b.new_context(viewport={'width':w,'height':h},has_touch=t,is_mobile=t,offline=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:160])); g.goto('file://'+W+'/f2.html'); time.sleep(2.5); f=g.frames[-1]; S=[]; said=[]
    def s(l): q=f'{W}/ob-{how}-{len(S)}.png'; g.screenshot(path=q); S.append(q)
    s('card')
    if how=='keys': g.keyboard.press('Enter')
    else:
        r=f.locator('.ht button').bounding_box(); g.mouse.click(r['x']+r['width']/2,r['y']+r['height']/2)
    t0=time.time(); down=None; held=None; dones=0; last=None; mode=None; shots=0
    while time.time()-t0<82:
        j=f.evaluate('()=>HEIST.job()'); mode=j['mode']
        if mode in('film','poster','fail'): break
        if mode!='play':
            if held: g.keyboard.up(held); held=None
            if down: g.mouse.up(); down=None
            time.sleep(1.2); s('between')
            if how=='keys': g.keyboard.press('Space')
            else: g.mouse.click(w/2,h*0.6)
            time.sleep(.3); dones=0; continue
        if j.get('say') and j['say']!=last: last=j['say']; said.append(f"go {j['go']} {j['t']:.0f}s: {last}"); print(said[-1],j['item'],round(j['lx']),round(j['x']),flush=True); time.sleep(.25); s('say') if len(S)<22 else None
        if how=='keys':
            d=j['x']-j['lx']; want='ArrowRight' if d>9 else 'ArrowLeft' if d<-9 else None
            if want!=held:
                if held: g.keyboard.up(held)
                if want: g.keyboard.down(want)
                held=want
        else:
            if not down: g.mouse.move(j['me']['x'],j['me']['y']); g.mouse.down(); down=True
            g.mouse.move(j['to']['x'],j['to']['y'],steps=3)
        dones=dones+1 if j.get('done') else 0
        if dones>12:
            if how=='keys':
                if held: g.keyboard.up(held); held=None
                time.sleep(.2); g.keyboard.press('Space')
            else:
                g.mouse.up(); down=None; n=j['next']; g.mouse.click(n['x'],n['y'])
            dones=0; time.sleep(.3)
        time.sleep(.09)
    time.sleep(3); s('end'); time.sleep(1)
    print(how,'ENDED',mode,'after',round(time.time()-t0),'s','errors',er[:2],f.evaluate('()=>JSON.stringify(HEIST.state())')); print('\n'.join('  '+x for x in said),flush=True); b.close()
H=430; I=[Image.open(q).convert('RGB') for q in S]; I=[m.resize((int(m.width*H/m.height),H)) for m in I]; n=11 if t else 7 if how=='mouse' else 4; R=[I[i:i+n] for i in range(0,len(I),n)]; M=Image.new('RGB',(max(sum(m.width+6 for m in r) for r in R),len(R)*(H+6)),(255,255,255))
for j,r in enumerate(R):
    x=0
    for m in r: M.paste(m,(x,j*(H+6))); x+=m.width+6
M.save(f'{W}/ob-{how}.jpg',quality=86)
