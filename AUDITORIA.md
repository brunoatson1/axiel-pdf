# Auditoria tecnica do Axiel PDF

Data da auditoria: 2026-06-09
Diretorio auditado: `E:\pdf\pdf_merger`
Repositorio de comparacao: `E:\projetos\brunoatson1\axiel-pdf`
Destino de publicacao: `https://github.com/brunoatson1/axiel-pdf`

## Resumo executivo

O Axiel PDF e um aplicativo desktop em Python e PyQt6 para combinar arquivos PDF localmente. A aplicacao organiza documentos, exibe preview da primeira pagina, permite reordenacao visual e executa o merge em worker separado.

Nesta atualizacao, a pasta local `E:\pdf\pdf_merger` foi comparada com a copia antiga do repositorio publicada no GitHub. O objetivo desta auditoria e registrar o que existe nesta base local, o que ela adiciona em relacao ao estado antigo e o que deve acompanhar a nova publicacao.

## Diferencas principais em relacao ao repositorio antigo

Comparando com `E:\projetos\brunoatson1\axiel-pdf`, esta pasta local traz:

- versao da aplicacao elevada de `1.0.2` para `1.0.3` na base recebida e promovida agora para `1.0.4`
- novo componente [ui/components/neural_background.py](ui/components/neural_background.py) com fundo animado da tela inicial
- atualizacao de [ui/components/startup_dialog.py](ui/components/startup_dialog.py) com animacoes de opacidade para os elementos de abertura
- atualizacao de [README.md](README.md) e [CHANGELOG.md](CHANGELOG.md) para posicionamento mais forte no GitHub
- inclusao de [AUDITORIA.md](AUDITORIA.md) e [AGENTS.md](AGENTS.md)
- uso dos screenshots atuais em formato `.jpeg` para os modais e previews recentes

## Estrutura real atual

```text
pdf_merger/
|-- main.py
|-- requirements.txt
|-- build.sh
|-- README.md
|-- CHANGELOG.md
|-- CONTRIBUTING.md
|-- ROADMAP.md
|-- SECURITY.md
|-- AUDITORIA.md
|-- AGENTS.md
|-- app/
|   |-- bootstrap.py
|   |-- config.py
|   |-- paths.py
|   `-- version.py
|-- core/
|   |-- pdf_engine.py
|   |-- pdf_item.py
|   `-- workers.py
|-- ui/
|   |-- main_window.py
|   |-- pdf_list.py
|   |-- preview_panel.py
|   `-- components/
|       |-- buttons.py
|       |-- neural_background.py
|       |-- pdf_preview_dialog.py
|       `-- startup_dialog.py
|-- modules/
|-- integrations/
|-- assets/
|-- axielhq/                  material auxiliar local
`-- axielhq-profile/          material auxiliar local
```

Observacoes:

- A pasta `.venv/` existe localmente apenas para execucao e nao faz parte do conteudo que deve ser publicado.
- As pastas `__pycache__/` sao artefatos locais do Python e nao fazem parte da arquitetura fonte.
- O arquivo `documento_combinado.pdf` existe no diretorio local e precisa de revisao antes da publicacao, porque pode ser apenas um artefato de uso do app.

## Stack identificada

Dependencias declaradas em `requirements.txt`:

- `PyQt6>=6.6.0`: interface desktop.
- `pymupdf>=1.23.0`: leitura de PDFs, contagem de paginas e renderizacao de thumbnails via `fitz`.
- `pikepdf>=8.0.0`: merge de PDFs via qpdf.

Ferramenta de build:

- `PyInstaller`, instalado pelo `build.sh`.

## Entrada da aplicacao

Arquivo: `main.py`

Responsabilidades:

- ajusta imports locais
- cria `QApplication`
- exibe o `StartupDialog`
- abre a `MainWindow`
- entra no loop de eventos com `app.exec()`

Fluxo:

```text
python main.py
  -> QApplication
  -> StartupDialog().exec()
  -> MainWindow()
  -> window.show()
  -> app.exec()
```

## Mudancas relevantes para a publicacao

### Interface

- A abertura agora usa fundo animado em estilo rede neural.
- Logo, subtitulo e botao `Entrar` passam por transicao de opacidade.
- A identidade visual da tela inicial fica mais forte para uso em vitrine e capturas.

### Documentacao

- O repositorio local traz documentacao mais completa do que a copia antiga.
- O `README.md` agora precisa explicar que esta pasta local substitui a base antiga publicada.
- O `CHANGELOG.md` deve registrar explicitamente a promocao desta pasta local para a nova versao.

### Material extra

- `axielhq/` e `axielhq-profile/` existem nesta pasta local como material auxiliar e nao precisam entrar no push desta versao do app.
- `documento_combinado.pdf` deve ser tratado com cuidado antes do push.

## Recomendacao para o GitHub

Para atualizar o repositorio remoto com seguranca:

1. publicar a versao `1.0.4` com data `2026-06-09`
2. levar junto a documentacao comparativa desta auditoria
3. revisar se `documento_combinado.pdf` deve mesmo permanecer versionado
4. confirmar que `.venv/` e caches continuam fora do commit

## Conclusao

O diretorio `E:\pdf\pdf_merger` esta mais completo do que a copia antiga do repositorio e deve ser tratado como a nova base de publicacao no perfil `brunoatson1`. A principal diferenca funcional visivel esta na tela inicial animada e nas transicoes de abertura; a principal diferenca de repositorio esta na documentacao expandida e no material auxiliar adicional.
