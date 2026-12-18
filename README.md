# Jumpy — Jogo em Pygame

Jogo de plataformas infinito ("Jumpy") feito em Python com Pygame, como projeto escolar.

## Estrutura

- `jogo.py` — jogo principal (menu, personagem, plataformas, inimigos, pontuação, fim de jogo)
- `enemy.py` — classe `Enemy` (pássaro/inimigo)
- `spritesheet.py` — classe `SpriteSheet` (recorte de sprites)
- `assets/` — imagens e sons do jogo (fundo, sprites do Jumpy, plataforma, pássaro, músicas/efeitos)
- `pastaTeste/score.txt` — pontuação máxima guardada

## Como executar

```bash
pip install -r requirements.txt
python jogo.py
```

## Controlos

- `←` / `→` — mover o personagem
- `Espaço` — saltar / reiniciar após fim de jogo
- `Enter` — selecionar personagem no menu

## Notas

- Os caminhos dos assets foram alterados de absolutos (`C:/Users/.../.venv/assets/...`) para relativos (`assets/...`) para o jogo correr em qualquer máquina.
- Os volumes de música/efeitos em `jogo.py` estão a `0.0` (silenciados) na versão canónica; altera `set_volume(...)` se quiseres som.
- Créditos dos assets de terceiros (sprites/sons/música) pertencem aos respetivos autores — verifica as licenças antes de publicar.
