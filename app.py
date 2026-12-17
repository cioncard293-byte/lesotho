from datetime import datetime
from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return "<h3>Bug New Key Service đang hoạt động!</h3>"


@app.route("/get-key")
def get_key_page():
    key = request.args.get("key", "").strip().lower()
    exp_raw = request.args.get("exp", "0").strip()

    if not key.startswith("bug-new-") or len(key) < 10:
        return (
            "<h2>❌ Key không hợp lệ</h2><p>Vui lòng quay lại bot Telegram gõ /getkey.</p>",
            400,
        )

    exp_text = "10 phút kể từ lúc tạo"
    try:
        exp_ts = float(exp_raw)
        if exp_ts > 0:
            exp_text = datetime.fromtimestamp(exp_ts).strftime("%H:%M:%S %d/%m/%Y")
    except Exception:
        pass

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Nhận Key - Bug New</title>
  <style>
    body {{
      margin: 0;
      padding: 24px;
      font-family: Arial, sans-serif;
      background: #0b0f19;
      color: #f8fafc;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
    }}
    .card {{
      max-width: 440px;
      width: 100%;
      background: #131b2e;
      border: 1px solid #263554;
      border-radius: 16px;
      padding: 24px;
      text-align: center;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
    }}
    h2 {{
      margin: 0 0 10px;
      color: #22d3ee;
    }}
    .key-box {{
      margin: 16px 0;
      padding: 14px;
      background: #0b1220;
      border: 1px dashed #38bdf8;
      border-radius: 12px;
      font-size: 20px;
      font-weight: bold;
      letter-spacing: 1px;
      color: #4ade80;
      word-break: break-all;
    }}
    .cmd-box {{
      background: #1e293b;
      padding: 10px 12px;
      border-radius: 8px;
      font-family: monospace;
      font-size: 15px;
      color: #facc15;
      margin: 12px 0;
    }}
    .note {{
      font-size: 13px;
      color: #94a3b8;
      line-height: 1.5;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h2>🎉 VƯỢT LINK THÀNH CÔNG</h2>
    <p>Key của bạn là:</p>
    <div class="key-box">{key}</div>
    <p>Quay lại bot Telegram và nhập lệnh:</p>
    <div class="cmd-box">/key {key}</div>
    <p class="note">
      ⏳ Hạn sử dụng key: <b>{exp_text}</b><br />
      ⚠️ Mỗi key chỉ dùng <b>1 lần</b> và tự hủy sau <b>10 phút</b>.
    </p>
  </div>
</body>
</html>"""
  
