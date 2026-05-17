#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║  NOVA LLAVE MAESTRA v1.0                                   ║
║  Backup blindado del ecosistema NovaSystem                  ║
║                                                             ║
║  Protegido con 3 palabras clave: huevo, muneca, nova       ║
║  Solo quien sepa las 3 palabras en ese orden exacto         ║
║  podra restaurar el backup.                                 ║
║                                                             ║
║  USO:                                                       ║
║    python nova_llave_maestra.py crear     -> Crea backup    ║
║    python nova_llave_maestra.py restaurar -> Restaura todo  ║
║    python nova_llave_maestra.py listar    -> Ver backups    ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import hashlib
import zipfile
from datetime import datetime
from pathlib import Path

# --- CONFIGURACION ---
VERSION = "1.0"
CREATOR = "angeldecente"
CREATED = "17/05/2026"

# Palabras clave en orden exacto: huevo, muneca, nova
# Sin estas 3 palabras NO se puede restaurar el backup
PALABRAS_CLAVE = ["huevo", "muneca", "nova"]

# Archivos y carpetas a respaldar
BACKUP_PATHS = [
    "nova_mandela.py",
    "proof_shield.py",
    "liberar_ram.py",
    "timeline_forger.py",
    "nova_turbo.bat",
    "payment_gateway.py",
    "payment_server.py",
    "landing_mandela_shield.html",
    "mandela_shield_dashboard.html",
    "license_system.py",
    "build_mandela_shield.py",
    "marketing_bots.py",
    "ESTRATEGIA_MANDELA_DUAL.md",
    "AUTOANALISIS_LOGROS.md",
    "nova_orquestador.py",
    "setup_drive.py",
    "configurar_drive.bat",
    "README.md",
    "SISTEMA_LOG.md",
    "ANALISIS_IMPACTO.md",
    "config/keys_config.json",
    "config/system_rules.json",
    "shared/drive_utils.py",
    "shared/canva_callback_server.py",
    "shared/terminal_fix.py",
    "shared/netlify_site/index.html",
    "data/mandela.db",
    "data/payments.json",
    "data/proofs/",
    "data/timelines/",
    "ingeniero_apis/ingenieria_propia.py",
    "ingeniero_arquitecto_web/ingenieria_propia.py",
    "ingeniero_automatizacion/ingenieria_propia.py",
    "ingeniero_datos/ingenieria_propia.py",
    "ingeniero_devops/ingenieria_propia.py",
    "ingeniero_documentacion/ingenieria_propia.py",
    "ingeniero_ia_ml/ingenieria_propia.py",
    "ingeniero_seguridad_forense/ingenieria_propia.py",
    "ingeniero_vector_png/ingenieria_propia.py",
]

REPOS = {
    "mandela-shield": "https://github.com/angeldecente/mandela-shield",
    "nova-mandela": "https://github.com/angeldecente/nova-mandela",
}


# --- UTILIDADES ---

def get_workspace():
    return Path(__file__).parent


def xor_encrypt(data: bytes, key: str) -> bytes:
    """Cifrado XOR con la clave derivada de las 3 palabras"""
    key_bytes = key.encode()
    return bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data)])


def get_backup_filename():
    date = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"nova_backup_{date}.nbm"


def pedir_palabras_clave():
    """Pide las 3 palabras clave en orden. Solo devuelve el hash si son correctas."""
    print("\n" + "="*60)
    print("  [SEGURIDAD] Ingresa las 3 palabras clave para desbloquear")
    print("="*60)
    
    for i, palabra_esperada in enumerate(PALABRAS_CLAVE, 1):
        respuesta = input(f"  Palabra {i}: ").strip().lower()
        if respuesta != palabra_esperada:
            print(f"  [ERROR] Palabra {i} incorrecta. Acceso denegado.")
            return None
    
    # Si llego aca, las 3 palabras son correctas
    seed = "_".join(PALABRAS_CLAVE) + "_NovaSystem_AngelDecente_2026_MasterKey_v1"
    master_hash = hashlib.sha256(seed.encode()).hexdigest()
    
    print("  [OK] Palabras clave correctas. Desbloqueando...")
    return master_hash


# --- COMANDOS ---

def cmd_crear():
    """Crea el backup maestro blindado"""
    ws = get_workspace()
    backup_name = get_backup_filename()
    backup_path = ws / backup_name
    
    # Primero pedir las palabras clave para generar la clave de cifrado
    master_hash = pedir_palabras_clave()
    if master_hash is None:
        return
    
    print(f"\n{'='*60}")
    print(f"  [LLAVE MAESTRA] CREANDO BACKUP")
    print(f"{'='*60}")
    print(f"  Version: {VERSION}")
    print(f"  Creador: {CREATOR}")
    print(f"  Fecha:   {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print(f"{'='*60}\n")
    
    # Crear ZIP temporal
    temp_zip = ws / "_temp_backup.zip"
    files_added = 0
    files_missing = []
    
    with zipfile.ZipFile(temp_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel_path in BACKUP_PATHS:
            full_path = ws / rel_path
            
            if full_path.exists():
                if full_path.is_dir():
                    for file in full_path.rglob("*"):
                        if file.is_file():
                            arcname = str(file.relative_to(ws))
                            zf.write(file, arcname)
                            files_added += 1
                else:
                    zf.write(full_path, rel_path)
                    files_added += 1
            else:
                files_missing.append(rel_path)
    
    # Leer ZIP y cifrar
    with open(temp_zip, "rb") as f:
        zip_data = f.read()
    
    encrypted = xor_encrypt(zip_data, master_hash)
    
    # Manifiesto
    manifest = {
        "version": VERSION,
        "creator": CREATOR,
        "created": datetime.now().isoformat(),
        "master_hash": master_hash[:16] + "..." + master_hash[-16:],
        "files_count": files_added,
        "files_missing": files_missing,
        "repos": REPOS,
        "checksum": hashlib.sha256(encrypted).hexdigest(),
        "palabras_clave": ["***", "***", "***"],  # Ocultas
        "instructions": (
            "Para restaurar necesitas las 3 palabras clave en orden.\n"
            "Solo el creador sabe cuales son."
        )
    }
    
    # Escribir .nbm
    with open(backup_path, "wb") as f:
        manifest_bytes = json.dumps(manifest, indent=2).encode()
        header = b"NBM1"
        header += len(manifest_bytes).to_bytes(4, "big")
        header += manifest_bytes
        f.write(header)
        f.write(encrypted)
    
    temp_zip.unlink()
    
    size_mb = backup_path.stat().st_size / (1024 * 1024)
    print(f"  [OK] BACKUP CREADO EXITOSAMENTE")
    print(f"  Archivo: {backup_name}")
    print(f"  Tamano:  {size_mb:.2f} MB")
    print(f"  Archivos: {files_added}")
    if files_missing:
        print(f"  [WARN] No encontrados: {len(files_missing)}")
        for f in files_missing:
            print(f"     - {f}")
    print(f"\n  [REPOS] GITHUB:")
    for name, url in REPOS.items():
        print(f"     * {name}: {url}")
    print(f"\n  [SAVE] Guardado en: {backup_path}")
    print(f"{'='*60}\n")
    
    return backup_path


def cmd_restaurar():
    """Restaura desde un backup (pide las 3 palabras clave primero)"""
    ws = get_workspace()
    
    # PEDIR LAS 3 PALABRAS CLAVE ANTES DE RESTAURAR
    master_hash = pedir_palabras_clave()
    if master_hash is None:
        print("\n  [BLOQUEADO] No puedes restaurar sin las 3 palabras clave correctas.")
        print("  Solo el creador (angeldecente) sabe las palabras clave.")
        return
    
    print(f"\n{'='*60}")
    print(f"  [LLAVE MAESTRA] RESTAURANDO")
    print(f"{'='*60}\n")
    
    backups = list(ws.glob("*.nbm"))
    
    if not backups:
        print("  [ERROR] No se encontraron archivos de backup (.nbm)")
        print(f"  Buscados en: {ws}")
        return
    
    print("  Backups encontrados:")
    for i, b in enumerate(backups, 1):
        size = b.stat().st_size / (1024 * 1024)
        print(f"  {i}. {b.name} ({size:.2f} MB)")
    
    if len(backups) == 1:
        backup_path = backups[0]
    else:
        try:
            choice = input("\n  Selecciona el numero de backup a restaurar (default: 1): ").strip()
            idx = int(choice) - 1 if choice else 0
            backup_path = backups[idx]
        except (ValueError, IndexError):
            print("  Usando el mas reciente...")
            backup_path = max(backups, key=lambda p: p.stat().st_mtime)
    
    print(f"\n  Restaurando desde: {backup_path.name}")
    
    with open(backup_path, "rb") as f:
        header = f.read(4)
        if header != b"NBM1":
            print("  [ERROR] Formato de backup invalido")
            return
        
        manifest_len = int.from_bytes(f.read(4), "big")
        manifest_bytes = f.read(manifest_len)
        encrypted_data = f.read()
    
    # Descifrar con el hash de las palabras clave
    try:
        decrypted = xor_encrypt(encrypted_data, master_hash)
    except:
        print("  [ERROR] Error al descifrar. Las palabras clave son correctas?")
        return
    
    manifest = json.loads(manifest_bytes)
    checksum = hashlib.sha256(encrypted_data).hexdigest()
    if checksum != manifest["checksum"]:
        print("  [WARN] El checksum no coincide. El archivo podria estar daniado.")
        confirm = input("  Continuar igual? (s/N): ").strip().lower()
        if confirm != "s":
            return
    
    # Restaurar
    temp_zip = ws / "_temp_restore.zip"
    with open(temp_zip, "wb") as f:
        f.write(decrypted)
    
    restored = 0
    with zipfile.ZipFile(temp_zip, "r") as zf:
        for file_info in zf.infolist():
            target_path = ws / file_info.filename
            target_path.parent.mkdir(parents=True, exist_ok=True)
            zf.extract(file_info, ws)
            restored += 1
    
    temp_zip.unlink()
    
    print(f"\n  [OK] RESTAURACION COMPLETA")
    print(f"  Archivos restaurados: {restored}")
    print(f"  Backup original: {manifest['created']}")
    print(f"\n  [REPOS] No olvides clonar los repos de GitHub:")
    for name, url in manifest.get("repos", REPOS).items():
        print(f"     git clone {url}")
    print(f"{'='*60}\n")


def cmd_listar():
    """Lista los backups disponibles"""
    ws = get_workspace()
    backups = list(ws.glob("*.nbm"))
    
    if not backups:
        print("  [ERROR] No se encontraron archivos de backup (.nbm)")
        return
    
    print(f"\n{'='*60}")
    print(f"  [LLAVE MAESTRA] LISTANDO BACKUPS")
    print(f"{'='*60}\n")
    
    for b in backups:
        size = b.stat().st_size / (1024 * 1024)
        modified = datetime.fromtimestamp(b.stat().st_mtime).strftime("%d/%m/%Y %H:%M")
        
        with open(b, "rb") as f:
            header = f.read(4)
            if header != b"NBM1":
                continue
            manifest_len = int.from_bytes(f.read(4), "big")
            manifest_bytes = f.read(manifest_len)
        
        manifest = json.loads(manifest_bytes)
        
        print(f"  {b.name}")
        print(f"     Tamano: {size:.2f} MB")
        print(f"     Modificado: {modified}")
        print(f"     Creado: {manifest.get('created', 'N/A')}")
        print(f"     Archivos: {manifest.get('files_count', 'N/A')}")
        print(f"     Checksum: {manifest.get('checksum', 'N/A')[:20]}...")
        print()


# --- MAIN ---

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    command = sys.argv[1].lower()
    
    commands = {
        "crear": cmd_crear,
        "restaurar": cmd_restaurar,
        "listar": cmd_listar,
    }
    
    if command in commands:
        commands[command]()
    else:
        print(f"  [ERROR] Comando desconocido: {command}")
        print("  Usa: crear, restaurar, listar")


if __name__ == "__main__":
    main()
