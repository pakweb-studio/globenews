#!/usr/bin/env python3
import io, os, textwrap, requests
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
ROOT=os.path.join(os.path.dirname(__file__),"..")
ART=os.path.join(ROOT,"content","articles"); UP=os.path.join(ROOT,"content","uploads")
def font(size,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,size)
# slug,title,cat,poster,kicker,commons file,credit,desc,keywords,source,url,accent,body
A=[
("iran-locked-and-loaded-trump-strikes","Iran says forces 'locked and loaded' as Trump weighs new US strikes","Middle East","IRAN 'LOCKED AND LOADED' AS TRUMP WEIGHS STRIKES","MIDDLE EAST • IRAN","Azadi_Tower_(29358497718).jpg","Azadi Tower in Tehran, Iran (Wikimedia Commons, CC BY-SA)","Iran's foreign minister Abbas Araghchi says Tehran's forces are 'locked and loaded' as US President Donald Trump weighs renewed strikes, with oil prices jumping.","Iran, Trump, Abbas Araghchi, US strikes Iran, Tehran, Strait of Hormuz, oil prices, Middle East news","CNN","https://www.cnn.com/2026/12/31/politics/trump-iran-attack-strike?cid=external-feeds_iluminar_meta",(200,16,46),
"""Iran has warned that its armed forces are ready to answer any new United States attack, as President Donald Trump weighs a fresh round of strikes and oil prices jump on the uncertainty.

Foreign Minister Abbas Araghchi said on Thursday, 31 December, that Iran's military is "locked and loaded" to confront any new aggression, warning that a new US attack would undermine efforts to end the war and endanger the whole Middle East region.

## Trump says no imminent decision

Trump said on Thursday night that he had no "imminent" plans to launch renewed military action against Iran, but repeatedly warned that Tehran was "misbehaving". He told Axios earlier that he had not made a decision: "I can't tell you. We haven't made a decision. No decisions yet."

CNN reported that Trump convened a meeting with top Cabinet and national security officials on Wednesday to discuss the path forward in Iran, and that among the options being considered is an attack on Pickaxe Mountain, a suspected underground nuclear site.

## Oil and Hormuz fears

Oil prices climbed amid the uncertainty, with Brent jumping more than 5% to almost $89 a barrel in one report. Iran has expanded attacks in and around the Strait of Hormuz over the past month, disrupting crude shipments through the vital waterway.

A senior Iranian security source told CNN that Tehran would unleash a "painful" wider war across the Middle East if the United States launches a fresh attack. Qatar's emir has spoken with Trump about easing tensions, and Doha is working with Oman on de-escalation.

## What happens next?

No final US decision has been announced. With Iran saying it is more prepared than ever and Washington refusing to rule out new strikes in January, the region enters 2027 on high alert."""),
("rose-parade-postponed-california-storm-january-2","Rose Parade postponed for first time in history as California storm hits Pasadena","USA","ROSE PARADE POSTPONED FOR FIRST TIME EVER","USA • CALIFORNIA STORM","2024_Rose_Parade_(53438832298).jpg","A Rose Parade float in Pasadena, California (Wikimedia Commons)","Pasadena's 138th Rose Parade moves from New Year's Day to Saturday 2 January 2027 as a powerful storm threatens Southern California — a first in its history.","Rose Parade 2027, Pasadena, California storm, Rose Parade postponed, January 2, Tournament of Roses, Rose Bowl","Reuters","https://www.reuters.com/world/us/rose-parade-california-moved-saturday-due-storm-forecast-postponed-first-time-2026-12-31/",(0,102,204),
"""California's famous Rose Parade has been postponed from New Year's Day for the first time in its history, after a powerful winter storm made Friday unsafe in Pasadena.

Organizers confirmed on Thursday, 31 December, that the 138th Tournament of Roses Parade will instead take place on Saturday, 2 January 2027, starting at 8 a.m. Pacific time.

## A historic first

The parade of flower-covered floats, marching bands and equestrian teams has been a New Year's Day tradition since the early 1890s. It has been cancelled four times before — in 1942, 1943 and 1945 during the Second World War, and in 2021 during the Covid pandemic — but never before postponed because of weather, according to the Pasadena Tournament of Roses Association.

Organizers said January 1 was "not a safe or viable option" after consulting public safety officials and the National Weather Service. A major atmospheric river storm is expected to bring high winds, heavy downpours and widespread flash flooding across Southern California.

## Rose Bowl game still on

The Rose Bowl college football game is still expected to go ahead as scheduled on Friday, 1 January, even as the parade moves to Saturday.

Television networks that planned to show the parade live on New Year's Day have had to rearrange their schedules, with the rescheduled two-hour parade due to be broadcast live on Saturday morning.

## When is the Rose Parade now?

The 2027 Rose Parade starts at 8 a.m. PT on Saturday, 2 January 2027, in Pasadena, California."""),
("russia-ukraine-prisoner-swap-new-year-ceasefire","Russia and Ukraine swap 700 prisoners as New Year ceasefire largely holds","Europe","700 PRISONERS SWAPPED AS TRUCE HOLDS","EUROPE • UKRAINE","Aerial_view_kyiv.jpg","Kyiv, Ukraine (Wikimedia Commons, CC BY-SA 3.0)","Russia and Ukraine exchanged 350 prisoners each on 31 December as their 48-hour New Year ceasefire largely held, despite both sides accusing each other of violations.","Russia Ukraine prisoner swap, Ukraine ceasefire, New Year truce, Kyiv, Zelenskyy, 700 prisoners","AAP","https://aapnews.aap.com.au/news/russia-ukraine-trade-accusations-of-breaking-ny-truce",(0,120,90),
"""Russia and Ukraine have exchanged another 700 prisoners of war as their 48-hour New Year ceasefire largely held, even as both sides accused each other of breaking the truce.

Moscow and Kyiv swapped 350 servicemen each on Thursday, 31 December, in an exchange mediated by the United States and the United Arab Emirates, bringing the total number of prisoners exchanged this week to 1,400.

## Both sides allege violations

Ukraine's General Staff said three people had been killed and 11 injured since the ceasefire took effect, reporting 3,940 infringements by Russian forces, mostly involving drones. Ukrainian officials said a drone hit a civilian vehicle in the north-eastern city of Kharkiv.

Russia's Defence Ministry accused Ukraine of 420 violations, including 257 first-person-view drone strikes, 79 ammunition drops and 13 artillery and mortar bombardments. The rival claims could not be independently verified.

Despite the accusations, both sides appeared to refrain from long-range strikes during the first day of the truce.

## More swaps planned

Ukraine's human rights ombudsman Dmytro Lubinets said 1,702 Ukrainians had now returned home in four swaps since 15 December, with a preliminary agreement for another exchange around 7 January, when 500 Ukrainians are expected to return.

The New Year ceasefire runs from 31 December to 2 January, and is due to be followed by another pause from 6 to 8 January for Orthodox Christmas."""),
("ben-stokes-adelaide-strikers-melbourne-stars-bbl","Ben Stokes stars as Adelaide Strikers beat Melbourne Stars by 64 runs in BBL","Sports","BEN STOKES STARS IN STRIKERS' BIG WIN","SPORTS • CRICKET • BBL","Adelaide_Oval_(23183793744).jpg","Adelaide Oval, Australia (Wikimedia Commons)","Ben Stokes made 59 and took 3-28, and Haris Rauf claimed 4-17, as Adelaide Strikers beat Melbourne Stars by 64 runs to top the Big Bash League table.","Ben Stokes, Adelaide Strikers, Melbourne Stars, Big Bash League, BBL, Haris Rauf, cricket news","cricket.com.au","https://www.cricket.com.au/news/4629621/match-report-adelaide-strikers-v-melbourne-stars-bbl16-stats-highlights-latest-news-short-stokes-rauf-maxwell-overton-siddle",(120,60,180),
"""England star Ben Stokes produced a superb all-round performance as Adelaide Strikers beat Melbourne Stars by 64 runs on New Year's Eve to go top of the Big Bash League table.

Stokes made 59 from 46 balls and then took 3 for 28, while Pakistan fast bowler Haris Rauf claimed 4 for 17 as the Stars were bowled out for just 103 at Adelaide Oval.

## Stokes and Scott set it up

Stokes and Liam Scott, who made 49, were the mainstays of the Strikers' 167 for 5 in front of a crowd of 41,700. Mark Chapman added a rapid 23 late in the innings.

Peter Siddle was the pick of the Stars bowlers with 2 for 31, including the wicket of Stokes, who miscued a high catch in the 16th over.

## Rauf and Stokes finish the job

The Stars' chase never recovered. Hilton Cartwright top-scored with only 23 as Rauf and Stokes shared seven wickets between them, bowling Melbourne out in 17.4 overs.

Stokes was on a hat-trick after bowling Matthew Spoors and then Craig Overton first ball, while Rauf also found himself on a hat-trick as he finished off the tail.

The result knocked the Stars off the top of the BBL|16 ladder and sent Adelaide into 2027 as leaders, one of four teams with three wins from five games.

## Match summary

Adelaide Strikers 167/5 (Stokes 59, Scott 49; Siddle 2-31) beat Melbourne Stars 103 (Cartwright 23; Rauf 4-17, Stokes 3-28) by 64 runs."""),
]
def poster(slug,headline,kicker,commons,accent):
    import hashlib, urllib.parse
    h=hashlib.md5(commons.encode()).hexdigest(); q=urllib.parse.quote(commons)
    url=f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1280px-{q}"
    r=requests.get(url,headers={"User-Agent":"GlobeNews/1.0"},timeout=60); r.raise_for_status()
    im=Image.open(io.BytesIO(r.content)).convert("RGB")
    w,h=im.size; t=1200/675
    if w/h>t:
        nw=int(h*t); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
    else:
        nh=int(w/t); y=(h-nh)//3; im=im.crop((0,y,w,y+nh))
    im=im.resize((1200,675)); im=ImageEnhance.Color(im).enhance(1.05)
    ov=Image.new("L",(1,675))
    for yy in range(675): ov.putpixel((0,yy),int(235*max(0,(yy-280)/395)**1.4))
    im=Image.composite(Image.new("RGB",(1200,675),(4,10,24)),im,ov.resize((1200,675)))
    d=ImageDraw.Draw(im); d.rectangle([0,0,1200,10],fill=accent)
    bf=font(34); tw=d.textlength("GLOBE NEWS",font=bf)
    d.rounded_rectangle([36,34,36+tw+44,92],radius=10,fill=accent)
    d.text((58,45),"GLOBE NEWS",font=bf,fill=(255,255,255))
    for size in (60,54,48,42,38):
        hf=font(size); lines=textwrap.wrap(headline,width=max(16,int(1100/(size*0.62))))
        if len(lines)<=3 and all(d.textlength(l,font=hf)<=1100 for l in lines): break
    lh=int(size*1.1); y=612-lh*len(lines)
    d.text((40,y-46),kicker,font=font(30),fill=(255,196,0))
    for line in lines:
        d.text((40,y),line,font=hf,fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0)); y+=lh
    d.text((40,638),"1 JANUARY 2027  -  GLOBENEWS",font=font(23),fill=(220,228,240))
    out=os.path.join(UP,slug+".jpg"); im.save(out,quality=88); return out
for slug,title,cat,head,kick,img,credit,desc,kw,sname,surl,accent,body in A:
    print("POSTER",poster(slug,head,kick,img,accent))
    md=f'''---
title: "{title}"
category: "{cat}"
date: "2027-01-01"
image: "/uploads/{slug}.jpg"
description: "{desc}"
seo_title: "{title} | Globe News"
seo_description: "{desc}"
keywords: "{kw}"
source_name: "{sname}"
source_url: "{surl}"
---

{body}

*Photo: {credit}. Reporting based on {sname}.*
'''
    open(os.path.join(ART,slug+".md"),"w").write(md); print("OK",slug)
print("TOTAL",len(A))
