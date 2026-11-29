# Prontidão PM-PI

Sistema de estudo para o concurso de **Soldado da Polícia Militar do Piauí**. Tem 24 mini-aulas com vídeo, mapa mental, resumo, pegadinhas de prova e 95 questões de certo ou errado, além de um simulado e do registro de progresso.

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
| Língua Portuguesa | Crase (amostra) |

Ainda faltam: Língua Portuguesa (além da crase), Raciocínio Lógico e Matemática, Noções de Informática e Conhecimentos Gerais.

## Estrutura

```
index.html          o sistema completo (abre direto no navegador)
videos/             24 vídeos verticais das aulas (MP4)
audios/             os mesmos áudios em MP3, para ouvir offline
gerador/            conteúdo e scripts que geram tudo
  data.py           aulas de Constituição, Penal, Leis Especiais, Administrativo e PM (federal)
  data2.py          aulas estaduais, Piauí, Português e todas as questões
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
cp out/*.mp4 ../videos/ && cp out/*.mp3 ../audios/
python3 build_system.py   # atualiza ../index.html
```

A narração usa a voz **Microsoft Francisca** (`pt-BR-FranciscaNeural`, velocidade +4%) pelo `edge-tts`.

## Fontes

As aulas estaduais foram escritas a partir dos textos oficiais e compilados das leis, com alterações até 2026:

- [Lei 7.725/2022 (Assembleia Legislativa do Piauí)](https://sapl.al.pi.leg.br/norma/5124)
- [Lei 3.808/1981](https://qlegislacao.com.br/legismais/piaui/lei3808) · [Lei 3.529/1977](https://qlegislacao.com.br/legismais/piaui/lei3529) · [LC 68/2006](https://qlegislacao.com.br/legismais/piaui/lc68) · [Decreto 12.422/2006](https://qlegislacao.com.br/legismais/piaui/dec12422) · [Lei 5.378/2004](https://qlegislacao.com.br/legismais/piaui/lei5378)
- [Constituição do Estado do Piauí (TCE-PI)](https://www.tcepi.tc.br/wp-content/uploads/2025/09/Constituicao-do-Estado-do-Piaui-de-1989.pdf)
- [IBGE: Piauí, Censo 2022](https://www.ibge.gov.br/cidades-e-estados/pi/)

As leis mudam. Antes da prova, confira se houve alteração recente nos artigos cobrados.
