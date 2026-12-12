"""Thu bằng chứng thực nghiệm Day 26 từ terminal, giữ bố cục bài nộp."""

import argparse
import getpass
import json
import math
import os
import re
import subprocess
import sys
from statistics import mean

from dotenv import dotenv_values

from voice_agent.config import PROJECT_ROOT
from voice_agent.knowledge import KnowledgeBase
from voice_agent.transcript import read_transcript

ENV = PROJECT_ROOT / ".env"
ARCH = PROJECT_ROOT / "ARCHITECTURE.md"
EVAL = PROJECT_ROOT / "docs/EVALUATION.md"
REPORT = PROJECT_ROOT / "report/README.md"
PROFILES = ("0.2", "0.6", "1.0")
SAMPLE = (1, 2, 3, 8, 17)


def save(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def setting(key, value):
    lines = ENV.read_text(encoding="utf-8").splitlines()
    lines = [line for line in lines if not line.startswith(key + "=")]
    save(ENV, "\n".join([*lines, f"{key}={value}"]) + "\n")


def ask(prompt, valid=bool):
    while True:
        value = input(prompt + " ").strip()
        if valid(value):
            return value
        print("Giá trị chưa hợp lệ.")


def number(prompt, maximum):
    return int(ask(prompt, lambda s: s.isdecimal() and int(s) <= maximum))


def durations(prompt, count):
    if count == 0:
        return []
    while True:
        try:
            values = list(map(float, input(prompt + " ").split()))
        except ValueError:
            continue
        if len(values) == count and all(math.isfinite(v) and v > 0 for v in values):
            return values
        print(f"Cần {count} số dương, phân cách bằng khoảng trắng, phần thập phân dùng dấu chấm.")


def cell(value):
    return " ".join(value.split()).replace("|", "&#124;")


def section(text, start, end, body):
    left = text.index(start) + len(start)
    right = text.index(end, left) if end else len(text)
    return text[:left] + "\n\n" + body.strip() + "\n\n" + text[right:]


def cases():
    return json.loads((PROJECT_ROOT / "eval/questions.json").read_text(encoding="utf-8"))


def cli(*args):
    return subprocess.call([sys.executable, "-m", "voice_agent.cli", *args])


def setup():
    if not ENV.exists():
        ENV.write_bytes((PROJECT_ROOT / ".env.example").read_bytes())
    vals = dotenv_values(ENV)
    placeholders = {None, "", "sk-replace_me", "replace_me"}
    if vals.get("LLM_BASE_URL") and vals.get("LLM_API_KEY") in placeholders:
        key = getpass.getpass("OpenRouter / LLM API key (ẩn khi nhập): ").strip()
        if not key or any(ch.isspace() for ch in key):
            raise SystemExit("Key trống hoặc có khoảng trắng.")
        setting("LLM_API_KEY", key)
    needs_openai = (
        not vals.get("LLM_BASE_URL")
        or (vals.get("STT_PROVIDER") or "openai").lower() == "openai"
        or (vals.get("TTS_PROVIDER") or "openai").lower() == "openai"
    )
    if needs_openai and dotenv_values(ENV).get("OPENAI_API_KEY") in placeholders:
        key = getpass.getpass("OpenAI API key cho STT/TTS (ẩn khi nhập): ").strip()
        if not key or any(ch.isspace() for ch in key):
            raise SystemExit("Key trống hoặc có khoảng trắng.")
        setting("OPENAI_API_KEY", key)
    return cli("check", "--online")


def run(profile):
    questions = cases()
    ids = range(1, len(questions) + 1) if profile == "final" else SAMPLE
    if profile != "final":
        os.environ["VAD_STOP_SECS"] = profile
    for i in ids:
        print(f"{i:2}. {questions[i - 1]['question']}")
    print("Mở http://localhost:7860/client và bấm Connect. Bấm giờ từng câu.", flush=True)
    return cli("run")


def tuning():
    doc = ARCH.read_text(encoding="utf-8")
    rows = []
    for i, profile in enumerate(PROFILES):
        print(f"Phiên VAD {profile} giây")
        times = durations("Năm latency đã bấm giờ (giây):", 5)
        cuts = number("Số lần bot cắt lời:", 999)
        correct = number("Số câu trả lời đúng (0–5):", 5)
        note = cell(ask("Nhận xét khi nói và nghe:"))
        rows.append(
            f"| {i} | VAD {profile} s | {mean(times):.3f} | {cuts} | {correct}/5 | {note} |"
        )
    choice = ask("Chọn VAD (0.2 / 0.6 / 1.0):", PROFILES.__contains__)
    reason = ask("Lý do chọn, đối chiếu độ trễ, độ đúng và hiện tượng cắt lời:")
    hardware = ask("Mic/tai nghe, CPU và mạng dùng khi đo:")
    doc = section(
        doc,
        "| --- | --- | ---: | ---: | ---: | --- |",
        "## 5.",
        "\n".join(rows) + f"\n\nChọn VAD {choice} s. {reason}",
    )
    doc = re.sub(r"\n\n(?=\| 0 \|)", "\n", doc)
    marker = "\nMôi trường đo giọng nói:"
    doc = doc.split(marker)[0].replace("TODO: Thiết bị và mạng dùng cho phần đo giọng nói.", "")
    save(ARCH, doc.rstrip() + marker + " " + hardware + "\n")
    setting("VAD_STOP_SECS", choice)


def evaluation():
    paths = sorted(
        (PROJECT_ROOT / "logs").glob("transcript-*.jsonl"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if not paths:
        raise SystemExit("Chưa có transcript. Chạy phiên final trước.")
    for i, path in enumerate(paths, 1):
        print(i, path.name)
    idx = ask(
        "Số thứ tự transcript của phiên final:",
        lambda s: s.isdecimal() and 1 <= int(s) <= len(paths),
    )
    records = read_transcript(paths[int(idx) - 1])
    turns = []
    for row in records:
        if row["role"] == "user":
            turns.append([row["text"], ""])
        elif row["role"] == "assistant" and turns and not row.get("greeting"):
            turns[-1][1] += " " + row["text"]
    for i, (heard, reply) in enumerate(turns, 1):
        print(f"{i}. {heard} → {reply.strip()}")
    if not turns:
        raise SystemExit("Phiên này chưa ghi được câu người dùng.")
    expected = {
        e.question: e.answer
        for e in KnowledgeBase.from_file(PROJECT_ROOT / "knowledge/faq.md").entries
    }
    results = []
    questions = cases()
    used = set()
    totals = {True: 0, False: 0}
    for i, case in enumerate(questions, 1):
        q = case["question"]
        print(f"\n{i}. {q}\nĐáp án đối chiếu:", expected.get(case["expect"], "Từ chối."))
        n = int(
            ask(
                "Chọn số lượt trong transcript, 0 nếu thiếu:",
                lambda s: s.isdecimal() and int(s) <= len(turns) and int(s) not in used,
            )
        )
        if n:
            used.add(n)
            heard, reply = turns[n - 1]
            print("STT:", heard, "\nBot:", reply.strip() or "(im lặng)")
            heard = input("Trích STT đã ẩn thông tin cá nhân (Enter giữ nguyên): ") or heard
            reply = (
                input("Trích/tóm tắt lời bot đã ẩn thông tin cá nhân (Enter giữ nguyên): ") or reply
            )
            ok = number("Trả lời đúng hoặc từ chối đúng? 1=có, 0=không:", 1) if reply.strip() else 0
        else:
            heard, reply, ok = "Thiếu lượt", "—", 0
        note = input("Ghi chú lỗi/quan sát, Enter để bỏ qua: ").strip() or "—"
        totals[case["expect"] is not None] += ok
        results.append(
            f"| {i} | {cell(q)} | {cell(heard)} | {cell(reply) or '—'} | "
            f"{'Có' if ok else 'Không'} | {cell(note)} |"
        )
    halluc = number("Số câu bot bịa chi tiết:", len(questions))
    errors = number("Số lỗi STT làm hỏng câu trả lời:", len(questions))
    times = durations(
        "Các latency nghe được (giây), ứng với mỗi lượt đã phát tiếng:",
        sum(bool(turns[n - 1][1].strip()) for n in used),
    )
    issues = ask(
        "Phân tích tối đa ba lỗi quan sát được, nguyên nhân và cách sửa; "
        "nếu không gặp lỗi, ghi giới hạn của phiên đo:"
    )
    metrics = [r["seconds"] for r in records if r.get("text") == "turn_latency"]
    bonus = (
        f"Trước khi thêm observer, starter ghi 0 cặp mốc cho mỗi lượt. "
        f"Phiên này ghi {len(metrics)} cặp cho {len(turns)} lượt STT."
    )
    if metrics:
        bonus += (
            f" Trung bình theo đồng hồ pipeline {mean(metrics):.3f} s, "
            f"p90 {sorted(metrics)[math.ceil(0.9 * len(metrics)) - 1]:.3f} s."
        )
    doc = EVAL.read_text(encoding="utf-8")
    doc = section(doc, "| --- | --- | --- | --- | --- | --- |", "## 3.", "\n".join(results))
    inside = sum(c["expect"] is not None for c in questions)
    avg = f"{mean(times):.3f}" if times else "Không có lượt phát tiếng"
    summary = (
        f"| Trả lời đúng tài liệu (trong phạm vi) | {totals[True]} / {inside} |\n"
        f"| Từ chối đúng (ngoài phạm vi) | {totals[False]} / {len(questions) - inside} |\n"
        f"| Câu bịa thông tin | {halluc} |\n| Lỗi STT làm hỏng câu trả lời | {errors} |\n"
        f"| Latency trung bình (s) | {avg} |"
    )
    doc = section(doc, "| Chỉ số | Giá trị |\n| --- | --- |", "## 4.", summary)
    doc = section(doc, "## 4. Phân tích lỗi", None, issues + "\n\n" + bonus)
    save(EVAL, doc.replace("|\n\n|", "|\n|").rstrip() + "\n")


def video():
    link = ask(
        "Link video Drive đã thử ở cửa sổ ẩn danh:",
        lambda s: re.fullmatch(r"https://drive\.google\.com/file/d/[\w-]+(?:/view)?(?:\?\S*)?", s),
    )
    doc = REPORT.read_text(encoding="utf-8")
    save(REPORT, re.sub(r"^Link video:.*$", "Link video: " + link, doc, flags=re.M))


if __name__ == "__main__":
    os.chdir(PROJECT_ROOT)
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    for name in ("setup", "tuning", "evaluation", "video"):
        commands.add_parser(name)
    commands.add_parser("run").add_argument("profile", choices=(*PROFILES, "final"))
    args = parser.parse_args()
    if args.cmd == "run":
        raise SystemExit(run(args.profile))
    raise SystemExit(
        {"setup": setup, "evaluation": evaluation, "tuning": tuning, "video": video}[args.cmd]()
    )
