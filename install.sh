#!/bin/bash
# passgen kurulum scripti

CYAN='\033[96m'
GREEN='\033[92m'
YELLOW='\033[93m'
RED='\033[91m'
BOLD='\033[1m'
RESET='\033[0m'

echo -e "${CYAN}${BOLD}"
echo "  passgen kurulum scripti başlatılıyor..."
echo -e "${RESET}"

# Python3 kontrolü
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[HATA] Python3 bulunamadı! Lütfen Python3 kurun.${RESET}"
    echo "  sudo apt install python3  veya  sudo dnf install python3"
    exit 1
fi

echo -e "${GREEN}[✓] Python3 bulundu: $(python3 --version)${RESET}"

# Hedef dizin
INSTALL_DIR="/usr/local/bin"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# passgen.py mevcut dizinde mi?
if [ ! -f "$SCRIPT_DIR/passgen.py" ]; then
    echo -e "${RED}[HATA] passgen.py bulunamadı!${RESET}"
    exit 1
fi

# Kopyala ve çalıştırılabilir yap
echo -e "${YELLOW}[*] /usr/local/bin/passgen konumuna kopyalanıyor...${RESET}"

if cp "$SCRIPT_DIR/passgen.py" "$INSTALL_DIR/passgen" 2>/dev/null; then
    chmod +x "$INSTALL_DIR/passgen"
    echo -e "${GREEN}[✓] Kurulum tamamlandı!${RESET}"
else
    echo -e "${YELLOW}[!] Root yetkisi gerekiyor, sudo ile deneniyor...${RESET}"
    sudo cp "$SCRIPT_DIR/passgen.py" "$INSTALL_DIR/passgen"
    sudo chmod +x "$INSTALL_DIR/passgen"
    # Shebang düzelt
    PYTHON_PATH=$(which python3)
    sudo sed -i "1s|.*|#!${PYTHON_PATH}|" "$INSTALL_DIR/passgen"
    echo -e "${GREEN}[✓] Kurulum tamamlandı!${RESET}"
fi

echo ""
echo -e "${CYAN}${BOLD}Kullanım:${RESET}"
echo -e "  ${GREEN}passgen${RESET}                          → Tek güçlü şifre"
echo -e "  ${GREEN}passgen -n 10${RESET}                    → 10 şifre"
echo -e "  ${GREEN}passgen -u 20${RESET}                    → 20 karakter uzunluk"
echo -e "  ${GREEN}passgen --sadece-rakam -u 6${RESET}      → 6 haneli PIN"
echo -e "  ${GREEN}passgen --kombinasyon \"0123456789\" -u 4 --tum-kombinasyonlar${RESET}"
echo -e "                                   → 4 haneli tüm olasılıklar"
echo -e "  ${GREEN}passgen --passphrase${RESET}             → Kelime tabanlı şifre"
echo -e "  ${GREEN}passgen --guc-analiz${RESET}             → Güç analizi ile"
echo -e "  ${GREEN}passgen -h${RESET}                       → Tüm seçenekler"
echo ""
