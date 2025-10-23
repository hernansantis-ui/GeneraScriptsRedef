"""
                              ENCRIPTADOR
En el marco de la encriptación de tablas para las bases de Transbank, se desarrolla
esta aplicación para generar los script SQL que permiten redefinir las tablas
encriptandolas y comprimiendolas

"""


from pathlib import Path
from Utils.validacionConfig import valida_archivo_config
from Utils.creaScriptsRedef  import inicia_scripts_redefinicion
from Utils.utilitariosSys   import obtiene_datos_logger
import logging

DIR_PROYECTO = Path.cwd()
CONFIG_FILE = DIR_PROYECTO/"config"/"redefinition.cfg"

def crea_logger(config_logger):
    """ Función para crear el logger de la aplicación
        - A partir de la tupla config_logger se obtienen log_level y log_file
        - Crea el logger con manejo de archivo y consola
    """
    nivel = config_logger[0].upper()
    log_file = config_logger[1]

    logger = logging.getLogger('main')
    file_handler = logging.FileHandler(
                filename=log_file,
                mode ='w',
                encoding='utf-8')
    console_handler = logging.StreamHandler()

    formatter_fh = logging.Formatter(
            '[{levelname}]:\t{asctime}\t[{filename}:{lineno}]: {message} ',
            datefmt='%Y-%m-%d %H:%M:%S',
            style='{',
            )
    formater_con = logging.Formatter(
            '[{levelname}]: {message} ',
            datefmt='%Y-%m-%d %H:%M:%S',
            style='{',
            )
    file_handler.setFormatter(formatter_fh)
    console_handler.setFormatter(formater_con)
    console_handler.setLevel(logging.INFO)
    file_handler.setLevel(logging.DEBUG)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    logger.setLevel(nivel)
    logger.debug(f"Logger creado con nivel {nivel} y archivo {log_file}")   
    return logger


def main():
    """ Función principal del programa :
            - Crea objeto configparser para leer el archivo de configuración
            - Crear logger para manejo de loging
            - Validar archivo de configuración        
            - Crear los script de redefinición de tablas
    """
    config_logger = obtiene_datos_logger(CONFIG_FILE)
    logger = crea_logger(config_logger)
    logger.info('Iniciamos proceso de generación de scripts')
    config = valida_archivo_config(CONFIG_FILE)
    exit()
    inicia_scripts_redefinicion(DIR_PROYECTO,config)

if __name__ == "__main__":
        main()
