# Chatbot RAG Local — PI-V

Chatbot para consultar uma base de leis, decretos e emendas constitucionais em Markdown. O projeto usa RAG (*Retrieval-Augmented Generation*): recupera trechos dos documentos e os fornece a um modelo local para elaborar a resposta.

A interface exibe os trechos recuperados e seus arquivos de origem para permitir a conferência das respostas. O título e o logo permanecem fixos no topo durante a rolagem.

Após instalar as dependências e baixar os modelos, as consultas podem ser executadas localmente, sem conexão com a internet e sem uma API paga. O processamento utiliza os recursos do computador.

## Tecnologias

| Componente | Tecnologia |
| --- | --- |
| Linguagem | Python |
| Interface | Streamlit |
| Integração RAG | LangChain |
| Modelo de respostas | `qwen3:8b`, servido pelo Ollama com `ChatOllama` |
| Modelo de embeddings | `nomic-embed-text`, servido pelo Ollama |
| Índice vetorial | FAISS, salvo localmente em `faiss_index_md/` |
| Documentos | Arquivos `.md` codificados em UTF-8 |

## Requisitos

- Python **3.11 ou 3.12** recomendado para montar o ambiente.
- [Ollama](https://ollama.com/download) instalado e em execução.
- Espaço em disco para os modelos, as dependências e o índice.
- Memória RAM e, preferencialmente, uma GPU compatível com o Ollama. O desempenho depende do hardware, da quantidade de documentos e do contexto utilizado.
- Internet durante a instalação e o download inicial dos modelos.

O `qwen3:8b` disponibilizado no Ollama tem aproximadamente 5,2 GB para download. O consumo de memória durante a execução também inclui o contexto e outros recursos; não corresponde apenas ao tamanho do arquivo.

## Arquivos do projeto

| Caminho | Finalidade |
| --- | --- |
| `app.py` | Aplicação Streamlit |
| `documentos/` | Base de consulta com os arquivos `.md` |
| `logo.png` | Logo opcional, na mesma pasta do `app.py` |
| `requirements.txt` | Lista de dependências, quando mantida no repositório |
| `README.md` | Instruções de instalação e uso |
| `.gitignore` | Exclusões do controle de versão |
| `faiss_index_md/` | Índice criado automaticamente; não precisa acompanhar o repositório |

A pasta deve se chamar **`documentos`**, sem acento. Coloque os Markdown diretamente nela: a configuração atual não procura em subpastas nem lê PDFs. Mantenha este README e outros textos de instalação fora dessa pasta para que não sejam incorporados à base de consulta.

## Instalação no Windows

Baixe ou clone o repositório e abra um PowerShell na pasta que contém o `app.py`.

### 1. Criar e ativar o ambiente virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Se o projeto já possui um ambiente chamado `venv`, ative-o com ` .\venv\Scripts\Activate.ps1` e use esse nome nos passos correspondentes.

Se o PowerShell bloquear a ativação, não é necessário alterar a política de execução. Use diretamente o Python do ambiente:

```powershell
.\.venv\Scripts\python.exe -m pip install streamlit langchain-community langchain-core langchain-text-splitters langchain-ollama faiss-cpu
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Antes de executar a aplicação, também prepare os modelos e documentos conforme as próximas etapas.

### 2. Instalar as dependências

Com o ambiente ativado:

```powershell
python -m pip install -r requirements.txt
```

```

O pacote `langchain-ollama` é necessário para a integração atual de chat. A aplicação ainda utiliza `langchain-community` para os carregadores, o FAISS e a integração de embeddings; avisos de descontinuação podem aparecer no terminal. Esses avisos, isoladamente, não significam que houve erro de execução.

### 3. Baixar os modelos

Com o Ollama instalado:

```powershell
ollama pull qwen3:8b
ollama pull nomic-embed-text
ollama list
```

Os dois modelos devem aparecer na lista. O download é necessário apenas na preparação inicial ou quando houver uma troca de modelo.

Mantenha o aplicativo Ollama em execução. Se estiver usando somente a linha de comando e não houver um servidor ativo, execute `ollama serve` em outro terminal e deixe-o aberto.

### 4. Preparar os documentos e o logo

- Coloque os arquivos `.md` em `documentos/` e salve-os em UTF-8.
- Para exibir o logo, salve a imagem como `logo.png` ao lado do `app.py`.
- Se a imagem não existir, o aplicativo continua funcionando sem o logo.

### 5. Iniciar o chatbot

Execute na pasta do projeto, com o ambiente ativado:

```powershell
python -m streamlit run app.py
```

Abra o endereço exibido no terminal, normalmente [http://localhost:8501](http://localhost:8501). Para encerrar, pressione `Ctrl+C` no terminal da aplicação.

## Linux e macOS

Na pasta do projeto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install streamlit langchain-community langchain-core langchain-text-splitters langchain-ollama faiss-cpu
ollama pull qwen3:8b
ollama pull nomic-embed-text
python -m streamlit run app.py
```

O Ollama deve estar instalado e ativo. Prepare `documentos/` e o logo conforme as instruções acima.

## Primeira execução e índice local

Na ausência de `faiss_index_md/`, o aplicativo:

1. Lê os arquivos Markdown.
2. Divide os textos em trechos de até 1.500 caracteres, com sobreposição de 300 caracteres.
3. Gera embeddings usando `nomic-embed-text`.
4. Cria o índice FAISS e o salva em `faiss_index_md/`.

Essa etapa pode demorar vários minutos, dependendo da base e do computador. A interface mostra uma mensagem de vetorização, mas a versão atual não possui barra de progresso nem retomada parcial. O índice é salvo somente após a conclusão; interromper antes disso pode exigir repetir o processamento.

Nas execuções seguintes, o índice salvo é reutilizado. Cada pessoa que baixar o projeto sem o índice precisará realizar essa preparação uma vez em seu computador.

A primeira pergunta também pode demorar mais devido ao carregamento do Qwen na memória.

## Como consultar e conferir as respostas

Faça perguntas específicas e, quando possível, mencione a norma pelo tipo e número. Exemplos:

- “Segundo a Lei nº 18.189/2022, qual IQE deve ser usado no exercício de 2022 e por quê?”
- “Quais anos escolares são considerados nas avaliações mencionadas na Lei nº 15.922/2015?”
- “Na EC nº 108/2020, qual é a redação do art. 158 sobre os percentuais de distribuição?”
- “O que o Decreto Estadual nº 29.306/2008 determina sobre o envio de dados ao Ipece?”

A busca reconhece referências a leis, decretos e emendas constitucionais, inclusive a abreviação `EC`, e utiliza o nome dos arquivos para localizar a norma. Preserve nomes identificáveis, como `Lei_15922_2015.md`, `Emenda_Constitucional_108.md` e `decreto_estadual_29306_2008_md.md`. Sem uma referência reconhecida, a busca é feita na base geral.

Abaixo de cada resposta, abra **Trechos recuperados** para conferir o texto e sua origem. A aplicação mostra os mesmos trechos usados na montagem do contexto enviado ao modelo.

Quando uma norma citada não possui trechos encontrados, o aplicativo retorna uma mensagem de informação insuficiente sem chamar o modelo. Quando existem trechos, o prompt orienta o modelo a recusar perguntas sem respaldo; essa orientação não elimina a possibilidade de erros.

O histórico permanece na sessão do Streamlit, mas **não é enviado como memória de conversa ao modelo**. Faça cada pergunta de forma completa, repetindo a referência à norma quando necessário.

## Configuração atual do modelo

| Parâmetro | Valor |
| --- | --- |
| Modelo de resposta | `qwen3:8b` |
| Contexto solicitado | 8.192 tokens |
| Limite máximo de geração | 1.024 tokens |
| Modo thinking | Desativado (`reasoning=False`) |
| Temperatura | `0` |
| Embeddings | `nomic-embed-text` |

O limite de geração é um teto, não um tamanho obrigatório de resposta. As métricas de tokens exibidas na interface são estimativas baseadas nas palavras da pergunta e da resposta; não incluem todo o contexto e não equivalem à contagem real do Ollama. O custo exibido como R$ 0,00 representa a ausência de cobrança por chamada de API, não custos de energia ou equipamento.

## Atualizar a base de documentos

**Adicionar, alterar ou remover arquivos não atualiza automaticamente o índice existente.**

Para reconstruí-lo:

1. Encerre o Streamlit com `Ctrl+C`.
2. Atualize os Markdown em `documentos/`.
3. Renomeie ou remova apenas a pasta `faiss_index_md/`. Renomeá-la permite guardar o índice anterior como backup.
4. Inicie novamente o aplicativo. A base será processada outra vez.

Não exclua a pasta `documentos/`. A pasta antiga `faiss_index/`, usada na versão com PDFs, não é utilizada pelo código atual.

Trocar somente o modelo de resposta não exige reconstruir o índice. Trocar o modelo de embeddings ou a forma de divisão dos textos exige reconstrução para manter a base consistente.

## Solução de problemas

| Situação | O que conferir |
| --- | --- |
| `ModuleNotFoundError` | Ative o ambiente correto e instale as dependências com o mesmo `python` usado para iniciar o Streamlit. |
| Ollama não responde | Verifique se está ativo e se `ollama list` funciona. |
| Modelo não encontrado | Execute o `ollama pull` do modelo indicado no erro. |
| Nenhum Markdown encontrado | Confirme o diretório atual, a pasta `documentos/`, a extensão `.md`, o conteúdo dos arquivos e a codificação UTF-8. |
| Documento novo não aparece nas respostas | Reconstrua o índice após encerrar o aplicativo. |
| Logo não aparece | Confirme o nome `logo.png` e sua localização ao lado do `app.py`. |
| Resposta incorreta | Confira os trechos recuperados: a falha pode estar na recuperação ou na interpretação do modelo. |
| Erro de memória ou muita lentidão | Confira os modelos carregados com `ollama ps`, feche aplicações que consomem memória e avalie o contexto e o modelo configurados. |

Durante o processamento, `ollama ps` mostra quais modelos estão carregados e se foram alocados na CPU, GPU ou em ambas. Isso não é uma barra de progresso e não mede, por si só, a utilização instantânea da GPU.

## O que enviar ao GitHub

Versione `app.py`, os documentos públicos em Markdown, `logo.png`, o README, o arquivo de dependências e o `.gitignore`. Os modelos do Ollama, o ambiente virtual e os índices locais não precisam ser enviados.

Sugestão de `.gitignore`:

```gitignore
venv/
.venv/
faiss_index/
faiss_index_md/
__pycache__/
*.py[cod]
.env
.streamlit/secrets.toml
```

Um arquivo já rastreado pelo Git não deixa de ser rastreado apenas por ser adicionado ao `.gitignore`. Os índices ignorados também precisam ficar fora dos commits enviados.

## Limites e cuidados com a base

- As respostas dependem das versões dos documentos fornecidos; o chatbot não verifica atualizações de legislação na internet.
- Textos riscados em `~~texto~~`, fórmulas em LaTeX e marcadores de página são carregados como parte do texto. A interpretação pelo modelo deve ser conferida.
- Não trate a ausência de risco em um trecho como comprovação de vigência de uma norma.
- O FAISS é carregado com desserialização habilitada. Utilize índices gerados por você ou provenientes de uma fonte confiável.
- A aplicação é uma ferramenta de consulta e estudo. Informações importantes devem ser confrontadas com o documento de origem.

## Referências técnicas

- [Streamlit](https://docs.streamlit.io/)
- [Ollama](https://docs.ollama.com/)
- [Qwen3:8b no Ollama](https://ollama.com/library/qwen3:8b)
- [LangChain](https://docs.langchain.com/)
- [Integração ChatOllama](https://docs.langchain.com/oss/python/integrations/chat/ollama)
