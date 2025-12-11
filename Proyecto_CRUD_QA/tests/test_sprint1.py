import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class TestLogin(unittest.TestCase):

    def setUp(self):
        # Configuración inicial antes de cada prueba
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        # URL de tu proyecto local
        self.driver.get("http://127.0.0.1:5000")
        time.sleep(2) # Espera breve para ver la acción

    def test_hu02_login_exitoso(self):
        driver = self.driver
        print("\n--- Ejecutando Test: Login Exitoso ---")

        # 1. Localizar elementos (Usando los IDs que pusimos en el HTML)
        campo_email = driver.find_element(By.ID, "email")
        campo_pass = driver.find_element(By.ID, "password")
        boton_login = driver.find_element(By.ID, "btn-login")

        # 2. Interactuar (Escribir credenciales correctas)
        campo_email.send_keys("estudiante@itla.edu.do")
        campo_pass.send_keys("123456")
        
        # 3. Accionar
        boton_login.click()
        time.sleep(2)

        # 4. Validar (Assertion)
        # Verificamos si redirigió y si aparece el mensaje de bienvenida
        mensaje_bienvenida = driver.find_element(By.ID, "welcome-msg").text
        self.assertIn("estudiante@itla.edu.do", mensaje_bienvenida)
        print("✔ Prueba de Login Exitoso: PASÓ")

    def test_hu02_login_fallido(self):
        driver = self.driver
        print("\n--- Ejecutando Test: Login Fallido ---")

        # 1. Intentar con clave errónea
        driver.find_element(By.ID, "email").send_keys("hacker@malvado.com")
        driver.find_element(By.ID, "password").send_keys("000000")
        driver.find_element(By.ID, "btn-login").click()
        time.sleep(1)

        # 2. Validar que aparezca la alerta de error
        alerta = driver.find_element(By.ID, "alert-error").text
        self.assertEqual(alerta, "Usuario o contraseña incorrectos")
        print("✔ Prueba de Login Fallido: PASÓ")

    def tearDown(self):
        # Cerrar el navegador al terminar
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()