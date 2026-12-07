# Códigos de Aula — UNIFAN

Repositório oficial para concentrar os códigos, exemplos práticos, APIs e projetos desenvolvidos em sala de aula pelo **Prof. Renan Felipe Brito Dantas** na **UNIFAN**.

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/renanfelipedev)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/renanfbdantas/)
[![Gmail](https://img.shields.io/badge/E--mail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:renan.fb.dantas@gmail.com)

---

## Sobre o Repositório

Este espaço foi criado para facilitar o acompanhamento das aulas pelos estudantes. Todo o código construído ao vivo em laboratório ou sala de aula é versionado aqui, permitindo que você revise os conceitos, reproduza os exemplos no seu computador e acompanhe a evolução dos projetos ao longo do semestre.

---

## Sobre o Docente

**Prof. Renan Felipe Brito Dantas**

- Docente no curso de **Engenharia de Software** na **UNIFAN**.
- **Analista de Tecnologia da Informação** na Secretaria de Tecnologia da Informação (STI / Diretoria de Sistemas de Informação) da **UNIVASF** (Universidade Federal do Vale do São Francisco).
- **Desenvolvedor Fullstack** com experiência em Python, PHP/Laravel, JavaScript/TypeScript, Node.js, React, Next.js, Vue e React Native.
- Pesquisador com publicações nas áreas de tecnologias educacionais, gestão acadêmica e desenvolvimento de software.

---

## Organização do Repositório

Os materiais são organizados de forma hierárquica seguindo o padrão:

```text
<semestre>/<disciplina-ou-projeto>/<semana-ou-tema>/<codigo>
```

### Estrutura Atual

```text
unifan/
├── 20262/                  # Semestre letivo 2026.2
│   └── pp4/                # Projeto Profissional PP4
│       └── semana-3/       # Conteúdos da Semana 3
│           └── api/        # Exemplo prático de API em Python (Flask)
└── README.md
```

### Índice de Semestres e Disciplinas

| Semestre | Disciplina | Pasta | Conteúdos |
| :---: | :--- | :--- | :--- |
| `2026.2` | `PP4` | [`20262/pp4/`](./20262/pp4/) | [`semana-3/api`](./20262/pp4/semana-3/api/) |

> **Dica:** A cada nova aula ou semana, novas pastas serão adicionadas seguindo o mesmo padrão.

---

## Como Utilizar este Repositório

### 1. Clonar o repositório pela primeira vez

No terminal, execute:

```bash
git clone https://github.com/renanfelipedev/unifan.git
cd unifan
```

### 2. Atualizar com os códigos das novas aulas

Sempre que houver novos códigos após uma aula, atualize sua cópia local:

```bash
git pull origin main
```

> **Atenção:** Se você quiser modificar os arquivos para fazer seus próprios testes e experimentos, recomenda-se criar uma branch própria (`git checkout -b meus-estudos`) ou copiar a pasta do exercício para outro diretório, evitando conflitos ao executar `git pull`.

### 3. Executando os projetos

Cada pasta de aula pode utilizar tecnologias diferentes (Python, Node.js, PHP, etc.). Quando um exemplo exigir configuração específica, consulte o `README.md` ou os arquivos de dependências dentro da própria pasta do projeto.

Para projetos em **Python** (ex.: APIs com Flask), o fluxo padrão é:

```bash
# Entre na pasta do projeto desejado
cd 20262/pp4/semana-3/api

# Crie e ative o ambiente virtual
python3 -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows (PowerShell/CMD)

# Instale as dependências (quando houver requirements.txt)
pip install -r requirements.txt
```

---

## Recomendações de Estudo

1. **Reproduza o código digitando:** evite apenas copiar e colar; digitar e testar ajuda a fixar a sintaxe e o raciocínio lógico.
2. **Experimente e quebre o código:** altere rotas, parâmetros e estruturas para observar como a aplicação se comporta e como tratar erros.
3. **Pratique Git no dia a dia:** use este repositório também como referência para manter seus próprios projetos versionados e bem documentados.

---

## Dúvidas e Contato

Ficou com alguma dúvida sobre os códigos das aulas ou sobre como executar algum projeto?

- Converse durante as aulas ou horários de atendimento;
- Envie um e-mail para [renan.fb.dantas@gmail.com](mailto:renan.fb.dantas@gmail.com);
- Conecte-se pelo [LinkedIn](https://www.linkedin.com/in/renanfbdantas/) ou acompanhe outros projetos didáticos no [GitHub](https://github.com/renanfelipedev).
