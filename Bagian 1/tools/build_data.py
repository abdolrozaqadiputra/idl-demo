"""
Perbarui isi website dari folder "5. Export".

Pakai saat materi berubah (soal, form, pesan, thumbnail, atau video versi baru).

    python tools/build_data.py "C:\\Users\\Yoga\\Videos\\AI E learning Video\\5. Export"

Yang dilakukan:
  1. Membaca pre_post_test_idl.csv dan assignment/*.md tiap topik, menulis ulang data.js
  2. Mengubah thumbnail.png menjadi media/<KODE>.jpg (lebar 640 px)
  3. Mengompres video ke media/<KODE>.mp4 (720p, ±12–14 MB) bila belum ada
     atau bila video sumbernya lebih baru

Butuh Python 3.9+ dan ffmpeg (https://ffmpeg.org) di PATH.
"""
import csv, glob, json, os, re, subprocess, sys

def row(text, key):
    m = re.search(r"\| " + re.escape(key) + r" \| (.*?) \|\n", text)
    return m.group(1).strip() if m else ""

def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return f.read()

def main(src):
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    media = os.path.join(repo, "media")
    os.makedirs(media, exist_ok=True)
    out = []
    for d in sorted(os.listdir(src)):
        folder = os.path.join(src, d)
        if not os.path.isdir(folder) or " - " not in d:
            continue
        code, title = d.split(" - ", 1)
        A = read(os.path.join(folder, "assignment", "assignment.md"))
        name = re.sub(r"^# Assignment — \S+ · ", "", A.splitlines()[0])
        name = re.sub(r" \(Staff\).*", "", name)
        qs = []
        with open(os.path.join(folder, "pre_post_test_idl.csv"), encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                qs.append({"o": r["objective_id"], "q": r["soal"],
                           "a": [r[k] for k in "abcd" if r[k].strip()],
                           "k": "abcd".index(r["kunci"].strip()), "fb": r["feedback"]})
        C = read(os.path.join(folder, "assignment", "form_c.md"))
        B = read(os.path.join(folder, "assignment", "form_b.md"))
        D = read(os.path.join(folder, "assignment", "form_d.md"))
        M = read(os.path.join(folder, "assignment", "messages.md"))
        msgs = {}
        for sec in re.split(r"\n## ", M)[1:]:
            h, body = sec.split("\n", 1)
            lines = [l[2:] if l.startswith("> ") else l for l in body.strip().splitlines() if l.startswith(">")]
            msgs[h.strip()] = "\n".join(lines).replace("**", "")
        vids = glob.glob(os.path.join(folder, "*.mp4"))
        if not vids:
            print("! video tidak ada:", d); continue
        v = vids[0]
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v]))
        ver = re.search(r"_v(\d+)\.mp4", v)
        out.append(dict(
            code=code, title=title, name=name, dur=round(dur), ver=int(ver.group(1)) if ver else 1,
            mb=round(os.path.getsize(v) / 1e6, 1),
            upload=re.search(r"dari upload (\d+ \w+ \d{4})", M).group(1),
            window=row(A, "Learning window"), formA_due=row(A, "Tugas penerapan"),
            formB=row(A, "Konfirmasi atasan (Form B)"), formC=row(A, "Observasi atasan (Form C, Level 3)"),
            objectives=[[o, t] for o, t in re.findall(r"- \*\*(O\d):\*\* Setelah topik ini, peserta mampu (.*)", A)],
            taskA=row(A, "Instruksi"), evidence=row(A, "Bukti yang diunggah"),
            criteria=[re.sub(r"^\d\) ", "", c) for c in row(A, "Kriteria memenuhi (dari indikator Level 2)").split("<br>")],
            behavior=re.search(r"\|---\|---\|---\|---\|\n\| (.*?) \|", C).group(1),
            formBq=re.findall(r"^\| ((?!Pertanyaan|---).*?) \| \| \| \|$", B, re.M),
            formDq=re.findall(r"^\| ((?!Pernyataan|---).*?) \| \| \|$", D, re.M),
            questions=qs, messages=msgs))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(folder, "thumbnail.png"),
                        "-vf", "scale=640:-2", "-q:v", "4", os.path.join(media, code + ".jpg")], check=True)
        dst = os.path.join(media, code + ".mp4")
        if not os.path.exists(dst) or os.path.getmtime(v) > os.path.getmtime(dst):
            print("kompres video", code, "…")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-vf", "scale=-2:720", "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "27", "-c:a", "aac", "-b:a", "96k",
                            "-movflags", "+faststart", dst], check=True)
        print("ok", code, name)
    with open(os.path.join(repo, "data.js"), "w", encoding="utf-8") as f:
        f.write('/* Dibangkitkan otomatis dari folder "5. Export". Jangan diedit manual: jalankan ulang tools/build_data.py */\n')
        f.write("window.IDL_TOPICS=" + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
    print(f"selesai: {len(out)} topik ditulis ke data.js")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
