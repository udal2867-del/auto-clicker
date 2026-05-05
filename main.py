import pyautogui
import keyboard
import time
import threading
from datetime import datetime

class OtoTiklayici:
    def __init__(self):
        self.clicking = False
        self.paused = False
        self.click_count = 0
        self.click_interval = 0.1  # varsayılan 0.1 saniye
        self.thread = None
        
    def baslat_tiklama(self):
        """Tıklamaya başla"""
        self.clicking = True
        self.click_count = 0
        print("\n✓ Oto tıklayıcı BAŞLATILDI!")
        print(f"→ Tıklama hızı: {self.click_interval} saniye")
        print("→ Durmak için: CTRL+SHIFT+E\n")
        self.thread = threading.Thread(target=self._tikla_dongusu)
        self.thread.daemon = True
        self.thread.start()
        
    def durdur_tiklama(self):
        """Tıklamayı durdur"""
        self.clicking = False
        if self.thread:
            self.thread.join()
        saat = datetime.now().strftime("%H:%M:%S")
        print(f"\n✗ Oto tıklayıcı DURDURULDU! [{saat}]")
        print(f"→ Toplam tıklama sayısı: {self.click_count}\n")
        
    def _tikla_dongusu(self):
        """Sürekli tıklama döngüsü"""
        try:
            while self.clicking:
                if not self.paused:
                    pyautogui.click()
                    self.click_count += 1
                    # Her 100 tıklamada bilgi ver
                    if self.click_count % 100 == 0:
                        print(f"→ Tıklama sayısı: {self.click_count}")
                time.sleep(self.click_interval)
        except Exception as e:
            print(f"Hata: {e}")
            
    def hiz_ayarla(self, saniye):
        """Tıklama hızını ayarla (saniye cinsinden)"""
        if saniye < 0.01:
            saniye = 0.01
        self.click_interval = saniye
        durum = "ÇALIŞIYOR" if self.clicking else "DURDURULDU"
        print(f"✓ Hız güncellendi: {saniye} saniye ({durum})")

def menu_goster():
    """Ana menüyü göster"""
    print("\n" + "="*50)
    print("       OTO TIKLAMACI - KONTROL PANELİ")
    print("="*50)
    print("1 - Başlat (CTRL+SHIFT+S)")
    print("2 - Durdur (CTRL+SHIFT+E)")
    print("3 - Hız Ayarla")
    print("4 - Çıkış (ESC)")
    print("="*50)

def main():
    tiklayici = OtoTiklayici()
    
    print("\n🚀 Oto Tıklayıcı başlatılıyor...\n")
    
    # Kısayol tuşları
    keyboard.add_hotkey('ctrl+shift+s', lambda: (
        tiklayici.baslat_tiklama() if not tiklayici.clicking else print("⚠ Zaten çalışıyor!")
    ))
    
    keyboard.add_hotkey('ctrl+shift+e', lambda: (
        tiklayici.durdur_tiklama() if tiklayici.clicking else print("⚠ Zaten durmuş!")
    ))
    
    while True:
        menu_goster()
        secim = input("Seçiminiz: ").strip()
        
        if secim == "1":
            if not tiklayici.clicking:
                tiklayici.baslat_tiklama()
            else:
                print("⚠ Zaten çalışıyor!")
                
        elif secim == "2":
            if tiklayici.clicking:
                tiklayici.durdur_tiklama()
            else:
                print("⚠ Zaten durmuş!")
                
        elif secim == "3":
            try:
                hiz = float(input("Tıklama hızını girin (saniye, örn: 0.1): "))
                tiklayici.hiz_ayarla(hiz)
            except ValueError:
                print("⚠ Geçerli bir sayı girin!")
                
        elif secim == "4":
            if tiklayici.clicking:
                tiklayici.durdur_tiklama()
            print("Çıkılıyor...\n")
            break
        else:
            print("⚠ Geçersiz seçim!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram kapatılıyor...")
