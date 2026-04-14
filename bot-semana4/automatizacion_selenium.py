# Importamos Selenium (permite controlar el navegador)
from selenium import webdriver

# Importamos By para buscar elementos en la página (ej: caja de búsqueda)
from selenium.webdriver.common.by import By

# Importamos time para hacer pausas y poder ver lo que ocurre
import time


# Creamos el navegador (abre Chrome automáticamente)
driver = webdriver.Chrome()


# Abrimos una página web (Google en Chile)
driver.get("https://www.google.cl")

# Mostramos mensaje en consola (para evidencia en tu trabajo)
print("Google se inició correctamente")


# Esperamos 2 segundos (para que cargue bien la página)
time.sleep(2)


# Buscamos la caja de texto de Google usando su atributo "name"
caja_busqueda = driver.find_element(By.NAME, "q")


# Escribimos dentro de la caja de búsqueda
caja_busqueda.send_keys("Selenium con Python")


# Esperamos 3 segundos para ver el resultado
time.sleep(3)


# Cerramos el navegador
driver.quit()