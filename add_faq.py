import os

dir = r"c:\projects\Сайты\Ремонт техники LA"

faqs = {
    "refrigerators.html": {
        "title": "Refrigerator Repair — Frequently Asked Questions",
        "jsonld": [
            ("How much does refrigerator repair cost in Los Angeles?",
             "Refrigerator repair in Los Angeles typically costs $150–$450. Our $50 diagnostic fee is applied to the repair when you approve. Common repairs: evaporator fan ($150–$250), defrost system ($120–$200), compressor ($350–$600+)."),
            ("Do you repair Sub-Zero, LG and Samsung refrigerators in Los Angeles?",
             "Yes. We service all major brands including Sub-Zero, Wolf, Thermador, Miele, Viking, LG, Samsung, Whirlpool, GE and Frigidaire across all of Los Angeles County."),
            ("What are the most common refrigerator problems you fix?",
             "The most common issues are: not cooling or warm temperatures (evaporator fan or compressor failure), ice maker not working, water leaking, noisy operation, and frost buildup in the freezer. Most can be repaired same day."),
            ("Do you offer same-day refrigerator repair in Los Angeles?",
             "Yes. We offer same-day service across all of Los Angeles County — from Santa Monica to Pasadena. Book before 1 PM for same-day availability. Call (323) 603-6399 or book online."),
            ("Is it worth repairing my refrigerator or should I replace it?",
             "If your refrigerator is under 10 years old and the repair is under $400, repair is almost always the better financial choice. We give you an honest assessment — if it does not make financial sense, we will tell you upfront."),
        ],
        "html_qs": [
            ("How much does refrigerator repair cost in Los Angeles?",
             "Refrigerator repair in Los Angeles typically costs <strong>$150–$450</strong>. Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve. Common repairs: evaporator fan ($150–$250), defrost system ($120–$200), compressor ($350–$600+)."),
            ("Do you repair Sub-Zero, LG and Samsung refrigerators?",
             "Yes. We service all brands including <strong>Sub-Zero, Wolf, Thermador, Miele, Viking, LG, Samsung, Whirlpool, GE</strong> and Frigidaire across all of Los Angeles County."),
            ("What are the most common refrigerator problems you fix?",
             "The most common issues: not cooling (evaporator fan or compressor failure), ice maker not working, water leaking, noisy operation, frost buildup. Most are repaired same day."),
            ("Do you offer same-day refrigerator repair in Los Angeles?",
             "Yes. Same-day service across all of Los Angeles County — Santa Monica to Pasadena. Book before 1 PM. Call <strong>(323) 603-6399</strong> or book online."),
            ("Is it worth repairing my refrigerator or replacing it?",
             "If your refrigerator is <strong>under 10 years old</strong> and the repair is under $400, repair is almost always the better financial choice. We give you an honest, upfront assessment."),
        ]
    },
    "washers.html": {
        "title": "Washer Repair — Frequently Asked Questions",
        "jsonld": [
            ("How much does washer repair cost in Los Angeles?",
             "Washer repair in Los Angeles typically costs $120–$380. Common repairs: drain pump ($150–$220), door lock ($130–$200), drive motor ($150–$280). Our $50 diagnostic fee is applied to the repair when you approve."),
            ("Do you repair LG and Samsung front-load washers in Los Angeles?",
             "Yes. We service all brands including LG, Samsung, Whirlpool, Maytag, GE, Bosch, Electrolux and Speed Queen — both top-load and front-load — across all of Los Angeles County."),
            ("My washer will not drain or spin — what could be wrong?",
             "A washer that will not drain is usually caused by a clogged drain pump filter, failed drain pump, or kinked drain hose. A washer that will not spin may have a worn drive belt, faulty lid switch (top-load), or failed door lock (front-load)."),
            ("Do you offer same-day washer repair in Los Angeles?",
             "Yes. Same-day washing machine repair across all of Los Angeles County. Call (323) 603-6399 or book online. Our trucks carry common parts for faster first-visit repairs."),
            ("Do you fix both top-load and front-load washing machines?",
             "Yes. We repair all types including top-load, front-load, high-efficiency (HE), and compact washer units. We also service washer-dryer combo units."),
        ],
        "html_qs": [
            ("How much does washer repair cost in Los Angeles?",
             "Washer repair typically costs <strong>$120–$380</strong>. Drain pump ($150–$220), door lock ($130–$200), drive motor ($150–$280). Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve."),
            ("Do you repair LG and Samsung front-load washers?",
             "Yes. We service <strong>LG, Samsung, Whirlpool, Maytag, GE, Bosch, Electrolux</strong> and all other major brands — top-load and front-load — across Los Angeles County."),
            ("My washer will not drain or spin — what could be wrong?",
             "Won't drain: clogged filter, failed drain pump, or kinked hose. Won't spin: worn drive belt, faulty lid switch (top-load), or failed door lock (front-load)."),
            ("Do you offer same-day washer repair in Los Angeles?",
             "Yes. Same-day service across all of Los Angeles County. Call <strong>(323) 603-6399</strong> or book online. Common parts stocked on every truck."),
            ("Do you fix both top-load and front-load machines?",
             "Yes. We repair all types: <strong>top-load, front-load, high-efficiency (HE)</strong>, compact, and washer-dryer combo units."),
        ]
    },
    "dryers.html": {
        "title": "Dryer Repair — Frequently Asked Questions",
        "jsonld": [
            ("How much does dryer repair cost in Los Angeles?",
             "Dryer repair in Los Angeles typically costs $100–$300. Heating element ($120–$220), thermal fuse ($80–$150), gas igniter ($100–$180). Our $50 diagnostic fee is applied to the repair when you approve."),
            ("Do you repair gas and electric dryers in Los Angeles?",
             "Yes. We repair both gas and electric dryers from all major brands including LG, Samsung, Whirlpool, Maytag, GE, Speed Queen and Electrolux across Los Angeles County."),
            ("My dryer has no heat — what is the most likely cause?",
             "For electric dryers, the most common cause is a blown heating element or thermal fuse. For gas dryers, it is usually a failed igniter or gas valve coil. Both repairs can usually be completed same day."),
            ("Do you offer same-day dryer repair in Los Angeles?",
             "Yes. Same-day dryer repair across all of Los Angeles County. Call (323) 603-6399 or book online. Heating elements, thermal fuses and igniters are stocked on every truck."),
        ],
        "html_qs": [
            ("How much does dryer repair cost in Los Angeles?",
             "Dryer repair typically costs <strong>$100–$300</strong>. Heating element ($120–$220), thermal fuse ($80–$150), gas igniter ($100–$180). Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve."),
            ("Do you repair gas and electric dryers?",
             "Yes. We repair both <strong>gas and electric dryers</strong> from LG, Samsung, Whirlpool, Maytag, GE, Speed Queen and Electrolux across all of Los Angeles County."),
            ("My dryer has no heat — what is the most likely cause?",
             "<strong>Electric dryers:</strong> blown heating element or thermal fuse. <strong>Gas dryers:</strong> failed igniter or gas valve coil. Both are straightforward repairs, usually done same day."),
            ("Do you offer same-day dryer repair in Los Angeles?",
             "Yes. Same-day service across all of Los Angeles County. Call <strong>(323) 603-6399</strong>. Heating elements, thermal fuses and igniters are on every truck."),
        ]
    },
    "dishwashers.html": {
        "title": "Dishwasher Repair — Frequently Asked Questions",
        "jsonld": [
            ("How much does dishwasher repair cost in Los Angeles?",
             "Dishwasher repair in Los Angeles typically costs $120–$350. Pump and motor assembly ($200–$350), control board ($250–$400 for premium brands), door latch ($80–$150). Our $50 diagnostic fee is applied to the repair."),
            ("Do you repair Bosch and Miele dishwashers in Los Angeles?",
             "Yes. We service all brands including Bosch, Miele, LG, Samsung, Whirlpool, KitchenAid, GE and Maytag across Los Angeles County."),
            ("My dishwasher is not cleaning properly — what could be wrong?",
             "Poor cleaning is usually caused by clogged spray arms, a failed wash pump, low water temperature, or a blocked filter at the bottom. We diagnose the exact cause and give you an upfront quote before work begins."),
            ("Do you offer same-day dishwasher repair in Los Angeles?",
             "Yes. Same-day dishwasher repair across all of Los Angeles County. Call (323) 603-6399 or book online. Common parts stocked on every truck."),
        ],
        "html_qs": [
            ("How much does dishwasher repair cost in Los Angeles?",
             "Typically <strong>$120–$350</strong>. Pump and motor ($200–$350), control board ($250–$400 for Bosch/Miele), door latch ($80–$150). Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve."),
            ("Do you repair Bosch and Miele dishwashers?",
             "Yes. We service <strong>Bosch, Miele, LG, Samsung, Whirlpool, KitchenAid, GE</strong> and Maytag across all of Los Angeles County."),
            ("My dishwasher is not cleaning properly — what could be wrong?",
             "Usually clogged <strong>spray arms</strong>, a failed wash pump, low water temperature, or a blocked filter. We diagnose the exact cause and give you an upfront quote before work begins."),
            ("Do you offer same-day dishwasher repair in Los Angeles?",
             "Yes. Same-day service across all of Los Angeles County. Call <strong>(323) 603-6399</strong>. Common dishwasher parts are stocked on every truck."),
        ]
    },
    "ovens-ranges.html": {
        "title": "Oven & Range Repair — Frequently Asked Questions",
        "jsonld": [
            ("How much does oven and range repair cost in Los Angeles?",
             "Oven and range repair in Los Angeles typically costs $130–$400. Gas igniter replacement ($130–$220), bake or broil element ($120–$200), control board ($250–$450). Our $50 diagnostic fee is applied to the repair."),
            ("Do you repair Wolf, Viking and Thermador ranges in Los Angeles?",
             "Yes. We service luxury brands including Wolf, Viking, Thermador, Miele and Bertazzoni, as well as GE, Samsung, LG, Whirlpool and KitchenAid across all of Los Angeles County."),
            ("My gas oven will not light — what could be causing this?",
             "The most common causes are a failed igniter (the glow plug that heats to ignite gas), a faulty gas valve, or a tripped safety cutoff. Gas igniter replacement is one of the most common oven repairs and is usually done same day."),
            ("Do you offer same-day oven and range repair in Los Angeles?",
             "Yes. Same-day oven and range repair across all of Los Angeles County. Call (323) 603-6399 or book online. Igniters, bake elements and common parts are on every truck."),
        ],
        "html_qs": [
            ("How much does oven and range repair cost in Los Angeles?",
             "Typically <strong>$130–$400</strong>. Gas igniter ($130–$220), bake or broil element ($120–$200), control board ($250–$450). Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve."),
            ("Do you repair Wolf, Viking and Thermador ranges?",
             "Yes. We service <strong>Wolf, Viking, Thermador, Miele, Bertazzoni</strong> and everyday brands like GE, Samsung, LG, Whirlpool and KitchenAid across all of Los Angeles County."),
            ("My gas oven will not light — what could be the cause?",
             "Most common: <strong>failed igniter</strong> (glow plug that heats to ignite gas), faulty gas valve, or tripped safety cutoff. Gas igniter replacement is a very common repair and is usually done same day."),
            ("Do you offer same-day oven repair in Los Angeles?",
             "Yes. Same-day service across all of Los Angeles County. Call <strong>(323) 603-6399</strong>. Igniters, bake elements and common parts are on every truck."),
        ]
    },
    "cooktops.html": {
        "title": "Cooktop Repair — Frequently Asked Questions",
        "jsonld": [
            ("Do you repair induction cooktops in Los Angeles?",
             "Yes. We repair induction, gas, and electric cooktops from all major brands including Wolf, Thermador, Viking, Bosch, Samsung, LG, GE and KitchenAid across Los Angeles County."),
            ("Do you service luxury cooktop brands like Wolf and Thermador?",
             "Yes. We are experienced with Wolf, Thermador, Viking, Miele and Gaggenau, as well as all standard brands across Los Angeles County."),
            ("How much does cooktop repair cost in Los Angeles?",
             "Cooktop repair typically costs $100–$300. Igniter replacement ($100–$180), burner switch ($80–$150), induction control board ($150–$350). Our $50 diagnostic fee applies to the repair."),
            ("My gas burner will not ignite — what is wrong?",
             "Most common causes: dirty or cracked igniter electrode, clogged burner cap, or failed spark module. Cleaning the burner ports sometimes fixes it — but a cracked electrode needs replacement by a technician."),
        ],
        "html_qs": [
            ("Do you repair induction cooktops in Los Angeles?",
             "Yes. We repair <strong>induction, gas, and electric cooktops</strong> from Wolf, Thermador, Viking, Bosch, Samsung, LG, GE and KitchenAid across all of Los Angeles County."),
            ("Do you service luxury brands like Wolf and Thermador?",
             "Yes. Experienced with <strong>Wolf, Thermador, Viking, Miele and Gaggenau</strong>, as well as all standard brands."),
            ("How much does cooktop repair cost in Los Angeles?",
             "Typically <strong>$100–$300</strong>. Igniter ($100–$180), burner switch ($80–$150), induction control board ($150–$350). Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve."),
            ("My gas burner will not ignite — what is wrong?",
             "Most common: dirty or cracked igniter electrode, clogged burner cap, or failed spark module. <strong>Cleaning the burner ports</strong> sometimes fixes it — a cracked electrode needs replacement."),
        ]
    },
    "microwaves.html": {
        "title": "Microwave Repair — Frequently Asked Questions",
        "jsonld": [
            ("Do you repair built-in and over-the-range microwaves in Los Angeles?",
             "Yes. We repair built-in, over-the-range, and countertop microwaves from GE, Samsung, LG, Whirlpool, KitchenAid, Sharp and Bosch across all of Los Angeles County."),
            ("My microwave turns on but will not heat food — what is wrong?",
             "Usually caused by a failed magnetron, blown high-voltage diode, or faulty capacitor. These components carry dangerous voltages even when unplugged — always call a certified technician for this repair."),
            ("How much does microwave repair cost in Los Angeles?",
             "Microwave repair typically costs $80–$250. Door switch ($80–$130), fuse ($60–$100), magnetron ($150–$280). Our $50 diagnostic fee is applied to the repair when you approve."),
            ("Do you offer same-day microwave repair in Los Angeles?",
             "Yes. Same-day microwave repair across all of Los Angeles County. Call (323) 603-6399 or book online."),
        ],
        "html_qs": [
            ("Do you repair built-in and over-the-range microwaves?",
             "Yes. We repair <strong>built-in, over-the-range, and countertop microwaves</strong> from GE, Samsung, LG, Whirlpool, KitchenAid, Sharp and Bosch across Los Angeles County."),
            ("My microwave turns on but will not heat — what is wrong?",
             "Usually a <strong>failed magnetron, blown high-voltage diode, or faulty capacitor</strong>. These carry dangerous voltages even when unplugged — always call a certified technician, never attempt this yourself."),
            ("How much does microwave repair cost in Los Angeles?",
             "Typically <strong>$80–$250</strong>. Door switch ($80–$130), fuse ($60–$100), magnetron ($150–$280). Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve."),
            ("Do you offer same-day microwave repair in Los Angeles?",
             "Yes. Same-day service across Los Angeles County. Call <strong>(323) 603-6399</strong> or book online."),
        ]
    },
    "wine-coolers.html": {
        "title": "Wine Cooler Repair — Frequently Asked Questions",
        "jsonld": [
            ("Do you repair Sub-Zero and built-in wine coolers in Los Angeles?",
             "Yes. We repair all wine cooler brands including Sub-Zero, Thermador, U-Line, Vinotemp, Marvel, Eurocave, Viking and Liebherr — both built-in and freestanding — across Los Angeles County."),
            ("My wine cooler is not staying cold — what could cause this?",
             "Most common causes are a failed evaporator fan, faulty thermostat, failed compressor, or broken door seal. Temperature drift that develops gradually usually indicates a defrost or fan issue."),
            ("How much does wine cooler repair cost in Los Angeles?",
             "Wine cooler repair typically costs $120–$350. Fan motor ($120–$200), thermostat ($100–$180), compressor ($250–$450+). Our $50 diagnostic fee is applied to the repair when you approve."),
            ("Do you offer same-day wine cooler repair in Los Angeles?",
             "Yes. Same-day wine cooler repair across Los Angeles County including Beverly Hills, Bel Air, Malibu and the Westside. Call (323) 603-6399 or book online."),
        ],
        "html_qs": [
            ("Do you repair Sub-Zero and built-in wine coolers in Los Angeles?",
             "Yes. We repair all brands including <strong>Sub-Zero, Thermador, U-Line, Vinotemp, Marvel, Eurocave, Viking</strong> and Liebherr — built-in and freestanding — across Los Angeles County."),
            ("My wine cooler is not staying cold — what could cause this?",
             "Most common: <strong>failed evaporator fan, faulty thermostat, failed compressor</strong>, or broken door seal. Gradual temperature drift usually indicates a defrost or fan issue."),
            ("How much does wine cooler repair cost in Los Angeles?",
             "Typically <strong>$120–$350</strong>. Fan motor ($120–$200), thermostat ($100–$180), compressor ($250–$450+). Our <strong>$50 diagnostic fee</strong> is applied to the repair when you approve."),
            ("Do you offer same-day wine cooler repair in Los Angeles?",
             "Yes. Same-day service across Los Angeles County including Beverly Hills, Bel Air, Malibu and the Westside. Call <strong>(323) 603-6399</strong>."),
        ]
    },
}

faq_script = """
<script>
  if (!window._faqInit) {
    window._faqInit = true;
    document.querySelectorAll('.faq-question').forEach(function(btn) {
      btn.addEventListener('click', function() {
        var item = btn.closest('.faq-item');
        var isOpen = item.classList.contains('open');
        document.querySelectorAll('.faq-item').forEach(function(i) { i.classList.remove('open'); });
        if (!isOpen) { item.classList.add('open'); }
        if (window.lucide) lucide.createIcons();
      });
    });
  }
</script>"""

for filename, data in faqs.items():
    path = os.path.join(dir, filename)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Build JSON-LD
    items = []
    for q, a in data['jsonld']:
        items.append(f'{{"@type":"Question","name":"{q}","acceptedAnswer":{{"@type":"Answer","text":"{a}"}}}}')
    jsonld = f"""
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [{",".join(items)}]
  }}
  </script>"""

    # Build FAQ HTML
    faq_items_html = ""
    for q, a in data['html_qs']:
        faq_items_html += f"""<div class="faq-item"><button class="faq-question">{q} <i data-lucide="chevron-down" width="20" height="20"></i></button><div class="faq-answer"><p>{a}</p></div></div>"""

    faq_html = f"""
<section class="faq-section">
  <div class="faq-container">
    <div class="faq-header">
      <span class="eyebrow">FAQ</span>
      <h2 class="faq-title">{data['title']}</h2>
    </div>
    <div class="faq-list">{faq_items_html}</div>
  </div>
</section>"""

    # Insert JSON-LD before </head>
    content = content.replace('</head>', jsonld + '\n</head>', 1)

    # Insert FAQ HTML before <footer
    content = content.replace('<footer class="footer">', faq_html + '\n<footer class="footer">', 1)

    # Insert accordion script before </body>
    content = content.replace('</body>', faq_script + '\n</body>', 1)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Done: {filename}")
