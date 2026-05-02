# 📊 Sistema de Monitoramento de Nível de Água (Simulação)
Este projeto consiste em um sistema simples de monitoramento de um reservatório de água, executado no terminal.
A aplicação simula diferentes níveis de água e exibe mensagens de alerta coloridas, facilitando a visualização do estado atual do reservatório.
As cores são aplicadas utilizando a biblioteca Colorama, enquanto a variação dos níveis é simulada com a biblioteca Random.

📊O programa possui uma lista com cinco estados possíveis do reservatório:**Crítico**, **Baixo**, **Médio**, **Alto** e **Muito Alto (alerta)**.
Um estado é escolhido aleatoriamente, utilizando da biblioteca Random, simulando a leitura de um sensor. O estado selecionado é exibido no terminal com uma cor específica:

🔴 Crítico → Vermelho
🟡 Baixo → Amarelo
🟢 Médio → Verde
🔵 Alto → Ciano
🔵 Muito Alto (alerta) → Azul



Após a exibição, o estilo padrão do terminal é restaurado.

A linguagem utilizada foi: Python



