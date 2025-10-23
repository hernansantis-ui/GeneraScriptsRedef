
from tomllib import load as toml_load
import logging
logger = logging.getLogger('main.validacionconfiguracion')


class ConfigError(Exception):
    """Excepción personalizada para errores de configuración."""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)    

def validacion_seccion_acceso(config):
    logger.debug('Validando sección [Acceso] del archivo redefinition.cfg')
    seccion_acceso =  config.get("Acceso")
    try:
        if seccion_acceso is None:
            raise ConfigError('Seccion [Acceso] en archivo "redefinition.cfg" no existe')

        acceso_base = seccion_acceso.get("acceso_base")
        parallel = seccion_acceso.get('paralelos')
        if acceso_base is None:
            raise ConfigError('Parámetro "acceso_base" en sección [Acceso] no existe')
        elif type(acceso_base) != bool:
            raise ConfigError('Parámetro "acceso_base" en sección [Acceso] no es booleano (true/false)')
        elif parallel is None:
            raise ConfigError('Parámetro "paralelos" en sección [Acceso] no existe')
        elif type(parallel) != int :
            raise ConfigError('Parámetro "paralelos" en sección [Acceso] no es numero entero')

    except ConfigError as e:
        logger.error(e)
        logger.critical('Corrija el archivo redefinition.cfg y vuelva a ejecutar el programa')
        raise SystemExit()
    logger.debug('Sección [Acceso] del archivo redefinition.cfg validada correctamente')  


def valida_seccion_database(config):
    """ Valida la sección [Database] del archivo redefinition.cfg """   

    logger.debug('Validando sección [Database] del archivo redefinition.cfg')

    # Obtenemos la opcion acceso_base 
    acceso_base = config.get("Acceso").get("acceso_base")

    # Si existe acceso a la base se validan los parámetros de conexión
    if acceso_base:
        try:
            opciones_database = ['usuario','clave','servidor','port','servicio']
            l_error = 0
            opciones = config.get("Database")
            if opciones is None:
                raise ConfigError('Sección [Database] no existe')
            
            elif not opciones:
                raise ConfigError('Sección [Database] sin parámetros')
            else:
            # Validamos que esten todas las opciones de [Database]
                for opt in opciones_database:
                    parametro = opciones.get(opt)
                    if parametro is None:
                        logger.error(f'Parámetro: "{opt}" no aparece en la sección "Database"')
                        l_error += 1
                    
                    if opt == 'port' : # Validamos que el puerto este entre 1 y 65535  
                        
                        if type(parametro) != int :
                            logger.error(f'Parámetro: "{opt}" debe ser un entero en 1 y 65535 ')
                            l_error += 1
                        elif  parametro <= 0 or parametro > 65535:
                            logger.error(f'Parametro "{opt}" debe ser un entero entre 1 y 65535')
                            l_error += 1
                        
            if l_error > 0:
                 raise ConfigError('Corrija el archivo redefinition.cfg y vuelva a ejecutar el programa')
        except ConfigError as e:
            if l_error == 0:
                logger.error(e)
            logger.critical('Corrija el archivo redefinition.cfg y vuelva a ejecutar el programa')   
            raise SystemExit()  
        except Exception as e:          
            logger.critical(f'Error inesperado al validar la sección [Database]: {e}')
            raise SystemExit()  
    logger.debug('Sección [Database] del archivo redefinition.cfg validada correctamente')  

def valida_seccion_tablas(config):
    """ Valida la sección [Tablas] del archivo redefinition.cfg """
    logger.debug('Validando sección [Tablas] del archivo redefinition.cfg')  

    # Verificamos que la sección Tablas exista
    seccion_tablas = config.get("Tablas")
    if seccion_tablas is None:
        logger.error('Seccion [Tablas] en archivo "redefinition.cfg" no existe')
        logger.critical('Corrija el archivo redefinition.cfg y vuelva a ejecutar el programa')
        raise SystemExit()
    
    # Verificamos  que la seccion Tablas tenga parámetros
    if len(seccion_tablas[0]) == 0 :
        logger.error('Seccion [Tablas] en archivo "redefinition.cfg" no contiene parámetros')
        logger.critical('Corrija el archivo redefinition.cfg y vuelva a ejecutar el programa')
        raise SystemExit()

    for dict_tablas in seccion_tablas:
        for tabla,dict_parametros in dict_tablas.items():
            esquema = dict_parametros.get('esquema')
            dominio = dict_parametros.get('dominio')
            if esquema is None:
                logger.error(f'La tabla {tabla} no tiene parámetro "esquema"')
                logger.critical('Corrija el archivo redefinition.cfg y vuelva a ejecutar el programa')
                raise SystemExit()
            if dominio is None:
                logger.error(f'La tabla {tabla} no tiene parámetro "dominio"')
                logger.critical('Corrija el archivo redefinition.cfg y vuelva a ejecutar el programa')
                raise SystemExit()

    logger.debug('Sección [Tablas] del archivo redefinition.cfg validada correctamente')  


def valida_archivo_config(archivo_cfg):

    """ Valida el archivo de configuración redefinition.cfg """

    logger.debug(f'Validando archivo de configuración ')

    # Leemos el archivo de configuracion usando la libreria "tomllib"
    with open(archivo_cfg,'rb') as f:
        config = toml_load(f)

    # Validamos que redefinition.cfg tenga las secciones esperadas
    validacion_seccion_acceso(config)
    
    valida_seccion_database(config)

    valida_seccion_tablas(config)
    logger.info(f'Archivo de configuración validado')
    return config
