import sys
import logging
from pathlib import Path
from tomllib import load as toml_load
logger = logging.getLogger('main.utilitariosSys')

def is_archivo_vacio(archivo):
    """
        Verifica si el archivo ingresado como argumento esta vacio o no
        ===============================================================
    """
    path_archivo = Path(archivo)
    if not path_archivo.is_file():
        #print(f"Error: '{archivo}' no es archivo o no existe")
        return False
    return path_archivo.stat().st_size == 0

def obtiene_datos_logger(config_file):
    """
    Obtiene los datos desde "redefintion.cfg" para configurar el logger

    """

    # Verificamos la existencia del archivo "config/redefinition.cfg"
    archivo_cfg = Path(config_file)
    if not archivo_cfg.is_file():
        print(f'ERROR: Archivo "{archivo_cfg.name}" no existe')
        print('CRITICAL: Proceso se detiene')
        exit()
    # Varificamos que los parametros log_level y log_file existan sean validos

    # Leemos el archivo usando la libreria "tomllib"
    with open(archivo_cfg,'rb') as f:
        configuracion = toml_load(f)

    # Verificamos la existencia de la sección "Logging"
    seccion_logging = configuracion.get("Logging")
    if seccion_logging is None:
        print(f'ERROR: Seccion "Logging" en archivo "{archivo_cfg.name}" no existe')
        print('CRITICAL: Proceso se detiene')
        exit()

    # Obtenemos los valores para "log_file" y "log_level"
    log_level = seccion_logging.get("log_level")
    log_file = seccion_logging.get("log_file")

    if log_level is None:
        print(f'ERROR: Parámetro "log_level" no existe')
        print('CRITICAL: Proceso se detiene')
        exit()
    elif log_level not in ['DEBUG','INFO','WARNING','ERROR','CRITICAL']:
        print(f'ERROR: Parámetro "log_level" con valor incorrecto {log_level}')
        print('CRITICAL: Proceso se detiene')
        exit()

    if log_file is None:
        print(f'ERROR: Parámetro "log_file" no existe')
        print('CRITICAL: Proceso se detiene')
        exit()
    else:
        archivo_log = Path(log_file)
        if not archivo_log.parent.is_dir():
            print(f'ERROR: Directorio "{archivo_log.parent.name}" no existe')
            print('CRITICAL: Proceso se detiene')
            exit()
        else:
            return (log_level,log_file)

def get_parametros_tablas(dict_tabla):
    logger.debug(f"Obteniendo parámetros para la tabla desde el archivo de configuración.")
    try:
        for llave,dict_parametros in  dict_tabla.items():
            tabla = llave.upper()
            esquema = dict_parametros.get("esquema").upper()
            dominio = dict_parametros.get("dominio").upper()
            ts_datos = dict_parametros.get("ts_datos")
            ts_indices = dict_parametros.get("ts_indices")
            lista_col = dict_parametros.get("columnas")
            if lista_col is None:
                columnas=[]
            else:    
                columnas = [col.upper() for col in lista_col]
        logger.debug(f"{esquema}.{tabla}: Columnas a encriptar={columnas}")
        return dominio,esquema, tabla, columnas,ts_datos,ts_indices
    except Exception as e: 
        logger.critical(f"Error al obtener parámetros para la tabla {tabla} {str(e)}")
        raise SystemExit()

def crea_directorio_SQL(sql_dir, dominio, esquema, tabla):
    logger.debug(f"Creando directorio para {dominio = } - {esquema = } - {tabla = }")
    try:
        ruta = sql_dir / dominio / esquema / tabla
        ruta.mkdir(parents=True, exist_ok=True)
        logger.debug(f"Directorio creado: {ruta}")  
    except Exception as e:
        logger.critical(f"Error al crear directorio {ruta}: {str(e)}")
        raise SystemExit()
