# Sky Invasions

Sky Invasions é um jogo de tiro (Shoot 'em up) desenvolvido em Python utilizando a biblioteca Pygame. 
Este projeto foi concebido como parte integrante da disciplina de Linguagem de Programação Aplicada.

O jogo apresenta mecânicas clássicas de combate espacial, progressão por níveis e suporte a resoluções dinâmicas, 
garantindo uma experiência fluida tanto em sistemas modernos quanto em configurações de hardware mais modestas.


## 🚀 Funcionalidades

- **Múltiplos Modos de Jogo:**
  - Single Player (1P).
  - Co-op (2P Cooperative).
  - Versus (2P Competitive).
- **Progressão:** 7 fases distintas com dificuldade incremental, culminando em uma batalha épica contra um Boss.
- **Sistema de Ranking:** Top 10 persistente utilizando banco de dados SQLite.
- **Interface Adaptativa:** Suporte a múltiplas resoluções (1400x700 e 700x350) com ajuste automático de fontes e ativos.
- **Elementos Multimídia:** Vídeos de introdução, logo e encerramento processados via OpenCV.


## 🛠️ Tecnologias e Padrões de Projeto

O desenvolvimento seguiu princípios sólidos de engenharia de software para garantir escalabilidade e limpeza do código:

- **Linguagem:** Python 3.10+
- **Principais Bibliotecas:** Pygame, OpenCV (cv2), SQLite3.
- **Arquitetura/Design Patterns:**
  - **Factory Pattern (`EntityFactory`):** Centraliza a criação de todas as entidades (jogadores, inimigos, disparos e cenários).
  - **Mediator Pattern (`EntityMediator`):** Gerencia todas as interações e colisões entre entidades, desacoplando a lógica de física dos objetos.
  - **Proxy Pattern (`DBProxy`):** Facilita a comunicação segura e eficiente com o banco de dados SQLite.
  - **Abstract Base Classes (ABC):** Utilizadas para definir a estrutura base de todas as entidades do jogo.


## 🎮 Controles (Padrão)

| Ação | Player 1 | Player 2 |
| :--- | :--- | :--- |
| **Mover para Cima** | `W` | `Seta Para Cima` |
| **Mover para Baixo**| `S` | `Seta Para Baixo` |
| **Mover para Esquerda** | `A` | `Seta Para Esquerda` |
| **Mover para Direita** | `D` | `Seta Para Direita` |
| **Atirar** | `Espaço` | `Ctrl Direito` |
| **Pausar** | `P` | `P` |
| **Menu** | `M` | `M` |

*As teclas podem ser remapeadas no menu de **Settings**.*


## 📦 Instalação e Execução

### Pré-requisitos
- Python 3.10 ou superior instalado.

### Passo a Passo
1. Clone o repositório ou baixe os arquivos.
2. Abra o terminal na pasta raiz do projeto.
3. Instale as dependências necessárias:
```bash
pip install -r requirements.txt
```
Para rodar o jogo, digite:
```bash
python main.py
```
Use o código com cuidado.

# ---=== Organização do código:
Para o código não virar uma bagunça, dividi o projeto em várias partes:
Criação de objetos (EntityFactory): Um arquivo central que cria todas as naves, monstros e tiros quando o jogo precisa deles.
Colisões (EntityMediator): É o script que calcula se o tiro bateu na nave ou se você bateu no inimigo. Ele calcula o dano, dá os pontos para o jogador certo e apaga o que morreu ou saiu da tela para o jogo não travar.
Vídeos (Game): Controla as telas do jogo e usa o OpenCV para rodar a introdução, a logo com som quando o jogo abre, e o vídeo final de vitória.
Fases (Level): Faz o fundo do espaço ficar rodando infinito e controla o tempo que os monstros demoram para aparecer. 
Também tem a função de pausar o jogo.
Configurações e Menu (Settings / Menu / const.py): Telas para escolher as opções e remapear as teclas se você quiser jogar de outro jeito. Todas as informações de vida, dano e velocidade ficam salvas no arquivo const.py.
Banco de Dados (DBProxy / Score): Mostra a tela de Game Over ou Vitória, deixa você digitar seu nome com 3 letras e salva tudo em um banco SQLite local.

Quer dar uma força?
Se quiser me ajudar a criar mais fases, melhorar o código ou expandir o jogo, é só mandar um Pull Request lá no meu GitHub!🔗 GitHub: 1989Adriano