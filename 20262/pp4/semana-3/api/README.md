# Sistema de Enquetes — API REST (Flask) + Cliente (`requests`)

Projeto prático desenvolvido na **Semana 3** da disciplina **PP4 (2026.2)** para exercitar a comunicação **Cliente-Servidor** via HTTP/JSON utilizando **Python**, **Flask** e **requests**.

---

## Estrutura do Projeto

```text
api/
├── servidor.py       # API REST em Flask (armazenamento em memória)
├── cliente.py        # Cliente CLI em Python consumindo a API com requests
├── requirements.txt  # Dependências Python do projeto (Flask e requests)
├── .gitignore        # Arquivos ignorados pelo Git (.venv, __pycache__, etc.)
└── README.md         # Este guia
```

Atualmente, o projeto já vem com a listagem de enquetes (`GET /enquetes`) implementada tanto no servidor quanto no cliente como exemplo de referência. As demais funcionalidades devem ser implementadas seguindo as especificações abaixo.

---

## Como Rodar o Projeto

### Pré-requisitos
- **Python 3.10+** instalado.

### 1. Clonar o repositório e entrar na pasta do projeto

```bash
git clone https://github.com/renanfelipedev/unifan.git
cd unifan/20262/pp4/semana-3/api
```

### 2. Criar e ativar o ambiente virtual

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> Caso utilize o **CMD** do Windows, ative com `.venv\Scripts\activate.bat`.

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar o servidor e o cliente

Abra **dois terminais** na pasta `20262/pp4/semana-3/api` (ambos com o `.venv` ativado):

**Terminal 1 — Iniciar a API (Servidor):**
```bash
python servidor.py
```
O servidor ficará disponível em `http://127.0.0.1:5000`.

**Terminal 2 — Iniciar o Cliente CLI:**
```bash
python cliente.py
```

---

## O que Deve Ser Feito

### Visão Geral dos Endpoints

| Método | Rota | Status Atual | Descrição |
| :---: | :--- | :---: | :--- |
| `GET` | `/enquetes` | Pronto | Lista todas as enquetes cadastradas |
| `POST` | `/enquetes` | **A fazer** | Cria uma nova enquete |
| `POST` | `/enquetes/<id>/votar` | **A fazer** | Registra um voto (`sim` ou `nao`) em uma enquete |
| `GET` | `/enquetes/<id>/resultado` | **A fazer** | Retorna a apuração de votos de uma enquete |

---

### Parte 1 — Implementar no `servidor.py`

#### 1. `POST /enquetes` — `criar_enquete()`
- Ler o corpo JSON da requisição com `request.get_json()`.
- Validar se o campo `"pergunta"` foi enviado e não está vazio; caso contrário, retornar erro com status **`400 Bad Request`**.
- Criar a nova enquete usando `proximo_id` com `"sim": 0` e `"nao": 0`, armazená-la no dicionário `enquetes` e incrementar `proximo_id` (`global proximo_id`).
- Retornar a enquete criada em JSON com status **`201 Created`**.

Exemplo de entrada (`POST /enquetes`):
```json
{
  "pergunta": "Devemos usar FastAPI na próxima aula?"
}
```

#### 2. `POST /enquetes/<int:enquete_id>/votar` — `votar(enquete_id)`
- Verificar se `enquete_id` existe em `enquetes`; se não existir, retornar erro com status **`404 Not Found`**.
- Ler o campo `"voto"` do JSON enviado e validar se o valor é `"sim"` ou `"nao"`; se for inválido, retornar erro com status **`400 Bad Request`**.
- Incrementar o contador correspondente (`"sim"` ou `"nao"`) na enquete.
- Retornar a enquete atualizada (ou mensagem de confirmação) em JSON com status **`200 OK`**.

Exemplo de entrada (`POST /enquetes/1/votar`):
```json
{
  "voto": "sim"
}
```

#### 3. `GET /enquetes/<int:enquete_id>/resultado` — `resultado(enquete_id)`
- Verificar se `enquete_id` existe em `enquetes`; se não existir, retornar erro com status **`404 Not Found`**.
- Calcular o `total` de votos (`sim + nao`) e, opcionalmente, os percentuais de `"sim"` e `"nao"` (lembrando de tratar o caso `total == 0` para evitar divisão por zero).
- Retornar o resultado em JSON com status **`200 OK`**.

Exemplo de saída (`GET /enquetes/1/resultado`):
```json
{
  "id": 1,
  "pergunta": "Devemos adotar Python no próximo projeto?",
  "sim": 3,
  "nao": 1,
  "total": 4,
  "percentual_sim": 75.0,
  "percentual_nao": 25.0
}
```

---

### Parte 2 — Implementar no `cliente.py`

#### 1. `criar_enquete()`
- Solicitar a pergunta ao usuário via `input()`.
- Enviar uma requisição `requests.post(f"{BASE_URL}/enquetes", json={"pergunta": pergunta})`.
- Se retornar `201`, exibir os dados da enquete criada; caso contrário, exibir a mensagem de erro retornada pela API.

#### 2. `votar()`
- Solicitar o ID da enquete e a opção de voto (`sim` ou `nao`).
- Tratar entradas inválidas (por exemplo, ID que não seja número inteiro).
- Enviar `requests.post(f"{BASE_URL}/enquetes/{enquete_id}/votar", json={"voto": voto})`.
- Exibir confirmação se retornar `200`, ou mostrar a mensagem de erro da API (`400` / `404`).

#### 3. `resultado()`
- Solicitar o ID da enquete.
- Enviar `requests.get(f"{BASE_URL}/enquetes/{enquete_id}/resultado")`.
- Se retornar `200`, exibir a apuração formatada no terminal (pergunta, votos `Sim`, votos `Não`, total e percentuais); se retornar `404`, informar que a enquete não foi encontrada.

---

## Cenários Recomendados para Teste

Além de testar pelo `cliente.py`, vale validar a API usando `curl`, Insomnia ou Postman nos seguintes casos:

- Criar uma enquete válida (`201`) e confirmar que ela aparece em `GET /enquetes`;
- Tentar criar uma enquete com pergunta vazia ou sem o campo `"pergunta"` (`400`);
- Votar `"sim"` e `"nao"` em uma enquete existente (`200`);
- Tentar votar com valor inválido, como `"talvez"` (`400`);
- Tentar votar ou consultar resultado de um ID inexistente, como `999` (`404`);
- Consultar o resultado de uma enquete que ainda tenha `0` votos (sem erro de divisão por zero).
