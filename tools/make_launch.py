#!/usr/bin/env python3
"""Launch content for Globe News: writes articles and professional posters.
Facts verified 1 Jan 2027 against official/major sources listed in each article.
Poster photos: Wikimedia Commons (free licence), credited in article body.
"""
import io, os, textwrap, requests
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "content", "articles")
UP = os.path.join(ROOT, "content", "uploads")
os.makedirs(ART, exist_ok=True); os.makedirs(UP, exist_ok=True)

def font(size, bold=True):
    paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
    for p in paths:
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

# slug, title, category, poster headline, kicker, image url, credit, description, source name, source url, body
A = [
("kashmir-avalanche-65-dead-rescue",
 "At least 65 dead after avalanche buries Kashmir village",
 "Asia", "65 DEAD IN KASHMIR AVALANCHE", "ASIA • BREAKING",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f8/Aru_Valley_Kashmir_in_winter_view.jpg/1280px-Aru_Valley_Kashmir_in_winter_view.jpg",
 "Aru Valley, Kashmir in winter (Wikimedia Commons)",
 "At least 65 people have died and many remain missing after an avalanche struck a village in Indian-administered Kashmir following the heaviest snowfall in decades.",
 "Reuters", "https://www.reuters.com/world/asia-pacific/deadly-avalanches-himalayas-2026-12-31/",
 """At least 65 people have died and many remain missing after an avalanche struck GG Sheikh village in Indian-administered Kashmir, following the heaviest snowfall the region has seen in decades.

Rescue teams, including Indian Army personnel, have been searching through deep snow in the Gurez Valley area, where homes were buried and roads cut off. Helicopters have been used to reach stranded residents and move the injured, while bulldozers work to clear blocked mountain roads.

## A week of deadly snow

The avalanche came after days of extreme winter weather across the Himalayas. In the week before it struck, at least 25 other people, including four Indian army personnel, were killed in multiple avalanches in the region.

Heavy snow has also stranded tourists and residents, cut electricity supplies and blocked major highways, making rescue work slow and dangerous. Officials have warned that the death toll could rise as search teams reach more buried homes.

## Why this region is at risk

The Himalayan valleys of Kashmir are among the most avalanche-prone areas in the world. Remote villages sit below steep, snow-loaded slopes, and in winter many are cut off for weeks at a time, with access possible only by helicopter when weather allows.

Authorities have urged people in snowbound areas to stay away from avalanche-prone slopes and follow official weather warnings while the severe spell continues."""),

("trump-canada-car-tariff-35-percent",
 "Trump raises tariff on Canadian cars to 35%",
 "USA", "TRUMP HITS CANADIAN CARS WITH 35% TARIFF", "USA • TRADE",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/fb/Car_carrier_ship_%27Neptune_Hellas%27_entering_the_port_of_Haifa%2C_Israel_-_2023-03-15_%28DSC1328%29.jpg/1280px-Car_carrier_ship_%27Neptune_Hellas%27_entering_the_port_of_Haifa%2C_Israel_-_2023-03-15_%28DSC1328%29.jpg",
 "A car carrier ship entering port (Wikimedia Commons)",
 "US President Donald Trump has signed a proclamation raising tariffs on Canadian passenger vehicles and core auto parts to 35%, up from 25%.",
 "Reuters", "https://www.reuters.com/world/us-raises-tariff-canadian-passenger-vehicles-35-25-2026-12-31/",
 """US President Donald Trump has signed a proclamation increasing tariffs on Canadian passenger vehicles to 35%, up from 25%, the White House said on Thursday.

Canadian core automobile parts will also face a 35% tariff. For vehicles and parts that qualify for preferential treatment under the USMCA trade agreement, the tariff will apply only to the value of the non-US content in the vehicle or part.

## What it means for car buyers

The move deepens the trade dispute between Washington and Ottawa and raises fresh questions about car prices in the United States. North America's auto industry is deeply integrated, with parts often crossing the border several times before a finished vehicle reaches a showroom, so higher tariffs can feed through into production costs.

Canadian auto workers and manufacturers in Ontario, the heart of Canada's car industry, face the most direct risk if US demand for Canadian-built vehicles falls.

## Below the threatened level

The 35% rate is below the higher level previously threatened, but it still marks a sharp escalation. The start date is to be set through the official process, and importers will need to declare US content to claim the USMCA treatment.

Canada and the United States ended 2026 without a new trade deal, leaving one of the world's largest trading relationships under continued pressure into 2027."""),

("uk-energy-price-cap-rises-26-percent",
 "UK energy bills rise 26% as price cap jumps to £2,166",
 "UK", "UK ENERGY BILLS UP 26% TO £2,166", "UK • MONEY",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c9/Big_Ben_at_Night_from_The_London_Eye%2C_2012-12-28.jpg/1280px-Big_Ben_at_Night_from_The_London_Eye%2C_2012-12-28.jpg",
 "Big Ben and the London Eye at night (Wikimedia Commons)",
 "Britain's energy price cap has risen 26% from 1 January, taking the typical household bill to £2,166 a year, regulator Ofgem has confirmed.",
 "Ofgem", "https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027",
 """Household energy prices in Britain rose 26% on Friday as regulator Ofgem's price cap increased to £2,166 a year for a typical home paying by Direct Debit, up from £1,723.

The new cap runs from 1 January to 31 March 2027. The £2,166 figure is what a typical household would pay if these rates lasted a full year — the cap limits unit rates and standing charges, not the total bill, so homes that use more energy will pay more.

## Who is affected

Around 20 million households on standard variable tariffs are affected by the rise. Around 10 million households on fixed tariffs will see no change while their fixed deal remains in place. The cap covers England, Scotland and Wales; it does not cover Northern Ireland.

Average Direct Debit rates from 1 January are 32.69p per kWh for electricity, with a 54.77p daily standing charge, and 10.96p per kWh for gas, with a 29.65p daily standing charge.

## Why prices jumped

Ofgem linked the increase to continued conflict in the Middle East pushing up international gas prices. The government says around 20 million households will receive £100 towards their energy bills from January, covering part of the rise.

Customers without a smart meter are advised to take a meter reading around 1 January so energy used in December is not charged at the new, higher rate. Ofgem will announce the next cap, for April to June, by 23 February."""),

("greece-social-media-ban-under-15",
 "Greece bans social media for under-15s in EU first",
 "Europe", "GREECE BANS SOCIAL MEDIA FOR UNDER-15s", "EUROPE • TECHNOLOGY",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2c/1029_Acropolis_of_Athens_in_Greece_at_night_Photo_by_Giles_Laurent.jpg/1280px-1029_Acropolis_of_Athens_in_Greece_at_night_Photo_by_Giles_Laurent.jpg",
 "The Acropolis of Athens at night (Wikimedia Commons)",
 "Children under 15 in Greece can no longer hold social media accounts from 1 January, making Greece the first EU country to enforce a nationwide ban of its kind.",
 "Associated Press reporting", "https://lexendia.com/news/greece-under-15-social-media-ban-2027",
 """Children under 15 in Greece will no longer be able to hold social media accounts from Friday, 1 January 2027, making Greece the first European Union country to enforce a nationwide ban of its kind.

The law, passed by parliament in October 2026, covers platforms such as Facebook, Instagram, TikTok and LinkedIn, and the social networking features of YouTube and Snapchat. Messaging apps are not banned.

## Platforms carry the responsibility

Age is counted by birth year: children born in 2013 or later are covered, while those who turn 15 during 2027 can keep an account. Existing accounts are not exempt.

Crucially, the legal duty falls on the platforms, not on parents or children. Companies must verify that account holders are old enough, using reliable age-verification systems or the government Kids Wallet app, which confirms age without sending personal information to the platform. There are no fines for children or parents, but platforms that break the rules risk fines of up to 6% of global annual revenue.

## What happens next

Meta and TikTok have pledged to cooperate and will begin deactivating underage accounts in early January, aiming to finish by the end of February. The government is expected to publish its first compliance report in mid-January.

The Greek ban could prove temporary: if the EU adopts its own regulation on the same issue, the Greek law lapses automatically. Other countries are watching closely as pressure grows worldwide to restrict children's access to social media."""),

("la28-cricket-five-teams-qualify",
 "LA28 cricket: India, Australia, GB, South Africa and USA qualify",
 "Sports", "FIVE TEAMS QUALIFY FOR LA28 CRICKET", "SPORTS • CRICKET",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bd/Ekana_cricket_stadium_.jpg/1280px-Ekana_cricket_stadium_.jpg",
 "A cricket stadium under lights (Wikimedia Commons)",
 "Five men's teams have secured direct qualification for cricket at the Los Angeles 2028 Olympics, where the sport returns after 128 years.",
 "ICC", "https://www.icc-cricket.com/media-releases/five-men-s-teams-confirm-qualification-to-la28-team-usa-secures-spot",
 """Five men's teams have secured direct qualification for the cricket tournament at the Los Angeles 2028 Olympic Games, the ICC and IOC confirmed on Thursday.

Great Britain (Europe, via England), India (Asia), Australia (Oceania) and South Africa (Africa) qualified as the highest-ranked eligible teams from their regions in the ICC Men's T20I Team Rankings at the 31 December 2026 cut-off. They will be joined by hosts the United States.

## Cricket returns after 128 years

Cricket will return to the Olympic programme at LA28 after a gap of 128 years, with matches at the Fairgrounds Cricket Stadium in Pomona, Southern California. Six teams will compete in each of the men's and women's events, with 28 matches in total.

The sixth and final men's place will be decided at the ICC Men's Olympic Qualifier in Bangladesh from 5 to 13 February 2028. New Zealand, Pakistan, Bangladesh, Sri Lanka, Afghanistan, Ireland and Zimbabwe are among the teams chasing that last spot.

## Women's race still open

In the women's competition, Australia, Great Britain, India and South Africa have already qualified through the 2026 Women's T20 World Cup. The fifth automatic place will go to the highest-ranked non-qualified team after the Women's T20 Champions Trophy on 1 March 2027, and the final spot will be decided at a qualifier in the USA in 2028.

For cricket fans, LA28 is a landmark: the sport's biggest stars could soon be playing for Olympic gold in front of a huge American audience."""),

("kane-williamson-knighted-new-zealand",
 "Sir Kane Williamson: New Zealand great knighted for services to cricket",
 "Sports", "SIR KANE WILLIAMSON KNIGHTED", "SPORTS • CRICKET",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/94/Kane_Williamson_in_Cricket_World_Cup_2019.jpg/1280px-Kane_Williamson_in_Cricket_World_Cup_2019.jpg",
 "Kane Williamson at the 2019 Cricket World Cup (Wikimedia Commons)",
 "Former New Zealand captain Kane Williamson has been knighted in the 2027 New Year Honours, only the second New Zealand cricketer to receive the honour for services to the game.",
 "New Zealand Government (DPMC)", "https://www.dpmc.govt.nz/honours/lists/ny2027-knzm",
 """Former New Zealand captain Kane Williamson has been knighted in the country's 2027 New Year Honours list, announced on 31 December.

Williamson was named a Knight Companion of the New Zealand Order of Merit (KNZM) for services to cricket. The official citation calls him widely regarded as New Zealand's greatest ever cricketer and one of the finest players of his generation globally, having captained his country in all formats.

## Only the second Kiwi cricketer knighted

Williamson is only the second New Zealand cricketer to be knighted for services to the game, after Sir Richard Hadlee, who received the honour in 1990 — the year Williamson was born.

The honour follows a 16-year international career that ended with his retirement in June 2026. He finishes as New Zealand's leading Test run-scorer, with 19,346 international runs, 48 centuries and six double hundreds. In 2021 he captained New Zealand to victory in the first World Test Championship.

## A list of 182 names

Williamson leads a New Year Honours list recognising 182 New Zealanders across sport, business, public service, science, the arts and community work, including four new knights and three new dames.

True to his understated reputation, Williamson reportedly thought the notification might be a scam when it first arrived. He will stay in the game in 2027, taking a head-coaching role in South Africa's SA20 league in January."""),

("south-korea-exports-record-ai-chips",
 "South Korea exports double to record $141.3bn on AI chip boom",
 "Business", "SOUTH KOREA EXPORTS HIT RECORD $141.3BN", "BUSINESS • AI CHIPS",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b8/A_semiconductor_wafer_being_removed_from_processing_equipment.jpg/1280px-A_semiconductor_wafer_being_removed_from_processing_equipment.jpg",
 "A semiconductor wafer in production equipment (Wikimedia Commons)",
 "South Korea's exports more than doubled in December to a record $141.3 billion as AI investment drove chip sales to all-time highs.",
 "Reuters", "https://www.reuters.com/world/asia-pacific/south-korea-exports-post-best-year-more-than-half-century-ai-boom-2027-01-01/",
 """South Korea's exports more than doubled in December from a year earlier, outpacing expectations, as AI investment drove chip sales to a record and ended 2026 with the country's best yearly export performance in 53 years.

Exports rose 103.3% in December to $141.3 billion, a record monthly value, trade data showed on Friday. For the whole of 2026, exports rose 68.2% — the biggest jump since 1973 — to $1.19 trillion, passing $1 trillion for the first time.

## Chips lead the surge

Semiconductor exports jumped 258.5% in December to $74.45 billion, another record, on demand for AI infrastructure and restocking by buyers, the trade ministry said. Computer sales surged 421.9% on AI server demand, while steel and machinery exports also rose on AI data centre construction.

Semiconductors accounted for about three-quarters of the year's total export increase, underlining how heavily the AI boom now shapes global trade. South Korea, Asia's fourth-largest economy, is seen as a bellwether for world trade because its chips sit inside products sold everywhere.

## What to watch in 2027

The big question for 2027 is whether AI spending by the world's technology giants keeps growing at this pace. Memory chip prices have risen sharply, which boosts Korean exporters but squeezes makers of phones and other devices that must buy those chips.

For now, the numbers confirm one thing: the AI race is redrawing the map of global trade, and South Korea is one of its biggest winners."""),

("taiwan-president-taiwan-is-taiwan",
 "'Taiwan is Taiwan, China is China,' president tells Trump and Beijing",
 "Asia", "'TAIWAN IS TAIWAN, CHINA IS CHINA'", "ASIA • WORLD",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7a/Taipei_Skyline_2013.jpg/1280px-Taipei_Skyline_2013.jpg",
 "Taipei skyline with Taipei 101 (Wikimedia Commons)",
 "Taiwan President Lai Ching-te has rejected characterisations of Taiwan by Donald Trump and renewed calls from Beijing for reunification.",
 "Reuters", "https://www.reuters.com/world/china/taiwan-president-says-taiwan-is-taiwan-china-is-china-after-trump-remark-2027-01-01/",
 """Taiwan President Lai Ching-te on Friday rejected US President Donald Trump's characterisation of Taiwan and its semiconductor industry, declaring: "Taiwan is Taiwan, and China is China."

Answering reporters after his New Year speech in Taipei, Lai said Taiwan's chip industry was the result of 40 years of joint effort by government, companies, academia and research institutions, with the support of the Taiwanese people. "Taiwan-made and China-made are completely different and must not be confused," he said.

## Chips at the centre of the dispute

Taiwan is home to TSMC, the world's largest contract chipmaker and the main producer of the advanced chips powering the global AI boom. Lai pointed to TSMC's investments in the United States as proof of Taiwan's separate status, arguing China would not have allowed such investment if Taiwan were part of China.

Trump's remarks earlier this week were a departure from Washington's long-standing tone on Taiwan and put the democratically governed island on the defensive about its sovereignty and its ties with the US.

## Softer words from Beijing

In his New Year's address on Thursday, Chinese President Xi Jinping called on the people of Taiwan to promote peaceful relations and "reunification" with China, striking a softer tone than in previous speeches. China claims Taiwan as its territory, a claim Taipei rejects.

Lai reiterated that Taiwan and China "are not subordinate to each other," while saying Taiwan remains committed to peace and stability in the Taiwan Strait. "Peace must rely on strength, and it must be maintained collectively," he said."""),

("ronaldo-1000-goals-al-nassr-al-hilal",
 "Ronaldo eight goals from 1,000 as Al-Nassr face Al-Hilal",
 "Entertainment", "RONALDO: 8 GOALS FROM 1,000", "FOOTBALL • RONALDO",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/68/20240107_Night_view_of_Hongkou_Football_Stadium.jpg/1280px-20240107_Night_view_of_Hongkou_Football_Stadium.jpg",
 "A football stadium at night (Wikimedia Commons)",
 "Cristiano Ronaldo starts 2027 on 992 career goals, eight short of 1,000, with a Riyadh derby against Al-Hilal first up.",
 "USA TODAY", "https://www.usatoday.com/story/sports/soccer/2026/12/28/cristiano-ronaldo-1000-goals-would-top-champions-league-ballon-dor/93398478007/",
 """Cristiano Ronaldo begins 2027 chasing a milestone no men's player has reached in the recognised professional era: 1,000 career goals.

The Al-Nassr star moved to 992 goals last week, scoring in a 3-1 Saudi Super Cup final win against Al-Ahli. Speaking at the Globe Soccer Awards in Dubai on 28 December, the 41-year-old said reaching 1,000 goals would be bigger for him than his first Champions League title or his first Ballon d'Or.

## Derby first, record in sight

Ronaldo's next chance to add to the total comes on Friday, 1 January, when Al-Nassr host Saudi Pro League leaders Al-Hilal in the Riyadh derby at Al-Awwal Park — a clash between the league's top two title contenders, subject to his fitness and team selection.

January gives him a run of opportunities, with league, cup and continental fixtures packed into the month. At his current scoring rate, the 1,000-goal mark is a realistic target early in 2027.

## Contract question too

From 1 January, Ronaldo can also talk to clubs outside Saudi Arabia, as his Al-Nassr contract enters its final six months and runs until June 2027. No renewal or departure has been confirmed by the player or the club.

Whatever happens next, the numbers already place Ronaldo in a class of his own — and the whole football world will be counting down the final eight goals with him."""),

("world-welcomes-2027-fireworks",
 "World welcomes 2027 with fireworks from Sydney to London",
 "World", "WORLD WELCOMES 2027", "WORLD • NEW YEAR",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d6/Sydney_Harbour_fireworks_and_smoke_2023.jpg/1280px-Sydney_Harbour_fireworks_and_smoke_2023.jpg",
 "Fireworks over Sydney Harbour (Wikimedia Commons)",
 "Revellers around the globe have welcomed 2027 with fireworks and celebrations, from Sydney's biggest-ever harbour display to London and New York.",
 "Reuters reporting", "https://www.thehindubusinessline.com/news/world/world-welcomes-2027-with-fireworks-celebrations-and-hopes-for-peace/article71878613.ece",
 """Revellers around the globe have bid goodbye to 2026 and welcomed 2027 with fireworks, concerts and hopes for a more peaceful year.

January 1 dawned first on Kiritimati (Christmas Island) and neighbouring Pacific islands just west of the International Date Line, followed by Samoa, Tonga and New Zealand, where Auckland lit up its Sky Tower.

## Sydney's biggest-ever display

In Sydney, crowds enjoyed what organisers said was the city's largest-ever fireworks and music extravaganza over the Harbour Bridge and Opera House, with more than nine tonnes of fireworks launched in a 12-minute display watched by around a million people around the harbour.

Celebrations spread across Asia and the Middle East, with Singapore's Marina Bay, Seoul's traditional bell-ringing ceremony and Beijing's drum blessing at the Great Wall among the highlights.

## Europe and America follow

In Europe, London welcomed 2027 with fireworks around the London Eye and Big Ben, with about 100,000 ticket holders along the River Thames. Paris staged its celebration at the Arc de Triomphe, Berlin gathered at the Brandenburg Gate, and Athens readied fireworks over the Acropolis.

In New York, crowds gathered in Times Square for the annual ball drop, with around a million people expected and security especially tight. City officials said there were no specific, credible threats to the celebration.

From the Pacific to New York, 2027 arrived city by city — a rolling global party that takes a full day to circle the planet."""),

("uk-smoke-free-generation-law",
 "UK 'smoke-free generation' law: tobacco sales banned for anyone born from 2009",
 "Health", "UK BANS TOBACCO SALES FOR BORN-FROM-2009", "HEALTH • UK",
 "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9e/Smoking_prohibition_sign%2C_The_queen_Victoria%2C_Llandudno_2023.jpg/1280px-Smoking_prohibition_sign%2C_The_queen_Victoria%2C_Llandudno_2023.jpg",
 "A no-smoking sign in Llandudno, Wales (Wikimedia Commons)",
 "From 1 January 2027 it is illegal in the UK to sell tobacco to anyone born on or after 1 January 2009 — for life.",
 "GOV.UK", "https://www.gov.uk/government/news/historic-day-in-fight-against-harms-of-smoking",
 """Young people across the UK will be protected from a lifetime of tobacco addiction as a landmark law to create the country's first smoke-free generation comes into force today, 1 January 2027.

From today it is illegal to sell cigarettes and other tobacco products, herbal smoking products or cigarette papers to anyone born on or after 1 January 2009. The rule applies in shops and online, across the whole UK, and the cut-off date stays the same as people get older — so anyone born on or after that date can never legally be sold these products, even in adulthood.

## How the law works

Anyone born before 1 January 2009 can continue to be legally sold tobacco, as before. It is also an offence for anyone aged 18 or over to buy, or try to buy, these products on behalf of someone born on or after the cut-off date.

Trading Standards will enforce the rules in England, Wales and Scotland, with district councils responsible in Northern Ireland. In England and Wales, fines start with £200 fixed penalty notices, with prosecution penalties of up to £2,500.

## Part of a wider act

The change comes from the Tobacco and Vapes Act 2026, which received Royal Assent on 29 April 2026 and was developed with the devolved governments. The separate minimum age of 18 for vapes and nicotine products remains in place, and a comprehensive ban on vaping advertising is intended to start on 1 June 2027.

Health officials say the law is designed to stop addiction before it starts, protecting future generations from the devastating harms of tobacco."""),

("uk-cigarette-ban-health-explainer",
 "placeholder", "Health", "x", "x", "", "", "x", "x", "x", "x"),
]
A = [a for a in A if a[1] != "placeholder"]

def poster(slug, headline, kicker, img_url):
    r = requests.get(img_url, headers={"User-Agent": "GlobeNews/1.0"}, timeout=30)
    r.raise_for_status()
    im = Image.open(io.BytesIO(r.content)).convert("RGB")
    # crop to 1200x675
    w, h = im.size; target = 1200/675
    if w/h > target:
        nw = int(h*target); x = (w-nw)//2; im = im.crop((x, 0, x+nw, h))
    else:
        nh = int(w/target); y = (h-nh)//3; im = im.crop((0, y, w, y+nh))
    im = im.resize((1200, 675))
    im = ImageEnhance.Color(im).enhance(1.05)
    # dark gradient bottom + top strip
    overlay = Image.new("L", (1, 675))
    for yy in range(675):
        overlay.putpixel((0, yy), int(235 * max(0, (yy-300)/375) ** 1.4))
    black = Image.new("RGB", (1200, 675), (4, 10, 24))
    im = Image.composite(black, im, overlay.resize((1200, 675)))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1200, 10], fill=(200, 16, 46))
    # badge
    bf = font(34)
    badge = "GLOBE NEWS"
    tw = d.textlength(badge, font=bf)
    d.rounded_rectangle([36, 34, 36+tw+44, 34+58], radius=10, fill=(200, 16, 46))
    d.text((58, 45), badge, font=bf, fill=(255, 255, 255))
    # headline wrapped, auto size (fit width exactly)
    for size in (62, 56, 50, 44, 40):
        hf = font(size)
        lines = textwrap.wrap(headline, width=max(16, int(1100/(size*0.62))))
        if len(lines) <= 2 and all(d.textlength(l, font=hf) <= 1100 for l in lines):
            break
    lines = lines[:2]
    lh = int(size*1.1)
    y = 612 - lh*len(lines)
    d.text((40, y-44), kicker, font=font(30), fill=(255, 196, 0))
    for line in lines:
        d.text((40, y), line, font=hf, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        y += lh
    d.text((40, 638), "1 JANUARY 2027  -  GLOBENEWS", font=font(23), fill=(220, 228, 240))
    out = os.path.join(UP, slug + ".jpg")
    im.save(out, quality=88)
    return out

for slug, title, cat, head, kicker, img, credit, desc, sname, surl, body in A:
    p = poster(slug, head, kicker, img)
    md = f"""---
title: "{title}"
category: "{cat}"
date: "2027-01-01"
image: "/uploads/{slug}.jpg"
description: "{desc}"
seo_title: "{title} | Globe News"
seo_description: "{desc}"
keywords: "{cat.lower()}, world news, globe news"
source_name: "{sname}"
source_url: "{surl}"
---

{body}

*Photo: {credit}. Reporting based on {sname}.*
"""
    with open(os.path.join(ART, slug + ".md"), "w") as f:
        f.write(md)
    print("OK", slug, p)
print("TOTAL", len(A))
