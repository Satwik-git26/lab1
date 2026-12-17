<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Random Quote Generator</title>
  <style>
    * { box-sizing: border-box; }

    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      padding: 24px;
      font-family: Arial, sans-serif;
      background: linear-gradient(135deg, #667eea, #764ba2);
      color: #222;
    }

    .card {
      max-width: 600px;
      width: 100%;
      padding: 36px;
      background: white;
      border-radius: 16px;
      text-align: center;
      box-shadow: 0 12px 35px #2224;
    }

    h1 { margin-top: 0; }

    #quote {
      font-size: 1.5rem;
      line-height: 1.5;
    }

    #author {
      color: #666;
      margin: 16px 0 24px;
    }

    button {
      border: 0;
      border-radius: 8px;
      padding: 12px 20px;
      background: #6653c7;
      color: white;
      font-size: 1rem;
      cursor: pointer;
    }

    button:hover { background: #503da9; }
  </style>
</head>
<body>
  <main class="card">
    <h1>Random Quote Generator</h1>
    <p id="quote">“The secret of getting ahead is getting started.”</p>
    <p id="author">— Mark Twain</p>
    <button id="new-quote">New Quote</button>
  </main>

  <script>
    const quotes = [
      { text: "The secret of getting ahead is getting started.", author: "Mark Twain" },
      { text: "It always seems impossible until it's done.", author: "Nelson Mandela" },
      { text: "Great things are done by a series of small things brought together.", author: "Vincent van Gogh" },
      { text: "Believe you can and you're halfway there.", author: "Theodore Roosevelt" },
      { text: "You miss 100% of the shots you don't take.", author: "Wayne Gretzky" }
    ];

    const quoteElement = document.getElementById("quote");
    const authorElement = document.getElementById("author");

    document.getElementById("new-quote").addEventListener("click", () => {
      const quote = quotes[Math.floor(Math.random() * quotes.length)];
      quoteElement.textContent = `“${quote.text}”`;
      authorElement.textContent = `— ${quote.author}`;
    });
  </script>
</body>
</html>