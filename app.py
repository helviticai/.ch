from pathlib import Path

import streamlit as st

st.set_page_config(page_title="HelveticAI", layout="wide")

# Affiche le site en pleine page, sans les marges de Streamlit
st.html("""<style>
[data-testid="stHeader"] { display: none; }
[data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
[data-testid="stMain"] { overflow: hidden; }
iframe { display: block; height: 100dvh !important; border: 0; }
</style>""")

# Fait fonctionner les liens du menu (#solutions, #contact...) dans Streamlit
liens = """<script>
document.addEventListener("click", (e) => {
  const lien = e.target.closest('a[href^="#"]');
  if (!lien) return;
  e.preventDefault();
  const cible = document.getElementById(lien.getAttribute("href").slice(1));
  if (cible) window.scrollTo({ top: cible.getBoundingClientRect().top + window.scrollY - 76 });
});
</script>"""

page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
st.iframe(page.replace("</body>", liens + "</body>"), height=900)
