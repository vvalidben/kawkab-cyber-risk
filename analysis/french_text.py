"""Espacement des textes de restitution ; ne modifie pas les fichiers sources/JSON."""
import re
def french_text(text):
    # Préserver le code et les cibles des liens avant tout espacement typographique.
    literals=[]
    def keep(match):
        literals.append(match.group(0))
        return f'§LITERAL{len(literals)-1}§'
    text=re.sub(r'```[\s\S]*?```|`[^`\n]+`|https?://[^\s)]+|(?<=\]\()[^)]+|(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.(?:md|json|py|pdf|png|pptx|\*)',keep,text)
    protected=['kMAD','maCERT','PowerPoint','ISO8601']
    for n,p in enumerate(protected):text=text.replace(p,f'§TOKEN{n}§')
    text=re.sub(r'(?<=[a-zà-ÿ])(?=[A-ZÉÀ])',' ',text)
    text=re.sub(r'\bà(?=[A-Za-zÀ-ÿ])','à ',text)
    text=re.sub(r'\bà(?=\d)','à ',text)
    text=re.sub(r'(?<=[a-zà-ÿ])(?=\d)',' ',text)
    text=re.sub(r'\b(Sprint|année|source|perte|cadence|dossier|proposée|dont|avec|maximum|minimum|marge|réserve|coût|date|objectif|fonction|les|des|toutes|tous|en|de|du|sur|sous|contre|depuis|RTO|RPO|article|art\.)(?=\d)',r'\1 ',text)
    text=re.sub(r'\b(janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)(?=\d)',r'\1 ',text)
    text=re.sub(r'\b(RTO|RPO|PRA|SOC|DG|DSI|RSSI|CNDP|ACAPS|PCA|GED|IAM|DNS)(?=[a-zà-ÿ])',r'\1 ',text)
    text=re.sub(r'(?<=\d)(?=[a-zà-ÿ])',' ',text)
    for n,p in enumerate(protected):text=text.replace(f'§TOKEN{n}§',p)
    for n,p in enumerate(literals):text=text.replace(f'§LITERAL{n}§',p)
    return text
