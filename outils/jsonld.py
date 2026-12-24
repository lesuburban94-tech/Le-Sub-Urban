"""Regénère les données structurées (JSON-LD) d'index.html à partir des listes V et D.
Lancer : python3 outils/jsonld.py   (dates de mise en ligne et descriptions : outils/donnees-videos.json)"""
import json,re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
U="https://lesuburban94-tech.github.io/Le-Sub-Urban/"
h=(R/"index.html").read_text()
yt=json.loads((R/"outils/donnees-videos.json").read_text())
V=json.loads("["+re.search(r"const V=\[(.*?)\n\];",h,re.S).group(1).rstrip().rstrip(",")+"]")
F="https://sub.vitry94.fr/sub-event/"
Dsrc=re.search(r'D=\[(.*?)\n\];',h,re.S).group(1).replace('F+"','"'+F)
D=json.loads("["+Dsrc.rstrip().rstrip(",")+"]")
def dur(s):
    p=[int(x) for x in s.split(":")];p=[0]*(3-len(p))+p
    return "PT"+(f"{p[0]}H" if p[0] else "")+f"{p[1]}M{p[2]}S"
lieu={"@type":"MusicVenue","@id":U+"#le-sub","name":"Le Sub","url":"https://sub.vitry94.fr/",
 "address":{"@type":"PostalAddress","streetAddress":"2, place Saint-Just","postalCode":"94400","addressLocality":"Vitry-sur-Seine","addressCountry":"FR"}}
g=[{"@type":"Organization","@id":U+"#org","name":"Le Sub Urban","url":U,"logo":U+"visuels/Le_Sub_Urban_blanc_photo_profil_800x800.png",
    "email":"lesuburban94@gmail.com","sameAs":["https://www.youtube.com/@LeSubUrban"]},
   {"@type":"WebSite","@id":U+"#site","url":U,"name":"Le Sub Urban","inLanguage":"fr","publisher":{"@id":U+"#org"}},lieu]
for v in V:
    if not v[1] or v[1] not in yt:continue
    t=v[2]+" x Le Sub"+(" "+v[3] if v[3].startswith("Partie") else "")
    g.append({"@type":"VideoObject","name":t,"description":yt[v[1]][1],"uploadDate":yt[v[1]][0],
      "thumbnailUrl":[f"https://i.ytimg.com/vi/{v[1]}/hqdefault.jpg"],"duration":dur(v[6]),
      "embedUrl":f"https://www.youtube.com/embed/{v[1]}","url":f"https://www.youtube.com/watch?v={v[1]}",
      "inLanguage":"fr","publisher":{"@id":U+"#org"},"contentLocation":{"@id":U+"#le-sub"}})
for d in D:
    if not d[1] or "confirmer" in d[8]:continue
    hh=re.match(r"\d+",d[1]).group(0).zfill(2)
    e={"@type":"MusicEvent","name":d[2]+" au Sub","description":d[3],"startDate":f"{d[0]}T{hh}:00:00+01:00",
       "eventStatus":"https://schema.org/EventScheduled","eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
       "location":{"@id":U+"#le-sub"},"url":d[7] or U+"#agenda","image":[U+"visuels/og-le-sub-urban.jpg"]}
    if d[5]:e["endDate"]=d[5]
    if d[6]:
        m=re.match(r"(\d+)\s*€",d[6])
        e["isAccessibleForFree"]=d[6].lower().startswith("entrée libre")
        if m or e["isAccessibleForFree"]:
            e["offers"]={"@type":"Offer","price":m.group(1) if m else "0","priceCurrency":"EUR","url":d[7]}
    g.append(e)
js=json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,indent=1).replace("</","<\\/")
bloc='<script type="application/ld+json" id="jsonld">\n'+js+'\n</script>'
if 'id="jsonld"' in h:h=re.sub(r'<script type="application/ld\+json" id="jsonld">.*?</script>',lambda m:bloc,h,flags=re.S)
else:h=h.replace("</head>",bloc+"\n</head>",1)
(R/"index.html").write_text(h);print(len(g),"objets")
