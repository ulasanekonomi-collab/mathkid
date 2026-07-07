<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Matematika Seru Anak!</title>
    <style>
        body {
            font-family: 'Comic Sans MS', 'Chalkboard SE', sans-serif;
            background-color: #e0f7fa;
            color: #333;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .game-container {
            background-color: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 20px rgba(0,0,0,0.1);
            text-align: center;
            max-width: 400px;
            width: 100%;
            border: 5px solid #4fc3f7;
        }
        h1 {
            color: #ff4081;
            font-size: 28px;
            margin-top: 0;
        }
        .score-board {
            font-size: 18px;
            font-weight: bold;
            color: #00e676;
            margin-bottom: 20px;
        }
        .question {
            font-size: 48px;
            font-weight: bold;
            margin: 20px 0;
            color: #0288d1;
        }
        .options-container {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }
        .btn-option {
            background-color: #ffb300;
            border: none;
            color: white;
            padding: 15px;
            font-size: 24px;
            font-weight: bold;
            border-radius: 15px;
            cursor: pointer;
            transition: transform 0.1s, background-color 0.2s;
            box-shadow: 0 5px #ff8f00;
        }
        .btn-option:active {
            transform: translateY(5px);
            box-shadow: none;
        }
        .btn-option:hover {
            background-color: #ffc107;
        }
        .feedback {
            margin-top: 20px;
            font-size: 20px;
            font-weight: bold;
            height: 30px;
        }
    </style>
</head>
<body>

<div class="game-container">
    <h1>🧮 Matika Seru! 🌟</h1>
    <div class="score-board">Skor Kamu: <span id="score">0</span> ⭐</div>
    
    <div class="question" id="question">5 + 3</div>
    
    <div class="options-container">
        <button class="btn-option" onclick="checkAnswer(this)">?</button>
        <button class="btn-option" onclick="checkAnswer(this)">?</button>
        <button class="btn-option" onclick="checkAnswer(this)">?</button>
        <button class="btn-option" onclick="checkAnswer(this)">?</button>
    </div>
    
    <div class="feedback" id="feedback"></div>
</div>

<script>
    // Bagian Logika JavaScript akan kita isi di bawah nanti, Mang!
</script>

</body>
</html>
