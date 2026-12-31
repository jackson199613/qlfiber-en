# -*- coding: utf-8 -*-
"""2026-12-31 client request: present news as a blog and add a Technical Innovation section.
Rewrites <main> of news.html (blog index) and creates innovation.html from the same shell.
Run from repo root:  python3 _en/blog.py   (independent of build.py)"""
import re, io
ARW = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
INNOV = {"news-19.html", "news-7.html", "news-13.html", "news-6.html", "news-8.html", "news-14.html"}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def posts(src):
    out = []
    pat = r'<a class="im" href="([^"]+)"><img src="([^"]+)"[^>]*></a><div class="bd">\s*<div class="meta"><b>([^<]+)</b><time>([^<]+)</time></div><h3><a href="[^"]+">(.*?)</a></h3><p>(.*?)</p>'
    for h, im, cat, d, t, p in re.findall(pat, src, flags=re.S):
        out.append(dict(href=h, img=im, cat=cat, date=d, title=t, sum=p))
    return out

def nice(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MON[int(m)-1]} {y}"

def post_html(p, big=False):
    tag = "Technical Innovation" if p["href"] in INNOV else p["cat"]
    return (f'<article class="bpost{" big" if big else ""} rv"><a class="im" href="{p["href"]}"><img src="{p["img"]}" alt="" loading="lazy"></a>'
            f'<div class="bd"><div class="bmeta"><b>{tag}</b><time datetime="{p["date"]}">{nice(p["date"])}</time><span>By QL Metal Fiber</span></div>'
            f'<h2><a href="{p["href"]}">{p["title"]}</a></h2><p>{p["sum"]}</p><a class="lnk" href="{p["href"]}">Read more{ARW}</a></div></article>')

def side(ps, cur):
    n_in = sum(1 for p in ps if p["href"] in INNOV)
    cats = [("news.html", "All posts", len(ps), cur == "all"), ("innovation.html", "Technical Innovation", n_in, cur == "innov"),
            ("insights.html", "Technical Articles", None, False)]
    c = "".join(f'<li><a class="{"on" if on else ""}" href="{h}">{t}{"" if n is None else f"<i>{n}</i>"}</a></li>' for h, t, n, on in cats)
    latest = "".join(f'<li><a href="{p["href"]}">{p["title"]}</a><time>{nice(p["date"])}</time></li>' for p in ps[:4])
    return (f'<aside class="bside"><div class="bbox"><h3>Categories</h3><ul class="bcats">{c}</ul></div>'
            f'<div class="bbox"><h3>Latest posts</h3><ul class="blatest">{latest}</ul></div>'
            f'<div class="bbox bcta"><h3>Have a project in mind?</h3><p>Send us your operating conditions and drawings. Our engineers reply within one working day.</p><a class="btn btn-y" href="contact.html#rfq">Get a Quote{ARW}</a></div></aside>')

def main_html(ps, cur):
    if cur == "all":
        crumb, eb, h1, lead, show = "Blog", "Company · Blog", "QL Blog", "Company news, events, recognition and what is new in the lab.", ps
    else:
        crumb, eb, h1 = "Technical Innovation", "Blog · Technical Innovation", "Technical Innovation"
        lead = "New processes, new products, patents and standards work from QL's R&amp;D teams."
        show = [p for p in ps if p["href"] in INNOV]
    tabs = (f'<div class="tabs" style="margin-bottom:0"><a class="" href="about.html">About QL</a><a class="" href="history.html">History</a>'
            f'<a class="{"on" if cur == "all" else ""}" href="news.html">Blog</a><a class="{"on" if cur == "innov" else ""}" href="innovation.html">Technical Innovation</a></div>')
    bc = ('<a href="news.html">Blog</a><i>/</i><span aria-current="page">Technical Innovation</span>' if cur == "innov" else '<span aria-current="page">Blog</span>')
    body = post_html(show[0], True) + "".join(post_html(p) for p in show[1:])
    return f'''<main id="main">
<section class="phero "><div class="wrap ph-g">
  <div class="ph-t"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><i>/</i>{bc}</nav><p class="eyebrow">{eb}</p><h1>{h1}</h1><p class="lead">{lead}</p></div>
</div></section>
<section class="sec tight" style="padding:26px 0 0"><div class="wrap">{tabs}</div></section>
<section class="sec"><div class="wrap blog"><div class="bmain">{body}</div>{side(ps, cur)}</div></section>
'''

def run():
    s = io.open("news.html", encoding="utf8").read()
    ps = posts(s) if 'class="bpost' not in s else None
    if ps is None:
        raise SystemExit("news.html is already in blog form; edit posts in place")
    a, b = s.index('<main id="main">'), s.index("</main>")
    shell_a, shell_b = s[:a], s[b:]
    out = shell_a + main_html(ps, "all") + shell_b
    out = out.replace("<title>" + re.search(r"<title>(.*?)</title>", s).group(1) + "</title>", "<title>QL Blog: News and Technical Innovation | QL Metal Fiber</title>")
    io.open("news.html", "w", encoding="utf8").write(out)
    inn = shell_a + main_html(ps, "innov") + shell_b
    inn = re.sub(r"<title>.*?</title>", "<title>Technical Innovation Blog | QL Metal Fiber</title>", inn, count=1)
    inn = re.sub(r'(<meta name="description" content=")[^"]*', r"\1New processes, new products, patents and standards work from QL Metal Fiber's R&amp;D teams.", inn, count=1)
    inn = inn.replace("/news.html", "/innovation.html").replace('/news"', '/innovation"')
    io.open("innovation.html", "w", encoding="utf8").write(inn)
    print(len(ps), "posts")

if __name__ == "__main__":
    run()
