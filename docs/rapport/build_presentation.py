# Génère la présentation courte (16:9) du projet ExamGuard IoT.
#   python docs\rapport\build_presentation.py
# puis impression en PDF (Edge / Chrome) : voir README ou GUIDE_HELMI.md
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "presentation.html")
A = "#1f4e78"
INK = "#16232e"
MUTED = "#5a6b7c"
RED = "#b03a35"

CSS = f"""
@page {{ size: 13.333in 7.5in; margin: 0; }}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: 'Segoe UI', Calibri, Arial, sans-serif; color: {INK}; -webkit-font-smoothing: antialiased; }}
.slide {{ width: 13.333in; height: 7.5in; padding: 0.72in 0.95in 0.62in; position: relative; overflow: hidden; background: #fff; page-break-after: always; display: flex; flex-direction: column; justify-content: center; }}
.slide:last-child {{ page-break-after: auto; }}
.slide::before {{ content: ""; position: absolute; left: 0; top: 0; right: 0; height: 7px; background: {A}; }}
.kicker {{ font-size: 10.5pt; letter-spacing: 2.6px; text-transform: uppercase; color: {A}; font-weight: 700; margin: 0 0 10px; }}
h1 {{ font-size: 38pt; line-height: 1.08; margin: 0; font-weight: 700; letter-spacing: -0.6px; }}
h1 small {{ display: block; font-size: 15pt; font-weight: 400; color: {MUTED}; letter-spacing: 0; margin-top: 14px; line-height: 1.45; }}
.rule {{ width: 62px; height: 4px; background: {A}; margin: 20px 0 0; }}
.body {{ margin-top: 26px; }}
p {{ font-size: 14pt; line-height: 1.55; margin: 0 0 12px; color: #26333d; max-width: 10.6in; }}
p.lead {{ font-size: 16pt; }}
b.accent {{ color: {A}; }}
ul {{ margin: 0; padding-left: 20px; }}
li {{ font-size: 13.5pt; line-height: 1.6; margin-bottom: 8px; color: #26333d; }}
.foot {{ position: absolute; left: 0.95in; right: 0.95in; bottom: 0.4in; display: flex; justify-content: space-between; font-size: 9pt; color: #93a2b1; border-top: 1px solid #e2e8ee; padding-top: 8px; }}
.foot b {{ color: {MUTED}; font-weight: 600; }}

/* couverture */
.cover {{ background: {A}; color: #fff; padding: 1.05in 1in; justify-content: flex-start; }}
.cover::before {{ display: none; }}
.cover .kicker {{ color: #9dc0e0; }}
.cover h1 {{ font-size: 62pt; letter-spacing: -1.5px; }}
.cover h1 small {{ color: #c9dcee; font-size: 18pt; max-width: 9.5in; }}
.cover .rule {{ background: #7fa8cd; width: 90px; }}
.cover .by {{ position: absolute; left: 1in; bottom: 1.05in; font-size: 13pt; }}
.cover .by b {{ color: #fff; }}
.cover .by span {{ color: #a9c6e0; }}
.cover .chips {{ position: absolute; right: 1in; bottom: 1.05in; display: flex; gap: 8px; }}
.cover .chip {{ border: 1px solid rgba(255,255,255,.35); border-radius: 20px; padding: 6px 14px; font-size: 9.5pt; color: #dceafa; letter-spacing: .4px; }}

/* chiffres clés */
.kpis {{ display: flex; gap: 16px; margin: 26px 0 0; }}
.kpi {{ flex: 1; border-top: 4px solid {A}; background: #f4f7fa; padding: 16px 18px 18px; }}
.kpi b {{ display: block; font-size: 34pt; color: {A}; line-height: 1.1; letter-spacing: -1px; }}
.kpi span {{ display: block; font-size: 10pt; color: {MUTED}; margin-top: 6px; line-height: 1.35; }}
.kpi.hot {{ border-top-color: {RED}; }}
.kpi.hot b {{ color: {RED}; }}

/* schéma */
.chain {{ display: flex; align-items: center; gap: 6px; margin: 22px 0 6px; }}
.node {{ flex: 1; border: 1.4px solid #b9c7d6; border-radius: 8px; padding: 14px 8px; text-align: center; background: #f7f9fc; }}
.node b {{ display: block; font-size: 11.5pt; }}
.node span {{ display: block; font-size: 8.5pt; color: {MUTED}; margin-top: 4px; }}
.node.hl {{ border: 2px solid {A}; background: #e6eff8; }}
.node.hl b {{ color: {A}; }}
.arrow {{ font-size: 15pt; color: #8fa1b3; width: 22px; text-align: center; }}
.cols {{ display: flex; gap: 34px; margin-top: 30px; }}.col {{ flex: 1; }}
.col h3 {{ font-size: 11pt; text-transform: uppercase; letter-spacing: 1.6px; color: {A}; margin: 0 0 8px; }}
.col.bad h3 {{ color: {RED}; }}
.col p {{ font-size: 11.5pt; margin: 0 0 6px; }}
.quote {{ font-size: 20pt; line-height: 1.4; color: {INK}; font-weight: 300; border-left: 4px solid {A}; padding-left: 22px; margin: 34px 0 0; max-width: 10in; }}

/* comparaison avant / après */
.compare {{ display: flex; gap: 22px; margin-top: 22px; }}
.card {{ flex: 1; background: #f7f9fc; border: 1px solid #dde5ee; border-top: 4px solid #aab7c4; padding: 22px 24px 24px; }}
.card .tag {{ font-size: 9.5pt; letter-spacing: 1.8px; text-transform: uppercase; color: #7d8b99; font-weight: 700; }}
.card b {{ display: block; font-size: 46pt; line-height: 1.05; letter-spacing: -1.2px; color: #5f7183; margin-top: 8px; }}
.card p {{ font-size: 11.5pt; color: #41525f; margin: 10px 0 0; max-width: none; line-height: 1.45; }}
.card.after {{ border-top-color: {A}; background: #edf3fa; }}
.card.after b {{ color: {A}; }}
.card.after .tag {{ color: {A}; }}

/* étapes */
.steps {{ display: flex; gap: 22px; margin-top: 24px; }}
.step {{ flex: 1; }}
.step .n {{ width: 34px; height: 34px; border-radius: 50%; background: {A}; color: #fff; font-weight: 700; font-size: 13pt; line-height: 34px; text-align: center; margin-bottom: 12px; }}
.step h3 {{ font-size: 13pt; margin: 0 0 6px; }}
.step p {{ font-size: 10.5pt; color: {MUTED}; margin: 0; }}
code {{ font-family: Consolas, 'Courier New', monospace; font-size: 0.92em; background: #eef2f6; padding: 1px 5px; border-radius: 3px; color: #1b2a3a; }}
.cover code, .step.code code {{ background: rgba(255,255,255,.16); color: #eaf2fa; }}
.cmd {{ display: inline-block; background: #f0f4f8; border: 1px solid #d6e0ea; border-left: 4px solid {A}; padding: 12px 16px; font-family: Consolas, 'Courier New', monospace; font-size: 12.5pt; color: #1b2a3a; margin: 4px 0; }}

/* image */
.shot {{ margin-top: 10px; text-align: center; }}
.shot img {{ width: 100%; max-height: 3.55in; object-fit: contain; border: 1px solid #dde4ec; }}
.shot.matrix img {{ max-height: 4.3in; width: auto; }}
.cap {{ font-size: 9.5pt; color: {MUTED}; margin-top: 10px; text-align: center; }}
.split {{ display: flex; gap: 30px; align-items: center; }}
.split .txt {{ flex: 1; }}
.split .vis {{ flex: 1.15; }}

/* fin */
.end {{ background: {A}; color: #fff; display: flex; flex-direction: column; justify-content: center; align-items: flex-start; padding-left: 1.1in; }}
.end::before {{ display: none; }}
.end h1 {{ font-size: 44pt; max-width: 9.5in; }}
.end p {{ color: #c9dcee; font-size: 15pt; margin-top: 18px; }}
.end .by {{ color: #a9c6e0; margin-top: 28px; font-size: 12pt; }}
"""


def slide(inner, cls="", foot=True, page=""):
    f = f'<div class="foot"><span><b>ExamGuard IoT</b> · Helmi Achour</span><span>{page}</span></div>' if foot else ""
    return f'<section class="slide {cls}">{inner}{f}</section>'


def kpi(v, label, hot=False):
    return f'<div class="kpi{" hot" if hot else ""}"><b>{v}</b><span>{label}</span></div>'


def node(title, sub="", hl=False):
    return f'<div class="node{" hl" if hl else ""}"><b>{title}</b><span>{sub}</span></div>'


arrow = '<div class="arrow">&#8594;</div>'

slides = []

# 1 — couverture
slides.append(slide(f"""
<div class="kicker">Master MP2L · Mini-projet IoT</div>
<h1>ExamGuard IoT<small>Surveiller une salle d'examen avec une webcam et un réseau de neurones, alerter en une seconde.</small></h1>
<div class="rule"></div>
<div class="by">Réalisé par <b>Helmi Achour</b><br><span>Décembre 2026</span></div>
<div class="chips"><span class="chip">YOLO11n</span><span class="chip">MQTT</span><span class="chip">SQLite</span><span class="chip">Flask</span></div>
""", "cover", foot=False))

# 2 — problème
slides.append(slide(f"""
<div class="kicker">Le problème</div>
<h1>Ce qui se passe sous la table reste invisible.</h1>
<div class="body">
<p class="lead">Un surveillant ne peut pas regarder 30 tables en permanence. Un téléphone posé sur les genoux, un livre ouvert sous la table ou des écouteurs passent inaperçus&nbsp;: l'incident est constaté trop tard, sans preuve.</p>
<div class="kpis">
{kpi("30", "tables par salle, un seul surveillant")}
{kpi("0", "photo conservée après un contrôle à l'œil")}
{kpi("3 %", "des images de test où le modèle générique voit un objet interdit (4 / 128)")}
</div>
</div>""", page="2"))

# 3 — la solution
slides.append(slide(f"""
<div class="kicker">La solution</div>
<h1>Une webcam, un PC, un modèle spécialisé.</h1>
<div class="body">
<p class="lead">Le système analyse la salle en continu, encadre les objets interdits, prévient le surveillant et garde une photo horodatée de chaque alerte.</p>
<div class="steps">
<div class="step"><div class="n">1</div><h3>Détecter</h3><p>YOLO11n fine-tuné repère téléphone, ordinateur, livre et écouteurs sur chaque image.</p></div>
<div class="step"><div class="n">2</div><h3>Alerter</h3><p>Un message JSON part en MQTT (QoS&nbsp;1) avec le type d'objet et la confiance, sans rafales.</p></div>
<div class="step"><div class="n">3</div><h3>Prouver</h3><p>La capture annotée est enregistrée et l'alerte est insérée dans une base SQLite.</p></div>
<div class="step"><div class="n">4</div><h3>Superviser</h3><p>Un site web affiche la vidéo en direct, le bandeau d'alerte et l'historique.</p></div>
</div>
<p style="margin-top:26px;font-size:12pt;color:{MUTED}">Matériel dédié&nbsp;: aucun. Un PC portable et sa webcam suffisent.</p>
</div>""", page="3"))

# 4 — architecture
slides.append(slide(f"""
<div class="kicker">Architecture</div>
<h1>Trois briques IoT : percevoir, transmettre, superviser.</h1>
<div class="chain">
{node("Webcam", "images", False)}
{arrow}
{node("Détecteur YOLO11n", "détection + capture", True)}
{arrow}
{node("Broker MQTT", "EMQX Cloud · TLS", False)}
{arrow}
{node("Subscriber", "validation", False)}
{arrow}
{node("SQLite", "examguard.db", False)}
{arrow}
{node("Site web", "port 8080", False)}
</div>
<div class="cols">
<div class="col"><h3>Découplé</h3><p>Le détecteur publie, il ne sait pas qui écoute&nbsp;: on ajoute un téléphone ou un serveur sans le modifier.</p></div>
<div class="col"><h3>Fiable</h3><p>QoS&nbsp;1, message <code>status</code> retenu, délai anti-répétition de 5&nbsp;s par objet.</p></div>
<div class="col"><h3>Local</h3><p>Les photos et la base restent sur le PC de surveillance&nbsp;; seul l'événement circule.</p></div>
</div>""", page="4"))

# 5 — le modèle
slides.append(slide(f"""
<div class="kicker">Le modèle</div>
<h1>YOLO11n, réentraîné sur des salles d'examen.</h1>
<div class="body">
<p class="lead">Le modèle générique COCO ne voit que les scènes de tous les jours&nbsp;: téléphones et livres, petits et souvent cachés, lui échappent. Le fine-tuning sur 15&nbsp;489 images de surveillance change tout.</p>
<div class="kpis">
{kpi("15 489", "images annotées, réparties en entraînement, validation et test")}
{kpi("5,4 Mo", "poids du modèle « nano »")}
{kpi("2,9 ms", "inférence par image sur GPU T4")}
{kpi("30", "époques, soit 1&nbsp;h&nbsp;40 sur Colab gratuit")}
</div>
<p style="margin-top:22px;font-size:12pt"><b class="accent">6 classes</b> — <code>cell phone</code>, <code>book</code>, <code>laptop</code>, <code>headphones</code> déclenchent une alerte&nbsp;; <code>person</code> et <code>tv</code> servent de contexte.</p>
</div>""", page="5"))

# 6 — avant / après
slides.append(slide(f"""
<div class="kicker">Pourquoi le fine-tuning</div>
<h1 style="font-size:32pt">Le même modèle, la même caméra. Seul le dataset change.</h1>
<div class="body">
<div class="compare">
<div class="card before">
<div class="tag">Avant · modèle COCO</div>
<b>3 %</b>
<p>4 images sur 128 seulement : c'est là qu'un objet interdit est repéré au-dessus du seuil de confiance de 0,35.</p>
</div>
<div class="card after">
<div class="tag">Après · modèle spécialisé</div>
<b>0,932</b>
<p>mAP50 sur les 1 801 images de validation, avec précision et rappel supérieurs à 0,9 sur les quatre classes surveillées.</p>
</div>
</div>
<p style="margin-top:24px;font-size:13pt">Coût de l'opération&nbsp;: 1&nbsp;h&nbsp;40 d'entraînement sur le GPU gratuit de Google Colab, aucun matériel supplémentaire.</p>
</div>""", page="6"))

# 7 — courbes
slides.append(slide(f"""
<div class="kicker">Résultats · entraînement</div>
<h1 style="font-size:30pt">Le mAP50 se stabilise à 0,93 en trente époques.</h1>
<div class="shot"><img src="img/courbes_entrainement.webp" alt="Courbes d'entraînement"></div>
<div class="cap">Pertes (boîte, classe, DFL) en entraînement et validation, puis précision, rappel, mAP50 et mAP50-95 sur 30 époques.</div>""", page="7"))

# 8 — matrice
slides.append(slide(f"""
<div class="kicker">Résultats · erreurs</div>
<div class="split">
<div class="vis shot matrix"><img src="img/matrice_confusion.webp" alt="Matrice de confusion"></div>
<div class="txt">
<h1 style="font-size:30pt">Les confusions restent marginales.</h1>
<ul style="margin-top:18px">
<li>Diagonale entre <b>0,95</b> et <b>0,99</b> pour toutes les classes.</li>
<li>Moins de <b>0,02</b> de confusion entre deux objets distincts.</li>
<li>Écouteurs&nbsp;: la classe la plus difficile (rappel 0,808).</li>
<li>Le reste des erreurs concerne l'arrière-plan.</li>
</ul>
</div>
</div>""", page="8"))

# 9 — démo
slides.append(slide(f"""
<div class="kicker">Démonstration</div>
<h1>Trois gestes, moins de deux minutes.</h1>
<div class="body">
<p>Le script ouvre le broker, le subscriber, le site et le détecteur, puis le navigateur.</p>
<div class="cmd">powershell -ExecutionPolicy Bypass -File scripts\\2_START_DEMO.ps1</div>
<div class="steps" style="margin-top:30px">
<div class="step"><div class="n">1</div><h3>Lancer la démo</h3><p>Le script démarre les quatre fenêtres et ouvre <code>http://127.0.0.1:8080</code>.</p></div>
<div class="step"><div class="n">2</div><h3>Activer le son</h3><p>Un clic sur «&nbsp;Activer le son&nbsp;» autorise le bip d'alerte du navigateur.</p></div>
<div class="step"><div class="n">3</div><h3>Montrer un téléphone</h3><p>L'objet est encadré en rouge, le bandeau s'affiche, la photo apparaît dans l'historique.</p></div>
</div>
<p style="margin-top:26px;font-size:12pt;color:{MUTED}">Sans webcam&nbsp;: <code>-Source samples\\test_backpack.jpg</code>. Autre caméra&nbsp;: <code>-Camera 1</code>.</p>
</div>""", page="9"))

# 10 — limites + fin
slides.append(slide(f"""
<div class="kicker">Limites et suite</div>
<h1 style="font-size:32pt">Un prototype qui tient debout, et une route claire.</h1>
<div class="cols" style="margin-top:26px">
<div class="col bad"><h3>Aujourd'hui</h3>
<p>Une caméra, un angle&nbsp;: un objet caché sous la table reste invisible.</p>
<p>Le modèle détecte un objet, pas une intention.</p>
<p>Pas encore de sacs à dos dans le dataset.</p></div>
<div class="col"><h3>Demain</h3>
<p>Une caméra par rangée, chacune avec son identifiant sur le même broker.</p>
<p>Images de la vraie salle ajoutées au dataset, annotées sur Roboflow.</p>
<p>Floutage des visages et purge automatique des captures.</p></div>
<div class="col"><h3>Ce que le projet prouve</h3>
<p>Détecter, alerter, prouver et superviser avec du matériel banal.</p>
<p>Une architecture MQTT extensible sans toucher au détecteur.</p></div>
</div>""", page="10"))

# 11 — fin
slides.append(slide(f"""
<div class="kicker" style="color:#9dc0e0">Merci</div>
<h1>Questions&nbsp;?</h1>
<p>ExamGuard IoT — surveillance des salles d'examen par vision artificielle et MQTT.</p>
<div class="by">Helmi Achour · Master MP2L · Décembre 2026</div>
""", "end", foot=False))

html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<title>ExamGuard IoT - Présentation</title>
<meta name="author" content="Helmi Achour">
<meta name="description" content="Présentation courte du projet ExamGuard IoT.">
<style>{CSS}</style></head><body>{''.join(slides)}</body></html>"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("ok", len(html), "->", OUT)
