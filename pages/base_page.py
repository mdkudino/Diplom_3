# pages/base_page.py
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")

    def __init__(self, driver):
        self.driver = driver

    def get_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def get_elements(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.find_elements(*locator)) >= 0
        )
        return self.driver.find_elements(*locator)
    
    def is_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator)).is_displayed()

    def wait_overlay_gone(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: (len(d.find_elements(*self.MODAL_OVERLAY)) == 0) or
                        EC.invisibility_of_element_located(self.MODAL_OVERLAY)(d)
        )
        

    def click_element(self, locator, timeout=10, retries=3):
        el = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        time.sleep(0.05)
        el.click()
        return
          

    def wait_for_element_visible(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def wait_for_element_invisible(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    def wait_for_url_contains(self, part, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(part))
        return self.driver.current_url

    def wait_for_url_matches(self, url, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))
        return self.driver.current_url
    
    def drag_and_drop_html5(self, source, target):
        self.wait_overlay_gone(timeout=10)

        script = """
        const source = arguments[0];
        const target = arguments[1];
        const dataTransfer = new DataTransfer();

        function fire(type, elem, x, y) {
          const evt = new DragEvent(type, {
            bubbles: true,
            cancelable: true,
            dataTransfer: dataTransfer,
            clientX: x,
            clientY: y
          });
        elem.dispatchEvent(evt);
        }

        const srcRect = source.getBoundingClientRect();
        const tgtRect = target.getBoundingClientRect();

        const srcX = srcRect.left + srcRect.width/2;
        const srcY = srcRect.top + srcRect.height/2;
        const tgtX = tgtRect.left + tgtRect.width/2;
        const tgtY = tgtRect.top + tgtRect.height/2;

        fire('dragstart', source, srcX, srcY);
        fire('dragenter', target, tgtX, tgtY);
        fire('dragover', target, tgtX, tgtY);
        fire('drop', target, tgtX, tgtY);
        fire('dragend', source, tgtX, tgtY);
        """
        self.driver.execute_script(script, source, target)
