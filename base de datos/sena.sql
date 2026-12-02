-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Versión del servidor:         10.4.32-MariaDB - mariadb.org binary distribution
-- SO del servidor:              Win64
-- HeidiSQL Versión:             12.20.0.7320
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Volcando estructura de base de datos para aerc_sena_v2
DROP DATABASE IF EXISTS `aerc_sena_v2`;
CREATE DATABASE IF NOT EXISTS `aerc_sena_v2` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci */;
USE `aerc_sena_v2`;

-- Volcando estructura para tabla aerc_sena_v2.area
DROP TABLE IF EXISTS `area`;
CREATE TABLE IF NOT EXISTS `area` (
  `id_area` int(11) NOT NULL AUTO_INCREMENT,
  `nombre_area` varchar(150) NOT NULL,
  PRIMARY KEY (`id_area`),
  UNIQUE KEY `nombre_area` (`nombre_area`)
) ENGINE=InnoDB AUTO_INCREMENT=44 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.area: ~43 rows (aproximadamente)
REPLACE INTO `area` (`id_area`, `nombre_area`) VALUES
	(1, 'Actividad física, recreación y deporte'),
	(2, 'Acuícola y de pesca'),
	(3, 'Aeroespacial'),
	(4, 'Agrícola'),
	(5, 'Ambiental'),
	(6, 'Artes gráficas'),
	(7, 'Artesanías'),
	(8, 'Automotor'),
	(9, 'Biotecnología'),
	(10, 'Comercio y ventas'),
	(11, 'Construcción'),
	(12, 'Cuero, calzado y marroquinería'),
	(13, 'Cultura'),
	(14, 'Electrónica y automatización'),
	(15, 'Energía eléctrica'),
	(16, 'Gestión administrativa y financiera'),
	(17, 'Hidrocarburos'),
	(18, 'Hotelería y turismo'),
	(19, 'Informática, diseño y desarrollo de software'),
	(20, 'Infraestructura'),
	(21, 'Logística y gestión de la producción'),
	(22, 'Materiales para la industria'),
	(23, 'Mecánica industrial'),
	(24, 'Minería'),
	(25, 'Pecuaria'),
	(26, 'Química aplicada'),
	(27, 'Salud'),
	(28, 'Servicios personales'),
	(29, 'Telecomunicaciones'),
	(30, 'Textil, confección, diseño y moda'),
	(31, 'Transporte'),
	(32, 'Aseguramiento de la Calidad'),
	(33, 'Sistemas y Tecnologías de la Información'),
	(34, 'Dirección y Subdirección de Centro'),
	(35, 'Coordinación Académica y de Formación'),
	(36, 'Administración Educativa'),
	(37, 'Bienestar al Aprendiz'),
	(38, 'SENNOVA - Investigación e Innovación'),
	(39, 'Relacionamiento Corporativo y Emprendimiento'),
	(40, 'Planeación'),
	(41, 'Sistema Integrado de Gestión (SIGA)'),
	(42, 'Diseño Curricular'),
	(43, 'Escuela Nacional de Instructores (ENI)');

-- Volcando estructura para tabla aerc_sena_v2.asignacion
DROP TABLE IF EXISTS `asignacion`;
CREATE TABLE IF NOT EXISTS `asignacion` (
  `id_asignacion` int(11) NOT NULL AUTO_INCREMENT,
  `id_evidenciaFK` int(11) NOT NULL,
  `id_usuario_evaluadorFK` int(11) NOT NULL,
  `id_usuario_asignaFK` int(11) NOT NULL,
  `fecha_asignacion` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id_asignacion`),
  UNIQUE KEY `id_evidenciaFK` (`id_evidenciaFK`,`id_usuario_evaluadorFK`),
  KEY `id_usuario_evaluadorFK` (`id_usuario_evaluadorFK`),
  KEY `id_usuario_asignaFK` (`id_usuario_asignaFK`),
  CONSTRAINT `asignacion_ibfk_1` FOREIGN KEY (`id_evidenciaFK`) REFERENCES `evidencia` (`id_evidencia`),
  CONSTRAINT `asignacion_ibfk_2` FOREIGN KEY (`id_usuario_evaluadorFK`) REFERENCES `usuario` (`id_usuario`),
  CONSTRAINT `asignacion_ibfk_3` FOREIGN KEY (`id_usuario_asignaFK`) REFERENCES `usuario` (`id_usuario`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.asignacion: ~0 rows (aproximadamente)

-- Volcando estructura para tabla aerc_sena_v2.autoevaluacion
DROP TABLE IF EXISTS `autoevaluacion`;
CREATE TABLE IF NOT EXISTS `autoevaluacion` (
  `id_autoevaluacion` int(11) NOT NULL AUTO_INCREMENT,
  `id_registro_calificadoFK` int(11) NOT NULL,
  `numero_autoevaluacion` tinyint(4) NOT NULL,
  `fecha_inicio_autoevaluacion` date NOT NULL,
  `fecha_fin_autoevaluacion` date DEFAULT NULL,
  `estado_autoevaluacion` enum('en_proceso','cerrada') NOT NULL DEFAULT 'en_proceso',
  PRIMARY KEY (`id_autoevaluacion`),
  UNIQUE KEY `id_registro_calificadoFK` (`id_registro_calificadoFK`,`numero_autoevaluacion`),
  CONSTRAINT `autoevaluacion_ibfk_1` FOREIGN KEY (`id_registro_calificadoFK`) REFERENCES `registro_calificado` (`id_registro_calificado`),
  CONSTRAINT `CONSTRAINT_1` CHECK (`numero_autoevaluacion` in (1,2))
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.autoevaluacion: ~4 rows (aproximadamente)
REPLACE INTO `autoevaluacion` (`id_autoevaluacion`, `id_registro_calificadoFK`, `numero_autoevaluacion`, `fecha_inicio_autoevaluacion`, `fecha_fin_autoevaluacion`, `estado_autoevaluacion`) VALUES
	(1, 1, 1, '2023-11-10', '2024-02-28', 'cerrada'),
	(2, 1, 2, '2026-05-11', NULL, 'en_proceso'),
	(3, 5, 1, '2022-07-20', '2022-10-30', 'cerrada'),
	(4, 5, 2, '2025-01-20', '2025-04-15', 'cerrada');

-- Volcando estructura para tabla aerc_sena_v2.calificacion
DROP TABLE IF EXISTS `calificacion`;
CREATE TABLE IF NOT EXISTS `calificacion` (
  `id_calificacion` int(11) NOT NULL AUTO_INCREMENT,
  `id_asignacionFK` int(11) NOT NULL,
  `valor_calificacion` decimal(3,2) NOT NULL,
  `grado_calificacion` enum('No se cumple','Insatisfactoriamente','Aceptablemente','Alto grado','Plenamente') GENERATED ALWAYS AS (case when `valor_calificacion` <= 2.99 then 'No se cumple' when `valor_calificacion` <= 3.49 then 'Insatisfactoriamente' when `valor_calificacion` <= 3.99 then 'Aceptablemente' when `valor_calificacion` <= 4.49 then 'Alto grado' else 'Plenamente' end) VIRTUAL,
  `observacion_calificacion` text DEFAULT NULL,
  `fecha_calificacion` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id_calificacion`),
  UNIQUE KEY `id_asignacionFK` (`id_asignacionFK`),
  CONSTRAINT `calificacion_ibfk_1` FOREIGN KEY (`id_asignacionFK`) REFERENCES `asignacion` (`id_asignacion`),
  CONSTRAINT `CONSTRAINT_1` CHECK (`valor_calificacion` between 1 and 5)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.calificacion: ~0 rows (aproximadamente)

-- Volcando estructura para tabla aerc_sena_v2.cargo
DROP TABLE IF EXISTS `cargo`;
CREATE TABLE IF NOT EXISTS `cargo` (
  `id_cargo` int(11) NOT NULL AUTO_INCREMENT,
  `nombre_cargo` varchar(120) NOT NULL,
  PRIMARY KEY (`id_cargo`),
  UNIQUE KEY `nombre_cargo` (`nombre_cargo`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.cargo: ~19 rows (aproximadamente)
REPLACE INTO `cargo` (`id_cargo`, `nombre_cargo`) VALUES
	(1, 'Instructor'),
	(2, 'Coordinador Académico'),
	(3, 'Dinamizador Planeación'),
	(4, 'Egresado'),
	(5, 'Aprendiz'),
	(6, 'Subdirector de Centro'),
	(7, 'Instructor SENNOVA'),
	(8, 'Profesional Aseguramiento de la Calidad'),
	(9, 'Equipo Pedagógico de Centro (EPC)'),
	(10, 'Profesional ENI'),
	(11, 'Líder Contrato de Aprendizaje'),
	(12, 'Profesional Bienestar al Aprendiz'),
	(13, 'Coordinador de Formación'),
	(14, 'Profesional Diseño Curricular'),
	(15, 'Líder Etapa Productiva'),
	(16, 'Dinamizador SENNOVA'),
	(17, 'Profesional de Emprendimiento'),
	(18, 'Coordinador de Administración Educativa'),
	(19, 'Dinamizador SIGA');

-- Volcando estructura para tabla aerc_sena_v2.centro_formacion
DROP TABLE IF EXISTS `centro_formacion`;
CREATE TABLE IF NOT EXISTS `centro_formacion` (
  `id_centro_formacion` int(11) NOT NULL AUTO_INCREMENT,
  `id_municipioFK` int(11) NOT NULL,
  `codigo_centro_formacion` varchar(20) NOT NULL,
  `nombre_centro_formacion` varchar(200) NOT NULL,
  PRIMARY KEY (`id_centro_formacion`),
  UNIQUE KEY `codigo_centro_formacion` (`codigo_centro_formacion`),
  KEY `id_municipioFK` (`id_municipioFK`),
  CONSTRAINT `centro_formacion_ibfk_1` FOREIGN KEY (`id_municipioFK`) REFERENCES `municipio` (`id_municipio`)
) ENGINE=InnoDB AUTO_INCREMENT=50 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.centro_formacion: ~5 rows (aproximadamente)
REPLACE INTO `centro_formacion` (`id_centro_formacion`, `id_municipioFK`, `codigo_centro_formacion`, `nombre_centro_formacion`) VALUES
	(1, 27, '9101', 'Centro de los Recursos Naturales Renovables - La Salada'),
	(2, 142, '9103', 'Centro para el Desarrollo Agroecológico y Agroindustrial'),
	(3, 150, '9104', 'Centro Agroempresarial y Minero'),
	(7, 362, '9113', 'Centro Agropecuario'),
	(42, 362, '9221', 'Centro de Teleinformática y Producción Industrial');


-- Volcando estructura para tabla aerc_sena_v2.condicion
DROP TABLE IF EXISTS `condicion`;
CREATE TABLE IF NOT EXISTS `condicion` (
  `id_condicion` int(11) NOT NULL,
  `nombre_condicion` varchar(200) NOT NULL,
  `peso_condicion` decimal(5,2) NOT NULL,
  PRIMARY KEY (`id_condicion`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.condicion: ~9 rows (aproximadamente)
REPLACE INTO `condicion` (`id_condicion`, `nombre_condicion`, `peso_condicion`) VALUES
	(1, 'Denominación', 5.00),
	(2, 'Justificación', 10.00),
	(3, 'Aspectos curriculares', 15.00),
	(4, 'Organización de actividades académicas y proceso formativo', 15.00),
	(5, 'Investigación, innovación y/o creación artística y cultural', 10.00),
	(6, 'Relación con el sector externo', 10.00),
	(7, 'Instructores', 15.00),
	(8, 'Medios educativos', 10.00),
	(9, 'Infraestructura física y tecnológica', 10.00);

-- Volcando estructura para tabla aerc_sena_v2.evidencia
DROP TABLE IF EXISTS `evidencia`;
CREATE TABLE IF NOT EXISTS `evidencia` (
  `id_evidencia` int(11) NOT NULL AUTO_INCREMENT,
  `id_autoevaluacionFK` int(11) NOT NULL,
  `id_itemFK` int(11) NOT NULL,
  `id_usuarioFK` int(11) NOT NULL,
  `nombre_evidencia` varchar(255) NOT NULL,
  `enlace_evidencia` varchar(500) NOT NULL,
  `fecha_carga_evidencia` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id_evidencia`),
  KEY `id_autoevaluacionFK` (`id_autoevaluacionFK`),
  KEY `id_itemFK` (`id_itemFK`),
  KEY `id_usuarioFK` (`id_usuarioFK`),
  CONSTRAINT `evidencia_ibfk_1` FOREIGN KEY (`id_autoevaluacionFK`) REFERENCES `autoevaluacion` (`id_autoevaluacion`),
  CONSTRAINT `evidencia_ibfk_2` FOREIGN KEY (`id_itemFK`) REFERENCES `item` (`id_item`),
  CONSTRAINT `evidencia_ibfk_3` FOREIGN KEY (`id_usuarioFK`) REFERENCES `usuario` (`id_usuario`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.evidencia: ~0 rows (aproximadamente)

-- Volcando estructura para tabla aerc_sena_v2.item
DROP TABLE IF EXISTS `item`;
CREATE TABLE IF NOT EXISTS `item` (
  `id_item` int(11) NOT NULL AUTO_INCREMENT,
  `id_condicionFK` int(11) NOT NULL,
  `codigo_item` varchar(20) NOT NULL,
  `descripcion_item` text NOT NULL,
  PRIMARY KEY (`id_item`),
  UNIQUE KEY `codigo_item` (`codigo_item`),
  KEY `id_condicionFK` (`id_condicionFK`),
  CONSTRAINT `item_ibfk_1` FOREIGN KEY (`id_condicionFK`) REFERENCES `condicion` (`id_condicion`)
) ENGINE=InnoDB AUTO_INCREMENT=42 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.item: ~41 rows (aproximadamente)
REPLACE INTO `item` (`id_item`, `id_condicionFK`, `codigo_item`, `descripcion_item`) VALUES
	(1, 1, '1.1.1.1', 'Documento de Análisis de la vigencia de la correlación y correspondencia de la denominación con los contenidos curriculares teniendo en cuenta los siguientes elementos: Diseño curricular, Acta de validación técnica y metodológica, NSCL/ Normas de competencia laboral que se encuentran en el diseño curricular del programa de formación, Soporte del Análisis de variables relacionadas a las Tendencias Sectoriales.'),
	(2, 2, '2.1.1.1', 'Documento de Análisis que contenga los siguientes elementos: a) Periodicidad de la oferta (Oferta regular y oferta especial empresarial): Detalle de la oferta del programa, indicando si se aperturó o canceló por falta de demanda. b) Número de personas inscritas y matriculadas c) Número de matriculados vs número de certificados d) Permanencia - Retención'),
	(3, 2, '2.1.1.2', 'Documento de Análisis que contega la Empleabilidad de los egresados del programa.'),
	(4, 2, '2.1.1.3', 'Documento que contenga el análisis de la Matriz de pertinencia asociada al programa de formación.'),
	(5, 3, '3.1.1.1', 'Evidencia que soporte la participación de aprendices e instructores en eventos internacionales, Nacionales (Locales y regionales) relacionados con el programa de formación, tales como: WorldSkills, proyectos para el fortalecimiento tecnológico de los programas de formación del SENA, Simposios, congresos, ponencias, proyectos de investigación, transferencias, entre otros. Esta evidencia se puede fortalecer con: * Acuerdos internacionales aplicables al programa de formación. * Convenios con instituciones (IES y otras) * Actividades que favorecen la internacionalización de instructores y aprendices (movilidad, transferencias de conocimiento, investigación con grupos internacionales, intercambio, bilingüismo, etc.) * Giras técnicas.'),
	(6, 3, '3.1.1.3', 'Soportes del vínculo con el sector productivo teniendo en cuenta la etapa Lectiva y productiva del programa de formación. Esta evidencia se puede fortalecer con: Soportes de la vinculación de aprendices para el desarrollo de la etapa productiva (Relación de Contratos de Aprendizaje), entre otras modalidades.'),
	(7, 3, '3.2.2.1', 'Soportes de capacitaciones o formación en pedagogía que hayan recibido los instructores del programa. Esta evidencia se puede fortalecer con: Acompañamientos de equipo pedagógico, Acompañamientos técnicos pedagógicos.'),
	(8, 3, '3.2.2.2', 'Soporte de Productos de innovación pedagógica y didáctica del equipo ejecutor del programa (Productos de investigación pedagógica, productos técnicos pedagógicos, entre otros)'),
	(9, 3, '3.2.2.3', 'Acto administrativo de conformación del equipo pedagógico del centro de formación y las respectivas actas de reunión periódicas.'),
	(10, 3, '3.3.1.1', 'Evidencia actualizada de conceptualización teórica y epistemológica del programa.'),
	(11, 3, '3.4.1.1', 'Seguimiento y evaluación etapa productiva (GFPI-F-023) de aprendices del programa.'),
	(12, 3, '3.4.1.2', 'Lista de verificación aplicación de la ejecución de la Formación (GFPI-F- 025) y/o documentos complementarios utilizados para la verificación de las formaciones presenciales y virtuales.'),
	(13, 3, '3.4.1.3', 'Reporte Juicios Evaluativos (Sofia Plus) del programa de formación.'),
	(14, 3, '3.4.1.4', 'Actas generadas de equipo Ejecutor del programa.'),
	(15, 3, '3.4.1.5', 'Acta de cierre de la formación (revisión y pertinencia, deserción, diseño de programa) de acuerdo al procedimiento de la ejecución de la Formación.'),
	(16, 3, '3.4.1.6', 'Actas de Comité de evaluación y seguimiento de aprendices del programa de formación.'),
	(17, 3, '3.4.1.7', 'Planes de mejoramiento de aprendices del programa.'),
	(18, 4, '4.1.1.1', 'Documento que de cuenta de la correlación de las horas del programa de formación (según diseño curricular y el Registro Calificado del programa) frente a las horas ficha del programa cargadas a la ejecución, teniendo como fuente el Panel de monitoreo y vigilancia.'),
	(19, 4, '4.1.1.2', 'Planeación Pedagógica del Programa'),
	(20, 4, '4.1.1.3', 'Evidencia de la Organización de actividades en LMS, en concordancia con la planeación pedagógica y modalidad del programa.'),
	(21, 5, '5.1.1.1', 'Soporte que el programa imparte la competencia relacionada con Investigación e innovación.'),
	(22, 5, '5.1.1.2', 'Soporte de capacitación y/o trasferencia de conocimiento en investigación a instructores del programa de formación'),
	(23, 5, '5.2.1.1', 'Evidencia que contenga: 1). Soporte del grupo de investigación y las líneas de investigacion asociadas al programa Formación 2). Registro de Semilleros de investigación Asociados al programa de Formación'),
	(24, 5, '5.2.1.2', 'Reporte de la asignación de horas a instructores para investigación en el programa de Formación.'),
	(25, 5, '5.3.1.1', 'Evidencia que contenga: 1). Reporte de los proyectos de investigación del Centro de Formación asociados al programa. 2). Productos de investigación asociados al Programa (Libros, Capítulos, artículos, patentes, revistas, publicaciones, entre otros)'),
	(26, 6, '6.1.1.1', 'Adjunte las evidencias que apliquen al programa de formación: * Acuerdos y /o Alianzas para el desarrollo del programa de formación * Convenios Docencia Servicio (si aplica) * Actas de intención y proyectos, para el fortalecimiento tecnológico y de los programas de formación del SENA * Convenios derivados para la cadena de formación con las IES. *Entre otros documentos que pueda demostrar la articulación del programa de formación con el sector externo.'),
	(27, 6, '6.1.2.1', 'Adjunte las evidencias que apliquen al programa de formación: *Reporte de proyectos presentados por aprendices y/o egresados del programa de formacion a Fondo emprender u Otras fuentes de financiación. * Reporte o acciones del área de emprendimiento asociados al programa. * Soportes de Producción de centros. (si Aplica) * Servicios tecnológicos prestados desde el programa de formación. (Si aplica) *Entre otros documentos que pueda demostrar la interacción con el sector externo que logre evidenciar la vinculación de la comunidad y sector productivo, social, cultural, público y privado.'),
	(28, 6, '6.1.2.2', 'Proyectos desarrollados articulados con el Sector externo (Investigación, Productivos, otros)'),
	(29, 6, '6.1.2.3', 'Soportes del vínculo con el sector productivo en las diferentes etapas (Lectiva- productiva) y modalidades de etapa productiva, del programa de formación.'),
	(30, 7, '7.1.1.1', 'Plantilla de Instructores - Incluyendo las horas de dedicación al programa, con el perfil del instructor asociado, a la competencia del programa'),
	(31, 7, '7.1.1.2', 'Anexo 2 Plan de contratación del periodo de Autoevaluación (inicial de cada vigencia) Actas de comité de selección de banco de instructores'),
	(32, 7, '7.1.1.3', 'Reporte de contratos del sistema de información de contratistas.'),
	(33, 7, '7.2.1.1', 'Evidencias de Talento Humano que contenga: 1) Reportes SEMMI (vinculación / actual) según periodo a evaluar. 2) Participación de instructores del programa en el Plan de Estímulos 3) Informe estadístico de la Participación de instructores en el plan de bienestar'),
	(34, 7, '7.2.1.2', 'Informe de capacitaciones o formación en pedagogía técnica y trasversal que hayan recibido los instructores del programa (ENI)'),
	(35, 7, '7.3.1.2', 'Evidencia que contenga: 1) Consolidado resultados evaluación del desempeño de instructores del programa. 2) Informes de Supervisión de Contratos. 3) Seguimiento Ejecución de la Formación del programa por medio del GFPI-F-025 y/o documentos complementarios utilizados para la verificación de las formaciones presenciales y virtuales. 4) Reporte de horas asignadas a los instructores del programa de formación registrados en SOFIA Plus en el P02-Gestión de Tiempos labores formativas, académicas, docentes, científicas, culturales y de extensión, Diagrama del instructor.'),
	(36, 8, '8.1.1.1', 'Plantilla validación medios Educativos del programa si aplica: Verificación a través la plantilla de los medios educativos en el caso que existan convenios, escenarios de prácticas o ambientes externos.'),
	(37, 8, '8.1.2.1', 'Plan de mantenimiento, actualización y reposición de los medios educativos.'),
	(38, 8, '8.2.1.1', 'Informe de biblioteca que contenga capacitación y estadísticas de los aprendices e instructores frente al uso de recursos bibliograficos (físicos y digitales) del programa de formación.'),
	(39, 9, '9.1.1.1', 'Evidencia que contenga: 1. Fichas técnicas de los ambientes de formación 2. Descripción general de la infraestructura que contribuye al desarrollo de la formación Y convenios o contratos vigentes de infraestructura. (si aplica)'),
	(40, 9, '9.1.1.2', 'Plantilla de infraestructura del programa de formación. Nota: (si aplica) En el caso de programas de formación del área de la salud, relacione Actas y/o Informes con análisis de las acciones que realizan conjuntamente el programa con los escenarios de práctica, en sus procesos de certificación, acreditación, reconocimiento como hospital universitario y acciones de mejora. Relacione: Actas y/o Informes que evidencie, en el caso de programas de formación del área de la salud.'),
	(41, 9, '9.1.1.3', 'Descripción de la infraestructura tecnológica por parte del operador de servicios tecnológicos.');

-- Volcando estructura para tabla aerc_sena_v2.item_cargo
DROP TABLE IF EXISTS `item_cargo`;
CREATE TABLE IF NOT EXISTS `item_cargo` (
  `id_item_cargo` int(11) NOT NULL AUTO_INCREMENT,
  `id_itemFK` int(11) NOT NULL,
  `id_cargoFK` int(11) NOT NULL,
  PRIMARY KEY (`id_item_cargo`),
  UNIQUE KEY `id_itemFK` (`id_itemFK`,`id_cargoFK`),
  KEY `id_cargoFK` (`id_cargoFK`),
  CONSTRAINT `item_cargo_ibfk_1` FOREIGN KEY (`id_itemFK`) REFERENCES `item` (`id_item`),
  CONSTRAINT `item_cargo_ibfk_2` FOREIGN KEY (`id_cargoFK`) REFERENCES `cargo` (`id_cargo`)
) ENGINE=InnoDB AUTO_INCREMENT=124 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.item_cargo: ~123 rows (aproximadamente)
REPLACE INTO `item_cargo` (`id_item_cargo`, `id_itemFK`, `id_cargoFK`) VALUES
	(1, 1, 14),
	(2, 1, 1),
	(3, 1, 13),
	(4, 2, 6),
	(5, 2, 1),
	(6, 2, 18),
	(7, 3, 4),
	(8, 3, 8),
	(9, 3, 18),
	(10, 4, 5),
	(11, 4, 1),
	(12, 4, 13),
	(13, 5, 5),
	(14, 5, 1),
	(15, 5, 14),
	(16, 6, 4),
	(17, 6, 15),
	(18, 6, 13),
	(19, 7, 1),
	(20, 7, 9),
	(21, 7, 10),
	(22, 8, 1),
	(23, 8, 2),
	(24, 8, 9),
	(25, 9, 13),
	(26, 9, 9),
	(27, 9, 10),
	(28, 10, 1),
	(29, 10, 7),
	(30, 10, 8),
	(31, 11, 4),
	(32, 11, 18),
	(33, 11, 15),
	(34, 12, 1),
	(35, 12, 19),
	(36, 12, 14),
	(37, 13, 5),
	(38, 13, 18),
	(39, 13, 15),
	(40, 14, 2),
	(41, 14, 9),
	(42, 14, 19),
	(43, 15, 1),
	(44, 15, 6),
	(45, 15, 8),
	(46, 16, 1),
	(47, 16, 13),
	(48, 16, 19),
	(49, 17, 12),
	(50, 17, 1),
	(51, 17, 5),
	(52, 18, 1),
	(53, 18, 6),
	(54, 18, 8),
	(55, 19, 1),
	(56, 19, 2),
	(57, 19, 9),
	(58, 20, 5),
	(59, 20, 9),
	(60, 20, 8),
	(61, 21, 4),
	(62, 21, 7),
	(63, 21, 14),
	(64, 22, 16),
	(65, 22, 7),
	(66, 22, 10),
	(67, 23, 5),
	(68, 23, 16),
	(69, 23, 7),
	(70, 24, 4),
	(71, 24, 1),
	(72, 24, 16),
	(73, 25, 16),
	(74, 25, 7),
	(75, 25, 8),
	(76, 26, 4),
	(77, 26, 1),
	(78, 26, 13),
	(79, 27, 4),
	(80, 27, 18),
	(81, 27, 17),
	(82, 28, 13),
	(83, 28, 16),
	(84, 28, 8),
	(85, 29, 5),
	(86, 29, 4),
	(87, 29, 11),
	(88, 30, 5),
	(89, 30, 4),
	(90, 30, 14),
	(91, 31, 6),
	(92, 31, 3),
	(93, 31, 8),
	(94, 32, 6),
	(95, 32, 2),
	(96, 32, 3),
	(97, 33, 10),
	(98, 33, 1),
	(99, 33, 8),
	(100, 34, 9),
	(101, 34, 1),
	(102, 34, 10),
	(103, 35, 6),
	(104, 35, 2),
	(105, 35, 9),
	(106, 36, 12),
	(107, 36, 1),
	(108, 36, 5),
	(109, 37, 4),
	(110, 37, 1),
	(111, 37, 3),
	(112, 38, 7),
	(113, 38, 1),
	(114, 38, 8),
	(115, 39, 6),
	(116, 39, 1),
	(117, 39, 5),
	(118, 40, 2),
	(119, 40, 1),
	(120, 40, 4),
	(121, 41, 2),
	(122, 41, 1),
	(123, 41, 3);

-- Volcando estructura para tabla aerc_sena_v2.municipio
DROP TABLE IF EXISTS `municipio`;
CREATE TABLE IF NOT EXISTS `municipio` (
  `id_municipio` int(11) NOT NULL AUTO_INCREMENT,
  `id_regionalFK` int(11) NOT NULL,
  `nombre_municipio` varchar(150) NOT NULL,
  PRIMARY KEY (`id_municipio`),
  KEY `id_regionalFK` (`id_regionalFK`),
  CONSTRAINT `municipio_ibfk_1` FOREIGN KEY (`id_regionalFK`) REFERENCES `regional` (`id_regional`)
) ENGINE=InnoDB AUTO_INCREMENT=1200 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.municipio: ~4 rows (aproximadamente)
REPLACE INTO `municipio` (`id_municipio`, `id_regionalFK`, `nombre_municipio`) VALUES
	(27, 2, 'Caldas'),
	(142, 4, 'Sabanalarga'),
	(150, 5, 'Cartagena De Indias'),
	(362, 10, 'Popayán');


-- Volcando estructura para tabla aerc_sena_v2.plan_mejoramiento
DROP TABLE IF EXISTS `plan_mejoramiento`;
CREATE TABLE IF NOT EXISTS `plan_mejoramiento` (
  `id_plan_mejoramiento` int(11) NOT NULL AUTO_INCREMENT,
  `id_evidenciaFK` int(11) NOT NULL,
  `id_evidencia_nuevaFK` int(11) DEFAULT NULL,
  `id_usuarioFK` int(11) NOT NULL,
  `descripcion_plan` text NOT NULL,
  `fecha_limite_plan` date NOT NULL,
  `estado_plan` enum('abierto','cerrado') NOT NULL DEFAULT 'abierto',
  PRIMARY KEY (`id_plan_mejoramiento`),
  UNIQUE KEY `id_evidenciaFK` (`id_evidenciaFK`),
  UNIQUE KEY `id_evidencia_nuevaFK` (`id_evidencia_nuevaFK`),
  KEY `id_usuarioFK` (`id_usuarioFK`),
  CONSTRAINT `plan_mejoramiento_ibfk_1` FOREIGN KEY (`id_evidenciaFK`) REFERENCES `evidencia` (`id_evidencia`),
  CONSTRAINT `plan_mejoramiento_ibfk_2` FOREIGN KEY (`id_evidencia_nuevaFK`) REFERENCES `evidencia` (`id_evidencia`),
  CONSTRAINT `plan_mejoramiento_ibfk_3` FOREIGN KEY (`id_usuarioFK`) REFERENCES `usuario` (`id_usuario`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.plan_mejoramiento: ~0 rows (aproximadamente)

-- Volcando estructura para tabla aerc_sena_v2.programa
DROP TABLE IF EXISTS `programa`;
CREATE TABLE IF NOT EXISTS `programa` (
  `id_programa` int(11) NOT NULL AUTO_INCREMENT,
  `id_areaFK` int(11) NOT NULL,
  `codigo_programa` varchar(30) NOT NULL,
  `nombre_programa` varchar(300) NOT NULL,
  PRIMARY KEY (`id_programa`),
  UNIQUE KEY `codigo_programa` (`codigo_programa`),
  KEY `id_areaFK` (`id_areaFK`),
  CONSTRAINT `programa_ibfk_1` FOREIGN KEY (`id_areaFK`) REFERENCES `area` (`id_area`)
) ENGINE=InnoDB AUTO_INCREMENT=143 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.programa: ~10 rows (aproximadamente)
REPLACE INTO `programa` (`id_programa`, `id_areaFK`, `codigo_programa`, `nombre_programa`) VALUES
	(1, 1, '525214-2', 'ACTIVIDAD FISICA'),
	(5, 19, '228106-102', 'ANALISIS Y DESARROLLO DE SISTEMAS DE INFORMACION'),
	(6, 19, '228118-1', 'ANALISIS Y DESARROLLO DE SOFTWARE'),
	(7, 19, '524703-1', 'ANIMACION 3D'),
	(11, 27, '323306-1', 'ATENCION PREHOSPITALARIA'),
	(13, 14, '223309-100', 'AUTOMATIZACIÓN INDUSTRIAL'),
	(18, 11, '223104-1', 'CONSTRUCCION EN EDIFICACIONES'),
	(58, 16, '123101-1', 'GESTION CONTABLE Y DE INFORMACION FINANCIERA'),
	(61, 25, '722200-1', 'GESTION DE EMPRESAS PECUARIAS'),
	(142, 4, '722143-1', 'PRODUCCIÓN AGROPECUARIA ECOLÓGICA');


-- Volcando estructura para tabla aerc_sena_v2.regional
DROP TABLE IF EXISTS `regional`;
CREATE TABLE IF NOT EXISTS `regional` (
  `id_regional` int(11) NOT NULL AUTO_INCREMENT,
  `nombre_regional` varchar(100) NOT NULL,
  PRIMARY KEY (`id_regional`),
  UNIQUE KEY `nombre_regional` (`nombre_regional`)
) ENGINE=InnoDB AUTO_INCREMENT=34 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.regional: ~33 rows (aproximadamente)
REPLACE INTO `regional` (`id_regional`, `nombre_regional`) VALUES
	(1, 'Amazonas'),
	(2, 'Antioquia'),
	(3, 'Arauca'),
	(4, 'Atlántico'),
	(5, 'Bolívar'),
	(6, 'Boyacá'),
	(7, 'Caldas'),
	(8, 'Caquetá'),
	(9, 'Casanare'),
	(10, 'Cauca'),
	(11, 'Cesar'),
	(12, 'Chocó'),
	(13, 'Córdoba'),
	(14, 'Cundinamarca'),
	(15, 'Distrito Capital'),
	(16, 'Guainía'),
	(17, 'Guajira'),
	(18, 'Guaviare'),
	(19, 'Huila'),
	(20, 'Magdalena'),
	(21, 'Meta'),
	(22, 'Nariño'),
	(23, 'Norte de Santander'),
	(24, 'Putumayo'),
	(25, 'Quindío'),
	(26, 'Risaralda'),
	(27, 'San Andrés, Providencia y Santa Catalina'),
	(28, 'Santander'),
	(29, 'Sucre'),
	(30, 'Tolima'),
	(31, 'Valle del Cauca'),
	(32, 'Vaupés'),
	(33, 'Vichada');

-- Volcando estructura para tabla aerc_sena_v2.registro_calificado
DROP TABLE IF EXISTS `registro_calificado`;
CREATE TABLE IF NOT EXISTS `registro_calificado` (
  `id_registro_calificado` int(11) NOT NULL AUTO_INCREMENT,
  `id_programaFK` int(11) NOT NULL,
  `id_centro_formacionFK` int(11) NOT NULL,
  `codigo_registro` varchar(50) NOT NULL,
  `modalidad_registro` enum('presencial','virtual','mixta') NOT NULL,
  `fecha_otorgamiento_registro` date NOT NULL,
  `fecha_vencimiento_registro` date GENERATED ALWAYS AS (`fecha_otorgamiento_registro` + interval 7 year) VIRTUAL,
  `documento_registro` varchar(500) DEFAULT NULL,
  PRIMARY KEY (`id_registro_calificado`),
  UNIQUE KEY `codigo_registro` (`codigo_registro`),
  KEY `id_programaFK` (`id_programaFK`),
  KEY `id_centro_formacionFK` (`id_centro_formacionFK`),
  CONSTRAINT `registro_calificado_ibfk_1` FOREIGN KEY (`id_programaFK`) REFERENCES `programa` (`id_programa`),
  CONSTRAINT `registro_calificado_ibfk_2` FOREIGN KEY (`id_centro_formacionFK`) REFERENCES `centro_formacion` (`id_centro_formacion`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.registro_calificado: ~6 rows (aproximadamente)
REPLACE INTO `registro_calificado` (`id_registro_calificado`, `id_programaFK`, `id_centro_formacionFK`, `codigo_registro`, `modalidad_registro`, `fecha_otorgamiento_registro`, `documento_registro`) VALUES
	(1, 6, 7, 'Res. 005371', 'presencial', '2021-05-10', 'https://drive.google.com/aerc/registros/res_005371.pdf'),
	(2, 6, 42, 'Res. 012845', 'presencial', '2022-03-15', 'https://drive.google.com/aerc/registros/res_012845.pdf'),
	(3, 58, 7, 'Res. 004410', 'presencial', '2019-08-20', 'https://drive.google.com/aerc/registros/res_004410.pdf'),
	(4, 58, 7, 'Res. 016620', 'presencial', '2026-06-12', 'https://drive.google.com/aerc/registros/res_016620.pdf'),
	(5, 61, 7, 'Res. 000874', 'presencial', '2020-01-20', 'https://drive.google.com/aerc/registros/res_000874.pdf'),
	(6, 142, 7, 'Res. 002233', 'mixta', '2019-02-01', NULL);

-- Volcando estructura para tabla aerc_sena_v2.resultado_item
DROP TABLE IF EXISTS `resultado_item`;
CREATE TABLE IF NOT EXISTS `resultado_item` (
  `id_resultado_item` int(11) NOT NULL AUTO_INCREMENT,
  `id_autoevaluacionFK` int(11) NOT NULL,
  `id_itemFK` int(11) NOT NULL,
  `valor_resultado_item` decimal(8,6) NOT NULL,
  `grado_resultado_item` enum('No se cumple','Insatisfactoriamente','Aceptablemente','Alto grado','Plenamente') GENERATED ALWAYS AS (case when round(`valor_resultado_item`,2) <= 2.99 then 'No se cumple' when round(`valor_resultado_item`,2) <= 3.49 then 'Insatisfactoriamente' when round(`valor_resultado_item`,2) <= 3.99 then 'Aceptablemente' when round(`valor_resultado_item`,2) <= 4.49 then 'Alto grado' else 'Plenamente' end) VIRTUAL,
  PRIMARY KEY (`id_resultado_item`),
  UNIQUE KEY `id_autoevaluacionFK` (`id_autoevaluacionFK`,`id_itemFK`),
  KEY `id_itemFK` (`id_itemFK`),
  CONSTRAINT `resultado_item_ibfk_1` FOREIGN KEY (`id_autoevaluacionFK`) REFERENCES `autoevaluacion` (`id_autoevaluacion`),
  CONSTRAINT `resultado_item_ibfk_2` FOREIGN KEY (`id_itemFK`) REFERENCES `item` (`id_item`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.resultado_item: ~0 rows (aproximadamente)

-- Volcando estructura para tabla aerc_sena_v2.resultado_rol
DROP TABLE IF EXISTS `resultado_rol`;
CREATE TABLE IF NOT EXISTS `resultado_rol` (
  `id_resultado_rol` int(11) NOT NULL AUTO_INCREMENT,
  `id_autoevaluacionFK` int(11) NOT NULL,
  `id_itemFK` int(11) NOT NULL,
  `id_cargoFK` int(11) NOT NULL,
  `personas_resultado_rol` int(11) NOT NULL,
  `valor_resultado_rol` decimal(8,6) NOT NULL,
  PRIMARY KEY (`id_resultado_rol`),
  UNIQUE KEY `id_autoevaluacionFK` (`id_autoevaluacionFK`,`id_itemFK`,`id_cargoFK`),
  KEY `id_itemFK` (`id_itemFK`),
  KEY `id_cargoFK` (`id_cargoFK`),
  CONSTRAINT `resultado_rol_ibfk_1` FOREIGN KEY (`id_autoevaluacionFK`) REFERENCES `autoevaluacion` (`id_autoevaluacion`),
  CONSTRAINT `resultado_rol_ibfk_2` FOREIGN KEY (`id_itemFK`) REFERENCES `item` (`id_item`),
  CONSTRAINT `resultado_rol_ibfk_3` FOREIGN KEY (`id_cargoFK`) REFERENCES `cargo` (`id_cargo`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.resultado_rol: ~0 rows (aproximadamente)

-- Volcando estructura para tabla aerc_sena_v2.rol
DROP TABLE IF EXISTS `rol`;
CREATE TABLE IF NOT EXISTS `rol` (
  `id_rol` int(11) NOT NULL AUTO_INCREMENT,
  `nombre_rol` varchar(60) NOT NULL,
  PRIMARY KEY (`id_rol`),
  UNIQUE KEY `nombre_rol` (`nombre_rol`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.rol: ~3 rows (aproximadamente)
REPLACE INTO `rol` (`id_rol`, `nombre_rol`) VALUES
	(1, 'Administrador'),
	(2, 'Aseguramiento de la Calidad'),
	(3, 'Evaluador');

-- Volcando estructura para tabla aerc_sena_v2.usuario
DROP TABLE IF EXISTS `usuario`;
CREATE TABLE IF NOT EXISTS `usuario` (
  `id_usuario` int(11) NOT NULL AUTO_INCREMENT,
  `id_rolFK` int(11) NOT NULL,
  `id_cargoFK` int(11) DEFAULT NULL,
  `id_centro_formacionFK` int(11) DEFAULT NULL,
  `id_areaFK` int(11) DEFAULT NULL,
  `tipo_documento_usuario` enum('CC','TI','CE','PPT','PA') NOT NULL DEFAULT 'CC',
  `numero_documento_usuario` varchar(20) NOT NULL,
  `nombres_usuario` varchar(100) NOT NULL,
  `apellidos_usuario` varchar(100) NOT NULL,
  `correo_usuario` varchar(150) NOT NULL,
  `telefono_usuario` varchar(20) DEFAULT NULL,
  `password_usuario` varchar(255) NOT NULL,
  `estado_usuario` enum('activo','inactivo') NOT NULL DEFAULT 'activo',
  PRIMARY KEY (`id_usuario`),
  UNIQUE KEY `numero_documento_usuario` (`numero_documento_usuario`),
  UNIQUE KEY `correo_usuario` (`correo_usuario`),
  KEY `id_rolFK` (`id_rolFK`),
  KEY `id_cargoFK` (`id_cargoFK`),
  KEY `id_centro_formacionFK` (`id_centro_formacionFK`),
  KEY `id_areaFK` (`id_areaFK`),
  CONSTRAINT `usuario_ibfk_1` FOREIGN KEY (`id_rolFK`) REFERENCES `rol` (`id_rol`),
  CONSTRAINT `usuario_ibfk_2` FOREIGN KEY (`id_cargoFK`) REFERENCES `cargo` (`id_cargo`),
  CONSTRAINT `usuario_ibfk_3` FOREIGN KEY (`id_centro_formacionFK`) REFERENCES `centro_formacion` (`id_centro_formacion`),
  CONSTRAINT `usuario_ibfk_4` FOREIGN KEY (`id_areaFK`) REFERENCES `area` (`id_area`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Volcando datos para la tabla aerc_sena_v2.usuario: ~0 rows (aproximadamente)

-- Volcando estructura para vista aerc_sena_v2.vista_calificacion_item
DROP VIEW IF EXISTS `vista_calificacion_item`;
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `vista_calificacion_item` (
	`id_autoevaluacion` INT(11) NOT NULL,
	`id_condicion` INT(11) NOT NULL,
	`id_item` INT(11) NOT NULL,
	`codigo_item` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_unicode_ci',
	`cargo_1` VARCHAR(1) NULL COLLATE 'utf8mb4_unicode_ci',
	`valor_cargo_1` DECIMAL(8,6) NULL,
	`cargo_2` VARCHAR(1) NULL COLLATE 'utf8mb4_unicode_ci',
	`valor_cargo_2` DECIMAL(8,6) NULL,
	`cargo_3` VARCHAR(1) NULL COLLATE 'utf8mb4_unicode_ci',
	`valor_cargo_3` DECIMAL(8,6) NULL,
	`valor_item` DECIMAL(8,6) NULL,
	`porcentaje_item` DECIMAL(15,10) NULL,
	`grado_item` VARCHAR(1) NULL COLLATE 'utf8mb4_unicode_ci'
);

-- Volcando estructura para vista aerc_sena_v2.vista_registro_fechas
DROP VIEW IF EXISTS `vista_registro_fechas`;
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `vista_registro_fechas` (
	`id_registro_calificado` INT(11) NOT NULL,
	`codigo_registro` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_unicode_ci',
	`fecha_otorgamiento_registro` DATE NOT NULL,
	`fecha_vencimiento_registro` DATE NULL,
	`fecha_autoevaluacion_1` DATE NULL,
	`fecha_autoevaluacion_2` DATE NULL,
	`fecha_aviso_renovacion` DATE NULL,
	`fecha_limite_renovacion` DATE NULL,
	`autoevaluaciones_cerradas` BIGINT(21) NULL,
	`alerta_registro` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci'
);

-- Volcando estructura para vista aerc_sena_v2.vista_resultado
DROP VIEW IF EXISTS `vista_resultado`;
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `vista_resultado` (
	`id_autoevaluacion` INT(11) NOT NULL,
	`items` DECIMAL(42,0) NULL,
	`items_calificados` DECIMAL(42,0) NULL,
	`valor_total` DECIMAL(43,16) NULL,
	`porcentaje_total` DECIMAL(50,20) NULL,
	`grado_total` VARCHAR(1) NULL COLLATE 'utf8mb4_bin'
);

-- Volcando estructura para vista aerc_sena_v2.vista_valor_condicion
DROP VIEW IF EXISTS `vista_valor_condicion`;
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `vista_valor_condicion` (
	`id_autoevaluacion` INT(11) NOT NULL,
	`id_condicion` INT(11) NOT NULL,
	`nombre_condicion` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_unicode_ci',
	`peso_condicion` DECIMAL(5,2) NOT NULL,
	`items` BIGINT(21) NOT NULL,
	`items_calificados` BIGINT(21) NOT NULL,
	`valor_condicion` DECIMAL(12,10) NOT NULL,
	`porcentaje_condicion` DECIMAL(19,14) NULL,
	`ponderado_condicion` DECIMAL(21,16) NULL
);

-- Volcando estructura para vista aerc_sena_v2.vista_valor_evidencia
DROP VIEW IF EXISTS `vista_valor_evidencia`;
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `vista_valor_evidencia` (
	`id_evidencia` INT(11) NOT NULL,
	`id_autoevaluacion` INT(11) NOT NULL,
	`id_item` INT(11) NOT NULL,
	`roles` BIGINT(21) NOT NULL,
	`valor_evidencia` DECIMAL(11,10) NULL,
	`vigente` INT(1) NOT NULL
);

-- Volcando estructura para procedimiento aerc_sena_v2.sp_calcular_item
DROP PROCEDURE IF EXISTS `sp_calcular_item`;
DELIMITER //
CREATE PROCEDURE `sp_calcular_item`(IN p_autoevaluacion INT, IN p_item INT)
BEGIN
    
    
    DELETE FROM resultado_rol WHERE id_autoevaluacionFK = p_autoevaluacion AND id_itemFK = p_item;

    INSERT INTO resultado_rol (id_autoevaluacionFK, id_itemFK, id_cargoFK, personas_resultado_rol, valor_resultado_rol)
    SELECT p_autoevaluacion, p_item, u.id_cargoFK, COUNT(*), AVG(c.valor_calificacion)
    FROM calificacion c
    JOIN asignacion a ON a.id_asignacion = c.id_asignacionFK
    JOIN usuario u ON u.id_usuario = a.id_usuario_evaluadorFK
    JOIN evidencia e ON e.id_evidencia = a.id_evidenciaFK
    JOIN item_cargo ic ON ic.id_itemFK = e.id_itemFK AND ic.id_cargoFK = u.id_cargoFK
    WHERE e.id_autoevaluacionFK = p_autoevaluacion AND e.id_itemFK = p_item
      AND NOT EXISTS (SELECT 1 FROM plan_mejoramiento p
                      JOIN asignacion an ON an.id_evidenciaFK = p.id_evidencia_nuevaFK
                      JOIN calificacion cn ON cn.id_asignacionFK = an.id_asignacion
                      WHERE p.id_evidenciaFK = e.id_evidencia)
    GROUP BY u.id_cargoFK;

    
    DELETE FROM resultado_item WHERE id_autoevaluacionFK = p_autoevaluacion AND id_itemFK = p_item;

    IF (SELECT COUNT(*) FROM resultado_rol WHERE id_autoevaluacionFK = p_autoevaluacion AND id_itemFK = p_item)
       = (SELECT COUNT(*) FROM item_cargo WHERE id_itemFK = p_item) THEN
        INSERT INTO resultado_item (id_autoevaluacionFK, id_itemFK, valor_resultado_item)
        SELECT p_autoevaluacion, p_item, AVG(valor_resultado_rol)
        FROM resultado_rol WHERE id_autoevaluacionFK = p_autoevaluacion AND id_itemFK = p_item;
    END IF;
END//
DELIMITER ;

-- Volcando estructura para función aerc_sena_v2.fn_grado
DROP FUNCTION IF EXISTS `fn_grado`;
DELIMITER //
CREATE FUNCTION `fn_grado`(valor DECIMAL(10,6)) RETURNS varchar(30) CHARSET utf8mb4 COLLATE utf8mb4_unicode_ci
    DETERMINISTIC
BEGIN
    RETURN CASE WHEN valor IS NULL THEN NULL
                WHEN ROUND(valor, 2) <= 2.99 THEN 'No se cumple'
                WHEN ROUND(valor, 2) <= 3.49 THEN 'Insatisfactoriamente'
                WHEN ROUND(valor, 2) <= 3.99 THEN 'Aceptablemente'
                WHEN ROUND(valor, 2) <= 4.49 THEN 'Alto grado'
                ELSE 'Plenamente' END;
END//
DELIMITER ;

-- Volcando estructura para disparador aerc_sena_v2.trg_calificacion_ad
DROP TRIGGER IF EXISTS `trg_calificacion_ad`;
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER trg_calificacion_ad AFTER DELETE ON calificacion FOR EACH ROW
BEGIN
    DECLARE v_autoevaluacion INT;
    DECLARE v_item INT;
    SELECT e.id_autoevaluacionFK, e.id_itemFK INTO v_autoevaluacion, v_item
    FROM asignacion a JOIN evidencia e ON e.id_evidencia = a.id_evidenciaFK WHERE a.id_asignacion = OLD.id_asignacionFK;
    CALL sp_calcular_item(v_autoevaluacion, v_item);
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador aerc_sena_v2.trg_calificacion_ai
DROP TRIGGER IF EXISTS `trg_calificacion_ai`;
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER trg_calificacion_ai AFTER INSERT ON calificacion FOR EACH ROW
BEGIN
    DECLARE v_autoevaluacion INT;
    DECLARE v_item INT;
    SELECT e.id_autoevaluacionFK, e.id_itemFK INTO v_autoevaluacion, v_item
    FROM asignacion a JOIN evidencia e ON e.id_evidencia = a.id_evidenciaFK WHERE a.id_asignacion = NEW.id_asignacionFK;
    CALL sp_calcular_item(v_autoevaluacion, v_item);
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador aerc_sena_v2.trg_calificacion_au
DROP TRIGGER IF EXISTS `trg_calificacion_au`;
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER trg_calificacion_au AFTER UPDATE ON calificacion FOR EACH ROW
BEGIN
    DECLARE v_autoevaluacion INT;
    DECLARE v_item INT;
    SELECT e.id_autoevaluacionFK, e.id_itemFK INTO v_autoevaluacion, v_item
    FROM asignacion a JOIN evidencia e ON e.id_evidencia = a.id_evidenciaFK WHERE a.id_asignacion = NEW.id_asignacionFK;
    CALL sp_calcular_item(v_autoevaluacion, v_item);
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador aerc_sena_v2.trg_plan_ai
DROP TRIGGER IF EXISTS `trg_plan_ai`;
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER trg_plan_ai AFTER INSERT ON plan_mejoramiento FOR EACH ROW
BEGIN
    DECLARE v_autoevaluacion INT;
    DECLARE v_item INT;
    SELECT id_autoevaluacionFK, id_itemFK INTO v_autoevaluacion, v_item FROM evidencia WHERE id_evidencia = NEW.id_evidenciaFK;
    CALL sp_calcular_item(v_autoevaluacion, v_item);
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador aerc_sena_v2.trg_plan_au
DROP TRIGGER IF EXISTS `trg_plan_au`;
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER trg_plan_au AFTER UPDATE ON plan_mejoramiento FOR EACH ROW
BEGIN
    DECLARE v_autoevaluacion INT;
    DECLARE v_item INT;
    SELECT id_autoevaluacionFK, id_itemFK INTO v_autoevaluacion, v_item FROM evidencia WHERE id_evidencia = NEW.id_evidenciaFK;
    CALL sp_calcular_item(v_autoevaluacion, v_item);
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `vista_calificacion_item`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `vista_calificacion_item` AS SELECT a.id_autoevaluacion, i.id_condicionFK AS id_condicion, i.id_item, i.codigo_item,
       MAX(IF(o.orden = 1, cg.nombre_cargo, NULL))        AS cargo_1,
       MAX(IF(o.orden = 1, rr.valor_resultado_rol, NULL)) AS valor_cargo_1,
       MAX(IF(o.orden = 2, cg.nombre_cargo, NULL))        AS cargo_2,
       MAX(IF(o.orden = 2, rr.valor_resultado_rol, NULL)) AS valor_cargo_2,
       MAX(IF(o.orden = 3, cg.nombre_cargo, NULL))        AS cargo_3,
       MAX(IF(o.orden = 3, rr.valor_resultado_rol, NULL)) AS valor_cargo_3,
       MAX(ri.valor_resultado_item)                       AS valor_item,
       MAX(ri.valor_resultado_item) * 100 / 5             AS porcentaje_item,
       fn_grado(MAX(ri.valor_resultado_item))             AS grado_item
FROM autoevaluacion a
CROSS JOIN item i
JOIN (SELECT ic.id_itemFK, ic.id_cargoFK,
             (SELECT COUNT(*) FROM item_cargo x WHERE x.id_itemFK = ic.id_itemFK AND x.id_item_cargo <= ic.id_item_cargo) AS orden
      FROM item_cargo ic) o ON o.id_itemFK = i.id_item
JOIN cargo cg ON cg.id_cargo = o.id_cargoFK
LEFT JOIN resultado_rol rr ON rr.id_autoevaluacionFK = a.id_autoevaluacion AND rr.id_itemFK = i.id_item AND rr.id_cargoFK = o.id_cargoFK
LEFT JOIN resultado_item ri ON ri.id_autoevaluacionFK = a.id_autoevaluacion AND ri.id_itemFK = i.id_item
GROUP BY a.id_autoevaluacion, i.id_condicionFK, i.id_item, i.codigo_item 
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `vista_registro_fechas`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `vista_registro_fechas` AS SELECT rc.id_registro_calificado, rc.codigo_registro, rc.fecha_otorgamiento_registro, rc.fecha_vencimiento_registro,
       rc.fecha_otorgamiento_registro + INTERVAL 30 MONTH AS fecha_autoevaluacion_1,
       rc.fecha_otorgamiento_registro + INTERVAL 60 MONTH AS fecha_autoevaluacion_2,
       rc.fecha_vencimiento_registro - INTERVAL 18 MONTH AS fecha_aviso_renovacion,
       rc.fecha_vencimiento_registro - INTERVAL 12 MONTH AS fecha_limite_renovacion,
       (SELECT COUNT(*) FROM autoevaluacion a WHERE a.id_registro_calificadoFK = rc.id_registro_calificado
                                                AND a.estado_autoevaluacion = 'cerrada') AS autoevaluaciones_cerradas,
       CASE
           WHEN EXISTS (SELECT 1 FROM registro_calificado n WHERE n.id_programaFK = rc.id_programaFK
                        AND n.id_centro_formacionFK = rc.id_centro_formacionFK
                        AND n.fecha_otorgamiento_registro > rc.fecha_otorgamiento_registro) THEN 'Renovado'
           WHEN CURDATE() > rc.fecha_vencimiento_registro THEN 'Vencido'
           WHEN CURDATE() >= rc.fecha_vencimiento_registro - INTERVAL 18 MONTH THEN 'Pedir renovación'
           WHEN CURDATE() >= rc.fecha_otorgamiento_registro + INTERVAL 60 MONTH AND NOT EXISTS (SELECT 1 FROM autoevaluacion a
                WHERE a.id_registro_calificadoFK = rc.id_registro_calificado AND a.numero_autoevaluacion = 2) THEN 'Hacer autoevaluación 2'
           WHEN CURDATE() >= rc.fecha_otorgamiento_registro + INTERVAL 30 MONTH AND NOT EXISTS (SELECT 1 FROM autoevaluacion a
                WHERE a.id_registro_calificadoFK = rc.id_registro_calificado AND a.numero_autoevaluacion = 1) THEN 'Hacer autoevaluación 1'
           ELSE 'Al día'
       END AS alerta_registro
FROM registro_calificado rc 
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `vista_resultado`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `vista_resultado` AS SELECT id_autoevaluacion, SUM(items) AS items, SUM(items_calificados) AS items_calificados,
       SUM(ponderado_condicion) AS valor_total, SUM(ponderado_condicion) * 100 / 5 AS porcentaje_total,
       IF(SUM(items_calificados) = SUM(items), fn_grado(SUM(ponderado_condicion)), 'Parcial') AS grado_total
FROM vista_valor_condicion
GROUP BY id_autoevaluacion 
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `vista_valor_condicion`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `vista_valor_condicion` AS SELECT a.id_autoevaluacion, c.id_condicion, c.nombre_condicion, c.peso_condicion,
       COUNT(i.id_item) AS items, COUNT(ri.id_resultado_item) AS items_calificados,
       IFNULL(AVG(ri.valor_resultado_item), 0) AS valor_condicion,
       IFNULL(AVG(ri.valor_resultado_item), 0) * 100 / 5 AS porcentaje_condicion,
       IFNULL(AVG(ri.valor_resultado_item), 0) * c.peso_condicion / 100 AS ponderado_condicion
FROM autoevaluacion a
CROSS JOIN condicion c
JOIN item i ON i.id_condicionFK = c.id_condicion
LEFT JOIN resultado_item ri ON ri.id_itemFK = i.id_item AND ri.id_autoevaluacionFK = a.id_autoevaluacion
GROUP BY a.id_autoevaluacion, c.id_condicion, c.nombre_condicion, c.peso_condicion 
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `vista_valor_evidencia`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `vista_valor_evidencia` AS 
SELECT e.id_evidencia, 
       e.id_autoevaluacionFK AS id_autoevaluacion, 
       e.id_itemFK AS id_item,
       COUNT(*) AS roles, 
       AVG(subq.valor_rol) AS valor_evidencia,
       NOT EXISTS (
           SELECT 1 
           FROM plan_mejoramiento p
           JOIN asignacion an ON an.id_evidenciaFK = p.id_evidencia_nuevaFK
           JOIN calificacion cn ON cn.id_asignacionFK = an.id_asignacion
           WHERE p.id_evidenciaFK = e.id_evidencia
       ) AS vigente
FROM evidencia e
INNER JOIN (
    SELECT a.id_evidenciaFK, 
           u.id_cargoFK, 
           AVG(c.valor_calificacion) AS valor_rol
    FROM calificacion c
    INNER JOIN asignacion a ON a.id_asignacion = c.id_asignacionFK
    INNER JOIN usuario u ON u.id_usuario = a.id_usuario_evaluadorFK
    GROUP BY a.id_evidenciaFK, u.id_cargoFK
) AS subq ON subq.id_evidenciaFK = e.id_evidencia
GROUP BY e.id_evidencia, e.id_autoevaluacionFK, e.id_itemFK
;

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
