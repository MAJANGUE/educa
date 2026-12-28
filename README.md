# RumenLab

Aplicação Flask para Vercel, com interface responsiva, medição morfométrica manual calibrada em imagens de microscopia e pesquisa científica externa.

## Executar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abrir http://127.0.0.1:5000

## Publicar no GitHub e Vercel

1. Extraia o ZIP e coloque **os ficheiros do interior** na raiz de um novo repositório GitHub.
2. Na Vercel, seleccione **Add New > Project > Import Git Repository**.
3. Escolha o repositório. O `app.py` expõe a instância `app` detectada pela Vercel para Flask. Não é necessário configurar build manual.
4. Adicione opcionalmente as variáveis `NCBI_EMAIL` (recomendado) e `NCBI_API_KEY` nas configurações do projecto.
5. Faça Deploy e verifique `/api/health`.
6. Em **Settings > Domains**, adicione o domínio próprio e configure os registos DNS conforme a Vercel indicar. O domínio é adquirido separadamente.

## Limites científicos e técnicos

- A medição usa **dois cliques** por eixo e uma calibração real (µm/pixel). Não é segmentação automática, reconhecimento por IA nem classificação validada.
- O CSV é exportado no browser; **não existe armazenamento persistente** nem autenticação. Para contas e histórico multiutilizador, integrar PostgreSQL gerido com autenticação e políticas de acesso.
- NCBI GenBank (nuccore) e Europe PMC têm integração API server-side. Google Académico e SciELO são ligações de pesquisa, **não** APIs integradas neste protótipo. “IMEP” carece de identificação e documentação da API.
- Nunca incluir chaves API no JavaScript ou no repositório.
- Dados moleculares 18S e morfologia requerem validação taxonómica por especialista. A base 18S de Lawther et al. (2026) é um recurso externo, não está automaticamente incorporada no classificador.

## Referências técnicas
- https://vercel.com/docs/frameworks/backend/flask
- https://www.ncbi.nlm.nih.gov/books/NBK25501/
- https://europepmc.org/developers
- https://github.com/lawkj/Protozoal_18S_rRNA_Database
