# Kit de artes do Instagram (Bento & Silva Filho)

Padrão desde 19/11/2026: feed em 1080x1440 (3:4), capas de Reels em 1080x1920. Azul-marinho #0A1326, dourado #C5A063, creme #F4F0E5; filete dourado a 48px da borda.

Tipografia (desde 22/12/2026, orientação do Dr. Paulo): **Spectral** nos títulos, com o destaque em itálico dourado (`<em>`) na maioria das artes, salvo quando não couber; **Montserrat** nos textos pequenos; **Cormorant Garamond** só na marca ("BENTO & SILVA FILHO" e o "&" grande ao fundo). Uso do "&" ao fundo: elemento de marca, frequente mas não em todas as artes; em cada 3 capas sem foto, cerca de 2 levam o "&" ("fundo":"e") e 1 leva o ícone do tema ("fundo":"icone"). Quando a capa for com foto ou com ícone, a tela final pode levar o "&" ("e":true). No máximo 2 telas com "&" por carrossel. O "&" deve variar entre fundo claro e fundo escuro: se a última arte com "&" foi escura, a próxima é clara, e vice-versa (vale para capas e telas finais, que aceitam "dark":false). Crimson Pro e Poppins não são mais usadas. Vale para artes NOVAS: não refazer posts publicados, destaques nem artes já prontas ou agendadas. O site não muda (Cormorant Garamond e Montserrat).

Uso:

    cd .src/posts                     # as fontes já estão em assets/fonts, sem npm i
    python3 render.py spec.json saida/   # gera HTML e PNG (Playwright já instalado no ambiente)

Formato do spec: ver o cabeçalho de render.py. Regras de conteúdo:
- carrossel didático: capa com gancho (alternando azul e creme entre posts seguidos), miolos alternando claro (dark=false) e azul (dark=true), tela final "Salve/compartilhe" (azul);
- toda base legal real, vigente e conferida; sem promessa de resultado, sem captação direta, sem hashtags na legenda (Provimento 205/2021);
- fotos dos advogados (paulo, heloisa, dupla) só de vez em quando, nos posts "Conheça" ou institucionais;
- enquadramento (23/12/2026): na capa com foto e texto embaixo, a pessoa precisa aparecer com ombros e tronco acima do texto, nunca só a cabeça. A foto da Dra. Heloísa já sai em 'center 70%' por padrão; conferir a imagem renderizada antes de publicar.

Ícones: alerta, aneis, aviao, balanca, bloqueio, calendario, carro, cartao, casa, celular, chave, conexao, conversa, coracao, crianca, dinheiro, doc, escudo, familia, grafico, hospital, mais, mala, martelo, prato, predio, relogio, trabalho, usuario.
