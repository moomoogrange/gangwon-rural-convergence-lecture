"""강원 농촌융복합산업 인증사업자 특강 발표 화면 만들기.
내용(화면 + 말할 원고)은 slides.py, 이 파일은 디자인과 조립만 맡는다.
디자인은 무무목장 웹사이트 타일 시스템(moomoo-landing-2026/design-system)을 따른다.
실행: python3 src/build.py  →  index.html (assets/, fonts/ 를 함께 씀)
발표: → ← 스페이스로 넘김, N 원고, F 전체화면, G 목차, P 인쇄(PDF)"""
import base64, html, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import slides as C  # noqa: E402

DS = os.path.expanduser("~/Projects/moomoogrange/moomoo-landing-2026/design-system")
FONTS = os.path.expanduser("~/Library/Fonts")
OUT = os.path.join(ROOT, "index.html")
e = html.escape

# ── 타일 스프라이트: 쓰는 타일만 남긴다 ──
sprite = open(os.path.join(DS, "tiles.svg")).read()
extra = ""
for n in range(101, 117):
    p = os.path.join(DS, "tiles", f"f-{n}.svg")
    if os.path.exists(p):
        inner = re.search(r"<svg[^>]*>(.*)</svg>", open(p).read(), re.S).group(1)
        extra += f'<symbol id="f-{n}" viewBox="0 0 96 96">{inner}</symbol>\n'
head_, _, _ = sprite.rpartition("</svg>")
sprite = head_ + extra + "</svg>"

S = C.SLIDES
body = "\n".join(
    f'<div class="slide" data-i="{i}" data-t="{e(s["toc"])}">{s["html"]}<div class="pg">{i + 1}</div></div>'
    for i, s in enumerate(S))
used = {int(x) for x in re.findall(r"#f-(\d+)", body)}
sprite = re.sub(r'<symbol id="f-(\d+)".*?</symbol>\n?',
                lambda m: m.group(0) if int(m.group(1)) in used else "", sprite, flags=re.S)

# ── 글꼴: 제목 고운돋움은 쓰는 글자만, 본문 Pretendard ──
os.makedirs(os.path.join(ROOT, "fonts"), exist_ok=True)
text = re.sub(r"<[^>]+>", "", body) + html.unescape(re.sub(r"<[^>]+>", "", body)) + C.TITLE + "0123456789①②③④⑤→·,.:%()?!"
tf = os.path.join(HERE, ".chars.txt")
open(tf, "w").write(text)
subprocess.run(["pyftsubset", os.path.join(HERE, "GowunDodum-Regular.ttf"), f"--text-file={tf}",
                "--flavor=woff2", f"--output-file={os.path.join(ROOT, 'fonts', 'gowun.woff2')}"], check=True)
os.remove(tf)
for w in ("Regular", "Bold"):
    subprocess.run(["pyftsubset", os.path.join(FONTS, f"Pretendard-{w}.otf"), "--unicodes=U+0020-007E,U+00B7,U+2013-2014,U+2018-201D,U+2022,U+2026,U+2192,U+2460-2464,U+3000-303F,U+AC00-D7A3,U+3131-318E,U+FF01-FF5E",
                    "--flavor=woff2", f"--output-file={os.path.join(ROOT, 'fonts', f'pretendard-{w.lower()}.woff2')}"], check=True)

CSS = open(os.path.join(HERE, "deck.css")).read()
JS = open(os.path.join(HERE, "deck.js")).read()
notes = [s["note"] for s in S]

doc = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(C.TITLE)} · {e(C.SPEAKER)}</title>
<style>{CSS}</style></head><body>{sprite}<div id="deck">{body}</div><div id="notes"></div><div id="toc"></div>
<div id="hint">→ 다음 · ← 이전 · N 원고 · G 목차 · F 전체화면 · R 다시 움직임(단계 처음부터) · P 인쇄</div>
<script>const NOTES={repr(notes).replace("</", "<\\/")};
{JS}</script></body></html>"""
open(OUT, "w").write(doc)
print(OUT, f"{len(S)} slides, {len(doc) / 1e3:.0f}KB")

# 강의 원고 페이지 (script.html): 화면마다 할 말을 한 장에 읽기 좋게
items = "".join(
    f'<section><h2><a href="./#{k}">{k}</a> {e(s["toc"])}</h2><p>{e(s["note"])}</p></section>'
    for k, s in enumerate(S, 1))
sdoc = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>강의 원고 · {e(C.TITLE)}</title>
<style>
@font-face{{font-family:P;src:url(fonts/pretendard-regular.woff2)}}@font-face{{font-family:P;font-weight:700;src:url(fonts/pretendard-bold.woff2)}}
body{{margin:0;background:#F7F2E6;color:#24392D;font-family:P,sans-serif;word-break:keep-all}}
main{{max-width:760px;margin:0 auto;padding:40px 22px 80px}}
h1{{font-size:28px;line-height:1.35;margin:0 0 8px;color:#2C6349}}
.meta{{font-size:16px;color:#4D6B5A;line-height:1.7;margin-bottom:28px}} .meta a{{color:#2C6349}}
section{{border-top:1px solid #D8E3CF;padding:18px 0}}
h2{{font-size:19px;margin:0 0 8px;color:#2C6349}} h2 a{{display:inline-block;min-width:30px;color:#fff;background:#43825E;border-radius:14px;text-align:center;font-size:14px;padding:3px 6px;margin-right:6px;text-decoration:none}}
p{{font-size:18px;line-height:1.8;margin:0}}
</style></head><body><main>
<h1>{e(C.TITLE)}<br><small style="font-size:18px;color:#4D6B5A">강의 원고</small></h1>
<div class="meta">2026. 12. 21.(월) 10:30~11:30, 태백 무무목장<br>현장 견학 10분, 강의 30분, 묻고 답하기 20분, 12:00 식사<br><a href="./">발표 화면 열기</a> (번호를 누르면 그 화면으로 갑니다)</div>
{items}</main></body></html>"""
open(os.path.join(ROOT, "script.html"), "w").write(sdoc)
print("script.html", len(S))
