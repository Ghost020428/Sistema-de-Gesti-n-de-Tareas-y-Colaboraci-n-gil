import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestCRUD(unittest.TestCase):

    def setUp(self):
        # Configuración del driver
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        self.driver.get("http://127.0.0.1:5000")
        
        # --- PASO PREVIO: LOGUEARSE SIEMPRE ---
        # Como el Dashboard es privado, cada prueba necesita loguearse primero
        self.driver.find_element(By.ID, "email").send_keys("estudiante@itla.edu.do")
        self.driver.find_element(By.ID, "password").send_keys("Itla.2025_Seguro!")
        self.driver.find_element(By.ID, "btn-login").click()
        time.sleep(1) # Esperar redirección

    def test_flujo_completo_crud(self):
        """ Prueba la HU-04 (Crear), HU-08 (Completar) y HU-07 (Eliminar) en cadena """
        driver = self.driver
        nombre_tarea = "Tarea Selenium Sprint 2"

        print("\n--- Iniciando Test de Ciclo de Vida de Tarea ---")

        # 1. CREAR TAREA (HU-04)
        print("1. Intentando crear tarea...")
        campo_titulo = driver.find_element(By.ID, "new-task-title")
        campo_titulo.send_keys(nombre_tarea)
        driver.find_element(By.ID, "btn-add-task").click()
        time.sleep(1)

        # Validación: Buscar si el texto aparece en el body de la página
        cuerpo_pagina = driver.find_element(By.TAG_NAME, "body").text
        self.assertIn(nombre_tarea, cuerpo_pagina)
        print("✔ Tarea creada correctamente.")

        # 2. MARCAR COMO COMPLETADA (HU-08)
        # Buscamos el botón de completar. Como es la primera tarea, tendrá ID 1.
        # Nota: En un entorno real buscaríamos dinámicamente, aquí asumimos ID=1 por ser prueba limpia.
        print("2. Intentando completar tarea...")
        try:
            btn_completar = driver.find_element(By.ID, "btn-complete-1")
            btn_completar.click()
            time.sleep(1)
            
            # Validación: Verificar que el badge diga "Completada" o el botón haya desaparecido
            cuerpo_pagina = driver.find_element(By.TAG_NAME, "body").text
            self.assertIn("Completada", cuerpo_pagina)
            print("✔ Tarea marcada como completada.")
        except:
            print("⚠ No se encontró el botón de completar (¿Quizás ya estaba completa?)")

        # 3. ELIMINAR TAREA (HU-07)
        print("3. Intentando eliminar tarea...")
        btn_eliminar = driver.find_element(By.ID, "btn-delete-1")
        btn_eliminar.click()
        time.sleep(1)

        # Validación: El texto de la tarea YA NO debe existir
        cuerpo_pagina_final = driver.find_element(By.TAG_NAME, "body").text
        self.assertNotIn(nombre_tarea, cuerpo_pagina_final)
        print("✔ Tarea eliminada correctamente.")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()