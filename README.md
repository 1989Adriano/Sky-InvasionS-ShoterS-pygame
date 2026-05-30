# ---=== Projeto: Sky Invasions:
Sky Invasions. Esse é um jog0 que eu fiz em Python usando a biblioteca Pygame. 
È um projeto para um trabalho da faculdade da matéria de Linguagem de Programação Aplicada sem o foco em produção.
Fiz tudo usando algaumas ferramentas versão grátis, usei o ChatGPT, Dreamina e Purple-planet para gerar as IMGs e os Sons,
e depois mexi no Canva para recortar os bonecos e cenários.

# ---=== Funcionamento:
 Como o jogo funciona?
 Fases: São 7 fases no total. 6 fases normais (com monstros que se movem de jeitos diferentes para ficar difícil) 
 e a última fase que é o Boss Final. Se você vencer, passa um vídeo de encerramento.
 Modos de jogo: Dá para jogar sozinho, em dupla ajudando o amigo (coop) ou contra o amigo para ver quem pontua mais (competitivo).
 Placar: Tem um sistema que salva o Top 10 das maiores pontuações.

# ---=== Como instalar e rodar:
Você vai precisar do Python 3.10 ou superior.Abra o terminal e instale o Pygame e o OpenCV (que roda os vídeos): bashpip install pygame opencv-python
Use o código com cuidado.Para rodar o jogo, entre na pasta do projeto e digite: bashpython main.py
Use o código com cuidado.

# ---=== Como o código foi organizado (Por trás dos panos):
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