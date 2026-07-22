# 🤖 IA Analytics Assistant

Transformando perguntas de negócio em análises inteligentes utilizando Inteligência Artificial.

---

## 📑 Sumário

- [📊 Visão do Produto](#-visão-do-produto)
- [📌 O Problema](#-o-problema)
- [💡 A Solução](#-a-solução)
- [🎥 Demonstração](#-demonstração)
- [✨ Principais Funcionalidades](#-principais-funcionalidades)
- [🏗️ Arquitetura da Solução](#️-arquitetura-da-solução)
- [🛠️ Tecnologias Utilizadas](#️-tecnologias-utilizadas)
- [📂 Organização do Projeto](#-organização-do-projeto)
- [🗺️ Roadmap](#️-roadmap)
- [👩‍💻 Sobre o Projeto](#-sobre-o-projeto)

---

## 📊 Visão do Produto

O **IA Analytics Assistant** é um assistente analítico desenvolvido para transformar perguntas de negócio em análises executivas utilizando Inteligência Artificial.

A solução integra **Python**, **SQL Server**, **OpenAI**, **Function Calling** e **Streamlit**, permitindo consultar indicadores em linguagem natural e gerar análises executivas automatizadas sobre desempenho financeiro, comercial e satisfação de clientes.

O projeto demonstra como **Analytics**, **Inteligência Artificial Generativa** e **Data Warehouse** podem atuar em conjunto para apoiar a tomada de decisão de forma mais rápida, acessível e orientada por dados.

---

## 📌 O Problema

O problema das empresas nem sempre é a falta de dados, mas a dificuldade em transformá-los rapidamente em decisões.

Organizações investem em **Data Warehouses**, dashboards e indicadores para apoiar o negócio. No entanto, responder perguntas do dia a dia ainda pode exigir consultas SQL, navegação por diferentes relatórios ou o apoio das equipes de BI e Analytics.

Perguntas como:

- Qual foi o faturamento no último mês?
- Como está o desempenho comercial?
- Houve mudanças na satisfação dos clientes?
- Quais indicadores merecem atenção?

Embora os dados já estejam disponíveis, obter respostas claras, contextualizadas e orientadas ao negócio nem sempre é um processo simples.

Foi justamente esse desafio que motivou o desenvolvimento do **IA Analytics Assistant**.

---

## 💡 A Solução

O **IA Analytics Assistant** foi desenvolvido para aproximar gestores dos dados por meio de uma experiência conversacional.

Em vez de depender de consultas SQL ou navegar por diferentes dashboards, o usuário realiza perguntas em linguagem natural, como faria em uma conversa.

A partir dessa interação, o assistente:

- 🧠 interpreta a intenção da pergunta;
- ⚙️ seleciona automaticamente a função adequada (*Function Calling*);
- 🗄️ consulta o Data Warehouse;
- 📊 recupera os indicadores solicitados;
- 🤖 utiliza Inteligência Artificial para gerar uma análise contextualizada e orientada ao negócio.

Dessa forma, o sistema transforma dados estruturados em respostas claras, objetivas e acionáveis, reduzindo a distância entre a informação disponível e a tomada de decisão.

---

## 🎥 Demonstração

Imagine um gestor que precisa entender rapidamente o desempenho do negócio.

Em vez de abrir diferentes dashboards ou solicitar uma consulta ao time de dados, ele pode simplesmente fazer uma pergunta em linguagem natural.

### Pergunta

> Faça uma análise financeira de março de 2018.

⬇️

O **IA Analytics Assistant**:

- interpreta a intenção da pergunta;
- identifica automaticamente a função responsável pela análise financeira;
- consulta o Data Warehouse;
- recupera os indicadores do período;
- gera uma análise executiva utilizando Inteligência Artificial.

⬇️

### Resposta

> **Resposta gerada**

```text
Em março de 2018, o faturamento foi de R$ 942.488,41, distribuído em 6.865 pedidos, resultando em um ticket médio de R$ 137,29.

O desempenho indica um volume consistente de vendas e sugere estabilidade na geração de receita durante o período analisado.
```

<p align="center">
  <img src="assets/analise_financeira.png" width="900">
</p>

<p align="center">
<i>Figura 1 - Exemplo de análise financeira gerada pelo IA Analytics Assistant.</i>
</p>

---

## ✨ Principais Funcionalidades

- ✅ **Linguagem Natural**
  - Consulte indicadores de negócio sem escrever SQL.

- ✅ **Function Calling**
  - Seleção automática da função responsável por responder cada pergunta.

- ✅ **Integração com SQL Server**
  - Consulta direta ao Data Warehouse.

- ✅ **Indicadores de Negócio**
  - Análises financeiras, comerciais e de satisfação.

- ✅ **Geração de Análises**
  - Respostas contextualizadas utilizando Inteligência Artificial.

- ✅ **Interface Conversacional**
  - Aplicação desenvolvida em Streamlit.

- ✅ **Arquitetura Escalável**
  - Preparada para evoluir para um Analytics Agent com memória, planejamento e governança.

---

## 🏗️ Arquitetura da Solução

O **IA Analytics Assistant** foi desenvolvido utilizando uma arquitetura modular, na qual cada componente possui uma responsabilidade específica. Essa organização facilita a manutenção do código, a evolução da solução e a inclusão de novas funcionalidades.

O fluxo abaixo apresenta o funcionamento da aplicação desde a interação do usuário até a geração da resposta.

<p align="center">
  <img src="assets/fluxo.png" width="220">
</p>

### 🧩 Componentes da Arquitetura

| Componente | Responsabilidade |
| :---------- | :--------------- |
| 👤 **Interface (Streamlit)** | Recebe a pergunta do usuário e apresenta a resposta. |
| 🧠 **OpenAI Responses API** | Interpreta a intenção da pergunta e coordena a geração da resposta. |
| 📝 **Prompts Especializados** | Adaptam o comportamento da IA conforme o tipo de análise. |
| ⚙️ **Function Calling** | Seleciona automaticamente a função responsável pela consulta. |
| 🐍 **Funções Python** | Executam a lógica de negócio e consultam o banco de dados. |
| 🗄️ **SQL Server / Data Warehouse** | Armazena os dados estruturados utilizados nas análises. |
| 🤖 **Inteligência Artificial** | Gera respostas contextualizadas com base nos dados recuperados. |

### 📐 Decisões de Arquitetura

- ✅ Separação entre interface, regras de negócio e acesso aos dados.
- ✅ Utilização de **Function Calling** para desacoplar a IA das consultas ao banco de dados.
- ✅ Organização das instruções da IA por meio de prompts especializados para cada tipo de análise.
- ✅ Estrutura modular, facilitando a inclusão de novos indicadores e funcionalidades.
- ✅ Arquitetura preparada para evoluir futuramente para um **Analytics Agent**, incorporando memória, planejamento e governança.

---

## 🛠️ Tecnologias Utilizadas

O **IA Analytics Assistant** foi desenvolvido utilizando tecnologias voltadas para engenharia de dados, desenvolvimento de aplicações e Inteligência Artificial.

| Categoria | Tecnologia |
| --------------------------- | -------------------- |
| **Linguagem** | Python |
| **Banco de Dados** | SQL Server |
| **IA Generativa** | OpenAI Responses API |
| **Interface** | Streamlit |
| **Manipulação de Dados** | Pandas |
| **Conectividade** | PyODBC |
| **Versionamento** | Git e GitHub |

---

## 📂 Organização do Projeto

O projeto foi organizado em módulos para separar cada etapa do desenvolvimento, desde a documentação inicial até a apresentação final da solução.

| Pasta | Objetivo |
|-------|----------|
| 📁 01_Documentacao | Documentos de visão, guias e evolução do projeto. |
| 📁 02_Dados_Brutos | Base de dados utilizada durante o desenvolvimento. |
| 📁 03_SQL | Scripts de criação do Data Warehouse e consultas SQL. |
| 📁 04_Python | Código-fonte da aplicação e lógica do assistente. |
| 📁 05_PowerBI | Dashboards e análises visuais. |
| 📁 06_Arquitetura | Diagramas e documentação técnica da solução. |
| 📁 07_Apresentacao | README, imagens, GIFs e materiais de apresentação. |

---

## 🗺️ Roadmap

### ✅ MVP Atual

- Interface conversacional
- Function Calling
- Integração com SQL Server
- Análises Financeiras
- Análises Comerciais
- Análises de Satisfação
- Streamlit

### 🚀 Evolução Planejada

- Memória Conversacional
- Planner
- Reviewer
- Aprendizado Contínuo
- Governança
- Analytics Agent

---

## 👩‍💻 Sobre o Projeto

O **IA Analytics Assistant** representa a consolidação da minha jornada em **Data Analytics** e **Inteligência Artificial Aplicada**, reunindo conhecimentos em engenharia de dados, análise de negócios e IA generativa em uma solução única.

Mais do que um projeto técnico, este assistente demonstra como tecnologias modernas podem aproximar gestores dos dados e tornar a tomada de decisão mais rápida, acessível e orientada por informações.

**Tecnologias:** Python • SQL Server • Streamlit • OpenAI • Pandas

**Autora:** Lucilene Martins Mion

**LinkedIn:** [(link)](https://www.linkedin.com/in/lucilene-m-86569056)

**GitHub:** [(link)](github.com/LuMMion)