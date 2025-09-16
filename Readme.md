# 🚀 Guia Rápido de Execução

## Para usuários iniciantes - Comandos básicos:

### 1. Verificar se está no diretório correto:
```bash
pwd
ls
```
*Você deve ver os arquivos: Arquivo_Secreto.zip, TOP500.txt, *.py*

### 2. Executar o quebrador de senha (RECOMENDADO):
```bash
python crack_zip_robust.py
```

## ⚡ Comando único para teste rápido:
```bash
python -c "
import zipfile
try:
    with zipfile.ZipFile('Arquivo_Secreto.zip', 'r') as zf:
        zf.extractall(pwd=b'matrix')
        print('✅ Senha matrix funciona!')
        print('Arquivos extraídos:', zf.namelist())
except Exception as e:
    print('❌ Erro:', e)
"
```

## 📋 Checklist rápido:
- [ ] Python instalado (`python --version`)
- [ ] Arquivo ZIP presente (`ls Arquivo_Secreto.zip`)
- [ ] Wordlist presente (`ls TOP500.txt`)
- [ ] Scripts presentes (`ls *.py`)
- [ ] Executar: `python crack_zip_robust.py`

## 🎯 Resultado esperado:
```
🔓 ZIP Password Cracker - Versão Robusta
==================================================
🔍 Tentando quebrar: Arquivo_Secreto.zip
📝 Usando wordlist: TOP500.txt
--------------------------------------------------
🎯 Testando senhas comuns primeiro...
🔑 Testando: 'matrix'
SUCCESS: Password found - matrix
File content:
[CONTEÚDO DO ARQUIVO SECRETO]

⏱️  Tempo: 0.52s | Tentativas: 1
```

*Para informações detalhadas, consulte o [README.md](README.md) completo.*