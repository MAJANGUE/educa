import os, requests
from flask import Flask, render_template, request, jsonify
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=8*1024*1024
BASE='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
@app.get('/')
def home(): return render_template('index.html')
@app.get('/api/health')
def health(): return jsonify(status='ok',version='1.0')
@app.get('/api/search')
def search():
    q=request.args.get('q','').strip()[:150]; source=request.args.get('source','europepmc')
    if len(q)<2:return jsonify(error='Introduza pelo menos 2 caracteres.'),400
    try:
        if source=='genbank':
            p={'db':'nuccore','term':q,'retmode':'json','retmax':8,'tool':'RumenLab','email':os.getenv('NCBI_EMAIL','')}
            if os.getenv('NCBI_API_KEY'):p['api_key']=os.environ['NCBI_API_KEY']
            r=requests.get(BASE+'esearch.fcgi',params=p,timeout=9);r.raise_for_status()
            ids=r.json().get('esearchresult',{}).get('idlist',[])
            if not ids:return jsonify(results=[])
            p={'db':'nuccore','id':','.join(ids),'retmode':'json'}
            r=requests.get(BASE+'esummary.fcgi',params=p,timeout=9);r.raise_for_status();data=r.json().get('result',{})
            return jsonify(results=[{'title':data.get(i,{}).get('title','Registo '+i),'detail':data.get(i,{}).get('caption',''),'url':'https://www.ncbi.nlm.nih.gov/nuccore/'+i,'source':'GenBank / NCBI'} for i in ids])
        if source=='europepmc':
            r=requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',params={'query':q,'format':'json','pageSize':10,'resultType':'lite'},timeout=9);r.raise_for_status()
            return jsonify(results=[{'title':x.get('title','Sem título'),'detail':(x.get('authorString','')+' · '+str(x.get('pubYear',''))),'url':'https://europepmc.org/article/'+str(x.get('source','MED'))+'/'+str(x.get('id','')),'source':'Europe PMC'} for x in r.json().get('resultList',{}).get('result',[])])
        return jsonify(error='Fonte inválida.'),400
    except (requests.RequestException,ValueError,KeyError):return jsonify(error='Serviço externo indisponível. Tente novamente.'),502
if __name__=='__main__':app.run(debug=os.getenv('FLASK_DEBUG')=='1')
