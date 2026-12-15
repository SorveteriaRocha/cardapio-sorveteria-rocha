# Cardápio — Sorvetes Rocha

Cardápio digital dos Sorvetes Rocha (@rocha.sorvetes), desde 1947 na Av. Dr. Altino Arantes, 90, Centro Histórico de São Sebastião (SP).

No ar em: https://cardapio-sorveteria-rocha.vercel.app

O site é só para consulta e não mostra preços: apresenta o que a loja vende (picolés de fruta à base de água, picolés cremosos à base de leite, zero açúcar, especiais, sorvete de massa, taças, açaí, café e bebidas, itens para viagem) e o horário de funcionamento, com busca e filtros (sem lactose, vegano, zero açúcar).

## Como atualizar o cardápio

Tudo que muda no dia a dia fica em **`dados.js`**. Não precisa mexer no layout.

- **Horário de funcionamento:** em `CONFIG.horarios` (0 = domingo; `null` = fechado). Para fechar à meia-noite ou depois, use `"00:00"`, `"01:00"` etc.
- **WhatsApp:** em `CONFIG.whatsapp` (o botão do rodapé abre a conversa nesse número). O número precisa ter WhatsApp, mesmo sendo fixo.
- **Categorias, sabores e produtos:** em `CATEGORIAS`. Picolés e sorvetes de massa usam `sabores` (com `cor` e `tags`: `sem-lactose`, `vegano`, `zero`); as demais categorias usam `itens` (`nome` e `desc`). Para marcar um sabor como acabado, use `esgotado: true`; para destacar, `novo: true` ou `casa: true`.
- **Fotos:** campo `foto` (uma foto) ou `fotos` (carrossel que passa sozinho) de cada categoria, na pasta `fotos/`. Os picolés usam `leque`: cada picolé recortado (`hd-agua-1.webp`, `hd-leite-1.webp` etc.) abre em leque e balança ao toque. Os sorvetes de massa usam `casquinha` (`hd-casquinha-*.webp`).
- **Ícones das categorias:** são desenhos feitos no `app.js` (`ICONES`), não fotos.

O horário é provisório e precisa ser confirmado com a loja.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `index.html` | Estrutura da página |
| `styles.css` | Visual |
| `app.js` | Monta o cardápio a partir dos dados, busca, filtros, carrossel e status aberto/fechado |
| `dados.js` | Categorias, sabores, produtos e horários |
| `topo.js` | Animações do cabeçalho: calda que escorre e selo que inclina e solta granulados ao toque |
| `fundo.js` | Fundo animado com picolés e granulados em traço fino |
| `fotos/` | Fotos e recortes usados no cardápio |
| `build.py` | Usado na publicação: copia os arquivos para `public/` e gera a imagem de prévia do link (`og.png`) e o ícone (`icone.png`) |
| `vercel.json` | Configuração da Vercel e cabeçalhos de segurança (CSP etc.) |

## Publicação na Vercel

- Install command: `python3 -m pip install --quiet --break-system-packages pillow==11.3.0`
- Build command: `python3 build.py`
- Output directory: `public`

As configurações acima também estão em `vercel.json`.

Para ver localmente sem a imagem de prévia, basta abrir `index.html` no navegador.
