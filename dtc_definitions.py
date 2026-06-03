DTC_DEFINITIONS = {
    "P0301": {
        "explanation": "Falla de encendido en el cilindro 1. Esto significa que el cilindro número 1 del motor no está quemando la mezcla de aire y combustible correctamente.",
        "causes": [
            "Bujía defectuosa o sucia.",
            "Bobina de encendido (o cable de bujía) dañada.",
            "Inyector de combustible obstruido o defectuoso.",
            "Fuga de vacío en el colector de admisión.",
            "Problemas de compresión en el cilindro."
        ],
        "severity": "Alta",
        "recommendation": "Revisá primero la bujía y la bobina del cilindro 1. Son las causas más comunes y fáciles de verificar. Si no encontrás nada obvio, lo mejor es llevar el auto a un mecánico."
    },
    "P0420": {
        "explanation": "Eficiencia del sistema catalizador por debajo del umbral (Banco 1). Esto indica que el catalizador de tu auto no está funcionando tan eficientemente como debería para reducir las emisiones.",
        "causes": [
            "Catalizador dañado o desgastado.",
            "Sensor de oxígeno (sonda lambda) defectuoso (antes o después del catalizador).",
            "Fugas en el sistema de escape.",
            "Problemas con la relación aire/combustible del motor (p. ej., inyectores sucios, sensor MAF defectuoso)."
        ],
        "severity": "Media",
        "recommendation": "Aunque el auto puede seguir funcionando, este problema afectará el consumo de combustible y las emisiones. Lo ideal es revisar los sensores de oxígeno y el catalizador. A veces, un tramo largo en ruta a velocidad constante puede ayudar a \'limpiar\' un poco el catalizador, pero si el problema persiste, necesitarás un diagnóstico profesional."
    },
    "P0171": {
        "explanation": "Sistema demasiado pobre (Banco 1). Esto significa que la computadora del auto detecta que hay demasiado aire o muy poco combustible en la mezcla que entra al motor.",
        "causes": [
            "Fugas de vacío en el motor (mangueras rotas, juntas defectuosas).",
            "Bomba de combustible débil o filtro de combustible obstruido.",
            "Inyectores de combustible sucios u obstruidos.",
            "Sensor MAF (Flujo de Aire Másico) sucio o defectuoso.",
            "Sensor de oxígeno (sonda lambda) defectuoso."
        ],
        "severity": "Media-Alta",
        "recommendation": "Una mezcla pobre puede causar daños al motor a largo plazo. Es importante revisar si hay mangueras de vacío sueltas o rotas. Limpiar el sensor MAF a menudo resuelve este problema. Si el problema persiste, un mecánico debería diagnosticar la presión de combustible y los inyectores."
    },
    "P0300": {
        "explanation": "Falla de encendido aleatoria/múltiple de cilindros. Hay varios cilindros que no están quemando correctamente, o la falla se mueve entre ellos.",
        "causes": [
            "Bujías, bobinas o cables de encendido defectuosos (en varios cilindros).",
            "Problemas en el sistema de combustible (baja presión, inyectores sucios).",
            "Fugas de vacío importantes.",
            "Problemas en el sistema de encendido (distribuidor, sensor de posición del cigüeñal)."
        ],
        "severity": "Alta",
        "recommendation": "Este código es más difícil de diagnosticar que uno específico de cilindro. Revisá si hay fugas de vacío visibles. Un diagnóstico profesional con escáner avanzado será necesario para identificar el origen de la falla múltiple."
    },
    "P0302": {
        "explanation": "Falla de encendido en el cilindro 2.",
        "causes": [
            "Bujía defectuosa o sucia del cilindro 2.",
            "Bobina de encendido (o cable de bujía) dañada del cilindro 2.",
            "Inyector de combustible obstruido o defectuoso del cilindro 2."
        ],
        "severity": "Alta",
        "recommendation": "Similar al P0301, revisá la bujía y la bobina del cilindro 2."
    },
    "P0303": {
        "explanation": "Falla de encendido en el cilindro 3.",
        "causes": [
            "Bujía defectuosa o sucia del cilindro 3.",
            "Bobina de encendido (o cable de bujía) dañada del cilindro 3.",
            "Inyector de combustible obstruido o defectuoso del cilindro 3."
        ],
        "severity": "Alta",
        "recommendation": "Similar al P0301, revisá la bujía y la bobina del cilindro 3."
    },
    "P0304": {
        "explanation": "Falla de encendido en el cilindro 4.",
        "causes": [
            "Bujía defectuosa o sucia del cilindro 4.",
            "Bobina de encendido (o cable de bujía) dañada del cilindro 4.",
            "Inyector de combustible obstruido o defectuoso del cilindro 4."
        ],
        "severity": "Alta",
        "recommendation": "Similar al P0301, revisá la bujía y la bobina del cilindro 4."
    },
    "P0442": {
        "explanation": "Sistema de control de emisiones por evaporación (EVAP) - Fuga pequeña detectada. Hay una pequeña fuga en el sistema que maneja los vapores de combustible.",
        "causes": [
            "Tapa del tanque de combustible suelta, dañada o incorrecta.",
            "Mangueras o líneas del sistema EVAP agrietadas o desconectadas.",
            "Válvula de purga o ventilación del EVAP defectuosa."
        ],
        "severity": "Baja-Media",
        "recommendation": "Asegurate de que la tapa del tanque de combustible esté bien cerrada. Si el problema persiste, revisá visualmente las mangueras del sistema EVAP en busca de grietas. A menudo es una reparación sencilla."
    },
    "P0455": {
        "explanation": "Sistema de control de emisiones por evaporación (EVAP) - Fuga grande detectada. Hay una fuga importante en el sistema de vapores de combustible.",
        "causes": [
            "Tapa del tanque de combustible ausente o muy suelta.",
            "Fuga grande en alguna manguera o componente del sistema EVAP."
        ],
        "severity": "Media",
        "recommendation": "Lo primero es verificar la tapa del tanque. Si está bien, el problema es una fuga más grande que requerirá inspección, posiblemente con una máquina de humo para encontrarla fácilmente."
    },
    "P0133": {
        "explanation": "Respuesta lenta del circuito del sensor de oxígeno (Banco 1 Sensor 1). El sensor de oxígeno antes del catalizador no está reaccionando a los cambios en los gases de escape tan rápido como debería.",
        "causes": [
            "Sensor de oxígeno defectuoso o envejecido.",
            "Cableado o conector del sensor de oxígeno dañado.",
            "Fugas en el sistema de escape cerca del sensor.",
            "Contaminación del sensor (por ejemplo, por anticongelante)."
        ],
        "severity": "Media",
        "recommendation": "Un sensor de oxígeno lento afecta el consumo y las emisiones. Podría necesitar ser reemplazado. Verificá si hay fugas en el escape antes de cambiarlo."
    },
    "P0141": {
        "explanation": "Circuito del calentador del sensor de oxígeno defectuoso (Banco 1 Sensor 2). El calentador del sensor de oxígeno después del catalizador no está funcionando.",
        "causes": [
            "Calentador del sensor de oxígeno defectuoso (integrado en el sensor).",
            "Cableado o conector del calentador dañado.",
            "Fusible del calentador del sensor de oxígeno quemado."
        ],
        "severity": "Media",
        "recommendation": "Este sensor es crucial para monitorear el catalizador. El problema suele ser el sensor mismo o su cableado/fusible. Reemplazar el sensor suele ser la solución."
    },
    "P0401": {
        "explanation": "Flujo insuficiente de recirculación de gases de escape (EGR). El sistema EGR no está recirculando suficientes gases de escape al motor.",
        "causes": [
            "Válvula EGR sucia o atascada.",
            "Conductos del sistema EGR obstruidos con carbonilla.",
            "Sensor de presión diferencial de EGR (DPFE) defectuoso.",
            "Problemas con la válvula de vacío que controla la EGR."
        ],
        "severity": "Media",
        "recommendation": "Esto puede causar golpeteo del motor y aumento de óxidos de nitrógeno. A menudo, limpiar la válvula EGR y sus conductos es suficiente. Si el problema persiste, puede ser un sensor o la válvula misma."
    },
    "P0402": {
        "explanation": "Flujo excesivo de recirculación de gases de escape (EGR). El sistema EGR está recirculando demasiados gases de escape al motor.",
        "causes": [
            "Válvula EGR atascada en posición abierta.",
            "Problemas con la válvula de vacío que controla la EGR."
        ],
        "severity": "Media",
        "recommendation": "Un flujo excesivo de EGR puede causar fallas de encendido y un mal funcionamiento del motor. La causa más común es una válvula EGR atascada. Puede que necesite limpieza o reemplazo."
    },
    "P0440": {
        "explanation": "Sistema de control de emisiones por evaporación (EVAP) - Mal funcionamiento. Un problema general en el sistema EVAP.",
        "causes": [
            "Tapa del tanque de combustible defectuosa.",
            "Fugas en mangueras o componentes del sistema EVAP.",
            "Válvulas de purga o ventilación defectuosas."
        ],
        "severity": "Media",
        "recommendation": "Este es un código genérico del EVAP. Empezá por revisar la tapa de la nafta. Si no es eso, requerirá un diagnóstico más profundo para encontrar la fuga o el componente defectuoso."
    },
    "P0446": {
        "explanation": "Sistema de control de emisiones por evaporación (EVAP) - Circuito de control de ventilación defectuoso. Problemas con la válvula que controla el flujo de aire al tanque de carbón.",
        "causes": [
            "Válvula de ventilación (vent valve) defectuosa o atascada.",
            "Cableado o conector de la válvula de ventilación dañado."
        ],
        "severity": "Baja-Media",
        "recommendation": "Este código suele apuntar directamente a la válvula de ventilación del sistema EVAP, que puede estar sucia, atascada o tener un problema eléctrico."
    },
    "P0128": {
        "explanation": "Temperatura del refrigerante por debajo de la temperatura reguladora del termostato. El motor no está alcanzando su temperatura de funcionamiento óptima.",
        "causes": [
            "Termostato defectuoso (se queda abierto).",
            "Sensor de temperatura del refrigerante defectuoso (lectura incorrecta).",
            "Nivel bajo de refrigerante."
        ],
        "severity": "Media",
        "recommendation": "Un motor que no calienta correctamente consume más combustible y emite más contaminantes. Lo más probable es que el termostato esté atascado en posición abierta y necesite ser reemplazado."
    },
    "P0102": {
        "explanation": "Circuito de entrada bajo del sensor de flujo de aire másico (MAF). La computadora recibe una señal de voltaje muy baja del sensor MAF.",
        "causes": [
            "Sensor MAF sucio o defectuoso.",
            "Cableado o conector del sensor MAF dañado.",
            "Fuga de vacío grande después del sensor MAF."
        ],
        "severity": "Media-Alta",
        "recommendation": "El sensor MAF es crucial para la mezcla aire/combustible. Intentá limpiarlo con un limpiador específico para MAF. Si el problema persiste, el sensor podría necesitar ser reemplazado o revisá el cableado."
    },
    "P0107": {
        "explanation": "Circuito de entrada bajo del sensor de presión absoluta del colector (MAP). La computadora recibe una señal de voltaje muy baja del sensor MAP.",
        "causes": [
            "Sensor MAP defectuoso.",
            "Fuga de vacío grande cerca del sensor MAP.",
            "Cableado o conector del sensor MAP dañado."
        ],
        "severity": "Media-Alta",
        "recommendation": "Similar al MAF, el sensor MAP es vital. Revisá si hay mangueras de vacío sueltas o rotas cerca del sensor. Si el sensor está mal, debe ser reemplazado."
    },
    "P0113": {
        "explanation": "Circuito de entrada alto del sensor de temperatura del aire de admisión (IAT). La computadora recibe una señal de voltaje muy alta del sensor IAT, indicando aire muy frío.",
        "causes": [
            "Sensor IAT defectuoso.",
            "Cableado del sensor IAT en corto circuito a positivo o abierto."
        ],
        "severity": "Baja-Media",
        "recommendation": "Este sensor afecta el rendimiento del motor. Revisá el conector y el cableado del sensor IAT. Si está en buen estado, el sensor necesitará ser reemplazado."
    },
    "P0118": {
        "explanation": "Circuito de entrada alto del sensor de temperatura del refrigerante del motor (ECT). La computadora recibe una señal de voltaje muy alta del sensor ECT, indicando refrigerante muy frío.",
        "causes": [
            "Sensor ECT defectuoso.",
            "Cableado del sensor ECT en corto circuito a positivo o abierto.",
            "Nivel muy bajo de refrigerante."
        ],
        "severity": "Media",
        "recommendation": "Un sensor ECT defectuoso puede causar problemas de arranque y consumo. Revisá el nivel de refrigerante y el cableado del sensor. Si todo está bien, reemplazá el sensor."
    },
    "P0135": {
        "explanation": "Circuito del calentador del sensor de oxígeno defectuoso (Banco 1 Sensor 1). El calentador del sensor de oxígeno antes del catalizador no está funcionando.",
        "causes": [
            "Calentador del sensor de oxígeno defectuoso (integrado en el sensor).",
            "Cableado o conector del calentador dañado.",
            "Fusible del calentador del sensor de oxígeno quemado."
        ],
        "severity": "Media",
        "recommendation": "Este es un problema común que afecta la capacidad del sensor para funcionar correctamente, impactando el consumo y las emisiones. Revisá el fusible y el cableado. Si no es eso, el sensor completo probablemente deba ser reemplazado."
    },
    "P0172": {
        "explanation": "Sistema demasiado rico (Banco 1). La computadora del auto detecta que hay demasiado combustible o muy poco aire en la mezcla.",
        "causes": [
            "Fugas en los inyectores de combustible (goteando).",
            "Regulador de presión de combustible defectuoso.",
            "Sensor MAF o MAP defectuoso (leyendo menos aire de lo real).",
            "Filtro de aire muy sucio.",
            "Sensor de oxígeno defectuoso (leyendo incorrectamente)."
        ],
        "severity": "Media-Alta",
        "recommendation": "Una mezcla rica puede causar humo negro, olor a combustible y daños al catalizador. Revisá el filtro de aire. Un diagnóstico de los inyectores y la presión de combustible es recomendable."
    },
    "P0430": {
        "explanation": "Eficiencia del sistema catalizador por debajo del umbral (Banco 2). Similar al P0420, pero en el Banco 2 (si tu auto tiene dos catalizadores).",
        "causes": [
            "Catalizador dañado o desgastado (Banco 2).",
            "Sensor de oxígeno defectuoso (Banco 2)."
        ],
        "severity": "Media",
        "recommendation": "Igual que el P0420, pero para el otro banco de cilindros. Revisá los sensores de oxígeno del Banco 2 y el propio catalizador."
    },
    "P0500": {
        "explanation": "Mal funcionamiento del sensor de velocidad del vehículo (VSS). La computadora no recibe una señal correcta de la velocidad del auto.",
        "causes": [
            "Sensor VSS defectuoso.",
            "Cableado o conector del VSS dañado.",
            "Problemas en la transmisión o el sistema ABS que envían la señal de velocidad."
        ],
        "severity": "Media",
        "recommendation": "Este código puede afectar el funcionamiento de la transmisión automática, el velocímetro y otros sistemas. Revisá el cableado del sensor VSS y el propio sensor."
    },
    "P0700": {
        "explanation": "Mal funcionamiento del sistema de control de la transmisión. Este es un código genérico que indica un problema en la transmisión, pero no especifica cuál.",
        "causes": [
            "Otros códigos de falla específicos de la transmisión (P07xx) presentes.",
            "Bajo nivel de líquido de transmisión o líquido sucio.",
            "Falla interna de la transmisión."
        ],
        "severity": "Alta",
        "recommendation": "Este código casi siempre viene acompañado de otros códigos P07xx más específicos. Es crucial escanear de nuevo para ver si hay otros códigos de transmisión. Revisá el nivel y estado del líquido de transmisión. Si el problema persiste, necesitás un especialista en transmisiones."
    },
    "P0705": {
        "explanation": "Fallo del circuito del sensor de rango de transmisión (PRNDL). El sensor que le dice a la computadora en qué posición está la palanca de cambios (Park, Reversa, Neutra, Drive, Low) está fallando.",
        "causes": [
            "Sensor de rango de transmisión (switch PRNDL) defectuoso.",
            "Cableado o conector del sensor dañado.",
            "Ajuste incorrecto del sensor."
        ],
        "severity": "Media-Alta",
        "recommendation": "Esto puede causar problemas al arrancar el auto, que la transmisión no cambie correctamente o que las luces de reversa no enciendan. Revisá el sensor y su cableado. A veces, un ajuste puede corregirlo."
    },
    "P0122": {
        "explanation": "Circuito de entrada bajo del sensor de posición del acelerador (TPS). La computadora recibe una señal de voltaje muy baja del sensor TPS.",
        "causes": [
            "Sensor TPS defectuoso.",
            "Cableado o conector del TPS dañado (corto a tierra o circuito abierto).",
            "Falla en la unidad de control del motor (ECM)."
        ],
        "severity": "Media-Alta",
        "recommendation": "El TPS es vital para el control del motor y la transmisión. Un problema puede causar aceleración errática o falta de respuesta. Revisá el conector y el cableado del TPS. Si está en buen estado, el sensor necesitará ser reemplazado."
    },
    "P0123": {
        "explanation": "Circuito de entrada alto del sensor de posición del acelerador (TPS). La computadora recibe una señal de voltaje muy alta del sensor TPS.",
        "causes": [
            "Sensor TPS defectuoso.",
            "Cableado o conector del TPS dañado (corto a positivo).",
            "Falla en la unidad de control del motor (ECM)."
        ],
        "severity": "Media-Alta",
        "recommendation": "Similar al P0122, pero indica un problema diferente en la señal. Revisá el conector y el cableado. Si está en buen estado, el sensor necesitará ser reemplazado."
    },
    "P0221": {
        "explanation": "Rango/rendimiento del circuito del sensor de posición del acelerador/pedal 'B'. Esto significa que hay una inconsistencia en la señal entre el sensor de posición del acelerador y el sensor de posición del pedal, o una lectura fuera de lo normal para el sensor 'B'.",
        "causes": [
            "Sensor de posición del acelerador (TPS) o sensor de posición del pedal del acelerador (APP) defectuoso.",
            "Cableado o conectores dañados entre los sensores y la PCM.",
            "Falla en la PCM (Módulo de Control del Tren de Potencia)."
        ],
        "severity": "Alta",
        "recommendation": "Este código puede causar que el auto entre en modo 'limp-home' (velocidad limitada) o que no acelere correctamente. Es crucial revisar el funcionamiento de ambos sensores y su cableado. Un escaneo con herramienta avanzada es ideal para ver los valores en tiempo real."
    },
    "P0222": {
        "explanation": "Entrada baja del circuito del sensor de posición del acelerador/pedal 'B'. Indica que la señal de voltaje del sensor 'B' está demasiado baja.",
        "causes": [
            "Sensor de posición del acelerador (TPS) o sensor de posición del pedal del acelerador (APP) defectuoso (circuito abierto o corto a tierra).",
            "Cableado o conector dañado del sensor 'B'.",
            "Problema interno en la PCM."
        ],
        "severity": "Media-Alta",
        "recommendation": "Similar al P0221, pero específicamente un problema de baja señal. Verificá el cableado y el conector del sensor 'B'. Si no hay daños visibles, el sensor probablemente necesite ser reemplazado."
    },
    "P0121": {
        "explanation": "Rango/rendimiento del circuito del sensor de posición del acelerador/pedal 'A'. La señal del sensor 'A' está fuera del rango esperado o no tiene el rendimiento correcto.",
        "causes": [
            "Sensor de posición del acelerador (TPS) o sensor de posición del pedal del acelerador (APP) defectuoso.",
            "Cableado o conectores dañados.",
            "Ajuste incorrecto del sensor.",
            "Falla en la PCM."
        ],
        "severity": "Media-Alta",
        "recommendation": "Este código es similar al P0221, pero para el sensor 'A'. Puede causar problemas de aceleración. Inspeccioná el cableado y los conectores. La calibración del sensor o su reemplazo podrían ser necesarios."
    },
    "P2118": {
        "explanation": "Rango/rendimiento del control del actuador del acelerador - Corriente demasiado alta. La Unidad de Control del Motor (ECU) detecta una corriente excesiva fluyendo hacia el motor del actuador del acelerador electrónico.",
        "causes": [
            "Motor del actuador del acelerador defectuoso.",
            "Cableado del actuador del acelerador en cortocircuito o dañado.",
            "Problemas con la ECU."
        ],
        "severity": "Alta",
        "recommendation": "Esto indica un problema serio con el acelerador electrónico. El auto puede tener una aceleración inestable o nula. Es vital que un profesional revise el sistema de acelerador electrónico y el cableado para evitar daños mayores o situaciones peligrosas."
    },
    "P0638": {
        "explanation": "Rango/rendimiento del control del actuador del acelerador (Banco 1). La ECU detecta que el sistema de control del actuador del acelerador (la mariposa electrónica) no está funcionando dentro de los parámetros esperados.",
        "causes": [
            "Actuador del acelerador electrónico sucio o defectuoso.",
            "Cableado o conector del actuador del acelerador dañado.",
            "Problemas con la PCM/ECU.",
            "Fugas de vacío que afectan la operación del acelerador."
        ],
        "severity": "Alta",
        "recommendation": "Este problema afecta directamente la capacidad del auto para acelerar. Intentá limpiar la mariposa del acelerador. Si el problema persiste, es probable que el actuador necesite ser reemplazado o que haya un problema eléctrico serio."
    },
    "P0108": {
        "explanation": "Entrada alta del circuito del sensor de presión absoluta del colector (MAP). La computadora recibe una señal de voltaje muy alta del sensor MAP, lo que puede indicar una alta presión o un problema en el sensor/circuito.",
        "causes": [
            "Sensor MAP defectuoso.",
            "Cableado del sensor MAP en cortocircuito a positivo.",
            "Restricción en la manguera de vacío del sensor MAP.",
            "Problemas con la PCM."
        ],
        "severity": "Media-Alta",
        "recommendation": "Un sensor MAP defectuoso puede afectar seriamente la mezcla de combustible. Revisá el cableado y el conector del sensor MAP. Asegurate de que la manguera de vacío al sensor no esté obstruida. Si todo lo demás está bien, el sensor probablemente necesite ser reemplazado."
    },
    "P061B": {
        "explanation": "Rendimiento del cálculo del par motor interno del módulo de control. La ECU ha detectado una falla interna en sus cálculos de par motor (torque) o en su sistema de monitoreo.",
        "causes": [
            "Falla interna del módulo de control (ECU/PCM).",
            "Corrupción del software de la ECU.",
            "Problemas de voltaje o masa en la ECU."
        ],
        "severity": "Alta",
        "recommendation": "Este es un código serio que apunta a un problema interno en la computadora del auto. Puede afectar el rendimiento general del motor y la transmisión. A menudo, una reprogramación o el reemplazo de la ECU son necesarios. Definitivamente requiere un diagnóstico profesional."
    },
    "P2138": {
        "explanation": "Correlación de voltaje D/E del sensor/interruptor de posición del acelerador/pedal. Hay una inconsistencia entre las señales de voltaje de dos sensores diferentes (generalmente 'D' y 'E') que miden la posición del acelerador o del pedal.",
        "causes": [
            "Sensores de posición del acelerador/pedal defectuosos.",
            "Cableado o conectores dañados entre los sensores y la PCM.",
            "Falla en la PCM."
        ],
        "severity": "Alta",
        "recommendation": "La falta de correlación entre estos sensores es crítica para la seguridad y el control del acelerador. Esto puede poner el auto en modo 'limp-home'. Es fundamental revisar el cableado y los conectores de los sensores D y E, y si es necesario, reemplazarlos. Un diagnóstico avanzado es muy recomendable."
    }
}
