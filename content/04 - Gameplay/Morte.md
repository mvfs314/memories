---
title: 🐾 Morte — O gato vem buscar
---
> [!abstract] Resumo
> Quando a barra de vida do protagonista esvazia, ele cai e **o gato vem buscá-lo**. Isso mostra que, mesmo mortos, os gatos continuam ajudando o protagonista.

## 📜 Regras

- A morte é mecânica: o protagonista toma dano e a barra de vida esvazia.
- Quando o protagonista cai, **o jogador passa a controlar o gato**, que vai buscá-lo.
- Os gatos **nunca sofrem dano**, então o trecho com o gato é um respiro depois da derrota, sem perigo.
- No final do jogo, quando o jogador descobre que os gatos já estavam mortos, essa mecânica ganha outro sentido: eram eles que vinham buscar o protagonista o tempo todo.

## 🌑 Onde o gato anda

- O gato anda pelo **vazio escuro das memórias** (a passagem neutra / lugares obscuros da mente, ver [[Transições]]). Isso mostra que o gato anda dentro da memória em si e tem livre acesso a ela, enquanto o protagonista só visita.
- A exploração é **curta e simples**, **sem inimigos**.
- Pelo caminho há **ecos do ponto de vista do gato**: memórias pequenas do cotidiano, contadas pela rotina dele. Exemplos:
  - "lá vem ele fazendo aquela vozinha de novo para me dar comida... mas ah! eu gosto";
  - "nossa, ele não chega logo do trabalho, vou ficar miando na porta".
- O caminho é **linear**: sem bifurcações, para o jogador não ter motivo de se matar de propósito só para explorar. Pode ir da esquerda para a direita ou da direita para a esquerda, com **pulos e descidas**, mas sempre um caminho só.
- No fim do caminho está o **protagonista caído**; quando o gato chega até ele, ele é restaurado (ver abaixo).

## ⚙️ Geração procedural

- Só **essas salas de resgate** são procedurais: a cada morte, o gato atravessa um caminho diferente.
- O jogo **cria o caminho do zero**, em vez de sortear salas prontas: um "passeio de plataformas" em que ele sorteia o tamanho de cada plataforma, o vão até a anterior e se ela fica na mesma altura, mais baixa ou um pouco mais alta.
- Os limites do sorteio vêm do **pulo do gato** (altura e distância que ele alcança), assim o caminho **sempre pode ser atravessado**.
- Os ecos são sorteados e colocados em algumas plataformas.
- O jogo decide quantas plataformas gerar (ex.: de 8 a 12). Na **última** ele coloca o protagonista caído; essa plataforma pode ser um pouco maior e plana, para o encontro ter espaço e a câmera enquadrar os dois.
- Para ir da direita para a esquerda dá para espelhar o caminho gerado, sem desenhar tudo de novo.
- Ainda é preciso fazer a **arte** (chão, visual do vazio, fragmentos); o jogo só gera a posição das plataformas.

## 💗 Recuperação de vida

- Quanto **maior o vínculo** do jogador com o gato, **mais vida o gato restaura** ao protagonista.
- A restauração acontece de um jeito **fofo**: o gato **senta na barriga** do protagonista, **senta na cara**, **se esfrega nele** ou outra coisa a definir.

---

> [!todo] A fazer
> Melhorar a ideia:
> - **A restauração de vida:** definir os gestos do gato (sentar na barriga, na cara, se esfregar, outros), se mudam conforme o gato ou o nível de vínculo, e quanta vida volta em cada nível de vínculo.
> - **O que o gato faz exatamente ao chegar:** só restaura a vida ou também leva o protagonista de volta, chama ajuda, guia até um lugar seguro?
> - **Qual gato vem:** o que estava junto na hora da morte ou outro?
> - **Inimigos de onde o protagonista caiu:** somem, ficam parados ou continuam lá?
> - **Duração e dificuldade:** quanto tempo dura o trecho (o desafio é só pular e explorar).
> - **Ecos do gato:** escrever os primeiros ecos e decidir quantos por trecho.
> - **O que se perde ao morrer**, se algo.
> - Relação com o [[Esquecimento]]: o que acontece quando a morte vem de um gato sequestrado/sumido por completo.
