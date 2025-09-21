import os
import webbrowser

archivo_html = "flores_amarillas.html"

html = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>🌼 Flores Amarillas para Alguien Muy Especial 🌼</title>
  <style>
    html {
      scroll-behavior: smooth;
    }
    body {
      background-color: #fff8dc;
      font-family: 'Segoe UI', sans-serif;
      text-align: center;
      padding: 50px;
      position: relative;
      overflow-x: hidden;
    }
    h1 {
      color: goldenrod;
      font-size: 2.5em;
    }
    p {
      font-size: 1.2em;
      color: #444;
    }
    .flores {
      font-size: 3em;
      margin-top: 20px;
    }
    .mensaje {
      margin-top: 30px;
      font-size: 1.1em;
      color: darkorange;
    }
    .corner {
      position: fixed;
      width: 80px;
      height: 80px;
      z-index: 10;
    }
    .top-left { top: 10px; left: 10px; }
    .top-right { top: 10px; right: 10px; }
    .bottom-left { bottom: 10px; left: 10px; }
    .bottom-right { bottom: 10px; right: 10px; }
    .mi-imagen {
      margin-top: 40px;
      width: 350px;
      border-radius: 10px;
      box-shadow: 0 0 10px rgba(0,0,0,0.2);
    }
    .carta {
      margin: 40px auto;
      padding: 20px;
      background: rgba(255,255,255,0.95);
      border-radius: 10px;
      max-width: 700px;
      color: #000;
      box-shadow: 0 0 10px rgba(0,0,0,0.1);
      position: relative;
      opacity: 0;
      transform: translateY(20px);
      transition: all 1.2s ease;
    }
    .carta.visible {
      opacity: 1;
      transform: translateY(0);
    }
    .flor-lado {
      position: absolute;
      width: 180px;
      top: 50%;
      transform: translateY(-50%);
    }
    .izquierda { left: -200px; }
    .derecha { right: -200px; }
    @media (max-width: 900px) {
      .flor-lado { display: none; }
    }
    .boton {
      padding: 12px 24px;
      background-color: goldenrod;
      color: white;
      font-weight: bold;
      border: none;
      border-radius: 8px;
      cursor: pointer;
      font-size: 1.2em;
      margin-top: 40px;
      transition: all 0.3s ease;
      box-shadow: 0 0 10px rgba(255,215,0,0.4);
    }
    .boton:hover {
      background-color: #ffcc00;
      box-shadow: 0 0 20px rgba(255,215,0,0.8);
      transform: scale(1.05);
    }
    #contenido {
      display: none;
    }
    .gif-central {
      margin-top: 20px;
      width: 180px;
      border-radius: 10px;
    }
  </style>
</head>
<body>

  <!-- Música de fondo -->
  <audio autoplay loop controls style="position:fixed; bottom:10px; left:10px; z-index:20;">
    <source src="mi_musica.mp3" type="audio/mpeg">
    Tu navegador no soporta audio HTML5.
  </audio>

  <!-- Esquinas decorativas -->
  <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" class="corner top-left" />
  <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" class="corner top-right" />
  <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" class="corner bottom-left" />
  <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" class="corner bottom-right" />

  <h1>🌼 Te regalo flores amarillas porque eres especial 🌼</h1>
  <p>Haz clic en el botón para descubrir tu sorpresa 💛</p>
  <button class="boton" onclick="mostrarSorpresa()">Ver Sorpresa</button>

  <p class="mensaje">🌻 Que cada pétalo te recuerde lo mucho que significas y lo especial que eres. En la esquina inferior izquierda hay una canción que elegí para ti, con todo mi cariño. 🌻</p>
  <img src="https://i.pinimg.com/originals/c7/f0/c4/c7f0c45fe3a2165d245f74653b80d846.gif" class="gif-central" alt="Flor amarilla animada" />

  <div id="contenido">
    <div class="flores">🌻🌼🌻🌼🌻🌼🌻</div>
    <img src="mi_imagen.jpg" alt="Foto especial" class="mi-imagen" />

    <div class="carta" id="carta">
      <img src="https://i.pinimg.com/originals/75/b2/9e/75b29edf84df6eb7c016b2ed27d375d2.gif" class="flor-lado izquierda" />
      <img src="https://i.pinimg.com/originals/75/b2/9e/75b29edf84df6eb7c016b2ed27d375d2.gif" class="flor-lado derecha" />
      <h2>💌 Carta para ti 💌</h2>
      <p>
        Quería tomar un momento para recordarte lo maravillosa que eres. Tu luz, tu alegría y tu forma de ver el mundo hacen que todo a tu alrededor florezca. 🌻<br><br>
        No tengo flores físicas, pero sí tengo palabras sinceras: me encantas profundamente, y cada día me siento afortunado de compartir momentos contigo. Eres única, valiente, hermosa y llena de magia. 💛<br><br>
        Gracias por existir, por ser tú, y por llenar la vida de color. Esta flor digital es solo un reflejo de lo que siento cuando pienso en ti. 🌼
      </p>
    </div>
  </div>

  <script>
    function mostrarSorpresa() {
      document.getElementById('contenido').style.display = 'block';
      document.body.style.overflowY = 'auto';
      setTimeout(() => {
        document.getElementById('carta').classList.add('visible');
        document.getElementById('carta').scrollIntoView({ behavior: 'smooth' });
      }, 300);
    }
  </script>
</body>
</html>
"""

with open(archivo_html, "w", encoding="utf-8") as f:
    f.write(html)

webbrowser.open("file://" + os.path.abspath(archivo_html))

print("🌼 Página lista con mensaje universal, música y animaciones.")
