"""
Кроссплатформенный скрипт сборки desktop-приложения (macOS / Windows / Linux)
"""
import os
import platform
import sys
import subprocess
import shutil
from pathlib import Path


def build_app():
    """Собрать исполняемый файл / .app бандл"""
    current_os = platform.system()
    
    print("=" * 60)
    print(f"🔨 СБОРКА DESKTOP ПРИЛОЖЕНИЯ ({current_os})")
    print("=" * 60)
    
    current_dir = Path(__file__).parent
    
    print("\n📦 Проверка PyInstaller...")
    try:
        import PyInstaller
        print(f"   ✓ PyInstaller {PyInstaller.__version__}")
    except ImportError:
        print("   ✗ PyInstaller не установлен")
        print("   Установка: pip install pyinstaller")
        sys.exit(1)
    
    app_name = "CompetitorMonitor"
    
    pyinstaller_args = [
        "pyinstaller",
        "--name", app_name,
        "--windowed",
        "--noconfirm",
        "--clean",
        "--add-data", f"styles.py{os.pathsep}.",
        "--add-data", f"api_client.py{os.pathsep}.",
        "--hidden-import", "PyQt6",
        "--hidden-import", "PyQt6.QtCore",
        "--hidden-import", "PyQt6.QtWidgets",
        "--hidden-import", "PyQt6.QtGui",
        "--hidden-import", "requests",
    ]
    
    if current_os == "Darwin":
        pyinstaller_args += [
            "--onedir",
            "--osx-bundle-identifier", "ru.competitormonitor.desktop",
        ]
        artifact_name = f"{app_name}.app"
    else:
        pyinstaller_args.append("--onefile")
        artifact_name = f"{app_name}.exe" if current_os == "Windows" else app_name
    
    pyinstaller_args.append("main.py")
    
    print(f"\n🚀 Запуск сборки: {artifact_name}")
    print("-" * 60)
    
    result = subprocess.run(pyinstaller_args, cwd=current_dir)
    
    if result.returncode == 0:
        if current_os == "Darwin":
            artifact_path = current_dir / "dist" / f"{app_name}.app"
        else:
            artifact_path = current_dir / "dist" / artifact_name
        
        if artifact_path.exists():
            if artifact_path.is_dir():
                size_mb = sum(f.stat().st_size for f in artifact_path.rglob("*") if f.is_file()) / (1024 * 1024)
            else:
                size_mb = artifact_path.stat().st_size / (1024 * 1024)
            
            print("\n" + "=" * 60)
            print("✅ СБОРКА ЗАВЕРШЕНА УСПЕШНО!")
            print("=" * 60)
            print(f"\n📁 Файл: {artifact_path}")
            print(f"📊 Размер: {size_mb:.1f} MB")
            print("\n💡 Для запуска:")
            print(f"   1. Запустите backend: python run.py")
            if current_os == "Darwin":
                print(f"   2. Откройте {artifact_name} из Finder или: open dist/{artifact_name}")
            else:
                print(f"   2. Запустите {artifact_name}")
        else:
            print(f"\n❌ Ошибка: {artifact_name} не найден")
    else:
        print("\n❌ Ошибка сборки")
        sys.exit(1)


def clean():
    """Очистить артефакты сборки"""
    current_dir = Path(__file__).parent
    
    dirs_to_remove = ["build", "dist", "__pycache__"]
    files_to_remove = ["*.spec"]
    
    print("🧹 Очистка артефактов сборки...")
    
    for dir_name in dirs_to_remove:
        dir_path = current_dir / dir_name
        if dir_path.exists():
            shutil.rmtree(dir_path)
            print(f"   Удалено: {dir_name}/")
    
    for pattern in files_to_remove:
        for file in current_dir.glob(pattern):
            file.unlink()
            print(f"   Удалено: {file.name}")
    
    print("✓ Очистка завершена")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "clean":
        clean()
    else:
        build_app()

