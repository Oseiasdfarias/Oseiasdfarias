<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/banner-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/banner-light.svg?v=5"><img alt="Oséias Farias, Agentic AI Engineer. Agentic AI and AI architecture, built on ML engineering." src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/banner-dark.svg?v=5" width="100%"></picture>

</div>

<br>

I design and build agentic AI systems for production: agents that use tools, retrieve knowledge and remember context, with security, identity and personal data handled in the architecture, not in the prompt. Machine learning and MLOps are the foundation those agents stand on. I come from electrical engineering and industrial maintenance, so I care about the whole system around the model.

**Agentic AI Engineer** · AI architecture · ML engineering · Brazil · open to remote roles · [Portfolio](https://oseiasdfarias.github.io) · [CV (EN)](https://oseiasdfarias.github.io/Oseias_Farias_CV_EN.pdf) · [CV (PT)](https://oseiasdfarias.github.io/Oseias_Farias_CV_PT.pdf) · [LinkedIn](https://www.linkedin.com/in/oseiasfarias/)

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/neural-dark.gif?v=1"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/neural-light.gif?v=1"><img alt="A real neural network (64 → 16 → 12 → 10 neurons, 95% test accuracy) recognizing a handwritten digit: the 8×8 image goes in, the neurons light up and the output shows the answer" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/neural-dark.gif?v=1" width="72%"></picture><br><sub>A real neural network recognizing handwritten digits (64 → 16 → 12 → 10, 95% test accuracy), from my <a href="https://oseiasdfarias.github.io">portfolio</a>.</sub></p>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-highlights-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-highlights-light.svg?v=5"><img alt="Highlights" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-highlights-dark.svg?v=5" width="100%"></picture>

| **AWS** | **−76%** | **1st author** | **Top 5%** |
|:--|:--|:--|:--|
| [Agentic AI Demonstrated](https://www.credly.com/badges/1cd036e5-8cf8-4c43-a3c3-11c70eb1bf9b) microcredential: agents on Amazon Bedrock and Bedrock Guardrails | LLM calls with the RAG case memory in the UFABC · AFOSR research | of two papers at CBA 2026, the Brazilian Automation Conference | in Tractian's ML Engineering hiring process, up to the final stage |

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-experience-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-experience-light.svg?v=5"><img alt="Experience" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-experience-dark.svg?v=5" width="100%"></picture>

- **AI Engineer & Researcher · UFABC** (Apr 2025 – present), in a project funded by the U.S. Air Force Office of Scientific Research (AFOSR): a supervisor where **LLM agents** (CrewAI) close the loop with a power converter behind a deterministic safety gate. I built the **RAG-style case memory** (PostgreSQL + pgvector), which retrieves similar faults and reuses validated recipes (−76% LLM calls), and the **Simulink plant** in software/hardware-in-the-loop with its fault detection (**unscented Kalman filter**, CUSUM). A journal paper on the architecture is in preparation.

<details>
<summary><b>UFABC supervisor architecture, end to end</b> (the parts I built have a thick border)</summary>

```mermaid
flowchart TB
  subgraph PLANT["1 · Plant: MATLAB / Simulink, SIL and HIL"]
    direction LR
    SIM["Buck converter model<br/>and controller"] <-->|ZeroMQ| FDI["Fault detection and isolation<br/>unscented Kalman filter, CUSUM<br/>Python port, numerical parity"]
    FDI <-->|ZeroMQ| GW["Plant gateway"]
  end

  subgraph BUS["2 · Messaging"]
    direction LR
    TC["Supervisor gateway<br/>SQLite and Redis"] --> EVT["Event detector<br/>fault event, pre and post windows"]
  end

  subgraph FLOW["3 · Supervisor: CrewAI Flow"]
    direction TB
    MEM(["Case memory check<br/>reuse · adapt · explore · full"])
    subgraph CREWS["LLM crews"]
      direction LR
      OBS["observation"] --> ANA["analysis"] --> DIA["diagnosis"] --> RD["recipe_design<br/>structured output"]
    end
    CR["case_review crew<br/>gray zone"]
    GATE["Deterministic safety gate<br/>gain design, robustness checks"]
    JUDGE["recipe_evaluation crew<br/>and deterministic judge"]
    MEM -->|miss| OBS
    MEM -.->|unsure| CR
    MEM -->|close case| GATE
    CR --> GATE
    RD --> GATE
  end

  DB[("4 · RAG case memory<br/>PostgreSQL and pgvector")]

  GW -->|MQTT: states and faults| TC
  EVT --> MEM
  GATE -->|MQTT: recipe, bumpless swap| GW
  GW -->|post-fault window| JUDGE
  JUDGE -->|retain verified case| DB
  DB -->|similar cases| MEM

  classDef mine stroke:#87867f,stroke-width:3px
  class SIM,FDI,GW,MEM,CR,DB mine
```

With the memory on, a paired campaign used **76% fewer LLM calls** and delivered the recipe about 0.4 s sooner in plant time.
</details>

- **Agentic architecture · [Secure Agentic Supply Chain](https://github.com/Oseiasdfarias/secure-agentic-supply-chain)** ([docs](https://oseiasdfarias.github.io/secure-agentic-supply-chain/)): the six challenges of the AWS Agentic AI lab rebuilt locally, with an orchestrator and a specialist, tools over **MCP**, delegation over **A2A**, RAG and memory shaped like **Bedrock AgentCore**, plus Bedrock-style guardrails, personal data pseudonymized before the model (LGPD), an OAuth2 scope per tool and a network with no route out. Every threat has an attack test.
- **Founder & Lead Engineer · [Otensor](https://docs.otensor.com.br)** (Jun 2026 – present): an IoT automation platform that connects ESP32 and Raspberry Pi devices to a real-time dashboard and an event-driven automation engine on AWS.
- **Backend & AI Developer · Verzel** (Dec 2025 – Jun 2026): voice AI and multi-tenant integrations for Lunella, an AI agent platform (Java/Quarkus, Vue.js, GraphQL, AWS serverless).
- **Education:** M.Sc. in Electrical and Information Engineering at UFABC (expected 2027); M.Sc. in Applied Computing at UFPA (2025–2027); B.Sc. in Electrical Engineering at UFPA (2024).

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-projects-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-projects-light.svg?v=5"><img alt="Featured projects" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-projects-dark.svg?v=5" width="100%"></picture>

<p align="center">
<a href="https://github.com/Oseiasdfarias/secure-agentic-supply-chain"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-secure-agentic-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-secure-agentic-light.svg?v=5"><img alt="secure-agentic-supply-chain: AI agents with security and LGPD" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-secure-agentic-dark.svg?v=5" width="49%"></picture></a>
<a href="https://github.com/Oseiasdfarias/realtime-fraud-detection"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-fraud-detection-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-fraud-detection-light.svg?v=5"><img alt="realtime-fraud-detection: event-driven fraud decisions in milliseconds" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-fraud-detection-dark.svg?v=5" width="49%"></picture></a>
<a href="https://github.com/Oseiasdfarias/rastro-agent"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-rastro-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-rastro-light.svg?v=5"><img alt="rastro: complaint-to-root-cause AI agent" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-rastro-dark.svg?v=5" width="49%"></picture></a>
<a href="https://github.com/Oseiasdfarias/youfy"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-youfy-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-youfy-light.svg?v=5"><img alt="youfy: MLOps lab built around music" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/card-youfy-dark.svg?v=5" width="49%"></picture></a>
</p>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-stack-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-stack-light.svg?v=5"><img alt="Tech stack" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-stack-dark.svg?v=5" width="100%"></picture>

**Agentic AI**<br>
<img alt="MCP" src="https://img.shields.io/badge/MCP-141413?style=flat-square&logo=modelcontextprotocol&logoColor=white&labelColor=141413"> <img alt="A2A" src="https://img.shields.io/badge/A2A-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="Strands Agents" src="https://img.shields.io/badge/Strands%20Agents-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="LangGraph" src="https://img.shields.io/badge/LangGraph-141413?style=flat-square&logo=langgraph&logoColor=white&labelColor=141413"> <img alt="CrewAI" src="https://img.shields.io/badge/CrewAI-141413?style=flat-square&logo=crewai&logoColor=white&labelColor=141413"> <img alt="LangChain" src="https://img.shields.io/badge/LangChain-141413?style=flat-square&logo=langchain&logoColor=white&labelColor=141413"> <img alt="Bedrock AgentCore" src="https://img.shields.io/badge/Bedrock%20AgentCore-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="Claude" src="https://img.shields.io/badge/Claude-141413?style=flat-square&logo=claude&logoColor=white&labelColor=141413"> <img alt="OpenAI API" src="https://img.shields.io/badge/OpenAI%20API-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="Ollama" src="https://img.shields.io/badge/Ollama-141413?style=flat-square&logo=ollama&logoColor=white&labelColor=141413">

**ML & MLOps**<br>
<img alt="Python" src="https://img.shields.io/badge/Python-141413?style=flat-square&logo=python&logoColor=white&labelColor=141413"> <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-141413?style=flat-square&logo=pytorch&logoColor=white&labelColor=141413"> <img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-141413?style=flat-square&logo=tensorflow&logoColor=white&labelColor=141413"> <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-141413?style=flat-square&logo=scikitlearn&logoColor=white&labelColor=141413"> <img alt="MLflow" src="https://img.shields.io/badge/MLflow-141413?style=flat-square&logo=mlflow&logoColor=white&labelColor=141413"> <img alt="DVC" src="https://img.shields.io/badge/DVC-141413?style=flat-square&logo=dvc&logoColor=white&labelColor=141413">

**Cloud & back end**<br>
<img alt="AWS" src="https://img.shields.io/badge/AWS-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="AWS Lambda" src="https://img.shields.io/badge/AWS%20Lambda-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="Terraform" src="https://img.shields.io/badge/Terraform-141413?style=flat-square&logo=terraform&logoColor=white&labelColor=141413"> <img alt="Docker" src="https://img.shields.io/badge/Docker-141413?style=flat-square&logo=docker&logoColor=white&labelColor=141413"> <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-141413?style=flat-square&logo=fastapi&logoColor=white&labelColor=141413"> <img alt="Quarkus" src="https://img.shields.io/badge/Quarkus-141413?style=flat-square&logo=quarkus&logoColor=white&labelColor=141413"> <img alt="GraphQL" src="https://img.shields.io/badge/GraphQL-141413?style=flat-square&logo=graphql&logoColor=white&labelColor=141413"> <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-141413?style=flat-square&logo=postgresql&logoColor=white&labelColor=141413"> <img alt="Redis" src="https://img.shields.io/badge/Redis-141413?style=flat-square&logo=redis&logoColor=white&labelColor=141413"> <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-141413?style=flat-square&logo=githubactions&logoColor=white&labelColor=141413">

**Physical systems**<br>
<img alt="MATLAB / Simulink" src="https://img.shields.io/badge/MATLAB%20/%20Simulink-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="ZeroMQ" src="https://img.shields.io/badge/ZeroMQ-141413?style=flat-square&logoColor=white&labelColor=141413"> <img alt="Raspberry Pi" src="https://img.shields.io/badge/Raspberry%20Pi-141413?style=flat-square&logo=raspberrypi&logoColor=white&labelColor=141413"> <img alt="Espressif ESP32" src="https://img.shields.io/badge/Espressif%20ESP32-141413?style=flat-square&logo=espressif&logoColor=white&labelColor=141413"> <img alt="MQTT" src="https://img.shields.io/badge/MQTT-141413?style=flat-square&logo=mqtt&logoColor=white&labelColor=141413">

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-research-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-research-light.svg?v=5"><img alt="Research and publications" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-research-dark.svg?v=5" width="100%"></picture>

- **Farias, O. D.**, Estrada Martínez, E., Lescano, J. C. O. S., Potts, A. S. *Supervisão Adaptativa de Conversor Buck por Sistema Multiagente com Ciclo Percepção-Raciocínio-Ação e Reconfiguração Autônoma de Controladores*. Brazilian Conference on Automation (CBA), 2026. **Presented.**
- **Farias, O. D.**, Teixeira, R. B. *FCS-MPC com ARX Adaptativo via RLS para Controle P-Q Robusto a Variações Paramétricas em Inversores Trifásicos Conectados à Rede*. Brazilian Conference on Automation (CBA), 2026. **Presented.**
- Cota, Y. O., **Farias, O. D.**, Teixeira, R. B., Bayma, R. S. *Explorando o potencial do Laboratório Virtual de Controle de Sistemas com VPython no ensino de Engenharia*. COBENGE, 2023.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-teaching-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-teaching-light.svg?v=5"><img alt="Teaching and writing" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-teaching-dark.svg?v=5" width="100%"></picture>

- **Udemy:** 2 Python courses for beginners, 2,100+ students.
- **YouTube:** [@otensor](https://youtube.com/@otensor), 1.7k subscribers.
- **Medium:** a 16-article series on MLOps, model serving, RAG and AI observability ([@oseiasfarias](https://medium.com/@oseiasfarias)).

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-connect-dark.svg?v=5"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-connect-light.svg?v=5"><img alt="Connect" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/develop/assets/section-connect-dark.svg?v=5" width="100%"></picture>

<p align="center">
<a href="https://oseiasdfarias.github.io"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-141413?style=flat-square&logo=googlechrome&logoColor=white&labelColor=141413"></a> <a href="https://www.linkedin.com/in/oseiasfarias/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-141413?style=flat-square&logoColor=white&labelColor=141413"></a> <a href="https://medium.com/@oseiasfarias"><img alt="Medium" src="https://img.shields.io/badge/Medium-141413?style=flat-square&logo=medium&logoColor=white&labelColor=141413"></a> <a href="https://youtube.com/@otensor"><img alt="YouTube" src="https://img.shields.io/badge/YouTube-141413?style=flat-square&logo=youtube&logoColor=white&labelColor=141413"></a> <a href="https://orcid.org/0009-0005-4960-0271"><img alt="ORCID" src="https://img.shields.io/badge/ORCID-141413?style=flat-square&logo=orcid&logoColor=white&labelColor=141413"></a> <a href="mailto:oseias.dfarias@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-141413?style=flat-square&logo=gmail&logoColor=white&labelColor=141413"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/output/snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/output/snake-light.svg">
    <img alt="Contribution graph animation" src="https://raw.githubusercontent.com/Oseiasdfarias/Oseiasdfarias/output/snake-dark.svg">
  </picture>
</p>
