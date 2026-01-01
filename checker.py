import whois
import socket
import logging

logging.getLogger('whois').setLevel(logging.CRITICAL)

def check_domain_availability(domain):
    """
    Domain müsaitliğini kontrol eder.
    Returns: (status, message)
    status: True (Boşta), False (Dolu), None (Hata)
    """
    domain = domain.strip().lower()
    if not domain:
        return None, "Geçersiz"

    try:
        # 1. Aşama: Hızlı DNS kontrolü (Socket)
        # Eğer DNS cevabı geliyorsa domain kesin doludur.
        try:
            socket.gethostbyname(domain)
            return False, "Kullanımda (DNS)"
        except socket.gaierror:
            # DNS bulunamadıysa WHOIS'e geçelim
            pass
        except Exception:
            pass

        # 2. Aşama: WHOIS Kontrolü
        try:
            w = whois.whois(domain)
            
            # Bazı kütüphane versiyonlarında boş domain için [] veya None döner
            if not w or (not w.registrar and not w.creation_date and not w.status):
                return True, "Boşta"
            
            return False, "Kullanımda (WHOIS)"
            
        except Exception:
            # WHOIS sunucusu reddettiyse veya hata verdiyse
            return False, "Bilinmiyor/Dolu"
                
    except Exception as e:
        return None, f"Hata"
