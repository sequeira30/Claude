"""Story text (EN + PT-PT) and page compositions for the 5 books."""
from engine import *


# ------------------------------------------------------------ scene helpers
def S(*ops):
    def draw(c, W, H, U):
        for op in ops:
            op(c, W, H, U)
    return draw


def B(kind):
    return lambda c, W, H, U: sky(c, W, H, kind)


def ST(seed=1, n=70):
    return lambda c, W, H, U: stars_bg(c, W, H, seed, n)


def G(h=0.25, seed=3):
    return lambda c, W, H, U: ground(c, W, H, h, seed=seed)


def SN(seed=2, n=90, big=False):
    return lambda c, W, H, U: snowfall(c, W, H, seed, n, big)


def IN(**kw):
    return lambda c, W, H, U: indoor(c, W, H, **kw)


def DK(a=0.55):
    return lambda c, W, H, U: darken_overlay(c, W, H, a)


def AU():
    return lambda c, W, H, U: aurora(c, W, H)


def CAVE():
    return lambda c, W, H, U: cave_bg(c, W, H)


def VIL(y=18):
    return lambda c, W, H, U: village(c, W, H, U, y)


def E(fn, x, y, s=1, **kw):
    return lambda c, W, H, U: fn(c, x, y, s, U, **kw)


def SP(*pts, col="#fff3b0"):
    return lambda c, W, H, U: sparkles(c, W, H, U, pts, col)


# characters
MAYA = dict(skin="#8d5524", hair="#2b1d1d", hairstyle="puffs", sweater="#ff70a6", pants="#5e548e")
MUM = dict(skin="#8d5524", hair="#2b1d1d", hairstyle="long", sweater="#2a9d8f", pants="#264653", adult=True)
DAD = dict(skin="#7a4a24", hair="#1b1212", hairstyle="short", sweater="#e76f51", pants="#3d405b", adult=True)
LEO = dict(skin="#f1c27d", hair="#c46a2b", hairstyle="short", sweater="#4361ee", pants="#264653")
GRAN = dict(skin="#f1c27d", hair="#d9d9d9", hairstyle="bun", sweater="#9b5de5", pants="#5e548e", adult=True,
            glasses=True)
NICO = dict(skin="#e0ac69", suit="#2d9a4e", hair="#3b2a2a")
WHITE = "#f4f6fb"

BOOKS = []

# ======================================================================= BOOK 1
BOOKS.append(dict(
    slug="01-littlest-snowflake",
    num=1,
    title={"en": "The Littlest Snowflake", "pt": "A Floquinha de Neve"},
    subtitle={"en": "A Christmas story about how even the smallest of us can make a big difference",
              "pt": "Uma história de Natal sobre como até os mais pequeninos podem fazer uma grande diferença"},
    theme={"en": "You matter, no matter how small you are.",
           "pt": "Tu és importante, por mais pequenino que sejas."},
    questions={"en": ["Why was Flurry worried at the beginning?",
                      "How did Flurry make Maya's wish come true?",
                      "What is one small thing you can do to make someone happy?"],
               "pt": ["Porque é que a Floquinha estava preocupada no início?",
                      "Como é que a Floquinha realizou o desejo da Maya?",
                      "Que coisa pequenina podes fazer para deixar alguém feliz?"]},
    blurb={"en": "Flurry is the littlest snowflake in the whole cloud. While the big snowflakes dream of "
                 "giant snowmen and snowy mountains, Flurry wonders: what can someone so small ever do? "
                 "But on Christmas Eve, a playful wind carries her to a glowing window, where a little girl "
                 "is making a very special wish...",
           "pt": "A Floquinha é o floco de neve mais pequenino de toda a nuvem. Enquanto os flocos grandes "
                 "sonham com bonecos de neve gigantes e montanhas brancas, a Floquinha pergunta-se: o que "
                 "pode fazer alguém tão pequenino? Mas, na Véspera de Natal, um vento brincalhão leva-a até "
                 "uma janela iluminada, onde uma menina está a pedir um desejo muito especial..."},
    cover=S(B("night"), ST(11, 90), SN(12, 70), E(moon, 80, 78, 1.0), G(0.22), E(tree, 10, 17, 1.0, decorated=True),
            E(tree, 90, 16, 0.9), E(house, 50, 14, 0.9), E(snowflake_char, 50, 56, 1.3, mood="happy"),
            SP((30, 60, 1), (70, 50, 0.8), (62, 68, 0.7), (38, 44, 0.6))),
    coloring=S(G(0.2), E(house, 70, 12, 0.75), E(snowman, 24, 12, 1.0), E(snowflake_char, 50, 58, 1.2)),
    pages=[
        (S(B("cloud"), E(cloud, 25, 30, 2.2), E(cloud, 75, 22, 2.6), E(cloud, 50, 50, 1.5, a=0.8),
           E(snowflake_char, 20, 42, 0.5), E(snowflake_char, 38, 52, 0.4, mood="sleep"),
           E(snowflake_char, 66, 40, 0.55), E(snowflake_char, 82, 34, 0.45), E(snowflake_char, 55, 30, 0.5)),
         "High above the world, in a soft gray cloud, lived millions and millions of snowflakes.",
         "Lá no alto, numa nuvem cinzenta e fofinha, viviam milhões e milhões de flocos de neve."),
        (S(B("dusk"), E(cloud, 30, 26, 2.4), E(cloud, 78, 18, 2.2), SP((20, 60, 1), (80, 55, 1.2), (50, 66, 0.8)),
           E(snowflake_char, 24, 40, 0.55, mood="big"), E(snowflake_char, 48, 46, 0.5),
           E(snowflake_char, 74, 34, 0.6, mood="big")),
         "They were getting ready for the most magical night of the whole year: Christmas Eve.",
         "Estavam a preparar-se para a noite mais mágica de todo o ano: a Véspera de Natal."),
        (S(B("cloud"), E(cloud, 50, 20, 3.4), E(snowflake_char, 28, 42, 1.1), E(snowflake_char, 72, 42, 1.1),
           E(snowflake_char, 50, 34, 0.32, mood="surprised")),
         "Flurry was the littlest snowflake of all. She was so tiny, she could hide behind a single raindrop.",
         "A Floquinha era o floco mais pequenino de todos. Era tão pequenina que se conseguia esconder atrás "
         "de uma gota de chuva."),
        (S(B("cloud"), E(cloud, 50, 18, 3.4), E(snowflake_char, 26, 44, 1.0, mood="big"),
           E(snowflake_char, 74, 44, 1.0, mood="big"), E(snowflake_char, 50, 28, 0.3, mood="sad")),
         "“I’m going to make a GIANT snowman!” said Big Flake. “And I’m going to cover "
         "a whole mountain!” said another.",
         "— Eu vou fazer um boneco de neve GIGANTE! — disse o Flocão. — E eu vou cobrir uma "
         "montanha inteira! — disse outro."),
        (S(B("cloud"), E(cloud, 50, 14, 3.6), E(snowflake_char, 50, 40, 1.7, mood="sad")),
         "Flurry looked at her tiny points and sighed. “What can someone as small as me ever do?”",
         "A Floquinha olhou para as suas pontinhas e suspirou. — O que é que alguém tão pequenino como "
         "eu pode fazer?"),
        (S(B("storm"), E(cloud, 50, 62, 3.2, col="#c4d3e6"), E(wind, 50, 36, 2.2),
           E(snowflake_char, 24, 30, 0.6, mood="surprised"), E(snowflake_char, 78, 24, 0.6, mood="big"),
           E(snowflake_char, 52, 20, 0.35, mood="surprised")),
         "Then the cloud gave a great big shiver and... WHOOSH! It was time to fall!",
         "De repente, a nuvem deu um grande arrepio e... ZÁS! Estava na hora de cair!"),
        (S(B("night"), ST(3), SN(4, 120), E(snowflake_char, 22, 52, 0.6), E(snowflake_char, 70, 60, 0.55),
           E(snowflake_char, 82, 30, 0.5), E(snowflake_char, 32, 22, 0.55), E(snowflake_char, 52, 40, 0.3)),
         "Down, down, down went the snowflakes, twirling and dancing through the cold night air.",
         "Para baixo, para baixo, para baixo desciam os flocos, a rodopiar e a dançar no ar frio da noite."),
        (S(B("night"), ST(5), SN(6, 60), E(wind, 55, 40, 2.4), E(snowflake_char, 80, 50, 0.4, mood="surprised"),
           E(snowflake_char, 14, 28, 0.35), E(snowflake_char, 24, 20, 0.35), E(snowflake_char, 10, 16, 0.3)),
         "A playful wind caught Flurry and carried her far, far away from all the others.",
         "Um vento brincalhão apanhou a Floquinha e levou-a para muito, muito longe dos outros."),
        (S(B("night"), ST(7), E(moon, 18, 70, 0.8), G(0.24), E(tree, 70, 18, 1.4), E(tree, 90, 15, 1.1),
           E(tree, 12, 14, 1.0), E(owl, 42, 20, 1.2), E(snowflake_char, 60, 58, 0.35)),
         "She floated over a dark, quiet forest, where an owl hooted, “Merry Christmas, little one!”",
         "Flutuou sobre uma floresta escura e silenciosa, onde uma coruja piou: — Feliz Natal, "
         "pequenina!"),
        (S(B("night"), ST(8), G(0.26), E(tree, 12, 18, 1.2), E(tree, 88, 16, 1.0), E(bush, 50, 18, 2.4),
           E(fox, 38, 16, 1.2, flip=True), E(rabbit, 60, 16, 1.0), E(heart, 50, 46, 1.4),
           E(snowflake_char, 74, 60, 0.35)),
         "She drifted past a fox and a rabbit, snuggled up together to keep each other warm.",
         "Passou por uma raposa e um coelho, aconchegados um ao outro para se manterem quentinhos."),
        (S(B("night"), ST(9), E(moon, 84, 72, 0.9), SN(10, 50), G(0.22), E(tree, 14, 18, 1.2, decorated=True),
           E(tree, 86, 14, 0.9), E(house, 52, 14, 1.4), E(snowflake_char, 26, 62, 0.35)),
         "At last, she saw a little house with one window glowing a warm, golden light.",
         "Por fim, viu uma casinha com uma janela a brilhar, com uma luz dourada e quentinha."),
        (S(IN(wall="#cdb4db", floor="#a0673f"), E(window, 74, 44, 1.4, night=True),
           E(kid_in_bed, 34, 22, 0.9, mood="sad", quilt_col="#ffafcc", **{k: MAYA[k] for k in ("skin", "hair", "hairstyle")})),
         "Inside, a girl named Maya was tucked up in bed. She had a bad cold, and she could not go outside.",
         "Lá dentro, uma menina chamada Maya estava deitada na cama. Estava constipada e não podia ir lá "
         "para fora."),
        (S(IN(wall="#cdb4db", floor="#a0673f"), E(window, 74, 44, 1.4, night=True),
           E(kid_in_bed, 34, 22, 0.9, mood="sad", quilt_col="#ffafcc", **{k: MAYA[k] for k in ("skin", "hair", "hairstyle")}),
           E(heart, 52, 62, 0.8, col="#ffd6e0")),
         "“I just wish I could see the snow up close,” Maya whispered. “Just one tiny "
         "snowflake.”",
         "— Só queria ver a neve de perto — sussurrou a Maya. — Só um floquinho de neve."),
        (S(B("night"), ST(13), SN(14, 40), E(house, 50, -8, 3.4, smoke=False), E(snowflake_char, 22, 62, 0.6, mood="big"),
           E(wind, 34, 52, 0.8)),
         "Flurry heard the wish. With all her might, she flew towards the glowing window...",
         "A Floquinha ouviu o desejo. Com todas as suas forças, voou em direção à janela iluminada..."),
        (S(IN(wall="#cdb4db", floor="#a0673f", floor_h=0.12), E(window, 50, 14, 3.4, night=True),
           E(snowflake_char, 58, 46, 0.7, mood="happy"), SP((40, 58, 0.8), (70, 34, 0.7))),
         "...and landed — tap! — right on the glass.",
         "...e pousou — toc! — mesmo no vidro."),
        (S(IN(wall="#cdb4db", floor="#a0673f"), E(window, 76, 44, 1.4, night=True, flake=True),
           E(child, 40, 18, 1.5, mood="surprised", arms="up", **MAYA), SP((62, 70, 0.9), (88, 66, 0.7))),
         "Maya's eyes went wide. “Look! The tiniest, most perfect snowflake in the world!”",
         "Os olhos da Maya ficaram enormes. — Olhem! O floco de neve mais pequenino e perfeito do "
         "mundo!"),
        (S(IN(wall="#cdb4db", floor="#a0673f", floor_h=0.12), E(window, 50, 14, 3.4, night=True),
           E(snowflake_char, 50, 44, 1.3, mood="big"), SP((30, 30, 1), (72, 60, 1), (70, 26, 0.8))),
         "She looked so closely, she could see every sparkly point. “No other snowflake is just like you,” "
         "she said.",
         "Olhou tão de perto que conseguia ver cada pontinha brilhante. — Não há nenhum floco igual a "
         "ti — disse ela."),
        (S(IN(wall="#cdb4db", floor="#a0673f"), E(window, 82, 46, 1.1, night=True, flake=True),
           E(kid_in_bed, 30, 20, 0.85, mood="big", quilt_col="#ffafcc", **{k: MAYA[k] for k in ("skin", "hair", "hairstyle")}),
           E(child, 58, 12, 1.25, mood="big", **MUM), E(child, 76, 10, 1.25, mood="happy", **DAD)),
         "Maya smiled so big that her mom and dad came running to see what was so wonderful.",
         "A Maya sorriu tanto que a mãe e o pai vieram a correr ver o que era tão maravilhoso."),
        (S(B("night"), ST(15), SN(16, 220, big=True), G(0.22), E(tree, 14, 16, 1.1, decorated=True), E(house, 56, 13, 1.3),
           E(tree, 90, 14, 0.9), SN(17, 80)),
         "Then more snowflakes began to fall. Soon the whole sky was dancing!",
         "Então começaram a cair mais flocos de neve. Em pouco tempo, o céu inteiro estava a dançar!"),
        (S(B("night"), ST(18), SN(19, 60), G(0.26), E(house, 70, 14, 1.3), E(snowman, 30, 13, 1.3),
           E(child, 12, 12, 1.0, mood="big", arms="up", hat="beanie", **DAD),
           E(child, 48, 12, 0.95, mood="big", hat="beanie", **MUM)),
         "Maya's family built a big, smiling snowman right outside her window, just for her.",
         "A família da Maya construiu um grande boneco de neve sorridente mesmo à frente da janela dela, "
         "só para ela."),
        (S(B("night"), ST(20, 100), SN(21, 50), E(snowflake_char, 50, 40, 1.6, mood="big"),
           SP((20, 60, 1.2), (80, 66, 1), (24, 22, 0.9), (78, 22, 1.1), (50, 70, 0.8))),
         "Flurry glittered with joy. She was small — but she had made a wish come true.",
         "A Floquinha brilhava de alegria. Era pequenina — mas tinha realizado um desejo."),
        (S(B("night"), ST(22, 90), E(moon, 22, 72, 0.9), SN(23, 70), G(0.24), E(tree, 84, 18, 1.2, decorated=True),
           E(house, 48, 14, 1.2), E(snowman, 78, 12, 0.6), E(snowflake_char, 26, 46, 0.4)),
         "Because sometimes, the smallest things bring the biggest happiness. Merry Christmas!",
         "Porque, às vezes, as coisas mais pequeninas trazem a maior felicidade. Feliz Natal!"),
    ],
))

# ======================================================================= BOOK 2
ATTIC = dict(wall="#7a5a43", floor="#4a3426", pattern="stripes", warm=True)
ROOM = dict(wall="#f3d9b1", floor="#b77b4b", pattern="dots")
BOOKS.append(dict(
    slug="02-star-who-couldnt-shine",
    num=2,
    title={"en": "The Star Who Couldn’t Shine", "pt": "A Estrela Que Não Conseguia Brilhar"},
    subtitle={"en": "A heart-warming Christmas story about love, family and what makes us special",
              "pt": "Uma história de Natal sobre o amor, a família e aquilo que nos torna especiais"},
    theme={"en": "It isn’t being new that makes you shine. It’s being loved.",
           "pt": "Não é ser novo que nos faz brilhar. É sermos amados."},
    questions={"en": ["Why did Twinkle feel sad when the family bought a new star?",
                      "What did Grandma remember about Twinkle?",
                      "What old thing at home is special to your family?"],
               "pt": ["Porque é que a Brilhinha ficou triste quando a família comprou uma estrela nova?",
                      "O que é que a avó se lembrava sobre a Brilhinha?",
                      "Que objeto antigo lá de casa é especial para a tua família?"]},
    blurb={"en": "Twinkle has topped the family Christmas tree for fifty years. But now her paint is faded and "
                 "one point is chipped, and a shiny new star has taken her place. Then, on a stormy Christmas Eve, "
                 "the lights go out... and Twinkle discovers what really makes a star shine.",
           "pt": "Há cinquenta anos que a Brilhinha enfeita o topo da árvore de Natal da família. Mas agora a "
                 "sua tinta está desbotada, tem uma ponta lascada e uma estrela nova e brilhante ficou com o seu "
                 "lugar. Até que, numa Véspera de Natal de tempestade, as luzes se apagam... e a Brilhinha "
                 "descobre o que faz realmente uma estrela brilhar."},
    cover=S(IN(**ROOM), E(window, 82, 50, 1.0), E(fireplace, 20, 28, 0.7), E(xmas_tree, 56, 24, 1.15, topper="star"),
            E(gift_pile, 56, 24, 0.7, n=5), E(child, 84, 14, 1.0, mood="big", arms="up", **LEO),
            SP((30, 70, 1), (78, 76, 0.8))),
    coloring=S(E(star_char, 50, 50, 2.6, mood="big"), E(bell_char, 16, 16, 1.4), E(glass_bird, 82, 20, 1.6)),
    pages=[
        (S(IN(**ATTIC), E(window, 76, 46, 0.9, night=True), E(deco_box, 40, 25, 1.4),
           E(star_char, 40, 42, 0.55, dull=True, chipped=True, mood="sleep")),
         "In a dusty box in the attic, a little star waited all year long. Her name was Twinkle.",
         "Numa caixa cheia de pó, no sótão, uma estrelinha esperava o ano inteiro. Chamava-se Brilhinha."),
        (S(IN(**ATTIC), E(star_char, 50, 44, 2.2, dull=True, chipped=True, mood="sad")),
         "Once, Twinkle had sparkled like a diamond. Now her paint was faded, and one point was a tiny bit "
         "chipped.",
         "Em tempos, a Brilhinha cintilara como um diamante. Agora a tinta estava desbotada e tinha uma "
         "pontinha lascada."),
        (S(IN(**ROOM), E(window, 78, 46, 1.1, night=False), E(deco_box, 40, 20, 1.4),
           E(child, 62, 14, 1.4, mood="big", arms="up", **LEO), SP((30, 54, 1), (50, 60, 0.8))),
         "One snowy morning, the box was opened. “The Christmas decorations!” shouted Leo.",
         "Numa manhã de neve, alguém abriu a caixa. — As decorações de Natal! — gritou o Leo."),
        (S(IN(**ROOM), E(deco_box, 50, 18, 1.2), E(bell_char, 22, 22, 1.3), E(bauble, 80, 26, 1.3, col="#e63946"),
           E(glass_bird, 76, 46, 1.4), E(bauble, 30, 50, 1.0, col="#4cc9f0", mood="big"),
           E(star_char, 50, 36, 0.6, dull=True, chipped=True, mood="surprised")),
         "Out came the bells, the baubles and the glass bird. And at the very bottom — Twinkle.",
         "Saíram os sinos, as bolas e o passarinho de vidro. E, mesmo lá no fundo — a Brilhinha."),
        (S(IN(**ROOM), E(window, 50, 48, 0.9, night=False), E(child, 28, 14, 1.4, mood="happy", **LEO),
           E(child, 72, 12, 1.25, mood="happy", **GRAN), E(star_char, 48, 26, 0.5, dull=True, chipped=True, mood="sad")),
         "“Grandma, this star looks so old,” said Leo. “Let’s get a new one!”",
         "— Avó, esta estrela está tão velhinha — disse o Leo. — Vamos comprar uma nova!"),
        (S(IN(**ROOM), E(window, 84, 48, 0.9, night=False), E(xmas_tree, 46, 18, 1.25, topper="new"),
           E(child, 14, 12, 1.2, mood="big", arms="up", **LEO), SP((30, 72, 0.8), (62, 72, 0.8), col="#bde0fe")),
         "So the family bought a big, shiny star that blinked red, green and blue.",
         "Então a família comprou uma estrela grande e brilhante que piscava em vermelho, verde e azul."),
        (S(IN(**ROOM), E(shelf, 50, 30, 2.2), E(star_char, 50, 40, 0.8, dull=True, chipped=True, mood="sad")),
         "Twinkle was put on a high shelf. “Maybe I’m not special any more,” she whispered.",
         "A Brilhinha foi posta numa prateleira alta. — Se calhar já não sou especial — "
         "sussurrou ela."),
        (S(IN(**ROOM), E(shelf, 50, 30, 2.6), E(star_char, 36, 40, 0.8, dull=True, chipped=True, mood="sad"),
           E(bell_char, 64, 31.6, 1.4, mood="big")),
         "“Don’t be sad,” jingled Bell. “You’ve been on top of the tree for fifty "
         "Christmases!”",
         "— Não fiques triste — tilintou o Sino. — Já estiveste no topo da árvore em cinquenta "
         "Natais!"),
        (S(IN(**ROOM), E(shelf, 50, 30, 2.6), E(star_char, 50, 40, 0.8, dull=True, chipped=True, mood="sad"),
           E(bell_char, 24, 31.6, 1.2), E(glass_bird, 76, 33, 1.6), E(heart, 34, 58, 0.8), E(heart, 66, 60, 0.7)),
         "“You’ve seen first steps, birthday cakes and snowball fights,” chirped Glass Bird.",
         "— Já viste primeiros passinhos, bolos de aniversário e lutas de bolas de neve — chilreou o "
         "Passarinho de Vidro."),
        (S(IN(**ATTIC), DK(0.35), E(star_char, 50, 44, 1.6, dull=True, chipped=True, mood="sad")),
         "But Twinkle only felt dull, and small, and forgotten.",
         "Mas a Brilhinha só se sentia baça, pequenina e esquecida."),
        (S(B("storm"), SN(30, 200, big=True), G(0.22), E(tree, 14, 16, 1.0), E(tree, 88, 16, 0.9),
           E(house, 52, 13, 1.3), E(wind, 30, 58, 1.4), E(wind, 72, 48, 1.2)),
         "On Christmas Eve, a great storm blew over the town. The wind howled: whoooooo!",
         "Na Véspera de Natal, uma grande tempestade soprou sobre a vila. O vento uivava: uuuuuuuh!"),
        (S(IN(**ROOM), E(xmas_tree, 50, 18, 1.25, topper="new", lit=False), DK(0.75)),
         "Then — click! — all the lights went out. Even the new star went dark.",
         "E então — clique! — todas as luzes se apagaram. Até a estrela nova ficou às escuras."),
        (S(IN(**ROOM), E(child, 36, 14, 1.4, mood="sad", arms="down", **LEO), E(child, 62, 12, 1.25, mood="happy", **GRAN),
           DK(0.7)),
         "“I don’t like the dark,” said Leo, holding Grandma’s hand tight.",
         "— Não gosto do escuro — disse o Leo, a apertar a mão da avó."),
        (S(IN(**ROOM), E(shelf, 70, 46, 1.6), E(star_char, 70, 54, 0.5, dull=True, chipped=True, mood="surprised"),
           E(child, 40, 12, 1.25, mood="happy", **GRAN), DK(0.65), E(candle, 22, 30, 1.3)),
         "Grandma lit a candle. Then she reached up to the shelf and gently picked up Twinkle.",
         "A avó acendeu uma vela. Depois esticou-se até à prateleira e pegou na Brilhinha com cuidado."),
        (S(IN(**ROOM), E(child, 30, 12, 1.25, mood="happy", **GRAN), E(child, 66, 14, 1.4, mood="surprised", **LEO),
           DK(0.6), E(candle, 86, 22, 1.2), E(star_char, 48, 46, 0.7, dull=True, chipped=True, mood="happy")),
         "“This star was mine when I was a little girl, just like you,” Grandma said softly.",
         "— Esta estrela era minha quando eu era pequenina, como tu — disse a avó, baixinho."),
        (S(IN(**ROOM), DK(0.55), E(candle, 86, 22, 1.2), E(star_char, 50, 42, 1.3, dull=True, chipped=True, mood="happy"),
           E(heart, 22, 56, 1.2), E(heart, 78, 60, 1.0), E(heart, 30, 28, 0.8), E(heart, 72, 30, 0.9)),
         "“Every Christmas, our family gathered under her light. She holds all of our love.”",
         "— Em todos os Natais, a nossa família juntava-se debaixo da sua luz. Ela guarda todo o nosso "
         "amor."),
        (S(IN(**ROOM), DK(0.7), E(star_char, 50, 42, 1.6, glowing=0.45, mood="surprised")),
         "As Grandma spoke, something wonderful began to happen. Twinkle started to glow.",
         "Enquanto a avó falava, algo maravilhoso começou a acontecer. A Brilhinha começou a brilhar."),
        (S(IN(**ROOM), DK(0.3), E(star_char, 50, 42, 1.8, glowing=1.0, mood="big"),
           SP((18, 60, 1.2), (82, 62, 1.1), (24, 24, 1), (76, 24, 1.2), (50, 72, 0.9))),
         "Soft and golden, her light grew warmer and brighter, until it filled the whole room.",
         "Suave e dourada, a sua luz foi ficando mais quente e mais forte, até encher a sala inteira."),
        (S(IN(**ROOM), DK(0.25), E(star_char, 72, 54, 1.0, glowing=1.0, mood="big"),
           E(child, 34, 14, 1.5, mood="surprised", arms="up", **LEO), SP((58, 30, 1), (88, 34, 0.9))),
         "Leo gasped. “Look, Grandma! She’s shining all by herself!”",
         "O Leo ficou de boca aberta. — Olha, avó! Ela está a brilhar sozinha!"),
        (S(IN(**ROOM), E(xmas_tree, 50, 18, 1.25, topper="star"), E(child, 16, 12, 1.2, mood="big", arms="up", **LEO),
           E(child, 84, 10, 1.15, mood="big", **GRAN), SP((30, 70, 0.9), (70, 72, 0.9))),
         "Together, they placed Twinkle back on top of the tree — right where she belonged.",
         "Juntos, puseram a Brilhinha outra vez no topo da árvore — mesmo no lugar dela."),
        (S(IN(**ROOM), DK(0.2), E(star_char, 50, 42, 1.8, glowing=0.9, mood="happy", chipped=True),
           E(heart, 18, 30, 1.1), E(heart, 82, 30, 1.1), E(heart, 22, 62, 0.8), E(heart, 78, 62, 0.8)),
         "And at last, Twinkle understood. It isn’t being new that makes you shine. It’s being loved.",
         "E, finalmente, a Brilhinha percebeu. Não é ser novo que nos faz brilhar. É sermos amados."),
        (S(IN(**ROOM), E(window, 84, 48, 0.9, night=True), E(fireplace, 18, 28, 0.6), E(xmas_tree, 52, 18, 1.2, topper="star"),
           E(gift_pile, 52, 18, 0.65, n=6), SP((40, 74, 0.8), (64, 74, 0.8))),
         "And from that night on, she was the brightest star of every single Christmas.",
         "E, a partir dessa noite, ela foi a estrela mais brilhante de todos os Natais."),
    ],
))

# ======================================================================= BOOK 3
BOOKS.append(dict(
    slug="03-bruno-bears-lantern",
    num=3,
    title={"en": "Bruno Bear’s Christmas Lantern", "pt": "A Lanterna de Natal do Urso Bruno"},
    subtitle={"en": "A cozy Christmas story about kindness, sharing and making room for everyone",
              "pt": "Uma história de Natal aconchegante sobre bondade, partilha e lugar para todos"},
    theme={"en": "Christmas means sharing what you have and making room for everyone.",
           "pt": "O Natal é partilhar o que temos e arranjar lugar para todos."},
    questions={"en": ["Why did Bruno stay awake when the other bears went to sleep?",
                      "How did Bruno's lantern help his friends?",
                      "What can you share with others this Christmas?"],
               "pt": ["Porque é que o Bruno ficou acordado quando os outros ursos foram dormir?",
                      "Como é que a lanterna do Bruno ajudou os seus amigos?",
                      "O que podes partilhar com os outros neste Natal?"]},
    blurb={"en": "Every bear in the forest is asleep for the winter — except Bruno. This year, he wants to "
                 "see Christmas! But when a great snowstorm sweeps through the forest, Bruno's little lantern "
                 "becomes a guiding light for friends who are lost and cold...",
           "pt": "Todos os ursos da floresta estão a dormir durante o inverno — menos o Bruno. Este ano, "
                 "ele quer ver o Natal! Mas quando uma grande tempestade de neve atravessa a floresta, a pequena "
                 "lanterna do Bruno torna-se a luz que guia amigos perdidos e cheios de frio..."},
    cover=S(B("dusk"), ST(31, 60), SN(32, 60), G(0.24), E(tree, 10, 18, 1.3), E(tree, 90, 16, 1.2),
            E(bear, 44, 16, 1.4, lantern_on=True, scarf="#e63946", mood="big"), E(rabbit, 76, 16, 0.85),
            E(fox, 22, 15, 0.8, flip=True), E(owl, 70, 52, 0.8)),
    coloring=S(G(0.2), E(tree, 84, 14, 1.2), E(bear, 42, 12, 1.6, lantern_on=True, scarf="#e63946"),
               E(rabbit, 78, 12, 0.9)),
    pages=[
        (S(B("night"), ST(40), E(moon, 80, 76, 0.8), G(0.26), E(cave_mouth, 34, 16, 1.4, lit=False),
           E(bear, 34, 16, 0.5, sleeping=True), E(tree, 88, 18, 1.2), E(bear, 70, 15, 1.1, mood="happy"),
           E(zzz, 38, 34, 1.4)),
         "Deep in the snowy forest, every bear was fast asleep for the winter. Every bear except Bruno.",
         "No fundo da floresta coberta de neve, todos os ursos dormiam durante o inverno. Todos menos o "
         "Bruno."),
        (S(B("night"), ST(41), SN(42, 40), G(0.2), E(bear, 50, 12, 1.8, mood="big"), SP((22, 56, 1), (78, 60, 1))),
         "“This year, I want to see Christmas!” he said, rubbing his sleepy eyes.",
         "— Este ano, quero ver o Natal! — disse ele, a esfregar os olhos ensonados."),
        (S(B("day"), G(0.26), E(tree, 22, 18, 1.4), E(bear, 62, 16, 1.4, mood="happy"),
           E(bird, 24, 50, 1.1, flip=True), E(bird, 40, 58, 1.0), E(notes, 30, 62, 0.8, col="#3b2a2a")),
         "The birds had told him all about it: twinkling lights, warm songs, and friends together.",
         "Os pássaros tinham-lhe contado tudo: luzes a cintilar, canções quentinhas e amigos juntos."),
        (S(B("dusk"), ST(43, 30), G(0.24), E(bear, 36, 16, 1.5, mood="happy"), E(jar, 64, 18, 1.4),
           E(candle, 78, 18, 1.0)),
         "So Bruno made himself a lantern from an old honey jar and a little candle.",
         "Então o Bruno fez uma lanterna com um frasco velho de mel e uma pequena vela."),
        (S(B("dusk"), ST(44, 40), G(0.24), E(bear, 50, 16, 1.6, lantern_on=True, scarf="#e63946", mood="big"),
           SP((24, 30, 0.8), (78, 28, 0.8), (70, 50, 0.6), (30, 52, 0.6))),
         "Its golden glow made the snow sparkle all around him.",
         "O seu brilho dourado fazia a neve cintilar à sua volta."),
        (S(B("storm"), SN(45, 220, big=True), G(0.24), E(tree, 16, 18, 1.4), E(tree, 84, 16, 1.2),
           E(wind, 50, 56, 1.8), E(wind, 40, 36, 1.2)),
         "That evening, the sky turned gray, and a great snowstorm swept through the forest.",
         "Nessa noite, o céu ficou cinzento e uma grande tempestade de neve varreu a floresta."),
        (S(B("storm"), SN(46, 180, big=True), G(0.24), E(tree, 84, 16, 1.2),
           E(bear, 40, 16, 1.5, lantern_on=True, scarf="#e63946", mood="surprised"), E(wind, 70, 58, 1.0)),
         "Through the swirling snow, Bruno heard a tiny voice. “Help! I can’t find my way home!”",
         "No meio da neve a rodopiar, o Bruno ouviu uma vozinha. — Socorro! Não encontro o caminho para "
         "casa!"),
        (S(B("storm"), SN(47, 150, big=True), G(0.28), E(bush, 50, 20, 2.6), E(rabbit, 50, 16, 1.2, mood="sad")),
         "It was Pip, a little rabbit, shivering under a bush.",
         "Era a Pipa, uma coelhinha, a tremer debaixo de um arbusto."),
        (S(B("storm"), SN(48, 120), G(0.24), E(bear, 36, 16, 1.5, lantern_on=True, scarf="#e63946", mood="happy"),
           E(rabbit, 72, 16, 1.0, mood="happy", flip=True)),
         "“Follow my light,” said Bruno kindly. “You can stay with me tonight.”",
         "— Segue a minha luz — disse o Bruno, com carinho. — Podes ficar comigo esta noite."),
        (S(B("storm"), SN(49, 120), G(0.24), E(tree, 86, 16, 1.2), E(fox, 54, 16, 1.4, mood="sad", snowy=True, flip=True)),
         "A little further on, they found Rusty the fox, his tail all covered in snow.",
         "Um pouco mais à frente, encontraram o Ruivo, uma raposa com a cauda toda coberta de neve."),
        (S(B("storm"), SN(50, 100), G(0.24), E(bear, 26, 16, 1.3, lantern_on=True, scarf="#e63946"),
           E(rabbit, 56, 16, 0.9, mood="big"), E(fox, 80, 16, 1.0, mood="happy", snowy=True, flip=True)),
         "“My den is buried in snow,” sniffed Rusty. “Then come with us!” said Pip.",
         "— A minha toca ficou enterrada na neve — fungou o Ruivo. — Então vem connosco! "
         "— disse a Pipa."),
        (S(B("storm"), SN(51, 100), G(0.22), E(tree, 62, 16, 1.6), E(owl, 52, 44, 0.9, mood="sad"),
           E(bear, 24, 14, 1.2, lantern_on=True, scarf="#e63946", mood="surprised")),
         "Then they heard “Hoo-hoo!” from above. The wind had broken Olive the owl’s branch.",
         "Depois ouviram “U-uh!” lá de cima. O vento tinha partido o ramo da Oliva, a coruja."),
        (S(B("night"), ST(52, 40), SN(53, 50), G(0.24), E(bear, 14, 16, 1.0, lantern_on=True, scarf="#e63946"),
           E(rabbit, 32, 16, 0.6), E(fox, 44, 16, 0.65, flip=True), E(owl, 56, 16, 0.6),
           E(mouse, 66, 16, 0.5, shirt="#4cc9f0"), E(mouse, 72, 16, 0.45, shirt="#ff70a6"),
           E(deer, 88, 16, 0.8, bell=False, flip=True), E(bird, 40, 46, 0.6), E(bird, 52, 52, 0.55)),
         "One by one, more friends followed the glowing lantern: two mice, a deer and a family of birds.",
         "Um a um, mais amigos seguiram a lanterna brilhante: dois ratinhos, um veado e uma família de "
         "pássaros."),
        (S(B("night"), ST(54), SN(55, 60), G(0.24), E(cave_mouth, 50, 16, 1.6), E(tree, 10, 16, 1.0), E(tree, 92, 16, 1.0),
           E(bear, 26, 14, 0.9, lantern_on=True, scarf="#e63946"), E(rabbit, 76, 14, 0.6, flip=True)),
         "At last, they reached Bruno’s cozy cave.",
         "Finalmente, chegaram à gruta aconchegante do Bruno."),
        (S(CAVE(), E(lantern, 50, 16, 1.2), E(bear, 22, 8, 1.3, mood="big"), E(rabbit, 72, 8, 0.9),
           E(fox, 88, 8, 0.9, flip=True), E(honey, 38, 10, 1.3), E(berries, 60, 10, 1.4), E(carrot, 66, 12, 1.2)),
         "Bruno shared his honey. Rusty shared his berries. Pip shared her carrots.",
         "O Bruno partilhou o seu mel. O Ruivo partilhou as suas amoras. A Pipa partilhou as suas cenouras."),
        (S(CAVE(), E(lantern, 50, 14, 1.1), E(mouse, 36, 10, 0.9, shirt="#4cc9f0", mood="big"),
           E(mouse, 64, 10, 0.9, shirt="#ff70a6", mood="big", flip=True), E(bird, 24, 40, 0.9), E(bird, 76, 42, 0.9, flip=True),
           E(notes, 36, 50, 1.0), E(notes, 56, 56, 0.9)),
         "The mice sang a Christmas song, and the birds joined in: tweet, tweet, tweet!",
         "Os ratinhos cantaram uma canção de Natal e os pássaros juntaram-se a eles: piu, piu, piu!"),
        (S(CAVE(), E(lantern, 50, 12, 1.0), E(bear, 20, 6, 1.1), E(fox, 36, 6, 0.8, flip=True), E(rabbit, 64, 6, 0.75),
           E(owl, 80, 6, 0.8), E(deer, 90, 30, 0.6, bell=False, flip=True), E(heart, 50, 50, 1.4)),
         "Outside, the storm roared. But inside, everyone was warm and safe.",
         "Lá fora, a tempestade rugia. Mas lá dentro, estavam todos quentinhos e seguros."),
        (S(CAVE(), E(lantern, 50, 10, 0.9), E(bear, 30, 6, 1.5, mood="happy"), E(rabbit, 72, 6, 1.2, mood="big", flip=True)),
         "“Bruno,” asked Pip quietly, “is this what Christmas is?”",
         "— Bruno — perguntou a Pipa baixinho —, é isto o Natal?"),
        (S(CAVE(), E(lantern, 50, 30, 1.4), E(bear, 50, 4, 1.2), E(fox, 20, 6, 0.8, flip=True), E(rabbit, 80, 6, 0.7),
           E(owl, 30, 30, 0.7), E(mouse, 70, 30, 0.6, shirt="#4cc9f0")),
         "Bruno looked at all his friends gathered around the lantern’s warm glow, and he smiled.",
         "O Bruno olhou para todos os amigos reunidos à volta do brilho quentinho da lanterna e sorriu."),
        (S(CAVE(), E(bear, 50, 4, 2.0, mood="big", lantern_on=True), SP((20, 50, 1), (80, 54, 1))),
         "“Yes,” he said. “I think it is.”",
         "— Sim — respondeu ele. — Acho que é."),
        (S(CAVE(), E(lantern, 50, 18, 1.4), E(heart, 50, 50, 1.4), E(bear, 16, 6, 0.9), E(fox, 32, 6, 0.6, flip=True),
           E(rabbit, 68, 6, 0.55), E(owl, 84, 6, 0.6)),
         "Because Christmas isn’t only lights and presents. It’s sharing what you have, and making room "
         "for everyone.",
         "Porque o Natal não é só luzes e presentes. É partilhar o que temos e arranjar lugar para todos."),
        (S(B("day"), G(0.3), E(tree, 10, 22, 1.2), E(tree, 90, 20, 1.2), E(cave_mouth, 50, 20, 1.5, lit=False),
           E(bear, 50, 20, 0.6, sleeping=True), E(rabbit, 30, 20, 0.6, mood="sleep"), E(zzz, 54, 38, 1.2, col="#4a5468")),
         "When morning came, the forest was white and quiet — and Bruno, at last, fell happily asleep.",
         "Quando a manhã chegou, a floresta estava branca e silenciosa — e o Bruno, finalmente, "
         "adormeceu feliz."),
    ],
))

# ======================================================================= BOOK 4
BAKE = dict(wall="#f6e7cb", floor="#9c6644", pattern="stripes", floor_h=0.22)
MIA = dict(col="#b8aeb8", apron=True, hat=True)
BOOKS.append(dict(
    slug="04-mias-christmas-bake",
    num=4,
    title={"en": "Mia Mouse’s Big Christmas Bake", "pt": "A Grande Fornada de Natal da Ratinha Mia"},
    subtitle={"en": "A funny Christmas story about teamwork, mistakes and the sweetest surprises",
              "pt": "Uma história de Natal divertida sobre trabalho de equipa, erros e as surpresas mais doces"},
    theme={"en": "The sweetest things are the ones we make together.",
           "pt": "As coisas mais doces são as que fazemos juntos."},
    questions={"en": ["What went wrong when Mia was baking?",
                      "How did Mia's friends help her?",
                      "What is something you like to do together with your friends or family?"],
               "pt": ["O que correu mal quando a Mia estava a fazer bolachas?",
                      "Como é que os amigos ajudaram a Mia?",
                      "O que gostas de fazer em conjunto com os teus amigos ou a tua família?"]},
    blurb={"en": "Mia the mouse has a big plan: to bake a Christmas cookie for every single mouse in Cheeseville! "
                 "But between flour explosions and burnt cookies, her plan starts to crumble... until a knock at "
                 "the door brings the best ingredient of all: friends.",
           "pt": "A ratinha Mia tem um grande plano: fazer uma bolacha de Natal para cada ratinho da Vila "
                 "Queijinho! Mas entre explosões de farinha e bolachas queimadas, o plano começa a desfazer-se "
                 "em migalhas... até que alguém bate à porta e traz o melhor ingrediente de todos: amigos."},
    cover=S(IN(**BAKE), E(window, 80, 52, 0.9, night=True), E(giant_cookie, 50, 36, 0.9),
            E(mouse, 22, 8, 1.3, mood="big", **MIA), E(mouse, 78, 8, 1.1, shirt="#4cc9f0", mood="big", flip=True),
            E(mouse, 62, 6, 0.9, shirt="#ff70a6", mood="big"), SP((20, 60, 1), (82, 34, 0.8))),
    coloring=S(E(giant_cookie, 50, 46, 0.9), E(mouse, 24, 8, 1.4, apron=True, hat=True),
               E(mouse, 76, 8, 1.2, shirt="#ffffff", flip=True)),
    pages=[
        (S(IN(**BAKE), E(mousehole, 50, 22, 1.8), E(mouse, 50, 22, 0.9, mood="happy", **MIA)),
         "Under the floor of the old village bakery lived a tiny mouse named Mia.",
         "Debaixo do soalho da velha padaria da vila vivia uma ratinha muito pequenina chamada Mia."),
        (S(IN(**BAKE), DK(0.25), E(table, 50, 22, 1.8), E(cookie, 30, 52, 1.4), E(cookie, 46, 52, 1.4, shape="tree"),
           E(cookie, 62, 52, 1.4, shape="round"), E(cookie, 74, 54, 1.2), E(mousehole, 14, 22, 1.4),
           E(mouse, 14, 22, 0.7, mood="big", **MIA)),
         "Every night, she watched the baker make bread, buns, and wonderful Christmas cookies.",
         "Todas as noites, via o padeiro fazer pão, pãezinhos e maravilhosas bolachas de Natal."),
        (S(IN(**BAKE), E(mouse, 50, 22, 2.0, mood="big", **MIA), SP((24, 50, 1.2), (76, 56, 1), (70, 30, 0.8))),
         "“This year,” said Mia, “I’m going to bake a cookie for every single mouse in "
         "Cheeseville!”",
         "— Este ano — disse a Mia —, vou fazer uma bolacha para cada ratinho da Vila "
         "Queijinho!"),
        (S(IN(**BAKE), E(flour_sack, 22, 22, 1.4, label="flour"), E(flour_sack, 78, 22, 1.1, label="sugar"),
           E(jar, 64, 22, 1.4, col="#fff3b0"), E(bowl, 42, 22, 1.2), E(mouse, 50, 22, 1.1, mood="happy", **MIA)),
         "She tied on her apron and gathered flour, sugar, butter and a pinch of cinnamon.",
         "Pôs o avental e juntou farinha, açúcar, manteiga e uma pitada de canela."),
        (S(IN(**BAKE), E(bowl, 50, 22, 1.6), E(flour_cloud, 50, 50, 1.6)),
         "She mixed and stirred and rolled. But the bowl was so big that... POOF! Flour everywhere!",
         "Misturou, mexeu e estendeu a massa. Mas a tigela era tão grande que... PUF! Farinha por todo o "
         "lado!"),
        (S(IN(**BAKE), E(mouse, 50, 22, 2.0, mood="big", flour=True, **MIA), SP((30, 60, 0.8), (70, 58, 0.7), col="#ffffff")),
         "Mia looked like a little snow-mouse! She giggled, shook herself off and started again.",
         "A Mia parecia uma ratinha de neve! Riu-se, sacudiu-se e começou outra vez."),
        (S(IN(**BAKE), E(oven, 70, 22, 1.4), E(cookie, 26, 28, 1.1), E(cookie, 38, 28, 1.1, shape="tree"),
           E(cookie, 32, 40, 1.1, shape="round"), E(mouse, 46, 22, 1.0, mood="happy", **MIA)),
         "She cut out stars, trees and bells, and popped them into the little oven.",
         "Recortou estrelas, árvores e sinos e meteu-os no pequeno forno."),
        (S(IN(**BAKE), E(oven, 56, 22, 1.5, smoky=True), E(mouse, 24, 22, 1.2, mood="surprised", **MIA)),
         "But Mia was so busy that she forgot all about the time. Sniff, sniff... something smelled smoky!",
         "Mas a Mia estava tão ocupada que se esqueceu das horas. Snif, snif... cheirava a queimado!"),
        (S(IN(**BAKE), E(cookie, 30, 36, 1.4, burnt=True), E(cookie, 46, 40, 1.4, burnt=True, shape="tree"),
           E(cookie, 64, 36, 1.4, burnt=True, shape="round"), E(smoke, 46, 50, 0.8), E(mouse, 76, 22, 1.2, mood="sad", **MIA)),
         "The cookies were as black as coal. Mia sat down, and a tear rolled down her little nose.",
         "As bolachas estavam pretas como carvão. A Mia sentou-se e uma lágrima escorreu-lhe pelo narizinho."),
        (S(IN(**BAKE), DK(0.3), E(mouse, 50, 22, 2.0, mood="sad", **MIA)),
         "“There isn’t enough time to make them all,” she sniffled. “Christmas is ruined.”",
         "— Já não há tempo para as fazer todas — fungou ela. — O Natal ficou estragado."),
        (S(IN(**BAKE), E(mousehole, 50, 22, 3.0), E(mouse, 34, 22, 1.0, shirt="#4cc9f0", mood="happy"),
           E(mouse, 50, 22, 1.0, shirt="#ff70a6", mood="happy"), E(mouse, 66, 22, 0.75, shirt="#06d6a0", mood="big")),
         "Knock, knock! It was her friends: Theo, Lola and little Benny.",
         "Truz, truz! Eram os amigos dela: o Teo, a Lola e o pequeno Beni."),
        (S(IN(**BAKE), E(mouse, 34, 22, 1.6, shirt="#ff70a6", mood="surprised"), E(mouse, 70, 22, 1.3, mood="sad", flip=True, **MIA)),
         "“We smelled smoke! Are you all right, Mia?” asked Lola.",
         "— Cheirou-nos a fumo! Estás bem, Mia? — perguntou a Lola."),
        (S(IN(**BAKE), E(mouse, 50, 22, 2.0, shirt="#4cc9f0", mood="big"), SP((26, 52, 1), (74, 50, 1))),
         "When they heard what had happened, Theo rolled up his sleeves. “Then we’ll help!”",
         "Quando ouviram o que tinha acontecido, o Teo arregaçou as mangas. — Então nós ajudamos!"),
        (S(IN(**BAKE), E(bowl, 50, 22, 1.5), E(mouse, 24, 22, 1.0, shirt="#4cc9f0"), E(mouse, 76, 22, 1.0, shirt="#ff70a6", flip=True),
           E(mouse, 64, 38, 0.7, shirt="#06d6a0", mood="surprised"), E(mouse, 36, 38, 0.8, mood="big", **MIA)),
         "Theo measured. Lola mixed. Benny cracked a tiny egg (and only dropped one!).",
         "O Teo mediu. A Lola misturou. O Beni partiu um ovinho (e só deixou cair um!)."),
        (S(IN(**BAKE), E(oven, 78, 22, 1.2), E(mouse, 20, 22, 1.0, shirt="#4cc9f0", mood="big"),
           E(mouse, 38, 22, 1.0, mood="big", **MIA), E(mouse, 56, 22, 1.0, shirt="#ff70a6", mood="big"),
           E(notes, 30, 52, 1.0, col="#9c6644"), E(notes, 54, 58, 0.9, col="#9c6644")),
         "They laughed and sang while they baked, and the kitchen grew warm and happy.",
         "Riram e cantaram enquanto cozinhavam, e a cozinha foi ficando quentinha e feliz."),
        (S(IN(**BAKE), E(mouse, 50, 22, 2.0, mood="big", **MIA), E(sparkle, 74, 62, 2.0), E(sparkle, 26, 58, 1.2)),
         "“I have an idea!” said Mia. “Instead of lots of little cookies... let’s make ONE "
         "giant one!”",
         "— Tive uma ideia! — disse a Mia. — Em vez de muitas bolachas pequeninas... vamos "
         "fazer UMA gigante!"),
        (S(IN(**BAKE), E(giant_cookie, 50, 46, 0.9, decorated=False), E(mouse, 16, 22, 1.0, mood="big", **MIA),
           E(mouse, 84, 22, 1.0, shirt="#4cc9f0", flip=True), E(mouse, 32, 22, 0.8, shirt="#ff70a6"),
           E(mouse, 68, 22, 0.7, shirt="#06d6a0", mood="big")),
         "Together, they shaped the biggest star cookie that Cheeseville had ever seen.",
         "Juntos, moldaram a maior bolacha em forma de estrela que a Vila Queijinho alguma vez tinha visto."),
        (S(IN(**BAKE), E(giant_cookie, 50, 46, 0.9), E(mouse, 16, 22, 1.0, mood="big", **MIA),
           E(mouse, 84, 22, 1.0, shirt="#4cc9f0", mood="big", flip=True)),
         "They decorated it with sprinkles, icing and a shiny red cherry right in the middle.",
         "Decoraram-na com pepitas coloridas, glacé e uma cereja vermelha e brilhante mesmo no meio."),
        (S(IN(**BAKE), E(window, 50, 60, 0.9, night=False), E(giant_cookie, 50, 34, 0.6),
           *[E(mouse, x, 14 + (i % 2) * 6, 0.6, shirt=c_, mood="big", flip=x > 50)
             for i, (x, c_) in enumerate(((8, "#e63946"), (20, "#4361ee"), (32, "#f4a261"), (68, "#9b5de5"),
                                           (80, "#2a9d8f"), (92, "#ffd166")))]),
         "On Christmas morning, every mouse in town came to share a piece.",
         "Na manhã de Natal, todos os ratinhos da vila vieram partilhar um bocadinho."),
        (S(IN(**BAKE), *[E(mouse, x, 22, 0.9, shirt=c_, mood="big", flip=x > 50)
                          for (x, c_) in ((14, "#e63946"), (32, "#4cc9f0"), (68, "#ff70a6"), (86, "#06d6a0"))],
           E(mouse, 50, 22, 1.1, mood="big", **MIA), SP((20, 60, 1), (50, 66, 1.2), (80, 60, 1)),
           E(heart, 34, 54, 0.8), E(heart, 66, 54, 0.8)),
         "“This is the best cookie EVER!” everyone cheered.",
         "— Esta é a melhor bolacha de SEMPRE! — gritaram todos."),
        (S(IN(**BAKE), E(mouse, 50, 22, 2.0, mood="happy", **MIA), E(cookie, 80, 56, 1.4), E(heart, 20, 56, 1.2)),
         "Mia smiled. Her plan hadn’t gone the way she expected. It had gone even better!",
         "A Mia sorriu. O plano não tinha corrido como ela esperava. Tinha corrido ainda melhor!"),
        (S(IN(**BAKE), E(window, 50, 58, 0.9, night=True), E(mouse, 26, 22, 1.2, shirt="#4cc9f0", mood="big"),
           E(mouse, 50, 22, 1.3, mood="big", **MIA), E(mouse, 74, 22, 1.2, shirt="#ff70a6", mood="big", flip=True),
           E(mouse, 62, 22, 0.8, shirt="#06d6a0", mood="big"), E(heart, 50, 50, 1.2)),
         "Because the sweetest things of all are the ones we make together. Merry Christmas!",
         "Porque as coisas mais doces de todas são as que fazemos juntos. Feliz Natal!"),
    ],
))

# ======================================================================= BOOK 5
SHOP = dict(wall="#e9d5b7", floor="#8d5a3b", pattern="stripes")
ELVES = [dict(skin="#f1c27d", suit="#2d9a4e", hair="#7a4b2a"), dict(skin="#8d5524", suit="#2a9d8f", hair="#1b1212"),
         dict(skin="#ffdbac", suit="#4361ee", hair="#e9c46a"), dict(skin="#c68642", suit="#9b5de5", hair="#3b2a2a")]
BOOKS.append(dict(
    slug="05-night-the-elves-overslept",
    num=5,
    title={"en": "The Night the Elves Overslept", "pt": "A Noite em que os Duendes Adormeceram"},
    subtitle={"en": "An exciting Christmas story about courage, helping and working together",
              "pt": "Uma história de Natal emocionante sobre coragem, entreajuda e trabalho de equipa"},
    theme={"en": "When we all help, even the biggest job becomes possible.",
           "pt": "Quando todos ajudamos, até o maior trabalho se torna possível."},
    questions={"en": ["Why were all the elves asleep?",
                      "Who helped Nico wrap the presents, and how?",
                      "How can you help someone at home this Christmas?"],
               "pt": ["Porque é que os duendes estavam todos a dormir?",
                      "Quem ajudou o Nico a embrulhar os presentes, e como?",
                      "Como podes ajudar alguém lá em casa neste Natal?"]},
    blurb={"en": "It's Christmas Eve at the top of the world, and the elves have worked so hard that they have all "
                 "fallen fast asleep! Only Nico, the youngest elf, is awake — and not a single present is "
                 "wrapped. Can one small elf and some very special friends of the North save Christmas in time?",
           "pt": "É Véspera de Natal no topo do mundo e os duendes trabalharam tanto que adormeceram todos! Só o "
                 "Nico, o duende mais novo, está acordado — e nem um único presente está embrulhado. Será "
                 "que um pequeno duende e uns amigos muito especiais do Norte conseguem salvar o Natal a tempo?"},
    cover=S(B("night"), ST(61, 100), AU(), E(moon, 76, 80, 0.9), G(0.24), VIL(16), E(sleigh, 24, 46, 0.6),
            E(deer, 42, 48, 0.4, flip=True), E(deer, 52, 50, 0.4, flip=True), E(elf, 50, 14, 1.1, mood="big", arms="up", **NICO),
            E(gift_pile, 76, 14, 0.7, n=5)),
    coloring=S(G(0.2), E(elf, 34, 12, 1.4, arms="up", **NICO), E(gift_pile, 72, 12, 0.9, n=6),
               E(deer, 80, 44, 0.7, flip=True)),
    pages=[
        (S(B("night"), ST(62, 100), AU(), E(moon, 18, 78, 0.8), G(0.26), VIL(18)),
         "At the very top of the world, where the snow never melts, there is a busy little village.",
         "Lá no topo do mundo, onde a neve nunca derrete, há uma pequena aldeia muito atarefada."),
        (S(IN(**SHOP), E(table, 50, 24, 2.0), E(drum, 34, 52, 1.2), E(drum, 56, 52, 1.0, col="#4361ee"),
           E(gift, 70, 52, 1.0), E(elf, 14, 22, 1.0, mood="happy", **ELVES[1]), E(elf, 86, 22, 1.0, mood="big", flip=True, **ELVES[2])),
         "All year long, the elves make toys there: trains, dolls, drums and spinning tops.",
         "Durante o ano inteiro, os duendes fazem brinquedos: comboios, bonecas, tambores e piões."),
        (S(IN(**SHOP), E(elf, 22, 22, 1.2, mood="sleep", **ELVES[0]), E(elf, 44, 22, 1.2, mood="sleep", **ELVES[1]),
           E(elf, 66, 22, 1.2, mood="sleep", **ELVES[2]), E(elf, 86, 22, 1.2, mood="sleep", **ELVES[3])),
         "By Christmas Eve, they had worked so hard that they all sat down for a little rest...",
         "Na Véspera de Natal, já tinham trabalhado tanto que se sentaram todos para descansar um "
         "bocadinho..."),
        (S(IN(**SHOP), DK(0.25), E(elf, 34, 24, 1.1, sleeping=True, **ELVES[0]), E(elf, 80, 24, 1.1, sleeping=True, **ELVES[1]),
           E(elf, 56, 40, 1.0, sleeping=True, **ELVES[2]), E(zzz, 30, 40, 1.4), E(zzz, 74, 42, 1.4), E(zzz, 50, 58, 1.2)),
         "...and fell fast asleep! Zzzzz...",
         "...e adormeceram profundamente! Zzzzz..."),
        (S(IN(**SHOP), E(elf, 18, 24, 0.9, sleeping=True, **ELVES[0]), E(elf, 92, 24, 0.9, sleeping=True, **ELVES[1]),
           E(elf, 52, 22, 1.6, mood="surprised", **NICO)),
         "Only one elf was still awake: Nico, the youngest of them all.",
         "Só um duende continuava acordado: o Nico, o mais novo de todos."),
        (S(IN(**SHOP), E(clock, 72, 56, 2.2, hour=9, minute=0), E(elf, 30, 22, 1.4, mood="surprised", arms="up", **NICO),
           E(drum, 58, 22, 1.0), E(drum, 80, 22, 1.0, col="#2a9d8f"), E(drum, 70, 30, 0.8, col="#ffd166")),
         "He looked at the clock. “Oh no! Santa leaves in three hours — and not one present is "
         "wrapped!”",
         "Olhou para o relógio. — Oh, não! O Pai Natal parte daqui a três horas — e nem um presente "
         "está embrulhado!"),
        (S(IN(**SHOP), E(elf, 50, 22, 1.4, mood="big", arms="up", **NICO), E(elf, 20, 26, 0.9, sleeping=True, **ELVES[2]),
           E(elf, 88, 26, 0.9, sleeping=True, **ELVES[3]), E(zzz, 16, 40, 1.6), E(zzz, 84, 40, 1.6)),
         "“WAKE UP!” Nico shouted. But the elves just snored even louder. Snoooore!",
         "— ACORDEM! — gritou o Nico. Mas os duendes só ressonaram ainda mais alto. Rrrronc!"),
        (S(IN(**SHOP), DK(0.15), E(elf, 50, 18, 2.0, mood="happy", **NICO), SP((22, 50, 1), (78, 54, 1))),
         "Nico took a deep breath. “If they can’t help, I’ll find someone who can.”",
         "O Nico respirou fundo. — Se eles não podem ajudar, vou encontrar quem possa."),
        (S(B("night"), ST(63, 100), AU(), G(0.24), E(house, 16, 16, 0.6), E(elf, 52, 16, 1.5, mood="big", arms="up", **NICO),
           E(tree, 86, 16, 1.0)),
         "He ran out into the snow and called: “Friends of the North! Christmas needs you!”",
         "Correu lá para fora, para a neve, e chamou: — Amigos do Norte! O Natal precisa de vocês!"),
        (S(B("night"), ST(64, 80), AU(), G(0.26), E(bear, 24, 16, 1.2, col=WHITE), E(deer, 76, 16, 1.0, flip=True),
           E(rabbit, 46, 16, 0.6, col=WHITE), E(rabbit, 54, 16, 0.55, col=WHITE), E(rabbit, 62, 16, 0.5, col=WHITE),
           E(owl, 50, 50, 0.8, col="#eeeeee")),
         "Out came the reindeer, a big polar bear, three Arctic hares and a snowy owl.",
         "Apareceram as renas, um grande urso-polar, três lebres-do-ártico e uma coruja-das-neves."),
        (S(B("night"), ST(65, 80), AU(), G(0.24), E(bear, 34, 16, 1.6, col=WHITE, mood="happy"),
           E(elf, 72, 16, 1.2, mood="big", flip=True, **NICO)),
         "“Tell us what to do,” said the polar bear with a friendly smile.",
         "— Diz-nos o que temos de fazer — disse o urso-polar, com um sorriso simpático."),
        (S(IN(**SHOP), E(rabbit, 22, 22, 1.0, col=WHITE, mood="big"), E(rabbit, 50, 22, 1.0, col=WHITE, mood="happy"),
           E(rabbit, 78, 22, 1.0, col=WHITE, mood="big", flip=True), E(gift, 36, 22, 1.2, col="#e63946"),
           E(gift, 64, 22, 1.2, col="#4361ee")),
         "The hares folded the wrapping paper: fold, fold, fold!",
         "As lebres dobraram o papel de embrulho: dobra, dobra, dobra!"),
        (S(IN(**SHOP), E(bear, 44, 22, 1.5, col=WHITE, mood="big"), E(gift_pile, 76, 22, 0.8, n=6)),
         "The polar bear carried the boxes in his big, soft paws.",
         "O urso-polar carregou as caixas nas suas patas grandes e fofinhas."),
        (S(IN(**SHOP), E(gift_pile, 44, 22, 1.1, n=7), E(owl, 46, 50, 0.7, col="#eeeeee", mood="happy"),
           E(deer, 82, 22, 1.0, flip=True)),
         "The owl tied the ribbons with her beak, and the reindeer stacked the presents high.",
         "A coruja atou as fitas com o bico e as renas empilharam os presentes bem alto."),
        (S(IN(**SHOP), E(scroll, 70, 46, 1.8), E(elf, 34, 22, 1.4, mood="happy", **NICO), E(gift_pile, 82, 22, 0.6, n=4)),
         "Nico ran here and there, checking every single name on the list.",
         "O Nico corria de um lado para o outro, a verificar cada nome da lista."),
        (S(IN(**SHOP), E(clock, 50, 60, 1.8, hour=11, minute=30), E(rabbit, 16, 22, 0.7, col=WHITE, mood="big"),
           E(bear, 36, 22, 0.9, col=WHITE, mood="big"), E(elf, 60, 22, 1.0, mood="big", arms="up", **NICO),
           E(deer, 84, 22, 0.8, flip=True), E(gift, 50, 22, 0.8)),
         "Tick-tock went the clock. Wrap, tie, stack! Faster and faster!",
         "Tique-taque, fazia o relógio. Embrulhar, atar, empilhar! Cada vez mais depressa!"),
        (S(IN(**SHOP), E(clock, 82, 62, 1.4, hour=12, minute=0), E(gift_pile, 46, 22, 1.4, n=7),
           E(elf, 82, 22, 1.1, mood="big", arms="up", flip=True, **NICO), SP((20, 62, 1), (56, 70, 0.9))),
         "Just as the clock struck midnight, the very last bow was tied.",
         "Mesmo quando o relógio bateu a meia-noite, o último laço ficou atado."),
        (S(IN(**SHOP), E(gift_pile, 30, 22, 1.0, n=7), E(santa, 70, 22, 1.4, mood="surprised", flip=True)),
         "Santa came in, rubbing his eyes. “Ho, ho, ho! Who did all of this?”",
         "O Pai Natal entrou, a esfregar os olhos. — Ho, ho, ho! Quem fez tudo isto?"),
        (S(IN(**SHOP), E(elf, 50, 22, 1.4, mood="big", arms="up", **NICO), E(bear, 20, 22, 1.0, col=WHITE, mood="big"),
           E(deer, 82, 22, 0.9, flip=True), E(rabbit, 66, 22, 0.6, col=WHITE, mood="big"), E(owl, 36, 50, 0.6, col="#eeeeee"),
           E(heart, 50, 60, 1.0)),
         "“We did,” said Nico. “All of us, together!”",
         "— Fomos nós — disse o Nico. — Todos juntos!"),
        (S(IN(**SHOP), E(santa, 34, 22, 1.5, mood="big"), E(elf, 70, 22, 1.3, mood="big", arms="up", flip=True, **NICO),
           SP((56, 60, 1), (84, 62, 0.9))),
         "Santa smiled from ear to ear. “Then tonight, Nico, you shall ride with me!”",
         "O Pai Natal sorriu de orelha a orelha. — Então esta noite, Nico, vais comigo!"),
        (S(B("night"), ST(66, 120), AU(), E(moon, 60, 52, 2.2), E(sleigh, 42, 40, 1.1),
           E(deer, 70, 44, 0.6, flip=True), E(deer, 84, 48, 0.6, flip=True), VIL(4)),
         "And off they flew across the starry sky, while the elves dreamed sweet dreams below.",
         "E lá foram eles a voar pelo céu estrelado, enquanto os duendes tinham sonhos doces lá em baixo."),
        (S(B("night"), ST(67, 100), AU(), E(moon, 82, 76, 0.8), G(0.24), VIL(16), E(sleigh, 30, 64, 0.45),
           E(deer, 44, 66, 0.3, flip=True), SP((60, 60, 0.8), (16, 56, 0.6))),
         "Because when we all help, even the biggest job becomes possible. Merry Christmas!",
         "Porque quando todos ajudamos, até o maior trabalho se torna possível. Feliz Natal!"),
    ],
))
