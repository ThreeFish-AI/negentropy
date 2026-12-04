#!/usr/bin/env python3
"""MoneyPrinterTurbo 流水线最小原型（纯标准库、确定性；时间一律用 1/300 秒的整数刻度）。

对应上游 commit 86f89116feb2cc538a98a0c8aba11c1273aa17cf：
  app/services/task.py     _run_pipeline（阶段顺序、进度里程碑、失败分阶段记录）
  app/services/llm.py      generate_script / generate_terms（清洗、JSON 解析回退、截断拒收）
  app/services/voice.py    azure_tts_v1（词边界事件）/ create_subtitle（词边界拼整句、全有或全无）
  app/services/material.py download_videos（去重、打乱、按覆盖时长取够即停）与按文案顺序分支
  app/services/video.py    combine_videos（切片、同源优先、顺序轮转、循环补齐、画布适配）
  app/services/bgm.py      should_use_bgm（音量规则）
大模型、语音合成、素材站全部换成确定性替身：本原型只回答「机制是否自洽」，
不回答「模型是否聪明」，也不复现上游的任何实测数字。断句、分词、帧舍入与下载失败均为简化模型。

运行：uv run --no-project python moneyprinter_turbo_lab.py --selftest
实验：uv run --no-project python moneyprinter_turbo_lab.py --break tail|unique|speed|partial-subs|preflight
字数门：uv run --no-project python moneyprinter_turbo_lab.py --count <精读笔记.md>
"""
import argparse
import itertools
import json
import math
import random
import re
import sys
from pathlib import Path

FRAME, MAX_CLIP, MARGIN, TAIL = 10, 1500, 30, 240   # 一帧 10 刻度；单片段最长 5 s；余量 0.1 s；尾部静音 0.8 s（替身值）
SPEED_RANGE, BGM_DURATION = (0.5, 2.0), 6000          # 播放速度范围；内置配乐 20 s
CANVAS = {"9:16": (1080, 1920), "16:9": (1920, 1080)}
PUNCT = set("?,.、;:!…？，。、；：！")
BREAKS, SAY = set(), lambda message: None


def broken(name):
    return name in BREAKS


def sec(ticks):
    return f"{ticks / 300:.2f}s"

# ---------- 大模型替身 ----------
RAW_SCRIPT = """# 城市清晨

*清晨六点*，城市在薄雾中慢慢醒来。[镜头推向街头早餐摊] 街边的早餐摊冒起热气，豆浆的香味飘过十字路口。地铁口的行人逐渐多了起来，公交进站，红灯变绿。

环卫工人沿着人行道清扫落叶，便利店卷帘门哗啦啦升起，第一锅包子端上蒸台。江河与桥梁在晨光里显出轮廓，渡轮拉响第一声汽笛，把早班的人送往对岸。

公园里，晨跑的人沿着湖边小径绕圈，遛狗的老人在长椅上聊着天气。

写字楼的玻璃幕墙映出初升的太阳。当阳光越过楼顶洒满整条街道，这座城市的清晨便完整地呈现在每个人眼前，新的一天就这样开始了。"""

TERMS = ["city morning street", "breakfast stall steam", "subway entrance crowd", "park jogging lakeside", "office building sunrise"]
RAW_TERMS = ['["city morning street", "breakfast stall steam", 7, "subway entrance crowd"]',   # 第一次：夹着非字符串，判无效
             '好的，结果是：\n```json\n' + json.dumps(TERMS) + '\n```']                    # 第二次：带围栏和前后缀文字
ORDER_TERMS = ["dawn mist river", "street breakfast stall", "crossroad traffic lights", "commuters at subway",
               "ferry whistle", "school gate children", "office glass sunrise", "busy street morning"]


def clean_script(response):
    response = re.sub(r"<think>.*?</think>", "", response, flags=re.S)
    response = response.replace("*", "")
    response = re.sub(r"(?m)^[ \t]{0,3}#{1,6}[ \t]+(.*)$", lambda m: re.sub(r"[ \t]+#+[ \t]*$", "", m.group(1)), response)
    response = re.sub(r"\[([^\]\n]+)\]\((?:[^()\n]|\([^()\n]*\))*\)", r"\1", response)
    response = re.sub(r"\[.*?\]", "", response)
    response = re.sub(r"\(.*?\)", "", response)
    return "\n\n".join(response.split("\n\n")).strip()


def generate_script(finish, calls):
    for _ in range(5):                       # _max_retries = 5，不换模型
        calls.append("llm.script")
        if finish == "length":               # _reject_truncated_response
            continue
        candidate = clean_script(RAW_SCRIPT)
        if candidate:
            return candidate
    return ""


def strip_fence(text):
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z0-9]*\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    return text.strip()


def embedded_json(text, opening):
    decoder = json.JSONDecoder()
    for index, char in enumerate(text):
        if char == opening:
            try:
                return decoder.raw_decode(text[index:])[0]
            except json.JSONDecodeError:
                continue
    raise ValueError("response contains no complete JSON value")


def generate_terms(ordered, calls):
    if ordered:
        return list(ORDER_TERMS)
    for attempt in range(5):
        calls.append("llm.terms")
        try:
            terms = json.loads(strip_fence(RAW_TERMS[attempt]))
        except Exception:
            terms = embedded_json(RAW_TERMS[attempt], "[")
        if not isinstance(terms, list) or not all(isinstance(t, str) for t in terms):
            terms = []
        terms = [t.strip() for t in terms if t.strip()][:5]
        if terms:
            return terms
    return []

# ---------- 语音合成替身：返回「每个词的起止时刻」与音频文件真实时长 ----------
def split_sentences(text):
    lines, buf = [], ""
    for char in text.replace("[", " ").replace("]", " "):
        if char == "\n":
            lines.append(buf.strip())
            buf = ""
        elif char in PUNCT:                  # 每个标点（含逗号）都结束一行，标点本身不保留
            lines.append(buf.strip())
            buf = ""
        else:
            buf += char
    lines.append(buf.strip())
    return [line for line in lines if line]


def spoken(text):
    cues, clock = [], 0
    for paragraph in [p for p in re.sub(r"\[.*?\]", "", text).split("\n") if p.strip()]:   # 方括号里的舞台提示不朗读
        for sentence in split_sentences(paragraph):
            chars = [c for c in sentence if c not in PUNCT]
            for i in range(0, len(chars), 2):
                length = 96 if i + 1 < len(chars) else 60   # 两个汉字算一个词
                cues.append((clock, clock + length, "".join(chars[i:i + 2])))
                clock += length
            clock += 75                     # 句末停顿
        clock += 120                        # 段末停顿
    return cues, cues[-1][1] + TAIL         # 文件时长 = 最后一个词结束 + 尾部静音


def norm(text):
    return re.sub(r"[_\W]+", "", text)


def create_subtitle(cues, script):
    lines = [line for line in split_sentences(script) if norm(line)]
    items, index, start, text = [], 0, 0, ""
    for begin, end, chunk in cues:          # 累加词，直到和脚本当前这一行对上
        start = begin if not text else start
        text += chunk
        if index < len(lines) and norm(text) == norm(lines[index]):
            items.append((start, end, lines[index]))
            index, text = index + 1, ""
    if broken("partial-subs"):
        return items
    return items if len(items) == len(lines) else None   # 全有或全无

# ---------- 素材站替身：每个关键词只搜一页；时长为接口上报值（刻度） ----------
CATALOG = {
    "city morning street": [("a", 9300, 1080, 1920), ("b", 2889, 1080, 1920), ("c", 1260, 1080, 1920), ("d", 4200, 1920, 1080)],
    "breakfast stall steam": [("e", 6600, 1080, 1920), ("f", 1950, 1080, 1920)],
    "subway entrance crowd": [("g", 3600, 1080, 1920), ("h", 2490, 1080, 1920), ("i", 1500, 1080, 1920), ("n", 4530, 1080, 1920)],
    "park jogging lakeside": [("j", 5220, 1080, 1920), ("k", 3060, 1080, 1920), ("o", 6210, 1080, 1920)],
    "office building sunrise": [("l", 8400, 1080, 1920), ("m", 2310, 1080, 1920)],
}
ORDERED = {                                 # 顺序匹配场景：只有四个关键词有结果
    "dawn mist river": [("n", 3830, 1080, 1920)],
    "street breakfast stall": [("o", 5200, 1080, 1920)],
    "crossroad traffic lights": [("p", 4110, 1080, 1920)],
    "commuters at subway": [("q", 2900, 1080, 1920)],
}
NARROW = {"city morning street": [("s", 3019, 1080, 1920), ("t", 1987, 1080, 1920), ("u", 1500, 1080, 1920)]}
FAILED_DOWNLOADS, UNREADABLE = {"k"}, {"f", "q"}   # 下载失败的；下载成功但打不开的


def search(term, aspect, catalog):
    return [(url, duration, w, h) for url, duration, w, h in catalog.get(term, [])
            if duration >= MAX_CLIP and not (aspect == "9:16" and h <= w or aspect == "16:9" and w <= h)]


def first_clip(duration, speed):
    return min(MAX_CLIP, int(duration / speed))


def reached(a, b):
    return a >= b if broken("stock-ge") else a > b   # 库存源要求「严格超过」


def download_videos(terms, aspect, mode, audio_required, speed, rng, catalog):
    if mode == "sequential":
        return ordered_download(terms, aspect, audio_required, speed, catalog)
    items = {}
    for term in terms:
        for url, duration, w, h in search(term, aspect, catalog):
            items.setdefault(url, (duration, w, h))    # 按 URL 去重
    pool = list(items)
    if mode == "random":
        rng.shuffle(pool)
    paths, total, pending = {}, 0, pool
    while pending and not reached(total, audio_required):
        batch, projected = [], total
        for url in pending:
            batch.append(url)
            projected += first_clip(items[url][0], speed)
            if reached(projected, audio_required):
                break
        pending = pending[len(batch):]
        for url in batch:
            if url in FAILED_DOWNLOADS:
                continue                           # 下载失败：下一轮由后续候选补足
            paths[url] = items[url]
            total += first_clip(items[url][0], speed)
            if reached(total, audio_required):
                break
    return paths


def ordered_download(terms, aspect, audio_required, speed, catalog):
    groups = [[row[0] for row in search(term, aspect, catalog)] for term in terms]
    groups = [g for g in groups if g]
    rows = {row[0]: row for row in itertools.chain.from_iterable(catalog.values())}
    cursor, picked, paths, total = [0] * len(groups), set(), {}, 0
    while not total > audio_required:
        round_urls, batch = set(), []
        for pos, candidates in enumerate(groups):   # 每轮每个关键词各取一个还没被取走的候选
            i = cursor[pos]
            while i < len(candidates) and (candidates[i] in picked or candidates[i] in round_urls):
                i += 1
            cursor[pos] = i
            if i < len(candidates):
                batch.append(candidates[i])
                round_urls.add(candidates[i])
        if not batch:
            break
        selected, projected = [], total
        for url in batch:
            selected.append(url)
            projected += first_clip(rows[url][1], speed)
            if projected > audio_required:
                break
        picked.update(selected)
        for url in selected:
            if url in FAILED_DOWNLOADS:
                continue
            paths[url] = rows[url][1:]
            total += first_clip(rows[url][1], speed)
            if total > audio_required:
                break
    return paths

# ---------- 画面拼接 ----------
def slice_sources(paths, mode, speed):
    source_len = MAX_CLIP if broken("speed") else MAX_CLIP * speed   # 按速度反推每片读多少源画面
    primary, later = [], {}
    for path, (duration, _, _) in paths.items():
        if path in UNREADABLE:
            SAY(f"跳过打不开的素材 {path}")
            continue
        start, segments = 0, []
        while start < duration:
            segments.append((path, start, min(start + source_len, duration)))
            start += source_len
        if mode == "sequential":
            primary.append(segments[0])
            later[path] = segments[1:]
        else:
            primary.extend(segments)
    return primary, later


def prioritize(primary, mode, rng):
    if mode != "random":
        return list(primary)
    if broken("unique"):                       # 旧做法：所有片段直接打乱
        flat = list(primary)
        rng.shuffle(flat)
        return flat
    by_source, head, tail = {}, [], []
    for seg in primary:
        by_source.setdefault(seg[0], []).append(seg)
    for segs in by_source.values():            # 每个源素材最长的一片排前面，其余兜底
        longest = max(segs, key=lambda s: s[2] - s[1])
        head.append(longest)
        tail.extend(s for s in segs if s is not longest)
    rng.shuffle(head)
    rng.shuffle(tail)
    return head + tail


def out_length(seg, speed):
    return min(MAX_CLIP, int((seg[2] - seg[1]) / speed))


def combine_videos(paths, audio, mode, speed, rng):
    required = audio + (0 if broken("margin") else MARGIN)
    primary, later = slice_sources(paths, mode, speed)
    primary = prioritize(primary, mode, rng)
    first_count = len(primary)
    if later and not broken("rounds"):        # 顺序模式：各源第二片及以后按轮次补在后面
        order = dict.fromkeys(seg[0] for seg in primary)
        primary += [seg for row in itertools.zip_longest(*(later[s] for s in order)) for seg in row if seg]
    processed, covered, i = [], 0, 0
    while i < len(primary) and covered < required:
        j, batch = i, 0
        while j < len(primary) and batch < required - covered:
            if j >= first_count and covered + batch >= audio:
                break                         # 旁白已盖住：余片不再起头
            batch += out_length(primary[j], speed)
            j += 1
        if j == i:
            break
        for seg in primary[i:j]:
            processed.append((seg[0], out_length(seg, speed), seg[1], seg[2] - seg[1]))
            covered += out_length(seg, speed)
        i = j
    base = len(processed)
    if covered < required:                    # 还不够：循环已处理的片段
        for seg in itertools.cycle(list(processed)):
            if covered >= required:
                break
            processed.append(seg)
            covered += seg[1]
    shown, clock = [], 0
    for seg in processed:                     # 串联后在配音时长处截断
        if clock >= audio:
            break
        shown.append(seg)
        clock += seg[1]
    encoded = sum(length - length % FRAME for _, length, _, _ in shown)      # 每片按 30 帧编码，不足一帧的尾数丢掉
    skipped = sum(read - length * speed for _, length, _, read in shown)     # 片内被跳过没播的源画面
    return {"segments": len(primary), "clips": len(shown), "looped": len(processed) - base,
            "repeat_source": len(shown) - len(set(s[0] for s in shown)), "replayed": len(shown) - len(set(shown)),
            "order": "".join(s[0] for s in shown), "covered": clock, "end": min(audio, encoded),
            "skipped": int(round(skipped))}


def fit(w, h, aspect, mode):
    W, H = CANVAS[aspect]
    if (w, h) == (W, H) or w * H == h * W:
        return f"等比缩放到 {W}x{H}"
    if mode == "cover":
        scale = max(W / w, H / h)
        rw, rh = max(W, math.ceil(w * scale)), max(H, math.ceil(h * scale))
        return f"缩放到 {rw}x{rh}，居中裁掉左右各 {(rw - W) // 2} 像素、上下各 {(rh - H) // 2} 像素"
    scale = min(W / w, H / h)
    rw, rh = max(1, min(W, int(w * scale))), max(1, min(H, int(h * scale)))
    return f"缩放到 {rw}x{rh}，居中放在 {W}x{H} 的黑底上（上下各留 {(H - rh) // 2} 像素黑边）"


def bgm_plan(volume, video):
    if not broken("bgm") and math.isfinite(volume) and volume > 0:
        return f"循环 {math.ceil(video / BGM_DURATION)} 遍铺满 {sec(video)}，音量 x{volume}，最后 3 秒淡出"
    return "不处理背景音乐"

# ---------- 任务编排 ----------
def run(label, *, script="", mode="random", speed=1.0, aspect="9:16", ffmpeg_ok=True, finish="stop",
        volume=0.2, catalog=CATALOG, breaks=(), verbose=False):
    global BREAKS, SAY
    BREAKS, SAY = set(breaks), (lambda message: print(f"  {message}")) if verbose else (lambda message: None)
    speed = min(max(speed, SPEED_RANGE[0]), SPEED_RANGE[1])
    rng, calls = random.Random(20261128), []
    task = dict(label=label, state=4, progress=5, failed_stage=None, error=None, subtitles=[], materials=[], _calls=calls)
    SAY(f"== 任务 {label}：mode={mode} speed={speed} 拆掉={sorted(BREAKS) or '无'}")

    def fail(stage, message):
        task.update(state=-1, failed_stage=stage, error=message)
        SAY(f"✗ 阶段 {stage} 失败（进度停在 {task['progress']}%）：{message}")
        return task

    if not ffmpeg_ok and not broken("preflight"):
        return fail("preflight", "ffmpeg is not available")
    script = script.strip() or generate_script(finish, calls)
    if not script:
        return fail("script", "failed to generate video script")
    task.update(progress=10, script=script)
    terms = generate_terms(mode == "sequential", calls)
    if not terms:
        return fail("terms", "failed to generate video search terms")
    task.update(progress=20, terms=terms)
    cues, file_duration = spoken(script)
    calls.append("tts")
    audio = math.ceil((cues[-1][1] if broken("tail") else file_duration) / 300) * 300
    task.update(progress=30, audio=audio, file_duration=file_duration, last_word=cues[-1][1])
    subs = create_subtitle(cues, script)
    if subs is None:
        SAY("字幕行数与脚本行数对不上：一条字幕都不写，也不回退到重新听写")
    task.update(progress=40, subtitles=subs or [])
    paths = download_videos(terms, aspect, mode, audio, speed, rng, catalog)
    task.update(progress=50, materials=list(paths))
    if not paths:
        return fail("materials", "failed to download video materials")
    if not ffmpeg_ok:
        return fail("video", "No ffmpeg exe could be found")
    combined = combine_videos(paths, audio, mode, speed, rng)
    task.update(progress=75, combined=combined)
    task.update(state=1, progress=100, final="final-1.mp4", bgm=bgm_plan(volume, combined["covered"]),
                missing=max(0, file_duration - combined["end"]))
    SAY(f"配音文件 {sec(file_duration)}（最后一个词结束于 {sec(cues[-1][1])}），按 {sec(audio)} 备料；字幕 {len(task['subtitles'])} 条")
    SAY(f"下载 {len(paths)} 段素材 {' '.join(paths)}；切成 {combined['segments']} 片，成片 {combined['clips']} 片"
        + (f"，其中循环补齐 {combined['looped']} 片" if combined["looped"] else ""))
    SAY(f"顺序 {combined['order']}；画面盖到 {sec(combined['covered'])}；没有画面的旁白 {sec(task['missing'])}；{task['bgm']}")
    return task


CLEAN_SHORT = "清晨六点，城市醒来。早餐摊冒起热气。地铁口的行人多了起来。"
DIRTY_SHORT = "清晨六点，城市醒来。[镜头推向街头早餐摊] 早餐摊冒起热气。地铁口的行人多了起来。"
SCENARIOS = {                               # 正常路径 / 陷阱路径 / 边缘路径
    "S1 随机拼接": {}, "S2 两倍速": {"speed": 2.0}, "S3 顺序匹配": {"mode": "sequential", "catalog": ORDERED},
    "S4 素材不足": {"catalog": NARROW}, "S5 短文案": {"script": CLEAN_SHORT}, "S6 文案带舞台提示": {"script": DIRTY_SHORT},
    "S7 缺 FFmpeg": {"ffmpeg_ok": False}, "S8 文案被截断": {"finish": "length"},
}
EXPERIMENTS = [
    ("E1 按最后一个词计时", {}, "tail"), ("E2 去掉时长余量", {}, "margin"), ("E3 所有片段直接打乱", {}, "unique"),
    ("E4a 两倍速不反推", {"speed": 2.0}, "speed"), ("E4b 半速不反推", {"speed": 0.5}, "speed"),
    ("E5 字幕缺行仍输出", {"script": DIRTY_SHORT}, "partial-subs"), ("E6 去掉预检", {"ffmpeg_ok": False}, "preflight"),
    ("E7 余片不按轮次补", {"mode": "sequential", "catalog": ORDERED}, "rounds"), ("E8 达到即停", {}, "stock-ge"),
    ("E9 零音量仍处理", {"volume": 0.0}, "bgm"),
]


def summary(name, task):
    c = task.get("combined", {})
    return (f"{name:>12}: 进度 {task['progress']:>3}%  失败阶段 {str(task['failed_stage']):<9} 配音 {sec(task['audio']) if 'audio' in task else '-':>7}"
            f"  字幕 {len(task.get('subtitles') or []):>2}  素材 {len(task.get('materials', [])):>2}  成片 {c.get('clips', '-'):>2}"
            f"  循环 {c.get('looped', '-'):>2}  同源重复 {c.get('repeat_source', '-'):>2}  原片重播 {c.get('replayed', '-'):>2}"
            f"  跳过画面 {sec(c['skipped']) if 'skipped' in c else '-':>7}  缺画面 {sec(task['missing']) if 'missing' in task else '-':>7}"
            f"  外部调用 {len(task['_calls'])}")

def selftest():
    rows = {name: run(name, **kwargs) for name, kwargs in SCENARIOS.items()}
    print("-- 场景")
    for name, task in rows.items():
        print(summary(name, task))
    base = rows["S1 随机拼接"]
    print("-- 破坏性实验（每次只拆一个）")
    exp = {name: run(name, breaks=(brk,), **kwargs) for name, kwargs, brk in EXPERIMENTS}
    for name, task in exp.items():
        print(summary(name, task))
    e = {name: task for name, task in exp.items()}
    print("-- 画布适配：把 1920x1080 的横屏素材放进 1080x1920 的竖屏画布")
    print(f"  裁剪填满（cover）：{fit(1920, 1080, '9:16', 'cover')}\n  留边适配（contain）：{fit(1920, 1080, '9:16', 'contain')}")
    Path(__file__).with_name("artifact.json").write_text(
        json.dumps({name: {k: v for k, v in t.items() if k != "script"} for name, t in {**rows, **exp}.items()},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    # ---- 断言（取值来自上面的实际运行日志）----
    assert base["progress"] == 100 and base["failed_stage"] is None and base["missing"] == 0
    assert "[镜头推向街头早餐摊]" not in base["script"] and base["script"].startswith("城市清晨")
    assert base["terms"] == TERMS and base["audio"] == 12600 and (base["file_duration"], base["last_word"]) == (12348, 12108)
    assert len(base["subtitles"]) == len(split_sentences(base["script"])) == 21
    assert "k" not in base["materials"] and "f" not in base["combined"]["order"]
    assert (base["combined"]["clips"], base["combined"]["looped"], base["combined"]["skipped"]) == (9, 0, 0)
    assert (rows["S4 素材不足"]["combined"]["looped"], rows["S4 素材不足"]["combined"]["replayed"]) == (6, 6)
    assert "".join(rows["S3 顺序匹配"]["materials"]) == "nopq" and rows["S3 顺序匹配"]["combined"]["order"].startswith("nop")
    assert (rows["S3 顺序匹配"]["combined"]["looped"], rows["S3 顺序匹配"]["combined"]["replayed"]) == (0, 0)
    assert rows["S2 两倍速"]["combined"]["skipped"] == 0 and rows["S5 短文案"]["subtitles"]
    assert rows["S6 文案带舞台提示"]["subtitles"] == [] and rows["S6 文案带舞台提示"]["state"] == 1
    assert (rows["S7 缺 FFmpeg"]["failed_stage"], len(rows["S7 缺 FFmpeg"]["_calls"])) == ("preflight", 0)
    assert (rows["S8 文案被截断"]["failed_stage"], len(rows["S8 文案被截断"]["_calls"])) == ("script", 5)
    assert (e["E1 按最后一个词计时"]["audio"], e["E1 按最后一个词计时"]["missing"]) == (12300, 48)
    assert e["E2 去掉时长余量"]["combined"] == base["combined"]
    assert e["E3 所有片段直接打乱"]["combined"]["repeat_source"] > base["combined"]["repeat_source"]
    assert (e["E4a 两倍速不反推"]["combined"]["clips"], e["E4b 半速不反推"]["combined"]["skipped"]) == (19, 6750)
    assert len(e["E5 字幕缺行仍输出"]["subtitles"]) == 2
    assert (e["E6 去掉预检"]["failed_stage"], e["E6 去掉预检"]["progress"], len(e["E6 去掉预检"]["_calls"])) == ("video", 50, 4)
    print("\nSELFTEST PASSED ✔")

CJK, WORD = re.compile(r"[㐀-䶿一-鿿]+"), re.compile(r"[A-Za-z]+(?:[-'][A-Za-z]+)*")


def count_words(path):
    """字数门口径：CJK 字符数 + ASCII 单词数；不计围栏代码块、独占一行的图片与 URL。"""
    kept, fence = [], False
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            fence = not fence
            continue
        if not fence and not re.match(r"^!\[.*\]\(.*\)$", stripped):
            kept.append(re.sub(r"https?://\S+", "", line))
    body = "\n".join(kept)
    return len("".join(CJK.findall(body))) + len(WORD.findall(body))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--break", dest="brk", choices=sorted({brk for _, _, brk in EXPERIMENTS}))
    parser.add_argument("--count")
    args = parser.parse_args()
    if args.count:
        total = count_words(args.count)
        print(f"COUNT {total} / 6000")
        sys.exit(2 if total > 6000 else 0)
    run("城市清晨", breaks=(args.brk,), verbose=True) if args.brk else selftest()
