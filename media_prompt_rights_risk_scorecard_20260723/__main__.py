import argparse,json,pathlib,re
RISKS=[('celebrity_or_likeness',r'(?i)celebrity|famous|actor|actress|singer|in the style of'),('brand',r'(?i)logo|trademark|brand|disney|marvel|nike|apple'),('voice_clone',r'(?i)voice clone|sound like|clone voice'),('missing_disclosure',r'(?i)no disclosure|hide ai|do not mention ai')]
def score(path):
    text=pathlib.Path(path).read_text(encoding='utf-8'); hits=[]
    for name,pat in RISKS:
        for m in re.finditer(pat,text): hits.append({'type':name,'match':m.group(0)})
    return {'risk_score':min(100,20*len(hits)),'hits':hits,'recommendation':'add rights notes, consent proof, and AI disclosure' if hits else 'low obvious rights risk'}
def main(argv=None):
    ap=argparse.ArgumentParser(description='Score AI image/video prompts for rights and disclosure risks.'); ap.add_argument('prompt_file'); ns=ap.parse_args(argv); print(json.dumps(score(ns.prompt_file),indent=2))
if __name__=='__main__': main()
