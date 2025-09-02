# 📝 Lista Compartilhada - Aplicação Full Stack

> **⚠️ Documentação gerada por IA** - Esta documentação foi criada com assistência de Inteligência Artificial para fornecer informações completas sobre a aplicação full stack com autenticação, gerenciamento de itens e histórico de atividades.

## 🎯 Objetivo

Criar uma aplicação simples onde múltiplos usuários possam adicionar, editar e remover itens de uma lista compartilhada em tempo real, com sistema de autenticação e histórico de atividades.

## ✨ Funcionalidades Implementadas

### 🔐 Autenticação

- **Registro de usuários** com validação de dados
- **Login seguro** com JWT (JSON Web Tokens)
- **Proteção de rotas** - apenas usuários autenticados podem acessar
- **Mensagens de erro amigáveis** para validação

### 📋 Gerenciamento de Itens

- **Criar itens** com título, descrição e prioridade
- **Editar itens** existentes
- **Excluir itens** com confirmação
- **Marcar como concluído** / desmarcar
- **Filtros** por prioridade e status
- **Lista compartilhada** entre todos os usuários

### 📊 Histórico de Atividades

- **Registro completo** de todas as ações
- **Rastreamento** de quem fez cada alteração
- **Timestamps** de quando cada ação ocorreu
- **Visualização** do histórico de atividades

### 🎨 Interface do Usuário

- **Design responsivo** com Tailwind CSS
- **Componentes modernos** com React
- **Feedback visual** para ações do usuário
- **Mensagens de erro** claras e amigáveis

## 🏗️ Arquitetura do Sistema

### Backend (FastAPI + Python)

```
backend/
├── app/
│   ├── controllers/          # Rotas da API
│   │   ├── auth_controller.py    # Autenticação
│   │   ├── item_controller.py    # Gerenciamento de itens
│   │   └── history_controller.py # Histórico
│   ├── services/             # Lógica de negócio
│   │   ├── auth_service.py
│   │   ├── item_service.py
│   │   └── history_service.py
│   ├── repositories/         # Acesso a dados
│   │   ├── user_repository.py
│   │   ├── item_repository.py
│   │   └── history_repository.py
│   ├── models/              # Modelos de dados
│   │   ├── user.py
│   │   ├── item.py
│   │   └── history.py
│   ├── utils/               # Utilitários
│   │   ├── jwt_utils.py
│   │   └── password_utils.py
│   ├── middleware/          # Middlewares
│   │   └── error_handler.py
│   └── main.py             # Aplicação principal
├── Dockerfile
└── requirements.txt
```

### Frontend (React + TypeScript)

```
frontend/
├── src/
│   ├── components/          # Componentes React
│   │   ├── Auth/               # Autenticação
│   │   ├── Items/              # Gerenciamento de itens
│   │   ├── History/            # Histórico
│   │   └── Layout/             # Layout da aplicação
│   ├── hooks/              # Hooks customizados
│   │   ├── useAuth.ts
│   │   └── useItems.ts
│   ├── services/           # Serviços de API
│   │   └── api.ts
│   ├── types/              # Tipos TypeScript
│   │   └── index.ts
│   └── utils/              # Utilitários
│       └── errorUtils.ts
├── Dockerfile
└── package.json
```

### Banco de Dados

- **MongoDB** - Banco NoSQL para armazenamento
- **Coleções**: users, items, history
- **Índices** para otimização de consultas

## 🚀 Como Executar Localmente

### Pré-requisitos

- [Docker](https://www.docker.com/get-started) e Docker Compose
- [Git](https://git-scm.com/)

### 1. Clone o Repositório

```bash
git clone <url-do-repositorio>
cd shared-list-app
```

### 2. Configuração do Ambiente

```bash
# Copie o arquivo de exemplo de variáveis de ambiente
cp backend/env.example backend/.env
```

### 3. Executar com Docker

```bash
# Construir e iniciar todos os serviços
docker-compose up --build

# Para executar em background
docker-compose up --build -d
```

### 4. Acessar a Aplicação

- **Frontend**: http://localhost:3001
- **Backend API**: http://localhost:8002
- **Documentação da API**: http://localhost:8002/docs

### 5. Parar os Serviços

```bash
# Parar todos os containers
docker-compose down

# Parar e remover volumes (dados do banco)
docker-compose down -v
```

## 🔧 Configuração Manual (Sem Docker)

### Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Instalar dependências
pip install -r requirements.txt

# Executar servidor
uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload
```

### Frontend

```bash
cd frontend

# Instalar dependências
npm install

# Executar servidor de desenvolvimento
npm start
```

### MongoDB

```bash
# Instalar MongoDB localmente
# Executar MongoDB na porta 27017
mongod --port 27017
```

## 📋 Portas Utilizadas

| Serviço  | Porta Externa | Porta Interna | Descrição       |
| -------- | ------------- | ------------- | --------------- |
| Frontend | 3001          | 3001          | Interface React |
| Backend  | 8002          | 8002          | API FastAPI     |
| MongoDB  | 27019         | 27017         | Banco de dados  |

## 🔐 Variáveis de Ambiente

### Backend (.env)

```env
# Aplicação
APP_NAME=Lista Compartilhada
DEBUG=true

# Banco de Dados
MONGODB_URL=mongodb://admin:password@mongodb:27017/shared_list?authSource=admin
DATABASE_NAME=shared_list

# JWT
SECRET_KEY=sua-chave-secreta-super-segura
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 🎯 Mapeamento dos Requisitos

### ✅ Requisitos Funcionais Atendidos

| Requisito                   | Implementação                               | Status |
| --------------------------- | ------------------------------------------- | ------ |
| **Criar contas**            | Sistema de registro com validação           | ✅     |
| **Entrar no sistema**       | Login com JWT                               | ✅     |
| **Criar itens**             | CRUD completo de itens                      | ✅     |
| **Editar itens**            | Edição inline com formulário                | ✅     |
| **Remover itens**           | Exclusão com confirmação                    | ✅     |
| **Lista compartilhada**     | Todos os usuários veem as mesmas alterações | ✅     |
| **Registro de histórico**   | Log completo de todas as ações              | ✅     |
| **Rastreamento de usuário** | Histórico mostra quem fez cada ação         | ✅     |
| **Timestamps**              | Data/hora de cada alteração                 | ✅     |

### 🔄 Funcionalidades Adicionais

- **Filtros avançados** por prioridade e status
- **Interface responsiva** para mobile e desktop
- **Mensagens de erro amigáveis** em português
- **Validação robusta** de dados
- **Autenticação segura** com JWT
- **Arquitetura escalável** com separação de responsabilidades

## 🛠️ Tecnologias Utilizadas

### Backend

- **FastAPI** - Framework web moderno e rápido
- **Python 3.11** - Linguagem de programação
- **MongoDB** - Banco de dados NoSQL
- **Motor** - Driver assíncrono para MongoDB
- **Pydantic** - Validação de dados
- **JWT** - Autenticação com tokens
- **Bcrypt** - Hash de senhas
- **Uvicorn** - Servidor ASGI

### Frontend

- **React 18** - Biblioteca para interfaces
- **TypeScript** - JavaScript com tipagem
- **Tailwind CSS** - Framework CSS utilitário
- **Axios** - Cliente HTTP
- **React Router** - Roteamento
- **Lucide React** - Ícones

### DevOps

- **Docker** - Containerização
- **Docker Compose** - Orquestração de containers
- **Nginx** - Proxy reverso (produção)

## 📊 Estrutura do Banco de Dados

### Coleção: users

```json
{
  "_id": "ObjectId",
  "email": "usuario@email.com",
  "username": "nome_usuario",
  "hashed_password": "hash_bcrypt",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### Coleção: items

```json
{
  "_id": "ObjectId",
  "title": "Título do item",
  "description": "Descrição opcional",
  "priority": "low|medium|high",
  "completed": false,
  "user_id": "ObjectId",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z",
  "completed_at": null
}
```

### Coleção: history

```json
{
  "_id": "ObjectId",
  "action": "created|updated|deleted|completed|uncompleted",
  "item_id": "ObjectId",
  "user_id": "ObjectId",
  "username": "nome_usuario",
  "changes": {},
  "timestamp": "2024-01-01T00:00:00Z"
}
```

## 🔍 API Endpoints

### Autenticação

- `POST /auth/register` - Registrar usuário
- `POST /auth/login` - Fazer login
- `GET /auth/me` - Obter usuário atual

### Itens

- `GET /items` - Listar itens
- `POST /items` - Criar item
- `PUT /items/{id}` - Atualizar item
- `DELETE /items/{id}` - Excluir item
- `PATCH /items/{id}/toggle` - Alternar status

### Histórico

- `GET /history` - Listar histórico
- `GET /history/item/{id}` - Histórico de um item
- `GET /history/user/{id}` - Histórico de um usuário

## 🐛 Solução de Problemas

### Erro de Porta em Uso

```bash
# Verificar portas em uso
netstat -ano | findstr :3001
netstat -ano | findstr :8002
netstat -ano | findstr :27019

# Parar processos se necessário
docker-compose down
```

### Erro de Conexão com MongoDB

```bash
# Verificar se MongoDB está rodando
docker-compose logs mongodb

# Reiniciar apenas o MongoDB
docker-compose restart mongodb
```

### Erro de Build do Frontend

```bash
# Limpar cache do npm
cd frontend
rm -rf node_modules package-lock.json
npm install
```

## 📈 Próximos Passos

### Melhorias Sugeridas

- [ ] **WebSockets** para atualizações em tempo real
- [ ] **Notificações push** para mudanças
- [ ] **Upload de arquivos** para itens
- [ ] **Categorias** para organizar itens
- [ ] **Comentários** nos itens
- [ ] **Permissões** granulares por usuário
- [ ] **Backup automático** do banco
- [ ] **Testes automatizados** (unit + integration)
- [ ] **CI/CD** com GitHub Actions
- [ ] **Monitoramento** com logs estruturados

## 📄 Licença

Este projeto foi desenvolvido como demonstração técnica e está disponível para fins educacionais.

## 🤖 Sobre a Documentação

Esta documentação foi criada com assistência de **Inteligência Artificial** para fornecer:

- Documentação completa e estruturada
- Instruções claras de instalação e uso
- Mapeamento detalhado dos requisitos
- Explicação da arquitetura do sistema
- Guias de solução de problemas
- Informações técnicas organizadas

---

**Documentação gerada com ❤️ e IA** - Aplicação full stack completa
