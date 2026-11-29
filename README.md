# Prontidão PM-PI

Sistema de estudo para o concurso de **Soldado da Polícia Militar do Piauí**. Cobre todo o edital com 58 mini-aulas em 10 módulos: vídeo, mapa mental, resumo, pegadinhas, dica de "como a FCC cobra" 348 questões no estilo da FCC (a banca do concurso; 6 por aula), com 5 alternativas, resolução comentada e o texto da lei, mais 231 afirmações de revisão rápida (certo ou errado), além de um simulado de 40 questões no formato da prova (20 básicas com peso 1 e 20 específicas com peso 2) e registro de progresso.

"Estar de prontidão" é estar pronto para a missão.

**Acesse o sistema:** https://santosmiqueias.github.io/prontidao-pmpi/

## Como usar

Abra o `index.html` no navegador. Não precisa instalar nada. O progresso fica salvo no próprio navegador.

Para publicar como site, ative o GitHub Pages em *Settings → Pages → Deploy from a branch → main / (root)*.

## Conteúdo

| Módulo | Aulas |
|---|---|
| Legislação da PM | Constituição do Piauí · Organização Básica (Lei 3.529/1977) · Estatuto, partes 1 e 2 (Lei 3.808/1981) · Código de Ética e Disciplina (Lei 7.725/2022) · Promoção de Praças e Vencimentos (LC 68/2006, Decreto 12.422/2006, Lei 5.378/2004) · DL 667/69, R-200 e Lei Orgânica 14.751/2023 |
| Constituição Federal | Princípios fundamentais · Direitos e garantias · Organização do Estado e administração pública · Segurança pública (art. 144) |
| Direito Penal | Aplicação da lei penal · Teoria do crime · Concursos e penas · Crimes em espécie |
| Legislação Especial e Direitos Humanos | Maria da Penha, ECA e Lei 9.099 · Abuso de autoridade, Pacote Anticrime, crimes ambientais e LAI · Carta da ONU, Pacto Civil e Convenção contra a Tortura |
| Direito Administrativo | Organização, poderes, controle e improbidade |
| Conhecimentos Regionais do Piauí | Formação histórica · Aspectos naturais · População, economia e espaço agrário · Questão ambiental |
| Língua Portuguesa | Interpretação e significação · Comunicação, variação e funções · Figuras e vícios de linguagem · Acentuação e ortografia · Morfologia · Sintaxe · Concordância · Regência · Crase · Pontuação |
| Raciocínio Lógico e Matemática | Proposições e tabela-verdade · Negação e equivalências · Argumentação e diagramas · Conjuntos · Números, MMC e MDC · Frações, razão, proporção e regra de três · Porcentagem e juros · Geometria plana · Geometria espacial e medidas · Equações e sistemas · Funções · Matrizes e sistemas lineares · PA e PG · Combinatória e probabilidade |
| Noções de Informática | Hardware · Windows 10 · Word 2019 · Excel 2019 · PowerPoint 2019 · Internet e navegadores |
| Conhecimentos Gerais | Capitalismo, imperialismo e globalização · Blocos e organismos internacionais · Conflitos atuais e recursos naturais · Espaço brasileiro · Questão ambiental |

## Estrutura

```
index.html          o sistema completo (abre direto no navegador)
videos/             58 vídeos verticais das aulas (MP4)
audios/             os mesmos áudios em MP3, para ouvir offline
gerador/            conteúdo e scripts que geram tudo
  data.py           aulas de Constituição, Penal, Leis Especiais, Administrativo e PM (federal)
  data2.py          aulas estaduais, Piauí, crase e questões dessas aulas
  data3.py          resoluções completas (com artigos) das questões de data.py e data2.py
  data_pt.py, data_rlm.py, data_info.py, data_cg.py   módulos de Português, Matemática, Informática e Conhecimentos Gerais
  build_mod.py      gera os vídeos de um desses módulos
  fcc_esp.py, fcc_bas.py, fcc_extra_esp.py, fcc_extra_bas.py   questões no estilo FCC
  mapas_extra.py    detalhes extras dos mapas mentais
  leis.py           nome das leis citadas só pelo número
  build_media.py    gera slides, narração e vídeos das aulas de data.py
  build_new.py      gera os vídeos das aulas de data2.py
  build_system.py   monta o index.html a partir do template
  sistema_template.html
  roteiros-narracao.txt
```

## Como regenerar

Requisitos: Python 3, `ffmpeg`, `pip install pillow edge-tts`.

```bash
cd gerador
python3 build_media.py    # vídeos das aulas de data.py
python3 build_new.py      # vídeos das aulas de data2.py
python3 build_mod.py data_pt AULAS_PT   # idem para data_rlm/AULAS_RLM, data_info/AULAS_INFO, data_cg/AULAS_CG
cp out/*.mp4 ../videos/ && cp out/*.mp3 ../audios/
python3 build_system.py   # atualiza ../index.html
```

A narração usa a voz **Microsoft Francisca** (`pt-BR-FranciscaNeural`, velocidade −10%, com pausa entre as frases) pelo `edge-tts`.

## Fontes

As aulas estaduais foram escritas a partir dos textos oficiais e compilados das leis, com alterações até 2026:

- [Lei 7.725/2022 (Assembleia Legislativa do Piauí)](https://sapl.al.pi.leg.br/norma/5124)
- [Lei 3.808/1981](https://qlegislacao.com.br/legismais/piaui/lei3808) · [Lei 3.529/1977](https://qlegislacao.com.br/legismais/piaui/lei3529) · [LC 68/2006](https://qlegislacao.com.br/legismais/piaui/lc68) · [Decreto 12.422/2006](https://qlegislacao.com.br/legismais/piaui/dec12422) · [Lei 5.378/2004](https://qlegislacao.com.br/legismais/piaui/lei5378)
- [Constituição do Estado do Piauí (TCE-PI)](https://www.tcepi.tc.br/wp-content/uploads/2025/09/Constituicao-do-Estado-do-Piaui-de-1989.pdf)
- [IBGE: Piauí, Censo 2022](https://www.ibge.gov.br/cidades-e-estados/pi/)

As leis mudam. Antes da prova, confira se houve alteração recente nos artigos cobrados.
