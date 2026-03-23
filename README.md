# 🧩 cubo_csTimer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Ursina](https://img.shields.io/badge/Ursina-Engine-orange?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)

> Simulador 3D interativo do cubo mágico com cronômetro integrado, geração de embaralhamentos e controles via teclado — inspirado no [csTimer](https://cstimer.net/).

---

## 📸 Preview

```
┌─────────────────────────────────────┐
│   R2 F' U L' D2 B R' F2 U' D ...   │  ← Scramble gerado
│                                     │
│         [ Cubo 3D Interativo ]      │  ← Renderização Ursina
│                                     │
│              12.45                  │  ← Timer em tempo real
│                                     │
│  W=U  S=D  A=L  D=R  Q=F  E=B      │  ← Controles
└─────────────────────────────────────┘
```

> 💡 *Screenshot real em breve — contribuições bem-vindas!*

---

## ✨ Funcionalidades

- 🎲 **Cubo 3D totalmente renderizado** com as 6 cores oficiais
- ⏱️ **Cronômetro de precisão** com `time.perf_counter`
- 🔀 **Geração de embaralhamentos** aleatórios de 25 movimentos (notação oficial WCA)
- ⌨️ **Controles via teclado** para todas as 6 faces (horário e anti-horário)
- 🎬 **Animações suaves** nas rotações das faces
- 🔁 **Botão "Novo Scramble"** para gerar embaralhamentos sem reiniciar o timer
- 🖤 **Interface minimalista** com tema escuro

---

## 🚀 Como executar

### Pré-requisitos

- Python 3.8 ou superior
- pip

### Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/cubo_csTimer.git
cd cubo_csTimer

# 2. (Opcional) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute
python cubo_csTimer.py
```

---

## ⌨️ Controles

### Movimentos horários
| Tecla | Movimento |
|-------|-----------|
| `W`   | U (face de cima) |
| `S`   | D (face de baixo) |
| `A`   | L (face esquerda) |
| `D`   | R (face direita) |
| `Q`   | F (face frontal) |
| `E`   | B (face traseira) |

### Movimentos anti-horários
| Tecla | Movimento |
|-------|-----------|
| `Z`   | U' |
| `X`   | D' |
| `C`   | L' |
| `V`   | R' |
| `F`   | F' |
| `R`   | B' |

### Timer e embaralhamento
| Tecla / Botão     | Ação |
|-------------------|------|
| `Espaço`          | Iniciar timer + embaralhar / Parar timer |
| `Novo Scramble`   | Gerar novo embaralhamento sem afetar o timer |

---

## 📁 Estrutura do projeto

```
cubo_csTimer/
│
├── cubo_csTimer.py     # Script principal
├── requirements.txt    # Dependências do projeto
├── README.md           # Este arquivo
├── .gitignore          # Arquivos ignorados pelo Git
│
└── assets/             # (futuro) Sons, texturas customizadas, ícones
```

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Uso |
|------------|-----|
| [Python](https://www.python.org/) | Linguagem principal |
| [Ursina Engine](https://www.ursinaengine.org/) | Renderização 3D e interface |

---

## 🗺️ Roadmap

- [ ] Histórico de tempos (ao3, ao5, ao12)
- [ ] Detecção automática de cubo resolvido
- [ ] Suporte a movimentos de fatia (M, E, S)
- [ ] Rotações do cubo inteiro (x, y, z)
- [ ] Exportação de sessão (.csv)
- [ ] Seleção de tema de cores

---

## 🤝 Contribuindo

Contribuições são muito bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/minha-feature`)
3. Commit suas mudanças (`git commit -m 'feat: adiciona minha feature'`)
4. Push para a branch (`git push origin feature/minha-feature`)
5. Abra um Pull Request

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

<p align="center">
  Feito com ❤️ e Python
</p>
