"""정책셰프 소개 영상 v2 — 길(서울→유통센터→광주→중랑) 흐름, 자막 = 내레이션 원고.
내레이션 녹음이 오면 narration.m4a를 넣고 다시 돌리면 음악을 낮춰 섞는다."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/claude/policychef"
OUT = "/home/claude/iv2"
W, H = 1920, 1080
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
KR = 1  # ttc index for Korean

# (사진, 초점 x, 초점 y, 길이초, 작은 제목, 자막)
SHOTS = [
    ("img/hero-mic.jpg", .45, .30, 4.5, "", "안녕하세요. 정책셰프 김현성입니다."),
    ("img/seoul-street-2015.jpg", .72, .45, 7.0, "서울 · 2011–2017",
     "서울시에서 시민의 말을 정책으로 옮겼습니다.\n심야의 통화 기록에서 올빼미버스 길을 찾았습니다."),
    ("img/sodam-con-2021.jpg", .42, .45, 6.5, "중소기업유통센터 · 2020–2022",
     "코로나 한복판에서는\n5만 4천여 소상공인의 디지털 전환과 교육을 도왔습니다."),
    ("img/gj/gj-indep-speech-2024.jpg", .5, .60, 6.0, "광주 · 2023–2026",
     "광주에서는 사장님들과 함께\n배달 수수료에 맞서 독립을 선언했습니다."),
    ("img/talks/ax2030-forum-2026.jpg", .30, .45, 7.0, "중랑 · 2026–",
     "지금은 중랑에서 묻습니다.\nAI는 주민과 직원의 하루를 어떻게 바꾸는가.", "right"),
    ("img/author-library.jpg", .68, .40, 5.0, "『소상공인을 버린 AI』",
     "그 물음을 책에 담았습니다."),
]
END = ("뜻과 땀으로 때를 짓습니다.", 5.0)


def cover(path, fx, fy, scale=1.12):
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    tw, th = int(W * scale), int(H * scale)
    r = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    cx = min(max(fx * im.width - tw / 2, 0), im.width - tw)
    cy = min(max(fy * im.height - th / 2, 0), im.height - th)
    return im.crop((int(cx), int(cy), int(cx) + tw, int(cy) + th))


def caption(kicker, text, align="left"):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for y in range(H // 2, H):
        gd.line([(0, y), (W, y)], fill=int(200 * ((y - H / 2) / (H / 2)) ** 1.6))
    ov.paste((10, 14, 18, 255), (0, 0), g)
    d = ImageDraw.Draw(ov)
    fk = ImageFont.truetype(SANS, 34, index=KR)
    ft = ImageFont.truetype(SANS, 54, index=KR)
    lines = text.split("\n")
    y = H - 110 - len(lines) * 76
    wmax = max(d.textlength(ln, font=ft) for ln in lines)
    x0 = 120 if align == "left" else int(W - 120 - wmax)
    if kicker:
        d.rectangle([x0, y - 70, x0 + 56, y - 64], fill=(214, 88, 64))
        d.text((x0, y - 56), kicker, font=fk, fill=(235, 226, 210))
    for ln in lines:
        d.text((x0, y), ln, font=ft, fill=(250, 246, 238))
        y += 76
    return ov


def end_card(text):
    im = Image.new("RGB", (W, H), (12, 16, 20))
    d = ImageDraw.Draw(im)
    fs = ImageFont.truetype(SERIF, 120, index=KR)
    fm = ImageFont.truetype(SANS, 46, index=KR)
    fu = ImageFont.truetype(SANS, 40, index=KR)
    d.rectangle([160, 330, 250, 338], fill=(214, 88, 64))
    d.text((160, 370), "정책셰프 김현성", font=fs, fill=(245, 240, 230))
    d.text((164, 540), text, font=fm, fill=(200, 192, 178))
    d.text((164, 680), "policychef.vercel.app  →", font=fu, fill=(214, 88, 64))
    return im


def main():
    os.makedirs(f"{OUT}/f", exist_ok=True)
    parts = []
    for i, (p, fx, fy, dur, k, t, *al) in enumerate(SHOTS):
        base = cover(p, fx, fy)
        base.save(f"{OUT}/f/b{i}.jpg", quality=92)
        caption(k, t, *al).save(f"{OUT}/f/c{i}.png")
        n = int(dur * 30)
        z = "1.0+0.0010*on" if i in (0, 2, 5) else "1.10-0.0010*on"
        out = f"{OUT}/f/s{i}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{OUT}/f/b{i}.jpg", "-i", f"{OUT}/f/c{i}.png",
            "-filter_complex",
            f"[0]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30[v];"
            f"[v][1]overlay,fade=t=in:st=0:d=0.5,fade=t=out:st={dur-0.5}:d=0.5,format=yuv420p",
            "-t", str(dur), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out], check=True)
        parts.append(out)
    end_card(END[0]).save(f"{OUT}/f/end.png")
    out = f"{OUT}/f/s_end.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{OUT}/f/end.png", "-vf",
        f"fade=t=in:st=0:d=0.6,format=yuv420p", "-t", str(END[1]), "-r", "30", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "20", out], check=True)
    parts.append(out)
    with open(f"{OUT}/f/list.txt", "w") as f:
        f.write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/f/list.txt", "-c", "copy",
        f"{OUT}/f/video.mp4"], check=True)
    total = sum(s[3] for s in SHOTS) + END[1]
    music = f"{OUT}/music.m4a"
    narr = f"{OUT}/narration.m4a"
    if os.path.exists(narr):
        af = (f"[1]aloop=loop=-1:size=2e9,atrim=0:{total},volume=0.25,afade=t=out:st={total-2}:d=2[m];"
              f"[2]adelay=300|300[n];[m][n]amix=inputs=2:duration=first:normalize=0[a]")
        ins = ["-i", music, "-i", narr]
    else:
        af = f"[1]aloop=loop=-1:size=2e9,atrim=0:{total},afade=t=out:st={total-2}:d=2[a]"
        ins = ["-i", music]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/f/video.mp4", *ins, "-filter_complex", af,
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
        "-movflags", "+faststart", f"{OUT}/intro-v2.mp4"], check=True)
    print("ok", total)


if __name__ == "__main__":
    main()
