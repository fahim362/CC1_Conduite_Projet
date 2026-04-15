from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>TP1 Docker - Fahim</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body { 
                background: #0f0c29;  /* fallback for old browsers */
                background: linear-gradient(to right, #24243e, #302b63, #0f0c29); 
                color: white;
                height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }
            .card {
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
                max-width: 600px;
                transition: transform 0.3s;
            }
            .card:hover {
                transform: translateY(-10px);
            }
            .docker-logo {
                width: 100px;
                margin-bottom: 20px;
            }
            .badge-custom {
                background-color: #2496ed;
                font-size: 0.9rem;
            }
            h1 { font-weight: 700; letter-spacing: 1px; }
            .name-highlight { color: #00d4ff; font-weight: bold; }
        </style>
    </head>
    <body>

    <div class="container d-flex justify-content-center">
        <div class="card text-center">
            <img src="https://www.docker.com/wp-content/uploads/2022/03/Moby-logo.png" alt="Docker Logo" class="docker-logo mx-auto">
            <h1 class="mb-4">Epreuve de CC1</h1>
            <div class="mb-3">
                <span class="badge badge-custom">TP 1 : DOCKER</span>
                <span class="badge bg-secondary">CONDUITE DE PROJET</span>
            </div>
            <p class="lead">
                Bonjour à tous, ceci est une simple application conteneurisée avec 
                <span class="name-highlight">Docker</span> par 
                <span class="name-highlight">Fahim</span> !
            </p>
            <hr class="my-4" style="border-color: rgba(255,255,255,0.2);">
            <p class="small text-light-50">Master 1 Cybersecurity - Keyce Informatique & IA</p>
        </div>
    </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)