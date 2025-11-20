Placeholder for the full Escape AI Python project.

I will populate this with a full working UI + AI system once you confirm framework.

Escape AI Full Project Structure

Core AI engine + 4 UI options (Web, PyQt5, Tkinter, Streamlit)

Project folders will be added step by step.

print("Project initialized: Core AI + Web UI + PyQt5 + Tkinter + Streamlit") (Tkinter / PyQt5 / Web Flask).")

=== CORE AI ENGINE START ===

=== ADVANCED AI BRAIN UPGRADE (Neural Logic + Pattern Prediction + Adaptive Weighting) ===

import math

class EscapeAICore: def init(self): self.stats_100 = defaultdict(int) self.last10 = [] self.rl_weights = {room: 1.0 for room in ROOMS} self.memory_map = {room: [] for room in ROOMS} self.trend_weights = {room: 1.0 for room in ROOMS}

def load_history(self, stats_100, last10):
    self.stats_100 = stats_100
    self.last10 = last10

def probability_analysis(self):
    total = sum(self.stats_100.values())
    if total == 0:
        return {r: 1/len(ROOMS) for r in ROOMS}
    probs = {room: self.stats_100[room]/total for room in ROOMS}
    return probs

def pattern_learning(self):
    if not self.last10:
        return {}
    freq = defaultdict(int)
    for r in self.last10:
        freq[r] += 1
    total = sum(freq.values())
    return {room: freq[room]/total for room in ROOMS}

def neural_logic(self):
    pattern = self.pattern_learning()
    enhancements = {}
    for room in ROOMS:
        p = pattern.get(room, 0)
        enhancements[room] = (math.sin(p*math.pi) + 1) / 2
    return enhancements

def simulate(self, loops=5000):
    results = defaultdict(int)
    pa = self.probability_analysis()
    nl = self.neural_logic()
    weights = [pa[r] * 0.7 + nl[r] * 0.3 for r in ROOMS]
    for _ in range(loops):
        pick = random.choices(ROOMS, weights=weights)[0]
        results[pick] += 1
    return {room: results[room]/loops for room in ROOMS}

def reinforcement_update(self, last_room):
    for room in ROOMS:
        if room == last_room:
            self.rl_weights[room] *= 1.12
        else:
            self.rl_weights[room] *= 0.96

def adaptive_trend(self):
    for room in ROOMS:
        values = self.memory_map[room]
        if len(values) < 2:
            continue
        self.trend_weights[room] = 1 + (values[-1] - values[-2]) * 0.05
    return self.trend_weights

def final_prediction(self):
    pa = self.probability_analysis()
    pl = self.pattern_learning()
    sim = self.simulate()
    nl = self.neural_logic()
    trend = self.adaptive_trend()

    final = {}
    for r in ROOMS:
        score = (
            pa.get(r, 0) * 0.25 +
            pl.get(r, 0) * 0.25 +
            sim.get(r, 0) * 0.25 +
            nl.get(r, 0) * 0.15
        ) * self.rl_weights[r] * trend[r]
        final[r] = score
        self.memory_map[r].append(score)

    total = sum(final.values())
    return {room: final[room]/total for room in ROOMS}

import json import random import numpy as np from collections import defaultdict

ROOMS = [ "Nhà Kho","Phòng họp","Phòng giám đốc","Phòng trò chuyện", "Phòng giám sát","Văn phòng","Phòng tài vụ","Phòng nhân sự" ]

class EscapeAICore: def init(self): self.stats_100 = defaultdict(int) self.last10 = [] self.rl_weights = {room: 1.0 for room in ROOMS}

def load_history(self, stats_100, last10):
    self.stats_100 = stats_100
    self.last10 = last10

def probability_analysis(self):
    total = sum(self.stats_100.values())
    if total == 0:
        return {r: 1/len(ROOMS) for r in ROOMS}
    return {room: self.stats_100[room]/total for room in ROOMS}

def pattern_learning(self):
    if not self.last10:
        return {}
    freq = defaultdict(int)
    for r in self.last10:
        freq[r] += 1
    total = sum(freq.values())
    return {room: freq[room]/total for room in ROOMS}

def simulate(self, loops=5000):
    results = defaultdict(int)
    pa = self.probability_analysis()
    for _ in range(loops):
        pick = random.choices(ROOMS, weights=[pa[r] for r in ROOMS])[0]
        results[pick] += 1
    total = loops
    return {room: results[room]/total for room in ROOMS}

def reinforcement_update(self, last_room):
    for room in ROOMS:
        if room == last_room:
            self.rl_weights[room] *= 1.1
        else:
            self.rl_weights[room] *= 0.97

def final_prediction(self):
    pa = self.probability_analysis()
    pl = self.pattern_learning()
    sim = self.simulate()

    final = {}
    for r in ROOMS:
        final[r] = (pa.get(r,0)*0.4 + pl.get(r,0)*0.3 + sim.get(r,0)*0.3) * self.rl_weights[r]

    s = sum(final.values())
    return {r: final[r]/s for r in ROOMS}

=== END CORE ENGINE ===

=== WEB UI (Dark Gaming Style) Scaffold ===

from flask import Flask, render_template_string, request, jsonify from core_engine import EscapeAICore

app = Flask(name) ai = EscapeAICore()

HTML_INDEX = """

<!DOCTYPE html><html lang='vi'>
<head>
<meta charset='UTF-8'>
<title>Escape AI Web UI</title>
<style>
body { background:#0a0f1b; color:white; font-family:Arial; }
.container { width:90%; margin:auto; margin-top:40px; }
.card { background:#111827; padding:20px; border-radius:12px; }
button { background:#1e40af; color:white; padding:10px 20px; border:none; border-radius:8px; }
input, select { padding:8px; border-radius:6px; border:none; margin-top:5px; }
h1 { color:#60a5fa; }
</style>
</head>
<body>
<div class='container'>
<h1>Escape AI — Dark Gaming UI</h1>
<div class='card'>
<form id='predictForm'>
<label>Phòng sát thủ 10 ván gần nhất (cách nhau bằng dấu phẩy):</label><br>
<input type='text' id='last10' placeholder='Nhà Kho, Phòng họp, ...'><br><br>
<button type='button' onclick='predict()'>Dự đoán</button>
</form>
<br><div id='result'></div>
</div>
</div>
<script>
function predict(){
  fetch('/predict',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({last10:document.getElementById('last10').value})})
  .then(r=>r.json()).then(data=>{
    let html = '<h2>Kết quả dự đoán:</h2>';
    for(let r in data){ html += r+': '+(data[r]*100).toFixed(2)+'%<br>'; }
    document.getElementById('result').innerHTML = html;
  });
}
</script>
<script>
// ROBOT WEB UI — real-time SSE stream
function startRobot(){
  const last10 = document.getElementById('last10').value;
  fetch('/robot_start',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({last10:last10})});const evtSource = new EventSource('/robot_stream'); const robotDiv = document.getElementById('robot_result');

evtSource.onmessage = function(e){ let data = JSON.parse(e.data); if(data.time){ let html = <h2>⏱ Còn ${data.time}s</h2>; data.ranked.forEach(r=>{ html += ${r[0]}: ${(r[1]*100).toFixed(2)}%<br>; }); robotDiv.innerHTML = html; } if(data.final){ let html = <h2>⏰ HẾT GIỜ — Kết quả cuối:</h2>; data.final.forEach((r,i)=>{ html += TOP ${i+1}: ${r[0]} — ${(r[1]*100).toFixed(2)}%<br>; }); robotDiv.innerHTML = html; } } } </script>

<div class='card'>
<h2>Robot AI (Dự đoán theo thời gian)</h2>
<button onclick='startRobot()'>Bắt đầu Robot</button>
<div id='robot_result' style='margin-top:15px;'></div>
</div></body>
</html>
"""@app.route('/') def index(): return render_template_string(HTML_INDEX)

@app.route('/predict', methods=['POST']) def predict(): data = request.json last10 = [x.strip() for x in data.get('last10','').split(',') if x.strip()] ai.last10 = last10 return jsonify(ai.final_prediction())

if name == 'main': app.run(host='0.0.0.0', port=5000, debug=True)

=== END WEB UI ===

=== TKINTER UI (Android Termux Compatible) ===

import tkinter as tk from tkinter import ttk

def launch_tkinter_ui(): win = tk.Tk() win.title("Escape AI - Tkinter UI") win.geometry("400x500") frame = ttk.Frame(win, padding=10) frame.pack(fill="both", expand=True)

lbl = ttk.Label(frame, text="Nhập 10 phòng gần nhất:")
lbl.pack()
txt = tk.Text(frame, height=5)
txt.pack(fill="x")

result = ttk.Label(frame, text="Kết quả sẽ hiển thị ở đây", wraplength=300)
result.pack(pady=10)

def predict():
    raw = txt.get("1.0", tk.END)
    last10 = [x.strip() for x in raw.split(',') if x.strip()]
    local_ai = EscapeAICore()
    local_ai.last10 = last10
    out = local_ai.final_prediction()
    s = "".join([f"{r}: {(out[r]*100):.2f}%

" for r in ROOMS]) result.config(text=s)

btn = ttk.Button(frame, text="Dự đoán", command=predict)
btn.pack(pady=10)

win.mainloop()

=== END TKINTER UI ===

=== PYQT5 UI (PC/Desktop) ===

from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton

def launch_pyqt_ui(): app = QApplication([]) w = QWidget() w.setWindowTitle("Escape AI - PyQt5 UI") layout = QVBoxLayout()

lbl = QLabel("Nhập 10 phòng gần nhất:")
layout.addWidget(lbl)

txt = QTextEdit()
layout.addWidget(txt)

result = QLabel("Kết quả sẽ hiển thị ở đây")
layout.addWidget(result)

def predict():
    raw = txt.toPlainText()
    last10 = [x.strip() for x in raw.split(',') if x.strip()]
    local_ai = EscapeAICore()
    local_ai.last10 = last10
    out = local_ai.final_prediction()
    s = "".join([f"{r}: {(out[r]*100):.2f}%

" for r in ROOMS]) result.setText(s)

btn = QPushButton("Dự đoán")
btn.clicked.connect(predict)
layout.addWidget(btn)

w.setLayout(layout)
w.show()
app.exec_()

=== END PYQT5 UI ===

=== ACCOUNT MANAGER + FAKE CONNECT + OCR (Tesseract + PaddleOCR) ===

import json, os from dataclasses import dataclass import pytesseract from PIL import Image

try: from paddleocr import PaddleOCR paddle = PaddleOCR(use_angle_cls=True, lang='en') except: paddle = None

ACCOUNT_FILE = 'account_data.json'

@dataclass class AccountData: username: str = "" usdt: float = 0.0 fcoin: float = 0.0 build: float = 0.0 game_link: str = ""

class AccountManager: def init(self): self.data = AccountData() self.load()

def load(self):
    if os.path.exists(ACCOUNT_FILE):
        try:
            with open(ACCOUNT_FILE,'r') as f:
                self.data = AccountData(**json.load(f))
        except:
            pass

def save(self):
    with open(ACCOUNT_FILE,'w') as f:
        json.dump(self.data.__dict__, f, indent=4)

def set_manual(self, username, usdt, fcoin, build, link):
    self.data.username = username
    self.data.usdt = usdt
    self.data.fcoin = fcoin
    self.data.build = build
    self.data.game_link = link
    self.save()

def paste_input(self, text):
    items = text.split(',')
    for item in items:
        kv = item.split(':')
        if len(kv)==2:
            key = kv[0].strip().lower()
            val = kv[1].strip()
            if key=='usdt': self.data.usdt = float(val)
            if key=='fcoin': self.data.fcoin = float(val)
            if key=='build': self.data.build = float(val)
            if key=='name': self.data.username = val
    self.save()

def ocr_extract(self, img_path):
    text_data = ""
    try:
        img = Image.open(img_path)
        text_data += pytesseract.image_to_string(img)
    except:
        pass

    if paddle:
        try:
            result = paddle.ocr(img_path)
            for line in result:
                for box in line:
                    text_data += f"{box[1][0]}

" except: pass

t = text_data.lower()
    for label in ['usdt','fcoin','build','name']:
        for seg in t.split():
            if label in seg:
                try:
                    val = seg.split(':')[1]
                    if label=='name': self.data.username = val
                    elif label=='usdt': self.data.usdt = float(val)
                    elif label=='fcoin': self.data.fcoin = float(val)
                    elif label=='build': self.data.build = float(val)
                except:
                    pass

    self.save()
    return text_data

account_manager = AccountManager()

=== END ACCOUNT MANAGER ===

=== ROBOT AI (Real-time Timer Prediction) ===

import time from typing import List, Dict

class EscapeAIRobot: def init(self, core: EscapeAICore): self.core = core self.history_snapshots = []

def update_game_state(self, last10=None, stats_100=None, last_slayer_room=None):
    if stats_100: self.core.stats_100 = stats_100
    if last10: self.core.last10 = last10
    if last_slayer_room: self.core.reinforcement_update(last_slayer_room)

def get_ranked_prediction(self):
    probs = self.core.final_prediction()
    return sorted(probs.items(), key=lambda x: x[1], reverse=True)

def run_timer_prediction(self, total_seconds=30, step_seconds=5):
    remain = total_seconds
    while remain > 0:
        ranked = self.get_ranked_prediction()
        self.history_snapshots.append({"time_left": remain, "ranked": ranked})
        print(f"

⏱ {remain}s – Robot dự đoán:") for room, p in ranked: print(f"  {room}: {p*100:.2f}%") time.sleep(step_seconds) remain -= step_seconds

final_ranked = self.get_ranked_prediction()
    print("

⏰ Hết giờ – Kết quả cuối:") for i, (room, p) in enumerate(final_ranked[:3], 1): print(f" TOP {i}: {room} – {p*100:.2f}%") return final_ranked

=== END ROBOT AI ===

=== ROBOT WEB UI ENDPOINTS ===

from flask import Response robot = EscapeAIRobot(ai)

@app.route('/robot_start', methods=['POST']) def robot_start(): data = request.json last10 = [x.strip() for x in data.get('last10','').split(',') if x.strip()] robot.update_game_state(last10=last10) return jsonify({"status":"started"})

@app.route('/robot_stream') def robot_stream(): def generate(): remain = 20 while remain > 0: ranked = robot.get_ranked_prediction() yield f"data: {json.dumps({'time':remain,'ranked':ranked})}

" time.sleep(2) remain -= 2 final_r = robot.get_ranked_prediction() yield f"data: {json.dumps({'final':final_r})}

" return Response(generate(), mimetype='text/event-stream')

=== END ROBOT WEB UI ===
