from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>深夜茶館偵探社 | Midnight Tea Detective</title>
  <style>
    :root {
      --bg-dark: #14100e;
      --wood: #241a15;
      --wood-light: #33251e;
      --amber: #e5a95c;
      --amber-soft: #f3d299;
      --cream: #f7efe4;
      --muted: #b5a491;
      --ok: #4da876;
      --err: #cf5344;
      --border: #594131;
    }
    * { box-sizing: border-box; font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif; }
    body {
      margin: 0;
      min-height: 100vh;
      background:
        radial-gradient(circle at 50% 0%, rgba(229, 169, 92, 0.16), transparent 55%),
        linear-gradient(180deg, #1b1410 0%, var(--bg-dark) 100%);
      color: var(--cream);
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 20px;
    }
    .shop-card {
      width: 100%;
      max-width: 660px;
      background: var(--wood);
      border: 1.5px solid var(--border);
      border-radius: 18px;
      padding: 28px;
      box-shadow: 0 18px 45px rgba(0, 0, 0, 0.65);
    }
    header {
      text-align: center;
      border-bottom: 1px dashed #4e392b;
      padding-bottom: 16px;
      margin-bottom: 20px;
    }
    .shop-badge {
      display: inline-block;
      font-size: 0.78rem;
      letter-spacing: 2px;
      color: var(--amber);
      background: rgba(229, 169, 92, 0.12);
      padding: 4px 12px;
      border-radius: 999px;
      margin-bottom: 8px;
    }
    h1 {
      margin: 0;
      font-size: 1.65rem;
      color: var(--amber-soft);
      letter-spacing: 1.5px;
    }
    .subtitle {
      margin: 6px 0 0;
      font-size: 0.9rem;
      color: var(--muted);
    }
    .case-selector {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      margin-bottom: 20px;
    }
    .case-btn {
      background: var(--wood-light);
      color: var(--cream);
      border: 1px solid #4f3a2c;
      border-radius: 12px;
      padding: 10px 8px;
      cursor: pointer;
      transition: all 0.2s ease;
      text-align: center;
    }
    .case-btn .lang-tag {
      display: block;
      font-size: 0.75rem;
      color: var(--amber);
      margin-bottom: 3px;
    }
    .case-btn .case-name {
      font-size: 0.88rem;
      font-weight: 600;
    }
    .case-btn.active {
      background: rgba(229, 169, 92, 0.2);
      border-color: var(--amber);
      box-shadow: 0 0 0 1px rgba(229, 169, 92, 0.35);
    }
    .hud {
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: #1a130f;
      border: 1px solid #3c2c22;
      border-radius: 12px;
      padding: 10px 16px;
      margin-bottom: 20px;
      font-size: 0.9rem;
    }
    .hud strong { color: var(--amber); }
    .clue-panel {
      background: #1c1410;
      border-left: 4px solid var(--amber);
      border-radius: 10px;
      padding: 18px;
      margin-bottom: 20px;
    }
    .tea-order {
      font-size: 0.82rem;
      color: var(--amber);
      margin-bottom: 8px;
    }
    .dialogue {
      font-size: 0.96rem;
      line-height: 1.6;
      color: #eadfd0;
      margin-bottom: 14px;
    }
    .clue-note {
      background: #2b1f18;
      border: 1px solid #664b38;
      border-radius: 10px;
      padding: 14px;
      text-align: center;
    }
    .clue-label {
      font-size: 0.75rem;
      color: var(--muted);
      letter-spacing: 1px;
      margin-bottom: 4px;
    }
    .clue-word {
      font-size: 1.45rem;
      font-weight: 700;
      color: var(--amber-soft);
      letter-spacing: 1px;
    }
    .options {
      display: grid;
      grid-template-columns: 1fr;
      gap: 10px;
    }
    .opt-btn {
      background: var(--wood-light);
      color: var(--cream);
      border: 1px solid #594131;
      border-radius: 10px;
      padding: 13px 16px;
      font-size: 0.98rem;
      text-align: left;
      cursor: pointer;
      transition: 0.18s ease;
    }
    .opt-btn:hover:not(:disabled) {
      border-color: var(--amber);
      transform: translateX(3px);
    }
    .opt-btn:disabled { cursor: default; }
    .opt-btn.correct {
      background: rgba(77, 168, 118, 0.25);
      border-color: var(--ok);
      color: #c8f2da;
    }
    .opt-btn.wrong {
      background: rgba(207, 83, 68, 0.25);
      border-color: var(--err);
      color: #f8cbc6;
    }
    .status-msg {
      margin-top: 14px;
      min-height: 24px;
      font-size: 0.92rem;
      font-weight: 600;
      text-align: center;
    }
    .action-btn {
      display: none;
      width: 100%;
      margin-top: 12px;
      padding: 12px;
      background: var(--amber);
      color: #19120e;
      border: none;
      border-radius: 10px;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
    }
    .summary-box {
      background: #1b130f;
      border: 1px solid var(--amber);
      border-radius: 12px;
      padding: 18px;
      line-height: 1.65;
    }
    .summary-box h3 {
      margin: 0 0 8px;
      color: var(--amber-soft);
    }
  </style>
</head>
<body>
  <div class="shop-card">
    <header>
      <div class="shop-badge">OPEN 00:00 - 04:00</div>
      <h1>🍵 深夜茶館偵探社</h1>
      <p class="subtitle">端上一杯熱茶，破譯客人留下的外語線索，還原午夜謎團</p>
    </header>

    <div class="case-selector">
      <button class="case-btn active" onclick="selectCase('en', this)">
        <span class="lang-tag">英文線索</span>
        <span class="case-name">遺失的末班車票</span>
      </button>
      <button class="case-btn" onclick="selectCase('jp', this)">
        <span class="lang-tag">日文線索</span>
        <span class="case-name">雨夜的舊書信</span>
      </button>
      <button class="case-btn" onclick="selectCase('kr', this)">
        <span class="lang-tag">韓文線索</span>
        <span class="case-name">午夜的錄音留言</span>
      </button>
    </div>

    <div class="hud">
      <div>線索進度：<strong id="progress">1 / 3</strong></div>
      <div>客人信任度：<strong id="trust">❤️❤️❤️</strong></div>
      <div>推理分數：<strong id="score">0</strong></div>
    </div>

    <div id="game-area">
      <div class="clue-panel">
        <div class="tea-order" id="tea-order">☕ 客人點餐：烘焙烏龍茶</div>
        <div class="dialogue" id="dialogue"></div>
        <div class="clue-note">
          <div class="clue-label">桌上發現的關鍵字條</div>
          <div class="clue-word" id="clue-word"></div>
        </div>
      </div>

      <div class="options" id="options"></div>
      <div class="status-msg" id="status-msg"></div>
      <button class="action-btn" id="next-btn" onclick="nextClue()">繼續追問線索 ➔</button>
    </div>
  </div>

  <script>
    const CASES = {
      en: {
        title: "遺失的末班車票",
        tea: "☕ 客人點餐：熱紅棗紅茶",
        truth: "原來這位旅客不是弄丟車票，而是為了趕去見多年未見的老友，刻意把舊票留在月台當作暗號。",
        clues: [
          {
            say: "「我一路跑到車站，卻在剪票口停住了。紙條上寫著這個詞……」",
            word: "Hesitate",
            options: ["猶豫、遲疑", "慶祝、歡呼", "購買、結帳"],
            ans: 0
          },
          {
            say: "「我在月台長椅等了很久，直到聽見遠處傳來的提示音……」",
            word: "Whisper",
            options: ["警報聲", "低語、輕聲說", "雷雨聲"],
            ans: 1
          },
          {
            say: "「最後我決定把車票折好放進信封，這趟旅程真正的意義是——」",
            word: "Promise",
            options: ["帳單", "行李", "約定、承諾"],
            ans: 2
          }
        ]
      },
      jp: {
        title: "雨夜的舊書信",
        tea: "☕ 客人點餐：焙茶拿鐵",
        truth: "信封裡沒有責怪，只有一句跨越十年的道歉與祝福；雨夜造訪茶館，是想在平靜的茶香裡放下心結。",
        clues: [
          {
            say: "「這封信在抽屜深處放了十年，紙角已經泛黃，開頭寫著：」",
            word: "秘密 (ひみつ)",
            options: ["天氣預報", "秘密", "菜單"],
            ans: 1
          },
          {
            say: "「雨滴打在窗玻璃上，我深吸一口茶香，想起那句：」",
            word: "約束 (やくそく)",
            options: ["約定", "車費", "鑰匙"],
            ans: 0
          },
          {
            say: "「謝謝你聽我說完，現在我心裡終於感到一陣：」",
            word: "安心 (あんしん)",
            options: ["慌張", "疲憊", "安心、放心"],
            ans: 2
          }
        ]
      },
      kr: {
        title: "午夜的錄音留言",
        tea: "☕ 客人點餐：桂花蜜香茶",
        truth: "那通未接來電其實是一份驚喜計畫的彩排，客人只是擔心自己太晚到，才先留下一句提醒。",
        clues: [
          {
            say: "「手機螢幕亮起時已經過了十二點，留言裡反覆提到：」",
            word: "기다리다 (Gidarida)",
            options: ["等待", "離開", "睡覺"],
            ans: 0
          },
          {
            say: "「我原本以為出了什麼事，直到聽見背景裡傳來：」",
            word: "노래 (Norae)",
            options: ["雨聲", "歌聲、歌曲", "門鈴聲"],
            ans: 1
          },
          {
            say: "「聽完最後一句，我忍不住笑了出來，因為那代表：」",
            word: "행복 (Haengbok)",
            options: ["迷路", "生氣", "幸福"],
            ans: 2
          }
        ]
      }
    };

    let currentKey = "en";
    let step = 0;
    let trust = 3;
    let score = 0;
    let finished = false;

    function selectCase(key, btn) {
      currentKey = key;
      document.querySelectorAll(".case-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      resetGame();
    }

    function resetGame() {
      step = 0;
      trust = 3;
      score = 0;
      finished = false;
      restoreGameArea();
      renderStep();
    }

    function restoreGameArea() {
      document.getElementById("game-area").innerHTML = `
        <div class="clue-panel">
          <div class="tea-order" id="tea-order"></div>
          <div class="dialogue" id="dialogue"></div>
          <div class="clue-note">
            <div class="clue-label">桌上發現的關鍵字條</div>
            <div class="clue-word" id="clue-word"></div>
          </div>
        </div>
        <div class="options" id="options"></div>
        <div class="status-msg" id="status-msg"></div>
        <button class="action-btn" id="next-btn" onclick="nextClue()">繼續追問線索 ➔</button>
      `;
    }

    function updateHud() {
      const total = CASES[currentKey].clues.length;
      document.getElementById("progress").textContent = `${Math.min(step + 1, total)} / ${total}`;
      document.getElementById("trust").textContent = trust > 0 ? "❤️".repeat(trust) : "💔 已關門";
      document.getElementById("score").textContent = score;
    }

    function renderStep() {
      const c = CASES[currentKey];
      updateHud();

      if (trust <= 0) {
        showEnding(false, c);
        return;
      }
      if (step >= c.clues.length) {
        showEnding(true, c);
        return;
      }

      const item = c.clues[step];
      document.getElementById("tea-order").textContent = c.tea;
      document.getElementById("dialogue").textContent = item.say;
      document.getElementById("clue-word").textContent = item.word;
      document.getElementById("status-msg").textContent = "";
      document.getElementById("next-btn").style.display = "none";

      const optWrap = document.getElementById("options");
      optWrap.innerHTML = "";
      item.options.forEach((opt, idx) => {
        const b = document.createElement("button");
        b.className = "opt-btn";
        b.textContent = opt;
        b.onclick = () => chooseOption(idx, b);
        optWrap.appendChild(b);
      });
    }

    function chooseOption(idx, btn) {
      if (finished) return;
      const item = CASES[currentKey].clues[step];
      const buttons = document.querySelectorAll(".opt-btn");
      buttons.forEach(b => b.disabled = true);

      const msg = document.getElementById("status-msg");
      if (idx === item.ans) {
        btn.classList.add("correct");
        score += 30;
        msg.style.color = "#7ce0a8";
        msg.textContent = "✨ 線索對上了！客人點點頭，願意透露更多細節（+30 分）";
      } else {
        btn.classList.add("wrong");
        buttons[item.ans].classList.add("correct");
        trust -= 1;
        msg.style.color = "#f28b7d";
        msg.textContent = "🍂 解讀似乎有些偏差，客人喝了口茶沉默下來（信任度 -1）";
      }

      updateHud();
      const nextBtn = document.getElementById("next-btn");
      nextBtn.textContent = (trust <= 0 || step + 1 >= CASES[currentKey].clues.length)
        ? "查看案件結果 ➔"
        : "繼續追問線索 ➔";
      nextBtn.style.display = "block";
    }

    function nextClue() {
      step++;
      renderStep();
    }

    function showEnding(solved, c) {
      finished = true;
      const rank = score >= 90 ? "S 級・深夜名偵探" : score >= 60 ? "A 級・細心茶館主理人" : "B 級・見習解謎員";
      document.getElementById("game-area").innerHTML = `
        <div class="summary-box">
          <h3>${solved ? "🕯️ 案件水落石出：《" + c.title + "》" : "🌙 客人起身道別，線索中斷"}</h3>
          <p>${solved ? c.truth : "信任度用盡了，這份午夜的秘密只能留待下次再解開。"}</p>
          <p><strong>最終得分：</strong>${score} 分 ｜ <strong>偵探稱號：</strong>${rank}</p>
        </div>
        <button class="action-btn" style="display:block;" onclick="resetGame()">重新調查本案</button>
      `;
    }

    renderStep();
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "midnight-tea-detective"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
