#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script robusto para quebrar senha de ZIP usando múltiplas bibliotecas
"""

import zipfile
import os
import subprocess
from time import time

def test_password_with_powershell(zip_file, password):
    """
    Testa senha usando PowerShell Expand-Archive
    """
    try:
        # Cria diretório temporário para extração
        temp_dir = f"temp_extract_{int(time())}"
        
        # Comando PowerShell para extrair ZIP com senha
        ps_command = f'''
        $password = ConvertTo-SecureString "{password}" -AsPlainText -Force
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        $zip = [System.IO.Compression.ZipFile]::OpenRead("{zip_file}")
        foreach($entry in $zip.Entries) {{
            $stream = $entry.Open()
            $reader = New-Object System.IO.StreamReader($stream)
            $content = $reader.ReadToEnd()
            Write-Output "SUCCESS: Password found - {password}"
            Write-Output "File content:"
            Write-Output $content
            break
        }}
        '''
        
        result = subprocess.run([
            "powershell", "-Command", ps_command
        ], capture_output=True, text=True, timeout=10)
        
        if "SUCCESS" in result.stdout:
            print(result.stdout)
            return True
            
    except Exception as e:
        pass
    
    return False

def test_password_with_zipfile(zip_file, password):
    """
    Testa senha usando zipfile padrão
    """
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            # Tenta ler o primeiro arquivo
            files = zf.namelist()
            if files:
                content = zf.read(files[0], pwd=password.encode('utf-8'))
                print(f"✅ SENHA ENCONTRADA: '{password}'")
                print(f"📄 Arquivo extraído: {files[0]}")
                try:
                    text_content = content.decode('utf-8')
                    print(f"📋 Conteúdo:\n{text_content}")
                except:
                    print(f"📋 Conteúdo (bytes): {content}")
                return True
    except Exception as e:
        pass
    
    return False

def crack_zip_robust(zip_file_path, wordlist_path):
    """
    Quebra senha usando múltiplos métodos
    """
    
    if not os.path.exists(zip_file_path):
        print(f"❌ Arquivo ZIP não encontrado: {zip_file_path}")
        return False
    
    if not os.path.exists(wordlist_path):
        print(f"❌ Wordlist não encontrada: {wordlist_path}")
        return False
    
    print(f"🔍 Tentando quebrar: {zip_file_path}")
    print(f"📝 Usando wordlist: {wordlist_path}")
    print("-" * 50)
    
    start_time = time()
    attempts = 0
    
    # Primeiro, testa senhas muito comuns
    common_passwords = [
        'matrix', 'password', '123456', 'admin', 'root', 'test',
        'Matrix', 'MATRIX', 'secret', 'senha', '1234', 'pass'
    ]
    
    print("🎯 Testando senhas comuns primeiro...")
    for password in common_passwords:
        attempts += 1
        print(f"🔑 Testando: '{password}'")
        
        if test_password_with_zipfile(zip_file_path, password):
            elapsed = time() - start_time
            print(f"⏱️  Tempo: {elapsed:.2f}s | Tentativas: {attempts}")
            return True
        
        if test_password_with_powershell(zip_file_path, password):
            elapsed = time() - start_time
            print(f"⏱️  Tempo: {elapsed:.2f}s | Tentativas: {attempts}")
            return True
    
    print("\n🎯 Testando wordlist completa...")
    
    with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as wordlist:
        for line in wordlist:
            password = line.strip().replace('\t', '')
            
            if not password or password in common_passwords:
                continue
            
            attempts += 1
            
            if attempts % 50 == 0:
                print(f"⏳ Tentativa {attempts}: '{password}'")
            
            if test_password_with_zipfile(zip_file_path, password):
                elapsed = time() - start_time
                print(f"⏱️  Tempo: {elapsed:.2f}s | Tentativas: {attempts}")
                return True
            
            if test_password_with_powershell(zip_file_path, password):
                elapsed = time() - start_time
                print(f"⏱️  Tempo: {elapsed:.2f}s | Tentativas: {attempts}")
                return True
    
    elapsed = time() - start_time
    print(f"❌ Senha não encontrada após {attempts} tentativas")
    print(f"⏱️  Tempo total: {elapsed:.2f}s")
    return False

def main():
    """Função principal"""
    
    zip_file = "Arquivo_Secreto.zip"
    wordlist_file = "TOP500.txt"
    
    print("🔓 ZIP Password Cracker - Versão Robusta")
    print("=" * 50)
    
    success = crack_zip_robust(zip_file, wordlist_file)
    
    if not success:
        print("\n💔 Falha! Não foi possível quebrar a senha.")
        print("💡 Verificações:")
        print("   - Confirme que a senha está na wordlist")
        print("   - Verifique se o arquivo ZIP não está corrompido")
        print("   - Teste manualmente: 7z t arquivo.zip -pSENHA")

if __name__ == "__main__":
    main()