<img src="assets/impressora.svg" width="100%" alt="Papel contínuo de impressora onde quatro objetos em ASCII 3D são impressos e rodam: um vírus (RAT Analyzer), uma casa (CADBuilder), um autocarro (Covilhã Desloca) e um planeta com um asteroide em órbita (Asteroides).">

Faço ferramentas, do motor à interface. Cada objeto da impressora é uma delas.

| Projeto | O que faz | Feito com |
|:--|:--|:--|
| **RAT Analyzer** | Procura trojans de acesso remoto num ficheiro: descompila-o, passa-lhe regras YARA, calcula o risco e pode observá-lo numa VM isolada. | Python, C#, React |
| **CADBuilder** | Desenho de edifícios em planta e em 3D, numa aplicação nativa que funciona offline. Em desenvolvimento. | Rust, egui, wgpu |
| **[Covilhã Desloca](https://github.com/tlxp/ProjetoPDM)** | App Android com rotas de autocarro e comboio. Projeto de grupo: fiz o motor de rotas e o backend. | Python, Kotlin, SQL |
| **Asteroides** | Base de dados de objetos próximos da Terra, com importação de CSV, triggers e gestão de alertas. | T-SQL, Python |

O código do Covilhã Desloca é aberto. Os outros três repositórios são privados.

<sub>A animação é um único SVG, sem JavaScript: [gerar.py](gerar.py) roda os objetos em 3D e converte-os em ASCII.</sub>
