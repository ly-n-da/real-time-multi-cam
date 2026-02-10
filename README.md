<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Multi-Camera Trigger Capture – Hikrobot</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {
            font-family: Arial, Helvetica, sans-serif;
            background-color: #f4f6f8;
            color: #333;
            margin: 0;
            padding: 0;
            line-height: 1.6;
        }
        header {
            background: #0a2540;
            color: white;
            padding: 30px 20px;
            text-align: center;
        }
        section {
            max-width: 1000px;
            margin: auto;
            padding: 20px;
            background: white;
            margin-top: 20px;
            border-radius: 6px;
        }
        h1, h2, h3 {
            color: #0a2540;
        }
        ul {
            padding-left: 20px;
        }
        code, pre {
            background: #eef1f4;
            padding: 10px;
            display: block;
            border-radius: 5px;
            overflow-x: auto;
        }
        footer {
            text-align: center;
            padding: 15px;
            margin-top: 30px;
            background: #0a2540;
            color: white;
        }
        .badge {
            display: inline-block;
            background: #1e88e5;
            color: white;
            padding: 5px 10px;
            border-radius: 4px;
            font-size: 12px;
            margin-right: 5px;
        }
    </style>
</head>

<body>

<header>
    <h1>🎥 Multi-Camera Trigger Capture</h1>
    <p>Hikrobot – Capture synchronisée avec trigger matériel (LINE0)</p>
    <span class="badge">Python</span>
    <span class="badge">Hikrobot</span>
    <span class="badge">Vision Industrielle</span>
</header>

<section>
    <h2>📌 Description</h2>
    <p>
        Ce projet permet de capturer <strong>simultanément des images depuis 3 caméras Hikrobot</strong>
        à l’aide d’un <strong>trigger matériel externe (LINE0)</strong>.
        Les images sont affichées en temps réel dans une interface <strong>Tkinter</strong>
        et sauvegardées automatiquement sur le disque.
    </p>
</section>

<section>
    <h2>🚀 Fonctionnalités</h2>
    <ul>
        <li>Compatible avec 3 caméras Hikrobot (SDK Galaxy / gxipy)</li>
        <li>Capture synchronisée par trigger matériel externe (LINE0)</li>
        <li>Interface graphique Tkinter avec 3 flux caméra</li>
        <li>Sauvegarde automatique des images</li>
        <li>Gestion des erreurs et caméras manquantes</li>
    </ul>
</section>

<section>
    <h2>🛠️ Prérequis</h2>

    <h3>Matériel</h3>
    <ul>
        <li>3 caméras Hikrobot</li>
        <li>Signal trigger matériel (LINE0)</li>
        <li>PC Windows</li>
    </ul>

    <h3>Logiciel</h3>
    <ul>
        <li>Python 3.8 ou plus récent</li>
        <li>SDK Hikrobot Galaxy / MVS</li>
        <li>Bibliothèque gxipy</li>
    </ul>
</section>

<section>
    <h2>📦 Installation</h2>

    <h3>1️⃣ Installer Python</h3>
    <p>
        Télécharger Python depuis :
        <a href="https://www.python.org/downloads/" target="_blank">https://www.python.org/downloads/</a>
    </p>

    <h3>2️⃣ Installer les dépendances Python</h3>
    <pre><code>pip install opencv-python Pillow numpy</code></pre>

    <h3>3️⃣ Installer le SDK Hikrobot + gxipy</h3>
    <ol>
        <li>Télécharger le SDK Galaxy / MVS depuis le site Hikrobot</li>
        <li>Installer le SDK</li>
        <li>Installer gxipy :</li>
    </ol>
    <pre><code>pip install gxipy</code></pre>
</section>

<section>
    <h2>📂 Dossier de sauvegarde</h2>
    <p>Les images sont enregistrées automatiquement dans :</p>
    <pre><code>C:/Users/Think/Desktop/IM</code></pre>
</section>

<section>
    <h2>▶️ Exécution</h2>
    <pre><code>python main.py</code></pre>
    <p>
        Une fenêtre Tkinter s’ouvre avec l’affichage en temps réel des 3 caméras.
        La capture se fait uniquement lors de la réception du signal trigger LINE0.
    </p>
</section>

<section>
    <h2>⚙️ Fonctionnement du Trigger</h2>
    <ul>
        <li>Mode : Trigger matériel</li>
        <li>Ligne utilisée : LINE0</li>
        <li>Capture simultanée des 3 caméras</li>
        <li>Adapté à la vision industrielle et à l’inspection multi-angles</li>
    </ul>
</section>

<section>
    <h2>📄 Licence</h2>
    <p>
        Projet à usage industriel ou éducatif.  
        Licence à définir selon vos besoins (MIT, propriétaire, etc.).
    </p>
</section>

<footer>
    <p>© 2026 – Multi-Camera Trigger Capture | Hikrobot</p>
</footer>

</body>
</html>
