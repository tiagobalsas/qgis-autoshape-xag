
# 🗺️ QGIS AutoShape XAG

Script automático para criação de **camadas shapefile padrão XAG** diretamente no QGIS, de forma rápida e padronizada.

---

## ⚙️ O que o script faz

Este script cria automaticamente um **shapefile poligonal** no mesmo diretório em que o projeto QGIS (.qgz) está salvo.  
O nome do shapefile é definido automaticamente com base no nome da **pasta do projeto**.

### 🔧 Configurações automáticas do shapefile
- **Tipo de geometria:** Polígono  
- **Sistema de coordenadas (CRS):** EPSG:4326 (WGS 84)  
- **Campos criados:**
  | Campo | Tipo | Descrição |
  |--------|------|-----------|
  | `Name` | Texto | Nome da feição (ex: área, limite etc.) |
  | `type` | Texto | Tipo (ex: boundary, obstacle, nospray etc.) |

Após a criação:
- O shapefile é **adicionado automaticamente** ao projeto.
- O **estilo padrão `estilo_xag.qml`** é aplicado (se encontrado).

---

## 📁 Estrutura recomendada de diretórios

```

C:\Users<SeuUsuario>
│
├── Documents
│   ├── QGIS_styles
│   │   └── estilo_xag.qml          ← Arquivo de estilo
│   └── QGIS_projects
│       └── Fazenda01
│           ├── Fazenda01.qgz       ← Projeto QGIS salvo
│           └── Fazenda01.shp       ← Criado automaticamente pelo script
│
└── AppData
└── Roaming
└── QGIS
└── QGIS3
└── profiles
└── default
└── python
└── createshp.py ← Script salvo aqui

```

---

## 🚀 Como instalar

1. **Baixe** o arquivo `createshp.py` e salve em:
```

C:\Users<SeuUsuario>\AppData\Roaming\QGIS\QGIS3\profiles\default\python\

```

2. **Baixe** o arquivo de estilo `estilo_xag.qml` e salve em:
```

C:\Users<SeuUsuario>\Documents\QGIS_styles\

````

3. **Certifique-se de que o projeto QGIS está salvo** (`Ctrl + S`).

---

## ▶️ Como executar o script no QGIS

1. Abra o **QGIS**.  
2. Vá em **Menu → Plugins → Console Python** (ou pressione `Ctrl + Alt + P`).  
3. No console, digite o comando abaixo e pressione **Enter**:
```python
import createshp
````

4. O script será executado automaticamente.

> 💡 Dica: se quiser automatizar ainda mais, crie um **botão personalizado** na barra de ferramentas para rodar este comando.

---

## 🧩 Resultado esperado

* Um shapefile com o mesmo nome da pasta do projeto será criado.
* Ele aparecerá automaticamente na lista de camadas.
* O estilo `estilo_xag.qml` será aplicado, se estiver no caminho correto.

Exemplo:

```
✅ Shapefile criado: C:\Users\<SeuUsuario>\Documents\QGIS_projects\Talhao01\Talhao01.shp
🎨 Estilo 'estilo_xag.qml' aplicado com sucesso.
```

---

## 🛠️ Requisitos

* QGIS 3.40 ou superior
* Python 3 (já incluído no QGIS)
* Nenhuma dependência adicional

---

## 📜 Licença

MIT License — você pode copiar, modificar e distribuir livremente este script, desde que mantenha os créditos originais.

---

## ✍️ Autor

**Tiago Nogueira dos Santos**
Com suporte de **ChatGPT (OpenAI)**
