import unittest
import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager

class MasterTestQA(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """ Se ejecuta UNA VEZ al principio. Prepara carpeta de evidencia y Driver. """
        # 1. Crear carpeta para guardar las fotos si no existe
        cls.folder_path = "evidencia_pruebas"
        if not os.path.exists(cls.folder_path):
            os.makedirs(cls.folder_path)
            print(f"--- Carpeta '{cls.folder_path}' creada ---")

        # 2. Configurar el navegador
        options = webdriver.ChromeOptions()
        options.add_argument("--disable-notifications") # Evita alertas molestas
        cls.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        cls.driver.maximize_window()
        print("--- Navegador Iniciado ---")

    def setUp(self):
        """ Se ejecuta antes de CADA test individual """
        self.driver.get("http://127.0.0.1:5000")
        time.sleep(1)

    def tomar_captura(self, nombre_hu):
        """ Función auxiliar para guardar foto con nombre de la HU """
        file_name = f"{self.folder_path}/{nombre_hu}.png"
        self.driver.save_screenshot(file_name)
        print(f"📸 Captura guardada: {file_name}")

    # --- INICIO DE LAS PRUEBAS POR HISTORIA DE USUARIO ---

    def test_01_hu02_login_usuario(self):
        """ HU-02: Verificar que un usuario pueda iniciar sesión """
        print("\n>>> Ejecutando HU-02: Login")
        driver = self.driver
        
        # Llenar formulario
        driver.find_element(By.ID, "email").send_keys("estudiante@itla.edu.do")
        driver.find_element(By.ID, "password").send_keys("Itla.2025_Seguro!") # Asegúrate que coincida con app.py
        
        # Foto del formulario lleno antes de enviar
        self.tomar_captura("HU-02_A_Formulario_Login")
        
        driver.find_element(By.ID, "btn-login").click()
        time.sleep(2)

        # Validar ingreso
        welcome_text = driver.find_element(By.ID, "welcome-msg").text
        self.assertIn("estudiante", welcome_text)
        
        # Foto del éxito
        self.tomar_captura("HU-02_B_Login_Exitoso")

    def test_02_hu04_crear_tarea(self):
        """ HU-04: Crear una nueva tarea """
        print("\n>>> Ejecutando HU-04: Crear Tarea")
        self._login_rapido() # Helper para loguearse rápido
        driver = self.driver

        # Crear Tarea 1
        driver.find_element(By.ID, "new-task-title").send_keys("Tarea Pruebas Selenium")
        driver.find_element(By.ID, "btn-add-task").click()
        time.sleep(1)
        
        # Validar y Foto
        body = driver.find_element(By.TAG_NAME, "body").text
        self.assertIn("Tarea Pruebas Selenium", body)
        self.tomar_captura("HU-04_Tarea_Creada")

    def test_03_hu10_hu09_busqueda_y_filtro(self):
        """ HU-10 y HU-09: Buscar tarea y filtrar por estado """
        print("\n>>> Ejecutando HU-10 (Buscador) y HU-09 (Filtros)")
        self._login_rapido()
        driver = self.driver

        # Crear una segunda tarea para diferenciar
        driver.find_element(By.ID, "new-task-title").send_keys("Estudiar DevOps")
        driver.find_element(By.ID, "btn-add-task").click()
        time.sleep(1)

        # 1. Probar Buscador (HU-10)
        driver.find_element(By.ID, "search-input").send_keys("DevOps")
        driver.find_element(By.ID, "btn-filter").click()
        time.sleep(1)
        self.tomar_captura("HU-10_Resultado_Busqueda")
        
        # Limpiar
        driver.find_element(By.LINK_TEXT, "Limpiar").click()
        time.sleep(1)

        # 2. Probar Filtro (HU-09)
        # Primero completamos la tarea 'DevOps' para tener estados diferentes
        # (Esto toca un poco la HU-08, pero es necesario para probar el filtro)
        # Buscamos el botón de check de la segunda tarea (índice aproximado)
        try:
            checks = driver.find_elements(By.XPATH, "//a[contains(@href, '/complete/')]")
            if len(checks) > 0:
                checks[-1].click() # Completar la última
                time.sleep(1)
        except:
            pass

        # Filtrar por 'Completadas'
        select = Select(driver.find_element(By.ID, "filter-select"))
        select.select_by_visible_text("Completadas")
        driver.find_element(By.ID, "btn-filter").click()
        time.sleep(1)
        
        self.tomar_captura("HU-09_Filtro_Completadas")

    def test_04_hu07_eliminar_tarea(self):
        """ HU-07: Eliminar una tarea del sistema """
        print("\n>>> Ejecutando HU-07: Eliminar Tarea")
        self._login_rapido()
        driver = self.driver

        # Limpiar filtros primero por si acaso
        driver.get("http://127.0.0.1:5000/dashboard")
        time.sleep(1)

        # Borrar la primera tarea que encuentre
        botones_borrar = driver.find_elements(By.XPATH, "//a[contains(@href, '/delete/')]")
        if len(botones_borrar) > 0:
            botones_borrar[0].click()
            time.sleep(1)
            self.tomar_captura("HU-07_Tarea_Eliminada")
        else:
            print("⚠ No había tareas para borrar")

    def _login_rapido(self):
        """ Método privado para saltarse el login en cada test """
        driver = self.driver
        # Si ya estamos dentro, no hacer nada
        if "dashboard" in driver.current_url:
            return
        
        driver.find_element(By.ID, "email").send_keys("estudiante@itla.edu.do")
        driver.find_element(By.ID, "password").send_keys("Itla.2025_Seguro!")
        driver.find_element(By.ID, "btn-login").click()
        time.sleep(1)

    @classmethod
    def tearDownClass(cls):
        """ Se ejecuta AL FINAL de todo. Cierra el navegador. """
        cls.driver.quit()
        print("\n--- Pruebas Finalizadas. Revisa la carpeta 'evidencia_pruebas' ---")

if __name__ == "__main__":
    unittest.main()