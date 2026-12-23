"""Version 2 indicator pages (markup only): one page per live indicator.

build_site.render_indicator_pages() passes each registry entry plus its history rows here. The
text, numbers and history come from the same registry as before; only the presentation changed.
"""
import json
import re
from datetime import datetime
from html import escape

from partials import page, SITE_URL
import v2_ui as ui
from home_v2 import LAB_LINKS, indicator_footer_links
from indicator_seo import SEO
from learn_pages2 import INDICATOR_LEARN

LAB_NAMES = {"pressure": "Institutional Positioning", "unwind": "Crowded Unwind Risk", "stables": "Stablecoin Flows"}


def _plain(s):
    t = re.sub(r"<[^>]+>", "", s or "")
    for a, b in (("&amp;", "&"), ("&ndash;", "-"), ("&mdash;", "-"), ("&middot;", "·"), ("&rarr;", "→"), ("&#39;", "'"), ("&nbsp;", " ")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


def render(ind, history_rows, refresh_note, all_inds):
    title = ind["page_title"]
    plain_title = _plain(title)
    sections = ind["page_sections"]
    cards = "".join(f'<article class="v2-ind-card"><h2>{h}</h2>{body}</article>' for h, body in sections)
    if history_rows:
        rows = "".join(f'<div class="v2-ind-row"><span class="v2-ind-date">{r["date_display"]}</span>'
                       f'<span class="v2-ind-hv">{ind["history_formatter"](r)}</span></div>' for r in history_rows)
    else:
        rows = '<p class="v2-ind-empty">No history yet. Check back after the next refresh.</p>'
    history = (f'<section class="v2-ind-history" aria-labelledby="hist-h"><h2 id="hist-h">Recent readings</h2>'
               f'<div class="v2-ind-rows">{rows}</div><p class="v2-ind-note">{refresh_note}</p></section>')
    lab = LAB_LINKS.get(ind["id"])
    lab_html = (f'<a class="v2-ind-lab" href="playback-lab.html#{lab}"><span>Go deeper</span><strong>See the {LAB_NAMES[lab]} reading in the Playback Lab</strong>'
                f'<em>&rarr;</em></a>') if lab else ""
    ls = INDICATOR_LEARN.get(ind["id"])
    if ls:
        from learn import TITLES
        lab_html += (f'<a class="v2-ind-lab" href="learn/{ls}.html"><span>Learn</span><strong>{TITLES[ls]}</strong><em>&rarr;</em></a>')
    chips = "".join(f'<a href="{o["page"]}">{ui.strip_emoji(o["card_label"])}</a>' for o in all_inds if o["id"] != ind["id"])
    related = (f'<section class="v2-ind-related" aria-labelledby="rel-h"><h2 id="rel-h">More live indicators</h2><div class="v2-ind-chips">{chips}</div></section>')
    first = _plain(sections[0][1]) if sections else ""
    desc = f"{plain_title}: {first}" if first else f"{plain_title}, a live crypto market indicator from The Crypto Playback."
    if len(desc) > 158:
        desc = desc[:155].rsplit(" ", 1)[0] + "..."
    seo = SEO.get(ind["id"])
    faq_html = ""
    if seo:
        desc = seo["desc"]
        qa = "".join(f'<article class="v2-ind-card"><h3>{q}</h3><p>{a}</p></article>' for q, a in seo["faq"])
        faq_html = (f'<section class="v2-ind-faq" aria-labelledby="faq-h"><h2 id="faq-h">In plain English</h2>'
                    f'<div class="v2-ind-grid">{qa}</div></section>')
    context = ind.get("page_context")
    context_html = f'\n    <p class="v2-ind-context">{escape(context)}</p>' if context else ""
    hero = f"""<section class="v2-ind-hero" aria-labelledby="ind-h">
  <div class="v2-wrap">
    <nav class="v2-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">›</span><a href="index.html#alerts">Indicators</a><span aria-hidden="true">›</span><span aria-current="page">{title}</span></nav>
    <div class="v2-kicker v2-kicker-brass v2-ind-kicker">Live indicator · refreshed automatically</div>
    <div class="v2-ind-title v2-ind-titlewrap"><span class="v2-ind-icon" aria-hidden="true">{ui.icon(ind['id'], 40)}</span><h1 class="v2-ind-h1" id="ind-h">{title}</h1></div>
    <div class="v2-ind-value">{ind['page_hero_html']}</div>{context_html}
    <p class="v2-ind-updated">Last updated {ind['last_updated_display']}</p>
  </div>
</section>"""
    body = f"""{hero}
<section class="v2-section v2-ind-body">
  <div class="v2-wrap">
    {ind.get('page_top_html', '')}
    <div class="v2-ind-grid">{cards}</div>
    {ind.get('page_extra_html', '')}
    {lab_html}
    {faq_html}
    {history}
    {related}
    <p class="v2-ind-sub"><a class="v2-btn v2-btn-navy" href="index.html#subscribe">Get the Playback free</a></p>
  </div>
</section>"""
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": "Indicators", "item": f"{SITE_URL}/#alerts"},
        {"@type": "ListItem", "position": 3, "name": plain_title, "item": f"{SITE_URL}/{ind['page']}"}]}
    ld = json.dumps(crumbs, separators=(",", ":"))
    if seo:
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in seo["faq"]]}
        ld += '</script><script type="application/ld+json">' + json.dumps(faq, separators=(",", ":"))
    base = seo["title"] if seo else f"{plain_title}: Live Crypto Indicator"
    page_title = next((c for c in (f"{base} | The Crypto Playback", f"{base} | The Playback", base) if len(c) <= 70), base)
    return page("", page_title, body, datetime.now().year, theme="v2",
                description=desc, path=ind["page"], indicator_links=indicator_footer_links(all_inds), jsonld=ld)
