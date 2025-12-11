import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select # Necesario para el dropdown
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class TestBusquedaYFiltros(unittest.TestCase):

    def setUp(self):
        # Configuración estándar (con opciones para evitar alertas)
        options = webdriver.ChromeOptions()
        options.add_argument("--disable-notifications")
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        self.driver.maximize_window()
        self.driver.get("http://127.0.0.1:5000")
        
        # 1. LOGUEARSE
        self.driver.find_element(By.ID, "email").send_keys("estudiante@itla.edu.do")
        self.driver.find_element(By.ID, "password").send_keys("Itla.2025_Seguro!") # O tu clave nueva si la cambiaste
        self.driver.find_element(By.ID, "btn-login").click()
        time.sleep(3)

    def test_hu09_hu10_busqueda_y_filtro(self):
        driver = self.driver
        print("\n--- Iniciando Test de Búsqueda y Filtros ---")

        # 2. PREPARAR DATOS: Crear 2 tareas distintas
        # Tarea A
        driver.find_element(By.ID, "new-task-title").send_keys("Comprar Leche")
        driver.find_element(By.ID, "btn-add-task").click()
        # Tarea B
        driver.find_element(By.ID, "new-task-title").send_keys("Estudiar Python")
        driver.find_element(By.ID, "btn-add-task").click()
        
        # Marcar la Tarea B como completada (Buscamos el botón por su href o posición, aquí simplificado)
        # Nota: Asumimos que "Estudiar Python" es la última o segunda tarea. 
        # Para asegurar, recargamos y marcamos la segunda.
        # Truco: Selenium puede buscar por texto parcial en enlaces
        time.sleep(1)
        # Vamos a completar "Estudiar Python". Como es difícil saber el ID exacto dinámicamente sin lógica compleja,
        # haremos la prueba del buscador primero que es más fácil.

        # --- PRUEBA HU-10: BUSCADOR ---
        print(">> Probando Buscador...")
        campo_busqueda = driver.find_element(By.ID, "search-input")
        campo_busqueda.clear()
        campo_busqueda.send_keys("Python")
        driver.find_element(By.ID, "btn-filter").click()
        time.sleep(1)

        cuerpo = driver.find_element(By.TAG_NAME, "body").text
        self.assertIn("Estudiar Python", cuerpo)     # Debe estar
        self.assertNotIn("Comprar Leche", cuerpo)    # NO debe estar
        print("✔ El buscador filtró correctamente.")

        # Limpiar filtro
        driver.find_element(By.LINK_TEXT, "Limpiar").click()
        time.sleep(1)

        # --- PRUEBA HU-09: FILTRO POR ESTADO ---
        # Primero completamos una tarea para tener mezcla de estados
        # Asumimos que el ID de la primera tarea visible es para completar
        try:
            driver.find_element(By.XPATH, "//a[contains(@href, '/complete/')]").click()
        except:
            print("No se pudo completar tarea, quizás ya no hay pendientes.")
        
        print(">> Probando Filtro de Estado 'Completadas'...")
        select_box = Select(driver.find_element(By.ID, "filter-select"))
        select_box.select_by_visible_text("Completadas")
        driver.find_element(By.ID, "btn-filter").click()
        time.sleep(1)

        # Validar que solo se vean las verdes (Badge 'Completada')
        # Buscamos si existe al menos un badge de éxito
        badges = driver.find_elements(By.CLASS_NAME, "bg-success")
        self.assertTrue(len(badges) > 0, "Debería haber al menos una tarea completada visible")
        print("✔ El filtro de estado funcionó.")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()