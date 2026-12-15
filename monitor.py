import socket
import subprocess
import platform
import sys
from datetime import datetime

# Список портов для проверки
PORTS_TO_CHECK = [22, 80, 443, 3306, 5432, 6379, 8080]

def check_port(host, port):
    """Проверяет, открыт ли порт на хосте."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

def get_os_info():
    """Возвращает информацию о ОС."""
    return f"{platform.system()} {platform.release()} ({platform.architecture()[0]})"

def check_updates():
    """Простая проверка наличия обновлений (эмуляция)."""
    # В реальности здесь был бы вызов apt list --upgradable или аналог
    return "Проверьте вручную: sudo apt update && sudo apt upgrade"

def generate_report(host='127.0.0.1'):
    """Формирует текстовый отчет."""
    lines = []
    lines.append(f"=== Отчет мониторинга безопасности ===")
    lines.append(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Хост: {host}")
    lines.append(f"ОС: {get_os_info()}")
    lines.append("")
    lines.append("--- Открытые порты ---")
    for port in PORTS_TO_CHECK:
        if check_port(host, port):
            lines.append(f"[ВНИМАНИЕ] Порт {port} ОТКРЫТ")
        else:
            lines.append(f"[OK] Порт {port} закрыт")
    lines.append("")
    lines.append("--- Рекомендации ---")
    lines.append(check_updates())
    return "\n".join(lines)

if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
    report = generate_report(host)
    print(report)
    with open('report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    print("\n[+] Отчет сохранен в report.txt")