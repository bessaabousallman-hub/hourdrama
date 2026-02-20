from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def batch_hybrid_scraper():
    print("🐺 [The Old Wolf] تشغيل البوت الهجين بوضع (الصيد الجماعي)...")
    
    # قائمة الروابط المتوقعة للحلقات الأولى على سيما ناو
    series_list = [
        {"name": "درش", "url": "https://cimanow.cc/مسلسل-درش-الحلقة-1-الاولي/watching/"},
        {"name": "علي كلاي", "url": "https://cimanow.cc/مسلسل-علي-كلاي-الحلقة-1-الاولي/watching/"},
        {"name": "الكينج", "url": "https://cimanow.cc/مسلسل-الكينج-الحلقة-1-الاولي/watching/"}
    ]

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service) 
    
    results = {}

    try:
        for item in series_list:
            print(f"\n======================================")
            print(f"🎬 جاري اقتحام صفحة مسلسل: {item['name']}")
            print(f"======================================")
            driver.get(item['url'])
            
            print(f"⏳ الماوس في إيدك: معاك 35 ثانية.")
            print("1. تجاهل سيرفر اليوتيوب.")
            print("2. اختار سيرفر تاني (Vidshare, Uqload, إلخ).")
            print("3. اقفل الإعلانات وسيب البوت يصور الشاشة...")
            
            time.sleep(35) 
            
            print("🕵️ الوقت انتهى.. جاري سحب الرابط...")
            iframes = driver.find_elements(By.TAG_NAME, 'iframe')
            
            found = False
            for iframe in iframes:
                src = iframe.get_attribute('src') or iframe.get_attribute('data-src')
                if src and 'google' not in src and 'facebook' not in src and 'youtube' not in src:
                    print(f"🔥 الله ينور! تم قنص سيرفر {item['name']} بنجاح!")
                    results[item['name']] = src
                    found = True
                    break
            
            if not found:
                print(f"❌ للأسف ملقيناش مشغل شغال لمسلسل {item['name']}.")
                results[item['name']] = "لم يتم العثور على رابط"

        # طباعة الغنيمة في النهاية
        print("\n🏆================ الغنيمة ================🏆")
        for name, link in results.items():
            print(f"مسلسل {name}: \n{link}\n")
        print("===========================================\n")

    except Exception as e:
        print(f"❌ حصل خطأ في السيستم: {e}")
    finally:
        driver.quit()
        print("🐺 تم إغلاق المتصفح وتأمين الانسحاب.")

# إطلاق العملية
batch_hybrid_scraper()