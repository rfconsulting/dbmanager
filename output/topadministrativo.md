# Documentación de Base de Datos: `topadministrativo`

**Motor:** MariaDB 10.9.8-MariaDB  
**Analizada:** 2026-01-01 20:09:57  
**Duración del análisis:** 112950ms  
**Charset:** utf8mb4  
**Collation:** utf8mb4_general_ci  

---

## Resumen de Contenidos

Este documento contiene la documentación técnica completa de la base de datos `topadministrativo`, incluyendo:

- Estructura de esquemas y tablas
- Definiciones de columnas y tipos de datos
- Relaciones y dependencias
- Índices y constraints
- Vistas, procedimientos almacenados y funciones


## Tabla de Contenidos

- [topadministrativo](#topadministrativo)
  - [Tabla: aperturacierrecaja](#topadministrativo-aperturacierrecaja)
  - [Tabla: aperturacierrecajadenominacion](#topadministrativo-aperturacierrecajadenominacion)
  - [Tabla: apolloposrecords](#topadministrativo-apolloposrecords)
  - [Tabla: apolloposserialdevices](#topadministrativo-apolloposserialdevices)
  - [Tabla: areasrestaurante](#topadministrativo-areasrestaurante)
  - [Tabla: auditoriacambiomesero](#topadministrativo-auditoriacambiomesero)
  - [Tabla: auditoriaconfiguracionespacios](#topadministrativo-auditoriaconfiguracionespacios)
  - [Tabla: auditoriaenviocomandas](#topadministrativo-auditoriaenviocomandas)
  - [Tabla: auditoriafacturacioncomandas](#topadministrativo-auditoriafacturacioncomandas)
  - [Tabla: auditoriaimpresioncomandas](#topadministrativo-auditoriaimpresioncomandas)
  - [Tabla: auditoriaitemsenviocomandas](#topadministrativo-auditoriaitemsenviocomandas)
  - [Tabla: auditoriaitemsfacturacioncomandas](#topadministrativo-auditoriaitemsfacturacioncomandas)
  - [Tabla: auditoriaitemsimpresioncomandas](#topadministrativo-auditoriaitemsimpresioncomandas)
  - [Tabla: auditoriamanipulacioncomandas](#topadministrativo-auditoriamanipulacioncomandas)
  - [Tabla: auditoriamanipulacionmesas](#topadministrativo-auditoriamanipulacionmesas)
  - [Tabla: auditoriamodificacionaccesos](#topadministrativo-auditoriamodificacionaccesos)
  - [Tabla: auditoriamodificacionareas](#topadministrativo-auditoriamodificacionareas)
  - [Tabla: auditoriamodificacionvendedores](#topadministrativo-auditoriamodificacionvendedores)
  - [Tabla: babenefi](#topadministrativo-babenefi)
  - [Tabla: bacompro](#topadministrativo-bacompro)
  - [Tabla: bacuenta](#topadministrativo-bacuenta)
  - [Tabla: bamovimi](#topadministrativo-bamovimi)
  - [Tabla: bancos](#topadministrativo-bancos)
  - [Tabla: basaldos](#topadministrativo-basaldos)
  - [Tabla: cfegeo1](#topadministrativo-cfegeo1)
  - [Tabla: cfegeo2](#topadministrativo-cfegeo2)
  - [Tabla: cfegeo3](#topadministrativo-cfegeo3)
  - [Tabla: cffecorrel](#topadministrativo-cffecorrel)
  - [Tabla: cffelec](#topadministrativo-cffelec)
  - [Tabla: cffiscal](#topadministrativo-cffiscal)
  - [Tabla: cfinstru](#topadministrativo-cfinstru)
  - [Tabla: cfmenure](#topadministrativo-cfmenure)
  - [Tabla: cfparame](#topadministrativo-cfparame)
  - [Tabla: cfprocli](#topadministrativo-cfprocli)
  - [Tabla: cfseniat](#topadministrativo-cfseniat)
  - [Tabla: cfservid](#topadministrativo-cfservid)
  - [Tabla: cftdevol](#topadministrativo-cftdevol)
  - [Tabla: cftipcom](#topadministrativo-cftipcom)
  - [Tabla: cftmoned](#topadministrativo-cftmoned)
  - [Tabla: cftreten](#topadministrativo-cftreten)
  - [Tabla: cfttran](#topadministrativo-cfttran)
  - [Tabla: cfusuari](#topadministrativo-cfusuari)
  - [Tabla: cfusubas](#topadministrativo-cfusubas)
  - [Tabla: cfusudet](#topadministrativo-cfusudet)
  - [Tabla: cfusunot](#topadministrativo-cfusunot)
  - [Tabla: cfvended](#topadministrativo-cfvended)
  - [Tabla: cfzona](#topadministrativo-cfzona)
  - [Tabla: cierredi](#topadministrativo-cierredi)
  - [Tabla: cjdetall](#topadministrativo-cjdetall)
  - [Tabla: cjheader](#topadministrativo-cjheader)
  - [Tabla: clientescr](#topadministrativo-clientescr)
  - [Tabla: cmpadcli](#topadministrativo-cmpadcli)
  - [Tabla: codubicacioncr](#topadministrativo-codubicacioncr)
  - [Tabla: comandasrestaurante](#topadministrativo-comandasrestaurante)
  - [Tabla: configuracioncr](#topadministrativo-configuracioncr)
  - [Tabla: dcamplia](#topadministrativo-dcamplia)
  - [Tabla: dcauxili](#topadministrativo-dcauxili)
  - [Tabla: dcdetall](#topadministrativo-dcdetall)
  - [Tabla: dcheader](#topadministrativo-dcheader)
  - [Tabla: dcobserv](#topadministrativo-dcobserv)
  - [Tabla: dcserial](#topadministrativo-dcserial)
  - [Tabla: denominacion](#topadministrativo-denominacion)
  - [Tabla: encabezado](#topadministrativo-encabezado)
  - [Tabla: estadomesas](#topadministrativo-estadomesas)
  - [Tabla: fecorrelenc](#topadministrativo-fecorrelenc)
  - [Tabla: fecorrellin](#topadministrativo-fecorrellin)
  - [Tabla: fecpbs](#topadministrativo-fecpbs)
  - [Tabla: felicense](#topadministrativo-felicense)
  - [Tabla: fenotas](#topadministrativo-fenotas)
  - [Tabla: feusers](#topadministrativo-feusers)
  - [Tabla: hinotas](#topadministrativo-hinotas)
  - [Tabla: hiprocli](#topadministrativo-hiprocli)
  - [Tabla: hiproduc](#topadministrativo-hiproduc)
  - [Tabla: hiresume](#topadministrativo-hiresume)
  - [Tabla: igtfconfig](#topadministrativo-igtfconfig)
  - [Tabla: igtfrecords](#topadministrativo-igtfrecords)
  - [Tabla: impuestoscr](#topadministrativo-impuestoscr)
  - [Tabla: instrumentoscr](#topadministrativo-instrumentoscr)
  - [Tabla: ivatribu](#topadministrativo-ivatribu)
  - [Tabla: ivatrpro](#topadministrativo-ivatrpro)
  - [Tabla: ivccosto](#topadministrativo-ivccosto)
  - [Tabla: ivcompue](#topadministrativo-ivcompue)
  - [Tabla: ivdeposi](#topadministrativo-ivdeposi)
  - [Tabla: ivimport](#topadministrativo-ivimport)
  - [Tabla: ivnivel1](#topadministrativo-ivnivel1)
  - [Tabla: ivnivel2](#topadministrativo-ivnivel2)
  - [Tabla: ivnivel3](#topadministrativo-ivnivel3)
  - [Tabla: ivproequ](#topadministrativo-ivproequ)
  - [Tabla: ivprorem](#topadministrativo-ivprorem)
  - [Tabla: ivproser](#topadministrativo-ivproser)
  - [Tabla: ivserial](#topadministrativo-ivserial)
  - [Tabla: ivtabdet](#topadministrativo-ivtabdet)
  - [Tabla: ivtabhea](#topadministrativo-ivtabhea)
  - [Tabla: linea](#topadministrativo-linea)
  - [Tabla: mobiliariosrestaurante](#topadministrativo-mobiliariosrestaurante)
  - [Tabla: movimientoscaja](#topadministrativo-movimientoscaja)
  - [Tabla: movimientoscajatemp](#topadministrativo-movimientoscajatemp)
  - [Tabla: movprod](#topadministrativo-movprod)
  - [Tabla: operacio](#topadministrativo-operacio)
  - [Tabla: otros_cargos](#topadministrativo-otros_cargos)
  - [Tabla: productoscr](#topadministrativo-productoscr)
  - [Tabla: servicioscr](#topadministrativo-servicioscr)
  - [Tabla: tipimpfis](#topadministrativo-tipimpfis)
  - [Tabla: unidadescr](#topadministrativo-unidadescr)
  - [Tabla: usuarios](#topadministrativo-usuarios)
  - [Tabla: vehodcd](#topadministrativo-vehodcd)
  - [Tabla: vehodch](#topadministrativo-vehodch)


## Estadísticas Generales

| Métrica | Valor |
|---------|-------|
| Esquemas | 1 |
| Tablas | 107 |
| Vistas | 0 |
| Procedimientos | 0 |
| Funciones | 1 |
| Relaciones (FK) | 0 |


## topadministrativo

**Charset:** utf8mb4  **Collation:** utf8mb4_general_ci

### Tablas (107)

#### Tabla: `aperturacierrecaja`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(10) unsigned | ✗ | - | - |
| `CODUSER` | varchar(10) | ✗ | - | - |
| `OPERACION` | varchar(3) | ✗ | - | - |
| `FECHAHORA` | timestamp | ✗ | current_timestamp() | - |

**Clave Primaria:** `CONTROL`

---

#### Tabla: `aperturacierrecajadenominacion`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(10) unsigned | ✗ | - | - |
| `CONTROLCAJA` | int(10) unsigned | ✗ | - | - |
| `DENOMINACION` | varchar(40) | ✗ | - | - |
| `VALOR` | decimal(17,2) | ✗ | - | - |
| `CANTIDAD` | int(11) | ✗ | - | - |

**Clave Primaria:** `CONTROL`

---

#### Tabla: `apolloposrecords`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(10) unsigned | ✗ | - | - |
| `PETITIONPROCESSED` | tinyint(3) unsigned | ✓ | NULL | - |
| `DEVICESERIAL` | varchar(20) | ✓ | NULL | - |
| `INVOICENUMBER` | varchar(30) | ✓ | NULL | - |
| `TRANSACTIONSTATE` | varchar(20) | ✓ | NULL | - |
| `ERRORMESSAGE` | varchar(40) | ✓ | NULL | - |
| `ACQUIREDID` | varchar(60) | ✓ | NULL | - |
| `OPERATIONBATCH` | varchar(10) | ✓ | NULL | - |
| `BANKAPPROVALCODE` | varchar(10) | ✓ | NULL | - |
| `CARDNUMBER` | varchar(18) | ✓ | NULL | - |
| `CARDTYPE` | varchar(20) | ✓ | NULL | - |
| `OPERATIONAMOUNT` | varchar(20) | ✓ | NULL | - |
| `RRN` | varchar(60) | ✓ | NULL | - |
| `CODVEN` | varchar(16) | ✓ | NULL | - |
| `RIF` | varchar(26) | ✓ | NULL | - |
| `CREATED_AT` | timestamp | ✗ | current_timestamp() | - |

**Clave Primaria:** `CONTROL`

---

#### Tabla: `apolloposserialdevices`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(10) unsigned | ✗ | - | - |
| `SERIALDEVICE` | varchar(20) | ✓ | NULL | - |
| `SERIALDEVICENAME` | varchar(26) | ✓ | NULL | - |

**Clave Primaria:** `CONTROL`

---

#### Tabla: `areasrestaurante`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IDAREA` | varchar(15) | ✗ | - | - |
| `NOMBREAREA` | varchar(20) | ✓ | NULL | - |
| `BACKGROUND` | varchar(255) | ✓ | NULL | - |

**Índices:**
- `AREAR_PKAREAR`: `IDAREA` (UNIQUE)

**Constraints:**
- `AREAR_PKAREAR` (UNIQUE): `IDAREA`

---

#### Tabla: `auditoriacambiomesero`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaCambioMesero` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `CodUserSupervisor` | varchar(255) | ✓ | NULL | - |
| `UserDescripSupervisor` | varchar(255) | ✓ | NULL | - |
| `CodUserMeseroNuevo` | varchar(255) | ✓ | NULL | - |
| `UserDescripMeseroNuevo` | varchar(255) | ✓ | NULL | - |
| `CodUserMeseroAnterior` | varchar(255) | ✓ | NULL | - |
| `UserDescripMeseroAnterior` | varchar(255) | ✓ | NULL | - |
| `IdGrupoComandas` | varchar(255) | ✓ | NULL | - |
| `IdMesa` | varchar(255) | ✓ | NULL | - |
| `NumeroMesa` | varchar(255) | ✓ | NULL | - |
| `IdArea` | varchar(255) | ✓ | NULL | - |
| `NombreArea` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriaconfiguracionespacios`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaConfiguracionEspacios` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `IdMobiliario` | varchar(255) | ✓ | NULL | - |
| `RutaDesocupada` | varchar(255) | ✓ | NULL | - |
| `RutaOcupada` | varchar(255) | ✓ | NULL | - |
| `RutaUnida` | varchar(255) | ✓ | NULL | - |
| `X` | varchar(255) | ✓ | NULL | - |
| `Y` | varchar(255) | ✓ | NULL | - |
| `W` | varchar(255) | ✓ | NULL | - |
| `H` | varchar(255) | ✓ | NULL | - |
| `NumeroMesa` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `IdArea` | varchar(255) | ✓ | NULL | - |
| `NombreArea` | varchar(255) | ✓ | NULL | - |
| `idBoton` | varchar(255) | ✓ | NULL | - |
| `idImage` | varchar(255) | ✓ | NULL | - |
| `EliminoItem` | varchar(255) | ✓ | NULL | - |
| `CreoItem` | varchar(255) | ✓ | NULL | - |
| `ModificoItem` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriaenviocomandas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaEnvioComandas` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `IdGrupoComandas` | varchar(255) | ✓ | NULL | - |
| `IdMesa` | varchar(255) | ✓ | NULL | - |
| `NumeroMesa` | varchar(255) | ✓ | NULL | - |
| `IdArea` | varchar(255) | ✓ | NULL | - |
| `NombreArea` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriafacturacioncomandas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaFacturacionComandas` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `IdMobiliario` | varchar(255) | ✓ | NULL | - |
| `NumeroMesa` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `CodCliente` | varchar(255) | ✓ | NULL | - |
| `DescripCliente` | varchar(255) | ✓ | NULL | - |
| `RIF` | varchar(255) | ✓ | NULL | - |
| `IdArea` | varchar(255) | ✓ | NULL | - |
| `NombreArea` | varchar(255) | ✓ | NULL | - |
| `Correlativo` | varchar(255) | ✓ | NULL | - |
| `CpdocuControl` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriaimpresioncomandas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaImpresionComandas` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `IdGrupoComandas` | varchar(255) | ✓ | NULL | - |
| `IdMesa` | varchar(255) | ✓ | NULL | - |
| `NumeroMesa` | varchar(255) | ✓ | NULL | - |
| `IdArea` | varchar(255) | ✓ | NULL | - |
| `NombreArea` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriaitemsenviocomandas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaItemsEnvioComandas` | varchar(255) | ✓ | NULL | - |
| `IdAuditoriaEnvioComandas` | varchar(255) | ✓ | NULL | - |
| `CODPRO` | varchar(255) | ✓ | NULL | - |
| `DetalleProducto` | varchar(255) | ✓ | NULL | - |
| `NOTASPRODUCTO` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriaitemsfacturacioncomandas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaItemsFacturacionComandas` | varchar(255) | ✓ | NULL | - |
| `CpdocuControl` | varchar(255) | ✓ | NULL | - |
| `CODPRO` | varchar(255) | ✓ | NULL | - |
| `DetalleProducto` | varchar(255) | ✓ | NULL | - |
| `Cantidad` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriaitemsimpresioncomandas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaItemsImpresionComandas` | varchar(255) | ✓ | NULL | - |
| `IdAuditoriaImpresionComandas` | varchar(255) | ✓ | NULL | - |
| `CODPRO` | varchar(255) | ✓ | NULL | - |
| `DetalleProducto` | varchar(255) | ✓ | NULL | - |
| `NOTASPRODUCTO` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriamanipulacioncomandas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaManipulacionComandas` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `CodUserSupervisor` | varchar(255) | ✓ | NULL | - |
| `UserDescripSupervisor` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `IdGrupoComandas` | varchar(255) | ✓ | NULL | - |
| `IdMesa` | varchar(255) | ✓ | NULL | - |
| `NumeroMesa` | varchar(255) | ✓ | NULL | - |
| `IdArea` | varchar(255) | ✓ | NULL | - |
| `NombreArea` | varchar(255) | ✓ | NULL | - |
| `CODPRO` | varchar(255) | ✓ | NULL | - |
| `DetalleProducto` | varchar(255) | ✓ | NULL | - |
| `Estado` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriamanipulacionmesas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaManipulacionMesas` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `CodUserSupervisor` | varchar(255) | ✓ | NULL | - |
| `UserDescripSupervisor` | varchar(255) | ✓ | NULL | - |
| `EstadoMesa` | varchar(255) | ✓ | NULL | - |
| `IdMobiliario` | varchar(255) | ✓ | NULL | - |
| `NumeroMesa` | varchar(255) | ✓ | NULL | - |
| `IdArea` | varchar(255) | ✓ | NULL | - |
| `NombreArea` | varchar(255) | ✓ | NULL | - |
| `IdMobiliarioUnido` | varchar(255) | ✓ | NULL | - |
| `NumeroMesaMobiliarioUnido` | varchar(255) | ✓ | NULL | - |
| `IdAreaMobiliarioUnido` | varchar(255) | ✓ | NULL | - |
| `NombreAreaMobiliarioUnido` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriamodificacionaccesos`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaModificacionAccesos` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `UsaRestaurant` | varchar(255) | ✓ | NULL | - |
| `UsaAreaUno` | varchar(255) | ✓ | NULL | - |
| `UsaAreaDos` | varchar(255) | ✓ | NULL | - |
| `UsaAreaTres` | varchar(255) | ✓ | NULL | - |
| `UsaAreaCuatro` | varchar(255) | ✓ | NULL | - |
| `UsaMonitorComandas` | varchar(255) | ✓ | NULL | - |
| `UsaConfiguracionEspacios` | varchar(255) | ✓ | NULL | - |
| `UsaMeseros` | varchar(255) | ✓ | NULL | - |
| `UsaFacturacionComandas` | varchar(255) | ✓ | NULL | - |
| `UsaReportesRestaurant` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriamodificacionareas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaModificacionAreas` | varchar(256) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `NombreAreaUno` | varchar(255) | ✓ | NULL | - |
| `BackgroundUno` | varchar(255) | ✓ | NULL | - |
| `NombreAreaDos` | varchar(255) | ✓ | NULL | - |
| `BackgroundDos` | varchar(255) | ✓ | NULL | - |
| `NombreAreaTres` | varchar(255) | ✓ | NULL | - |
| `BackgroundTres` | varchar(255) | ✓ | NULL | - |
| `NombreAreaCuatro` | varchar(255) | ✓ | NULL | - |
| `BackgroundCuatro` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `auditoriamodificacionvendedores`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IdAuditoriaModificacionVendedores` | varchar(255) | ✓ | NULL | - |
| `CodUserBase` | varchar(255) | ✓ | NULL | - |
| `UserDescripBase` | varchar(255) | ✓ | NULL | - |
| `CodUserVendedor` | varchar(255) | ✓ | NULL | - |
| `UserDescripVendedor` | varchar(255) | ✓ | NULL | - |
| `NuevoNombreVendedor` | varchar(255) | ✓ | NULL | - |
| `EsSupervisorMesas` | varchar(255) | ✓ | NULL | - |
| `EsJefeCocina` | varchar(255) | ✓ | NULL | - |
| `IngresoNuevaClave` | varchar(255) | ✓ | NULL | - |
| `FECHA` | varchar(255) | ✓ | NULL | - |
| `HORA` | varchar(255) | ✓ | NULL | - |

---

#### Tabla: `babenefi`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `NOMBRE` | varchar(100) | ✗ | - | - |
| `CODBEN` | varchar(25) | ✓ | NULL | - |

**Índices:**
- `KeyBen01`: `NOMBRE` (UNIQUE)
- `KeyBen02`: `CODBEN`

**Constraints:**
- `KeyBen01` (UNIQUE): `NOMBRE`

---

#### Tabla: `bacompro`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `NUMLIN` | tinyint(4) | ✗ | - | - |
| `CUENTACON` | varchar(22) | ✓ | NULL | - |
| `DESCRIP1` | varchar(60) | ✓ | NULL | - |
| `DEBITOS` | decimal(17,2) | ✓ | NULL | - |
| `CREDITOS` | decimal(17,2) | ✓ | NULL | - |
| `CODCC` | varchar(60) | ✓ | NULL | - |
| `CODTER` | varchar(24) | ✓ | NULL | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |

**Índices:**
- `KeyCon01`: `CONTROL`, `NUMLIN` (UNIQUE)
- `KeyCon02`: `CUENTACON`, `CONTROL`

**Constraints:**
- `KeyCon01` (UNIQUE): `CONTROL`, `NUMLIN`

---

#### Tabla: `bacuenta`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CUENTACON` | varchar(22) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |
| `CC` | tinyint(4) | ✓ | NULL | - |
| `TER` | tinyint(4) | ✓ | NULL | - |
| `MOV` | tinyint(4) | ✓ | NULL | - |
| `BAS` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyCue01`: `CUENTACON` (UNIQUE)
- `KeyCue02`: `NOMBRE`

**Constraints:**
- `KeyCue01` (UNIQUE): `CUENTACON`

---

#### Tabla: `bamovimi`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CODIGO` | varchar(15) | ✓ | NULL | - |
| `FECHA` | int(11) | ✓ | NULL | - |
| `TIPOREF` | varchar(2) | ✓ | NULL | - |
| `REFEREN` | varchar(20) | ✓ | NULL | - |
| `CONCEPTO` | varchar(60) | ✓ | NULL | - |
| `BENEFICIARIO` | varchar(60) | ✓ | NULL | - |
| `DEBITOS` | decimal(17,2) | ✓ | NULL | - |
| `CREDITOS` | decimal(17,2) | ✓ | NULL | - |
| `AUTMAN` | tinyint(4) | ✓ | NULL | - |
| `MARCAR` | tinyint(4) | ✓ | NULL | - |
| `FECHACON` | int(11) | ✓ | NULL | - |
| `CONCILIADA` | tinyint(4) | ✓ | NULL | - |
| `FECHALIB` | int(11) | ✓ | NULL | - |
| `MONEFE` | decimal(17,2) | ✓ | NULL | - |
| `MONCHE` | decimal(17,2) | ✓ | NULL | - |
| `MONTAR` | decimal(17,2) | ✓ | NULL | - |
| `DIFERIDO` | tinyint(4) | ✓ | NULL | - |
| `CONCEPTO1` | varchar(60) | ✓ | NULL | - |
| `NULO` | tinyint(4) | ✓ | NULL | - |
| `OTRAPLAZA` | tinyint(4) | ✓ | NULL | - |
| `PORIDB` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIDB` | decimal(17,2) | ✓ | NULL | - |
| `NROCOMPROBANTE` | int(11) | ✓ | NULL | - |
| `REPCAJA` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyMov01`: `CONTROL` (UNIQUE)
- `KeyMov03`: `CODIGO`, `MARCAR`
- `KeyMov04`: `CODIGO`, `FECHA`, `TIPOREF`, `REFEREN`
- `KeyMov05`: `CODIGO`, `DIFERIDO`, `FECHALIB`
- `KeyMov06`: `CODIGO`, `FECHACON`

**Constraints:**
- `KeyMov01` (UNIQUE): `CONTROL`

---

#### Tabla: `bancos`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `CUENTA` | varchar(30) | ✓ | NULL | - |
| `CUENTACON` | varchar(22) | ✓ | NULL | - |
| `SALANTCON` | decimal(17,2) | ✓ | NULL | - |
| `SALACTLIB` | decimal(17,2) | ✓ | NULL | - |
| `SALDISPO` | decimal(17,2) | ✓ | NULL | - |
| `DEBDIF` | decimal(17,2) | ✓ | NULL | - |
| `CREDIF` | decimal(17,2) | ✓ | NULL | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |
| `NOMBRERPT` | varchar(254) | ✓ | NULL | - |
| `MESEDO` | tinyint(4) | ✓ | NULL | - |
| `ANIOEDO` | int(11) | ✓ | NULL | - |
| `SALDOEDO` | decimal(17,2) | ✓ | NULL | - |
| `FECHACON` | int(11) | ✓ | NULL | - |
| `CORRELATIVO` | int(11) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |
| `NOMBRECHE` | varchar(254) | ✓ | NULL | - |
| `BANCOINTERNO` | tinyint(4) | ✓ | NULL | - |
| `IDB` | tinyint(4) | ✓ | NULL | - |
| `PORIDB` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIDB` | decimal(17,2) | ✓ | NULL | - |
| `CUENTAIDB` | varchar(22) | ✓ | NULL | - |
| `NOMBRERPTDEP` | varchar(254) | ✓ | NULL | - |
| `NOMBRERPTND` | varchar(254) | ✓ | NULL | - |
| `NOMBRERPTNC` | varchar(254) | ✓ | NULL | - |
| `TELCONF1` | varchar(30) | ✓ | NULL | - |
| `TELCONF2` | varchar(30) | ✓ | NULL | - |

**Índices:**
- `KeyBan01`: `CODIGO` (UNIQUE)
- `Keyban02`: `CUENTACON`, `CODIGO`
- `KeyBan03`: `NOMBRE`

**Constraints:**
- `KeyBan01` (UNIQUE): `CODIGO`

---

#### Tabla: `basaldos`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `FECHACON` | int(11) | ✗ | - | - |
| `ANIOCON` | int(11) | ✓ | NULL | - |
| `MESCON` | tinyint(4) | ✓ | NULL | - |
| `FECHACONANT` | int(11) | ✓ | NULL | - |
| `SALDOCONANT` | decimal(17,2) | ✓ | NULL | - |
| `DEPOCON` | decimal(17,2) | ✓ | NULL | - |
| `NCCON` | decimal(17,2) | ✓ | NULL | - |
| `CHCON` | decimal(17,2) | ✓ | NULL | - |
| `NDCON` | decimal(17,2) | ✓ | NULL | - |
| `SALDOCONACT` | decimal(17,2) | ✓ | NULL | - |
| `SALDOEDOCTA` | decimal(17,2) | ✓ | NULL | - |
| `DEPOTRA` | decimal(17,2) | ✓ | NULL | - |
| `NCTRA` | decimal(17,2) | ✓ | NULL | - |
| `CHTRA` | decimal(17,2) | ✓ | NULL | - |
| `NDTRA` | decimal(17,2) | ✓ | NULL | - |
| `SALLIBROACT` | decimal(17,2) | ✓ | NULL | - |
| `IDBCON` | decimal(17,2) | ✓ | NULL | - |
| `IDBTRA` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeySab01`: `CODIGO`, `FECHACON` (UNIQUE)

**Constraints:**
- `KeySab01` (UNIQUE): `CODIGO`, `FECHACON`

---

#### Tabla: `cfegeo1`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `NOMBREEGEO1` | varchar(40) | ✗ | - | - |
| `IDESTADO` | varchar(5) | ✓ | NULL | - |

**Índices:**
- `ENG1_KEYENG101`: `NOMBREEGEO1` (UNIQUE)

**Constraints:**
- `ENG1_KEYENG101` (UNIQUE): `NOMBREEGEO1`

---

#### Tabla: `cfegeo2`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `NOMBREEGEO1` | varchar(40) | ✗ | - | - |
| `NOMBREEGEO2` | varchar(40) | ✗ | - | - |
| `IDCIUDAD` | varchar(5) | ✓ | NULL | - |

**Índices:**
- `ENG2_KEYENG201`: `NOMBREEGEO1`, `NOMBREEGEO2` (UNIQUE)
- `ENG2_KEYENG202`: `NOMBREEGEO2`

**Constraints:**
- `ENG2_KEYENG201` (UNIQUE): `NOMBREEGEO1`, `NOMBREEGEO2`

---

#### Tabla: `cfegeo3`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `NOMBREEGEO2` | varchar(40) | ✗ | - | - |
| `NOMBREEGEO3` | varchar(40) | ✗ | - | - |
| `IDMUNICIPIO` | varchar(5) | ✓ | NULL | - |

**Índices:**
- `ENG3_KEYENG301`: `NOMBREEGEO2`, `NOMBREEGEO3` (UNIQUE)
- `ENG3_KEYENG302`: `NOMBREEGEO3`

**Constraints:**
- `ENG3_KEYENG301` (UNIQUE): `NOMBREEGEO2`, `NOMBREEGEO3`

---

#### Tabla: `cffecorrel`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `TIPOFAC` | char(1) | ✓ | NULL | - |
| `FECHORAEMIS` | varchar(19) | ✓ | NULL | - |
| `FECHORAEMISAMODIFICAR` | varchar(19) | ✓ | NULL | - |
| `FECHORAVENC` | varchar(19) | ✓ | NULL | - |
| `PRECON` | varchar(13) | ✓ | NULL | - |
| `UUID` | varchar(40) | ✓ | NULL | - |
| `DESDE` | int(11) | ✓ | NULL | - |
| `ESTATUS` | tinyint(4) | ✓ | NULL | - |
| `MOTIVONC` | varchar(1) | ✓ | NULL | - |

**Índices:**
- `FEC_KEY01`: `CONTROL` (UNIQUE)

**Constraints:**
- `FEC_KEY01` (UNIQUE): `CONTROL`

---

#### Tabla: `cffelec`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `CODPAIS` | varchar(4) | ✓ | NULL | - |
| `PAISNAME` | varchar(60) | ✓ | NULL | - |
| `USUARIO` | varchar(20) | ✓ | NULL | - |
| `CLAVE` | varchar(20) | ✓ | NULL | - |
| `TOKEN1` | varchar(60) | ✓ | NULL | - |
| `TOKEN2` | varchar(60) | ✓ | NULL | - |
| `URL` | varchar(100) | ✓ | NULL | - |
| `RD_CF` | varchar(30) | ✓ | NULL | - |
| `RD_CTE` | varchar(60) | ✓ | NULL | - |
| `RD_GOB` | varchar(60) | ✓ | NULL | - |
| `RD_ESP` | varchar(60) | ✓ | NULL | - |

**Índices:**
- `CFEL_KEYCFE02`: `CODPAIS` (UNIQUE)
- `CFEL_KEYCFEL01`: `CODIGO` (UNIQUE)

**Constraints:**
- `CFEL_KEYCFEL01` (UNIQUE): `CODIGO`
- `CFEL_KEYCFE02` (UNIQUE): `CODPAIS`

---

#### Tabla: `cffiscal`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `NROCOLUMNAS` | int(11) | ✓ | NULL | - |
| `ESSERIAL` | tinyint(4) | ✓ | NULL | - |
| `PUERTOSERIAL` | tinyint(4) | ✓ | NULL | - |
| `BAUDIOS` | tinyint(4) | ✓ | NULL | - |
| `PARIDAD` | tinyint(4) | ✓ | NULL | - |
| `BITSPARADA` | tinyint(4) | ✓ | NULL | - |
| `BITSDATOS` | tinyint(4) | ✓ | NULL | - |
| `BITSGAVETA` | tinyint(4) | ✓ | NULL | - |
| `MODELOIMPFISCAL` | tinyint(4) | ✓ | NULL | - |
| `MODELOIMP` | varchar(19) | ✓ | NULL | - |
| `SERIALIMP` | varchar(19) | ✓ | NULL | - |
| `STRGAVETA` | char(20) | ✓ | NULL | - |
| `IMPRIMECODPRODU` | tinyint(4) | ✓ | NULL | - |
| `DOSLINEASDESCRIP` | tinyint(4) | ✓ | NULL | - |
| `IMPRESIONFACTURAS` | tinyint(4) | ✓ | NULL | - |
| `USACAJON` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `CFI_KEYCFI01`: `CODIGO` (UNIQUE)

**Constraints:**
- `CFI_KEYCFI01` (UNIQUE): `CODIGO`

---

#### Tabla: `cfinstru`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODTAR` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `PORRET` | decimal(5,2) | ✓ | NULL | - |
| `PORIMP` | decimal(5,2) | ✓ | NULL | - |
| `DIASDIF` | int(11) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |
| `FUNCION` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyTar01`: `CODTAR` (UNIQUE)
- `KeyTar02`: `NOMBRE`

**Constraints:**
- `KeyTar01` (UNIQUE): `CODTAR`

---

#### Tabla: `cfmenure`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `NIVELMENURPT` | int(11) | ✗ | - | - |
| `NIVELPROCEDIMIENTORPT` | char(20) | ✗ | - | - |
| `MENPROC` | varchar(64) | ✗ | - | - |
| `NOMRPTCORTO` | char(13) | ✓ | NULL | - |
| `NOMRPTLARGO` | char(255) | ✓ | NULL | - |
| `TIPORPT` | char(32) | ✓ | NULL | - |
| `POSICION` | int(11) | ✓ | NULL | - |

**Índices:**
- `RPT_KEYRPT01`: `NIVELMENURPT`, `NIVELPROCEDIMIENTORPT`, `MENPROC` (UNIQUE)

**Constraints:**
- `RPT_KEYRPT01` (UNIQUE): `NIVELMENURPT`, `NIVELPROCEDIMIENTORPT`, `MENPROC`

---

#### Tabla: `cfparame`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(11) | ✗ | - | - |
| `NOMBRE` | varchar(100) | ✓ | NULL | - |
| `DIRECC1` | varchar(40) | ✓ | NULL | - |
| `DIRECC2` | varchar(40) | ✓ | NULL | - |
| `NUMTEL` | varchar(40) | ✓ | NULL | - |
| `IDFISCAL` | varchar(8) | ✓ | NULL | - |
| `NUMFISCAL` | varchar(30) | ✓ | NULL | - |
| `IDIMPUESTO` | varchar(8) | ✓ | NULL | - |
| `MONEDA` | varchar(10) | ✓ | NULL | - |
| `NROINIFAC` | int(11) | ✓ | NULL | - |
| `NROINIPRE` | int(11) | ✓ | NULL | - |
| `NROINIDEV` | int(11) | ✓ | NULL | - |
| `NROINIREC` | int(11) | ✓ | NULL | - |
| `NROININC` | int(11) | ✓ | NULL | - |
| `NROININD` | int(11) | ✓ | NULL | - |
| `IMPVENTAS` | tinyint(4) | ✓ | NULL | - |
| `IMPCOMPRAS` | tinyint(4) | ✓ | NULL | - |
| `IMPPOR` | decimal(5,2) | ✓ | NULL | - |
| `RUTADATOS` | varchar(255) | ✓ | NULL | - |
| `FPRECIO1` | varchar(999) | ✓ | NULL | - |
| `ACTPRECIO1` | tinyint(4) | ✓ | NULL | - |
| `FPRECIO2` | varchar(999) | ✓ | NULL | - |
| `ACTPRECIO2` | tinyint(4) | ✓ | NULL | - |
| `FPRECIO3` | varchar(999) | ✓ | NULL | - |
| `ACTPRECIO3` | tinyint(4) | ✓ | NULL | - |
| `FECCIERRE` | int(11) | ✓ | NULL | - |
| `FECCIERRES` | varchar(10) | ✓ | NULL | - |
| `CODPROAU` | tinyint(4) | ✓ | NULL | - |
| `OBSERVACION` | tinyint(4) | ✓ | NULL | - |
| `IDFISCAL2` | varchar(8) | ✓ | NULL | - |
| `NUMFISCAL2` | varchar(20) | ✓ | NULL | - |
| `REDONDEO` | tinyint(4) | ✓ | NULL | - |
| `PREAUTO` | tinyint(4) | ✓ | NULL | - |
| `NROINITRA` | int(11) | ✓ | NULL | - |
| `NROINIDES` | int(11) | ✓ | NULL | - |
| `NROINICAR` | int(11) | ✓ | NULL | - |
| `NROINIAJU` | int(11) | ✓ | NULL | - |
| `TITPRECIO1` | varchar(19) | ✓ | NULL | - |
| `TITPRECIO2` | varchar(19) | ✓ | NULL | - |
| `TITPRECIO3` | varchar(19) | ✓ | NULL | - |
| `SERIAL` | varchar(30) | ✓ | NULL | - |
| `DEMO` | tinyint(4) | ✓ | NULL | - |
| `NROINITRAS` | int(11) | ✓ | NULL | - |
| `NROFACESP` | int(11) | ✓ | NULL | - |
| `DIASVEN` | int(11) | ✓ | NULL | - |
| `IMPRESORA` | varchar(256) | ✓ | NULL | - |
| `USACONTABILIDAD` | tinyint(4) | ✓ | NULL | - |
| `RUTACONTAB` | varchar(254) | ✓ | NULL | - |
| `RUTADATOSCONTAB` | varchar(254) | ✓ | NULL | - |
| `USACXCGEN` | tinyint(4) | ✓ | NULL | - |
| `CTACXCGEN` | varchar(22) | ✓ | NULL | - |
| `USACXPGEN` | tinyint(4) | ✓ | NULL | - |
| `CTACXPGEN` | varchar(22) | ✓ | NULL | - |
| `USAINVPER` | tinyint(4) | ✓ | NULL | - |
| `CTAVENIMP` | varchar(22) | ✓ | NULL | - |
| `CTAVENFIS` | varchar(22) | ✓ | NULL | - |
| `CTAVENDES` | varchar(22) | ✓ | NULL | - |
| `CTAVENDEV` | varchar(22) | ✓ | NULL | - |
| `USACAJA` | tinyint(4) | ✓ | NULL | - |
| `CTAVENCAJA` | varchar(22) | ✓ | NULL | - |
| `CTACOMIMP` | varchar(22) | ✓ | NULL | - |
| `CTACOMFIS` | varchar(22) | ✓ | NULL | - |
| `CTACOMDES` | varchar(22) | ✓ | NULL | - |
| `CTACOMDEV` | varchar(22) | ✓ | NULL | - |
| `CTAINVCON` | varchar(22) | ✓ | NULL | - |
| `CTAINVCRE` | varchar(22) | ✓ | NULL | - |
| `CTAINVCOM` | varchar(22) | ✓ | NULL | - |
| `CTAINVCAR` | varchar(22) | ✓ | NULL | - |
| `CTAINVDES` | varchar(22) | ✓ | NULL | - |
| `CTAINVAJU` | varchar(22) | ✓ | NULL | - |
| `CTAINVREAL` | varchar(22) | ✓ | NULL | - |
| `CTASERCON` | varchar(22) | ✓ | NULL | - |
| `CTASERCRE` | varchar(22) | ✓ | NULL | - |
| `CTASERCOM` | varchar(22) | ✓ | NULL | - |
| `CAT1` | tinyint(4) | ✓ | NULL | - |
| `CAT2` | tinyint(4) | ✓ | NULL | - |
| `CAT3` | tinyint(4) | ✓ | NULL | - |
| `CAT4` | tinyint(4) | ✓ | NULL | - |
| `CAT5` | tinyint(4) | ✓ | NULL | - |
| `NOMCAT1` | varchar(20) | ✓ | NULL | - |
| `NOMCAT2` | varchar(20) | ✓ | NULL | - |
| `NOMCAT3` | varchar(20) | ✓ | NULL | - |
| `NOMCAT4` | varchar(20) | ✓ | NULL | - |
| `NOMCAT5` | varchar(20) | ✓ | NULL | - |
| `CIUDAD` | varchar(40) | ✓ | NULL | - |
| `ESTADO` | varchar(40) | ✓ | NULL | - |
| `TELEFONOS` | varchar(40) | ✓ | NULL | - |
| `ACTECONOMICA` | varchar(40) | ✓ | NULL | - |
| `REPRESENTANTE` | varchar(40) | ✓ | NULL | - |
| `CEDULA` | varchar(20) | ✓ | NULL | - |
| `CEDULAR` | varchar(20) | ✓ | NULL | - |
| `NROCPC` | varchar(20) | ✓ | NULL | - |
| `TASACAMBIO1` | decimal(11,2) | ✓ | NULL | - |
| `NROINIODC` | int(11) | ✓ | NULL | - |
| `NROINISOL` | int(11) | ✓ | NULL | - |
| `NROINIBANCHE` | int(11) | ✓ | NULL | - |
| `NROINIBANDEP` | int(11) | ✓ | NULL | - |
| `NROINIBANND` | int(11) | ✓ | NULL | - |
| `NROINIBANNC` | int(11) | ✓ | NULL | - |
| `USANE` | tinyint(4) | ✓ | NULL | - |
| `CONESPECIAL` | tinyint(4) | ✓ | NULL | - |
| `NRORETIMP` | int(11) | ✓ | NULL | - |
| `PORRETIMP` | decimal(5,2) | ✓ | NULL | - |
| `PORRETIMPCLI` | decimal(5,2) | ✓ | NULL | - |
| `CTARETIMPCOM` | varchar(22) | ✓ | NULL | - |
| `CTARETIMPVEN` | varchar(22) | ✓ | NULL | - |
| `IDIMPUESTO2` | varchar(8) | ✓ | NULL | - |
| `IMPPOR2` | decimal(5,2) | ✓ | NULL | - |
| `IDIMPUESTO3` | varchar(8) | ✓ | NULL | - |
| `IMPPOR3` | decimal(5,2) | ✓ | NULL | - |
| `ACTIMP2` | tinyint(4) | ✓ | NULL | - |
| `ACTIMP3` | tinyint(4) | ✓ | NULL | - |
| `NROAUTOSER` | tinyint(4) | ✓ | NULL | - |
| `CONTADORSER` | int(11) | ✓ | NULL | - |
| `CONTADORCAJA` | int(11) | ✓ | NULL | - |
| `CONTADORCONTROL` | int(11) | ✓ | NULL | - |
| `NRO_NC_DEV_VENTAS` | int(11) | ✓ | NULL | - |
| `PVPMENOR` | tinyint(4) | ✓ | NULL | - |
| `NRO_ND_DEV_COMPRAS` | int(11) | ✓ | NULL | - |
| `NRO_ND_LIBRO_CXC` | int(11) | ✓ | NULL | - |
| `NROPAGOCXP` | int(11) | ✓ | NULL | - |
| `CONTRIFORMAL` | tinyint(4) | ✓ | NULL | - |
| `RECONVERSION` | tinyint(4) | ✓ | NULL | - |
| `FACTORCONVERSION` | decimal(15,4) | ✓ | NULL | - |
| `NOMBREMONEDA` | varchar(19) | ✓ | NULL | - |
| `MASKDECCANT` | varchar(10) | ✓ | NULL | - |
| `CONTCIERREDIA` | int(11) | ✓ | NULL | - |
| `USAOPERACIONES` | tinyint(4) | ✓ | NULL | - |
| `OPEROBLIGA` | tinyint(4) | ✓ | NULL | - |
| `USACAMPOSADD` | tinyint(4) | ✓ | NULL | - |
| `NOMBRETABLAADIC` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPTEX01` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPTEX02` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPTEX03` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPTEX04` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPTEX05` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPFEC01` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPFEC02` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPNUM01` | varchar(15) | ✓ | NULL | - |
| `NOMCAMPNUM02` | varchar(15) | ✓ | NULL | - |
| `VERCAMPTEXTADD02` | tinyint(4) | ✓ | NULL | - |
| `VERCAMPTEXTADD03` | tinyint(4) | ✓ | NULL | - |
| `VERCAMPTEXTADD04` | tinyint(4) | ✓ | NULL | - |
| `VERCAMPTEXTADD05` | tinyint(4) | ✓ | NULL | - |
| `VERCAMPFECADD01` | tinyint(4) | ✓ | NULL | - |
| `VERCAMPFECADD02` | tinyint(4) | ✓ | NULL | - |
| `VERCAMPNUMADD01` | tinyint(4) | ✓ | NULL | - |
| `VERCAMPNUMADD02` | tinyint(4) | ✓ | NULL | - |
| `ACTIVIDADAUTOMOTRIZ` | tinyint(4) | ✓ | NULL | - |
| `RUTALOGOEMPRE` | varchar(250) | ✓ | NULL | - |
| `VERCAMPTEXTADD06` | tinyint(4) | ✓ | NULL | - |
| `NOMCAMPTEX06` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV01` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV02` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV03` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV04` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV05` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV06` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV07` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV08` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV09` | varchar(15) | ✓ | NULL | - |
| `NOMOBSERV10` | varchar(15) | ✓ | NULL | - |
| `NROPEDCLI` | int(11) | ✓ | NULL | - |
| `NROINIATRIBUTOS` | int(11) | ✓ | NULL | - |
| `DESAMP01` | int(11) | ✓ | NULL | - |
| `DESAMP02` | int(11) | ✓ | NULL | - |
| `DESAMP03` | int(11) | ✓ | NULL | - |
| `DESAMP04` | int(11) | ✓ | NULL | - |
| `DESAMP05` | int(11) | ✓ | NULL | - |
| `DESAMP06` | int(11) | ✓ | NULL | - |
| `DESAMP07` | int(11) | ✓ | NULL | - |
| `DESAMP08` | int(11) | ✓ | NULL | - |
| `DESAMP09` | int(11) | ✓ | NULL | - |
| `DESAMP10` | int(11) | ✓ | NULL | - |
| `LNGOBS01` | int(11) | ✓ | NULL | - |
| `LNGOBS02` | int(11) | ✓ | NULL | - |
| `LNGOBS03` | int(11) | ✓ | NULL | - |
| `LNGOBS04` | int(11) | ✓ | NULL | - |
| `LNGOBS05` | int(11) | ✓ | NULL | - |
| `LNGOBS06` | int(11) | ✓ | NULL | - |
| `LNGOBS07` | int(11) | ✓ | NULL | - |
| `LNGOBS08` | int(11) | ✓ | NULL | - |
| `LNGOBS09` | int(11) | ✓ | NULL | - |
| `LNGOBS10` | int(11) | ✓ | NULL | - |
| `MULTIPLICA_DIVIDE` | varchar(1) | ✓ | NULL | - |
| `ACT_MSN` | tinyint(4) | ✓ | NULL | - |
| `MSN_VENTAS_MENOS_COSTO` | tinyint(4) | ✓ | NULL | - |
| `MSN_VENTAS_MENOS_MINIMO` | tinyint(4) | ✓ | NULL | - |
| `MSN_CHE_MONTO_MAX` | tinyint(4) | ✓ | NULL | - |
| `MSN_CHE_MONTO` | decimal(17,2) | ✓ | NULL | - |
| `MSN_RES_VENTAS` | tinyint(4) | ✓ | NULL | - |
| `PREFIJO_MOVIL1` | varchar(4) | ✓ | NULL | - |
| `NUMERO_MOVIL1` | varchar(10) | ✓ | NULL | - |
| `PREFIJO_MOVIL2` | varchar(4) | ✓ | NULL | - |
| `NUMERO_MOVIL2` | varchar(10) | ✓ | NULL | - |
| `USUARIO_SMS_EMP` | varchar(32) | ✓ | NULL | - |
| `CLAVE_SMS_EMP` | varchar(32) | ✓ | NULL | - |
| `APLICAESTADPROD` | tinyint(4) | ✓ | NULL | - |
| `FEC_PER_INI` | int(11) | ✓ | NULL | - |
| `FEC_PER_FIN` | int(11) | ✓ | NULL | - |
| `SEGENEROESTD` | tinyint(4) | ✓ | NULL | - |
| `NROCIEPAR` | int(11) | ✓ | NULL | - |
| `NROCIEDEF` | int(11) | ✓ | NULL | - |
| `NOMDETDIR1` | varchar(19) | ✓ | NULL | - |
| `NOMDETDIR2` | varchar(19) | ✓ | NULL | - |
| `NOMDETDIR3` | varchar(19) | ✓ | NULL | - |
| `VALMAS1` | tinyint(4) | ✓ | NULL | - |
| `VALGRA1` | tinyint(4) | ✓ | NULL | - |
| `LEER_CAN_PRE_EN` | varchar(19) | ✓ | NULL | - |
| `POS_INICIAL_CODREF` | tinyint(4) | ✓ | NULL | - |
| `LARGO_CODREF` | tinyint(4) | ✓ | NULL | - |
| `POS_INICIAL_MEDIDA` | tinyint(4) | ✓ | NULL | - |
| `LARGO_MEDIDA` | tinyint(4) | ✓ | NULL | - |
| `ACTIVARSAINTINSPECTOR` | tinyint(4) | ✓ | NULL | - |
| `SERIALKEYPRO` | varchar(30) | ✓ | NULL | - |
| `IDSAINTINSPECTOR` | int(11) | ✓ | NULL | - |
| `HOSTNOTIFY` | varchar(100) | ✓ | NULL | - |
| `PUERTONOTIFY` | int(11) | ✓ | NULL | - |
| `FACXREGIMEN` | tinyint(4) | ✓ | NULL | - |
| `NOMREGIMEN1` | varchar(20) | ✓ | NULL | - |
| `NOMREGIMEN2` | varchar(20) | ✓ | NULL | - |
| `NROINIFAC2` | int(11) | ✓ | NULL | - |
| `VALMAS2` | tinyint(4) | ✓ | NULL | - |
| `LICSERIAL` | varchar(99) | ✓ | NULL | - |
| `LICKEY` | varchar(99) | ✓ | NULL | - |
| `LICHOST` | varchar(99) | ✓ | NULL | - |
| `LICPUERTO` | int(11) | ✓ | NULL | - |
| `CODPRO` | varchar(15) | ✓ | NULL | - |
| `CODPROFOR` | varchar(254) | ✓ | NULL | - |
| `CODPROALE` | tinyint(4) | ✓ | NULL | - |
| `VALMAS3` | tinyint(4) | ✓ | NULL | - |
| `NROESTABLECIMIENTO` | varchar(20) | ✓ | NULL | - |
| `VALMAS4` | tinyint(4) | ✓ | NULL | - |
| `PREFAC_CONFIN` | varchar(19) | ✓ | NULL | - |
| `NROFAC_CONFIN` | double | ✓ | NULL | - |
| `PRENC_CONFIN` | varchar(19) | ✓ | NULL | - |
| `NRONC_CONFIN` | double | ✓ | NULL | - |
| `PREFAC_CONTRI` | varchar(19) | ✓ | NULL | - |
| `NROFAC_CONTRI` | double | ✓ | NULL | - |
| `PRENC_CONTRI` | varchar(19) | ✓ | NULL | - |
| `NRONC_CONTRI` | double | ✓ | NULL | - |
| `NROFAC_CONFIN_H` | double | ✓ | NULL | - |
| `NRONC_CONFIN_H` | double | ✓ | NULL | - |
| `NROFAC_CONTRI_H` | double | ✓ | NULL | - |
| `NRONC_CONTRI_H` | double | ✓ | NULL | - |
| `NROFAC_CONFIN_D` | double | ✓ | NULL | - |
| `NRONC_CONFIN_D` | double | ✓ | NULL | - |
| `NROFAC_CONTRI_D` | double | ✓ | NULL | - |
| `NRONC_CONTRI_D` | double | ✓ | NULL | - |
| `PREFAC_GUBER` | varchar(19) | ✓ | NULL | - |
| `NROFAC_GUBER` | double | ✓ | NULL | - |
| `NROFAC_GUBER_D` | double | ✓ | NULL | - |
| `NROFAC_GUBER_H` | double | ✓ | NULL | - |
| `PRENC_GUBER` | varchar(19) | ✓ | NULL | - |
| `NRONC_GUBER` | double | ✓ | NULL | - |
| `NRONC_GUBER_D` | double | ✓ | NULL | - |
| `NRONC_GUBER_H` | double | ✓ | NULL | - |
| `PREFAC_REGESP` | varchar(19) | ✓ | NULL | - |
| `NROFAC_REGESP` | double | ✓ | NULL | - |
| `NROFAC_REGESP_D` | double | ✓ | NULL | - |
| `NROFAC_REGESP_H` | double | ✓ | NULL | - |
| `PRENC_REGESP` | varchar(19) | ✓ | NULL | - |
| `NRONC_REGESP` | double | ✓ | NULL | - |
| `NRONC_REGESP_D` | double | ✓ | NULL | - |
| `NRONC_REGESP_H` | double | ✓ | NULL | - |
| `PAIS` | varchar(6) | ✓ | NULL | - |
| `PRECIOVENTAD` | tinyint(4) | ✓ | NULL | - |
| `TIPOVENCMTO` | tinyint(4) | ✓ | NULL | - |
| `ACTIVARCUMPLE` | tinyint(4) | ✓ | NULL | - |
| `MENSAJECUMPLE` | varchar(60) | ✓ | NULL | - |
| `IMAGENCUMPLE` | varchar(80) | ✓ | NULL | - |
| `DURACIONASISTENCIA` | tinyint(4) | ✓ | NULL | - |
| `DIAVENCE` | tinyint(4) | ✓ | NULL | - |
| `DIATOLERANCIA` | tinyint(4) | ✓ | NULL | - |
| `PRORRATACUOTA` | tinyint(4) | ✓ | NULL | - |
| `INSCRIPCIONVENCE` | tinyint(4) | ✓ | NULL | - |
| `INSCRIPCIONVENCETIPO` | tinyint(4) | ✓ | NULL | - |
| `INSCRIPCIONFECHADIAS` | int(11) | ✓ | NULL | - |
| `MONTOMAXDCTOIVA` | decimal(17,2) | ✓ | NULL | - |
| `NRORETIMPISLR` | int(11) | ✓ | NULL | - |
| `ACTIVARGYM` | tinyint(4) | ✓ | NULL | - |
| `MONTOMAXDCTOIVA2` | decimal(17,2) | ✓ | NULL | - |
| `ACTIVARIVAREDUCIDO` | tinyint(4) | ✓ | NULL | - |
| `Restaurante` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `Keypar01`: `CONTROL` (UNIQUE)

**Constraints:**
- `Keypar01` (UNIQUE): `CONTROL`

---

#### Tabla: `cfprocli`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `TIPREG` | tinyint(4) | ✗ | - | - |
| `CODIGO` | varchar(25) | ✗ | - | - |
| `NOMBRE` | varchar(100) | ✓ | NULL | - |
| `REPRESEN` | varchar(40) | ✓ | NULL | - |
| `DIRECC1` | varchar(60) | ✓ | NULL | - |
| `DIRECC2` | varchar(60) | ✓ | NULL | - |
| `NUMTEL` | varchar(40) | ✓ | NULL | - |
| `RIF` | varchar(25) | ✓ | NULL | - |
| `NIT` | varchar(25) | ✓ | NULL | - |
| `PRECIO` | tinyint(4) | ✓ | NULL | - |
| `FECHA1` | int(11) | ✓ | NULL | - |
| `FECHA2` | int(11) | ✓ | NULL | - |
| `FECHA1S` | varchar(10) | ✓ | NULL | - |
| `FECHA2S` | varchar(10) | ✓ | NULL | - |
| `MONTODEB` | decimal(17,2) | ✓ | NULL | - |
| `MONTOCRE` | decimal(17,2) | ✓ | NULL | - |
| `LIMITECRE` | decimal(17,2) | ✓ | NULL | - |
| `CODVEN` | varchar(15) | ✓ | NULL | - |
| `DIASBLOQUEO` | int(11) | ✓ | NULL | - |
| `TIPOCLI` | varchar(19) | ✓ | NULL | - |
| `DIASCRE` | int(11) | ✓ | NULL | - |
| `PORRET` | decimal(5,2) | ✓ | NULL | - |
| `TIPOPRO` | varchar(19) | ✓ | NULL | - |
| `ANTICIPOS` | decimal(13,2) | ✓ | NULL | - |
| `CODZON` | varchar(4) | ✓ | NULL | - |
| `NUMFAX` | varchar(40) | ✓ | NULL | - |
| `DIRCORREO` | varchar(100) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |
| `PERCREDITO` | tinyint(4) | ✓ | NULL | - |
| `CUENTACON` | varchar(22) | ✓ | NULL | - |
| `CUENTATER` | varchar(22) | ✓ | NULL | - |
| `CALCIMPUESTO` | tinyint(4) | ✓ | NULL | - |
| `DIRECCALTERNA1` | varchar(60) | ✓ | NULL | - |
| `DIRECCALTERNA2` | varchar(60) | ✓ | NULL | - |
| `PORRETIMP` | decimal(5,2) | ✓ | NULL | - |
| `CONESPECIAL` | tinyint(4) | ✓ | NULL | - |
| `TIPOPROVEEDOR` | tinyint(4) | ✓ | NULL | - |
| `PORMAXDESPAR` | decimal(7,2) | ✓ | NULL | - |
| `PORMAXDESGLO` | decimal(7,2) | ✓ | NULL | - |
| `SERFUMA` | tinyint(4) | ✓ | NULL | - |
| `SERALERGIAS` | tinyint(4) | ✓ | NULL | - |
| `SERDIABETES` | tinyint(4) | ✓ | NULL | - |
| `SERSIDA` | tinyint(4) | ✓ | NULL | - |
| `SERTENSIONBAJA` | tinyint(4) | ✓ | NULL | - |
| `SERTENSIONALTA` | tinyint(4) | ✓ | NULL | - |
| `SERASMA` | tinyint(4) | ✓ | NULL | - |
| `SERPROBLEMASRENALES` | tinyint(4) | ✓ | NULL | - |
| `SERINFARTO` | tinyint(4) | ✓ | NULL | - |
| `SEREPILEPSIA` | tinyint(4) | ✓ | NULL | - |
| `SERCANCER` | tinyint(4) | ✓ | NULL | - |
| `SEROTROS1` | varchar(39) | ✓ | NULL | - |
| `SEROTROS2` | varchar(39) | ✓ | NULL | - |
| `FECHANAC` | int(11) | ✓ | NULL | - |
| `SEXO` | varchar(19) | ✓ | NULL | - |
| `FOTO` | varchar(80) | ✓ | NULL | - |
| `PREFIJO_MOVIL` | varchar(4) | ✓ | NULL | - |
| `NUMERO_MOVIL` | varchar(10) | ✓ | NULL | - |
| `MARKAR` | tinyint(4) | ✓ | NULL | - |
| `NUMTELCONTACTO` | varchar(40) | ✓ | NULL | - |
| `NOMBREGERENTE` | varchar(40) | ✓ | NULL | - |
| `NUMTELGERENTE` | varchar(40) | ✓ | NULL | - |
| `FECNACCONTACTO` | int(11) | ✓ | NULL | - |
| `FECNACGERENTE` | int(11) | ✓ | NULL | - |
| `TIPOCOMERCIO` | varchar(30) | ✓ | NULL | - |
| `MENSAFACTURAR` | varchar(60) | ✓ | NULL | - |
| `NOMBREEGEO1` | varchar(40) | ✓ | NULL | - |
| `NOMBREEGEO2` | varchar(40) | ✓ | NULL | - |
| `NOMBREEGEO3` | varchar(40) | ✓ | NULL | - |
| `NOMBRE1` | varchar(30) | ✓ | NULL | - |
| `NOMBRE2` | varchar(30) | ✓ | NULL | - |
| `APELLIDO1` | varchar(30) | ✓ | NULL | - |
| `APELLIDO2` | varchar(30) | ✓ | NULL | - |
| `CODIGOPOSTAL` | varchar(20) | ✓ | NULL | - |
| `NOMBREBAREMO` | varchar(40) | ✓ | NULL | - |
| `APLICADSTOFAC` | tinyint(4) | ✓ | NULL | - |
| `TIPOAFILIADO` | tinyint(4) | ✓ | NULL | - |
| `CODIGOPAGADOR` | varchar(25) | ✓ | NULL | - |
| `SITAFILIADO` | tinyint(4) | ✓ | NULL | - |
| `INTEGRADO` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyPro01`: `TIPREG`, `CODIGO` (UNIQUE)
- `KeyPro02`: `TIPREG`, `NOMBRE`
- `KeyPro03`: `CODIGO`
- `KeyPro04`: `CODVEN`
- `KeyPro05`: `NOMBRE`
- `KeyPro06`: `RIF`
- `PRO_KEYPRO07`: `MARKAR`, `TIPREG`
- `PRO_KEYPRO08`: `NOMBREBAREMO`, `CODIGO`
- `PRO_KEYPRO09`: `CODIGOPAGADOR`, `CODIGO`
- `PRO_KEYPRO10`: `INTEGRADO`, `TIPREG`, `CODIGO`

**Constraints:**
- `KeyPro01` (UNIQUE): `TIPREG`, `CODIGO`

---

#### Tabla: `cfseniat`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `ANIOF` | int(11) | ✓ | NULL | - |
| `MESF` | int(11) | ✓ | NULL | - |
| `F30EXCBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30EXCCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30DEVBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30DEVCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30IMPBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30IMPCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30COMEXBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30COMEXCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIMBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIMCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30COMINBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30COMINCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIM10BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIM10CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIM20BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIM20CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIN10BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIN10CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIN20BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30COMIN20CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30TCPYCRBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30TCPYCRCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VEXEBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VEXECREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VEXPBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VEXPCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTCBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTCCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTNCBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTNCCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTC10BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTC10CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTC20BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTC20CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTNC10BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTNC10CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTNC20BASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30VOTNC20CREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30TVEDBBASEIMPONIBLE` | decimal(15,2) | ✓ | NULL | - |
| `F30TVEDBCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30EXECCREDITOFISCAL` | decimal(15,2) | ✓ | NULL | - |
| `F30TIMPA` | decimal(15,2) | ✓ | NULL | - |
| `F30TIMPB` | decimal(15,2) | ✓ | NULL | - |
| `F30TPAGAR` | decimal(15,2) | ✓ | NULL | - |
| `F131BA` | decimal(11,0) | ✓ | NULL | - |
| `F131BB` | decimal(15,2) | ✓ | NULL | - |
| `F131BC` | decimal(15,2) | ✓ | NULL | - |
| `F132AA` | decimal(11,0) | ✓ | NULL | - |
| `F132AB` | decimal(15,2) | ✓ | NULL | - |
| `F132AC` | decimal(15,2) | ✓ | NULL | - |
| `F133BA` | decimal(11,0) | ✓ | NULL | - |
| `F133BB` | decimal(15,2) | ✓ | NULL | - |
| `F133BC` | decimal(15,2) | ✓ | NULL | - |
| `F133CA` | decimal(11,0) | ✓ | NULL | - |
| `F133CB` | decimal(15,2) | ✓ | NULL | - |
| `F133CC` | decimal(15,2) | ✓ | NULL | - |
| `F1391A` | decimal(11,0) | ✓ | NULL | - |
| `DIA` | int(11) | ✓ | NULL | - |
| `MES` | int(11) | ✓ | NULL | - |
| `F1391B` | decimal(11,0) | ✓ | NULL | - |
| `F1391C` | decimal(11,0) | ✓ | NULL | - |
| `F1392A` | decimal(11,0) | ✓ | NULL | - |
| `F1392B` | decimal(15,2) | ✓ | NULL | - |
| `F1392C` | decimal(15,2) | ✓ | NULL | - |
| `F1310A` | decimal(11,0) | ✓ | NULL | - |
| `F1310B` | decimal(15,2) | ✓ | NULL | - |
| `F1310C` | decimal(15,2) | ✓ | NULL | - |
| `F1311A` | decimal(11,0) | ✓ | NULL | - |
| `F1311B` | decimal(15,2) | ✓ | NULL | - |
| `F1311C` | decimal(15,2) | ✓ | NULL | - |
| `F1312A` | decimal(11,0) | ✓ | NULL | - |
| `F1312B` | decimal(15,2) | ✓ | NULL | - |
| `F1312C` | decimal(15,2) | ✓ | NULL | - |
| `F1313A` | decimal(11,0) | ✓ | NULL | - |
| `F1313B` | decimal(15,2) | ✓ | NULL | - |
| `F1313C` | decimal(15,2) | ✓ | NULL | - |
| `F1314AA` | decimal(11,0) | ✓ | NULL | - |
| `F1314AB` | decimal(15,2) | ✓ | NULL | - |
| `F1314AC` | decimal(15,2) | ✓ | NULL | - |
| `F1314BA` | decimal(11,0) | ✓ | NULL | - |
| `F1314BB` | decimal(15,2) | ✓ | NULL | - |
| `F1314BC` | decimal(15,2) | ✓ | NULL | - |
| `F1315A` | decimal(11,0) | ✓ | NULL | - |
| `F1315B` | decimal(15,2) | ✓ | NULL | - |
| `F1315C` | decimal(15,2) | ✓ | NULL | - |
| `F1316A` | decimal(11,0) | ✓ | NULL | - |
| `F1316B` | decimal(15,2) | ✓ | NULL | - |
| `F1316C` | decimal(15,2) | ✓ | NULL | - |
| `F1317A` | decimal(11,0) | ✓ | NULL | - |
| `F1317B` | decimal(15,2) | ✓ | NULL | - |
| `F1317C` | decimal(15,2) | ✓ | NULL | - |
| `F1318A` | decimal(11,0) | ✓ | NULL | - |
| `F1318B` | decimal(15,2) | ✓ | NULL | - |
| `F1318C` | decimal(15,2) | ✓ | NULL | - |
| `F1319AA` | decimal(11,0) | ✓ | NULL | - |
| `F1319AB` | decimal(15,2) | ✓ | NULL | - |
| `F1319AC` | decimal(15,2) | ✓ | NULL | - |
| `F1319BA` | decimal(11,0) | ✓ | NULL | - |
| `F1319BB` | decimal(15,2) | ✓ | NULL | - |
| `F1319BC` | decimal(15,2) | ✓ | NULL | - |
| `F1320A` | decimal(11,0) | ✓ | NULL | - |
| `F1320B` | decimal(15,2) | ✓ | NULL | - |
| `F1320C` | decimal(15,2) | ✓ | NULL | - |
| `F1321A` | decimal(11,0) | ✓ | NULL | - |
| `F1321B` | decimal(15,2) | ✓ | NULL | - |
| `F1321C` | decimal(15,2) | ✓ | NULL | - |
| `MONTO` | decimal(15,2) | ✓ | NULL | - |
| `EFECTIVO` | decimal(15,2) | ✓ | NULL | - |
| `BONOS` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO1A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO1B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO2A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO2B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO3A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO3B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO4A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO4B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO5A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO5B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO6A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO6B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO7A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO7B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO8A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO8B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO9B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO10A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO10APO10` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO10B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO11A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO11APO11` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO11B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO12A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO12APO12` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO12B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO13B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO14A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO15A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO16A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO17A` | decimal(11,0) | ✓ | NULL | - |
| `F26CONCEPTO17AA` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO18A` | decimal(11,0) | ✓ | NULL | - |
| `F26CONCEPTO18AA` | decimal(11,0) | ✓ | NULL | - |
| `F26CONCEPTO19A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO20A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO21A` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO22B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO23B` | decimal(15,2) | ✓ | NULL | - |
| `F26CONCEPTO24B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO1A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO1B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO2A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO2B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO3A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO3B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO4A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO4B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO5A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO5B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO6A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO6B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO7A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO8B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO9A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO10B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO11B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO12A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO13A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO14AN` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO14A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO15A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO16A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO17A` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO18B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO19B` | decimal(15,2) | ✓ | NULL | - |
| `F28CONCEPTO20B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO1A` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO1B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO1C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO2A` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO2B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO2C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO3C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO4C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO5C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO6C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO7C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO8C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO9C` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO10B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO11B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO12B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO13B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO14B` | decimal(15,2) | ✓ | NULL | - |
| `F31CONCEPTO15B` | decimal(15,2) | ✓ | NULL | - |
| `F311ACTIVOSTANGIBLESA` | decimal(15,2) | ✓ | NULL | - |
| `F311ACTIVOSTANGIBLESB` | decimal(15,2) | ✓ | NULL | - |
| `F312ACTIVOSTANGIBLESA` | decimal(15,2) | ✓ | NULL | - |
| `F312ACTIVOSTANGIBLESB` | decimal(15,2) | ✓ | NULL | - |
| `F313ACTIVOSTANGIBLESA` | decimal(15,2) | ✓ | NULL | - |
| `F313ACTIVOSTANGIBLESB` | decimal(15,2) | ✓ | NULL | - |
| `F314ACTIVOSTANGIBLESA` | decimal(15,2) | ✓ | NULL | - |
| `F314ACTIVOSTANGIBLESB` | decimal(15,2) | ✓ | NULL | - |

**Índices:**
- `KeyFOR00`: `ANIOF`, `MESF` (UNIQUE)

**Constraints:**
- `KeyFOR00` (UNIQUE): `ANIOF`, `MESF`

---

#### Tabla: `cfservid`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODSER` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `DIRECC1` | varchar(40) | ✓ | NULL | - |
| `DIRECC2` | varchar(40) | ✓ | NULL | - |
| `NUMTEL` | varchar(40) | ✓ | NULL | - |
| `NUMFAX` | varchar(40) | ✓ | NULL | - |
| `DIRCORREO` | varchar(100) | ✓ | NULL | - |
| `PORCOMISION` | decimal(5,2) | ✓ | NULL | - |
| `MONTOCOMISION` | decimal(17,2) | ✓ | NULL | - |
| `PORVENBAJO` | decimal(5,2) | ✓ | NULL | - |
| `PORVENP1` | decimal(5,2) | ✓ | NULL | - |
| `PORVENP2` | decimal(5,2) | ✓ | NULL | - |
| `PORVENP3` | decimal(5,2) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |
| `REPRESEN` | varchar(40) | ✓ | NULL | - |
| `CUENTACON` | varchar(22) | ✓ | NULL | - |
| `CUENTATER` | varchar(22) | ✓ | NULL | - |
| `LOAFECTARET` | tinyint(4) | ✓ | NULL | - |
| `ESPECIALIDAD_ME` | varchar(40) | ✓ | NULL | - |
| `HORARIO_ME` | varchar(254) | ✓ | NULL | - |
| `REGCOLEGIO` | varchar(20) | ✓ | NULL | - |
| `CERTIFICADO` | varchar(20) | ✓ | NULL | - |
| `CODUSER` | varchar(10) | ✓ | NULL | - |
| `FOTO` | varchar(80) | ✓ | NULL | - |

**Índices:**
- `KeySVD01`: `CODSER` (UNIQUE)
- `KeySVD02`: `NOMBRE`
- `SVD_KEYSVD03`: `ESPECIALIDAD_ME`, `NOMBRE`
- `SVD_KEYSVD04`: `CODUSER`

**Constraints:**
- `KeySVD01` (UNIQUE): `CODSER`

---

#### Tabla: `cftdevol`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODDEV` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |

**Índices:**
- `KeyDEV01`: `CODDEV` (UNIQUE)

**Constraints:**
- `KeyDEV01` (UNIQUE): `CODDEV`

---

#### Tabla: `cftipcom`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `TIPOCOMERCIO` | varchar(30) | ✗ | - | - |
| `TIPODESCRIP` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `TIPC_KEYTIPC01`: `TIPOCOMERCIO` (UNIQUE)

**Constraints:**
- `TIPC_KEYTIPC01` (UNIQUE): `TIPOCOMERCIO`

---

#### Tabla: `cftmoned`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `FACTORCAMBIO` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeyTMO01`: `CODIGO` (UNIQUE)

**Constraints:**
- `KeyTMO01` (UNIQUE): `CODIGO`

---

#### Tabla: `cftreten`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODRET` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `AUTOMATIZAR` | tinyint(4) | ✓ | NULL | - |
| `ACTIVARCORRELATIVO` | tinyint(4) | ✓ | NULL | - |
| `PROXIMOCORRELATIVO` | int(11) | ✓ | NULL | - |
| `PNR_PORRETENCION` | decimal(7,2) | ✓ | NULL | - |
| `PNR_APLICAR` | tinyint(4) | ✓ | NULL | - |
| `PNR_MONTOMAYORA` | decimal(17,2) | ✓ | NULL | - |
| `PNR_SUSTRAENDO` | decimal(17,2) | ✓ | NULL | - |
| `PNR_CLASIFICACION` | varchar(19) | ✓ | NULL | - |
| `PNR_REFERENCIA` | varchar(19) | ✓ | NULL | - |
| `PJD_PORRETENCION` | decimal(7,2) | ✓ | NULL | - |
| `PJD_APLICAR` | tinyint(4) | ✓ | NULL | - |
| `PJD_MONTOMAYORA` | decimal(17,2) | ✓ | NULL | - |
| `PJD_SUSTRAENDO` | decimal(17,2) | ✓ | NULL | - |
| `PJD_CLASIFICACION` | varchar(19) | ✓ | NULL | - |
| `PJD_REFERENCIA` | varchar(19) | ✓ | NULL | - |
| `PNNR_PORRETENCION` | decimal(7,2) | ✓ | NULL | - |
| `PNNR_APLICAR` | tinyint(4) | ✓ | NULL | - |
| `PNNR_MONTOMAYORA` | decimal(17,2) | ✓ | NULL | - |
| `PNNR_SUSTRAENDO` | decimal(17,2) | ✓ | NULL | - |
| `PNNR_CLASIFICACION` | varchar(19) | ✓ | NULL | - |
| `PNNR_REFERENCIA` | varchar(19) | ✓ | NULL | - |
| `PJND_PORRETENCION` | decimal(7,2) | ✓ | NULL | - |
| `PJND_APLICAR` | tinyint(4) | ✓ | NULL | - |
| `PJND_MONTOMAYORA` | decimal(17,2) | ✓ | NULL | - |
| `PJND_SUSTRAENDO` | decimal(17,2) | ✓ | NULL | - |
| `PJND_CLASIFICACION` | varchar(19) | ✓ | NULL | - |
| `PJND_REFERENCIA` | varchar(19) | ✓ | NULL | - |

**Índices:**
- `KeyRET01`: `CODRET` (UNIQUE)
- `KeyRET02`: `NOMBRE`

**Constraints:**
- `KeyRET01` (UNIQUE): `CODRET`

---

#### Tabla: `cfttran`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `TIPTRAN` | varchar(10) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `TIPDOC` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyTIP01`: `TIPTRAN` (UNIQUE)

**Constraints:**
- `KeyTIP01` (UNIQUE): `TIPTRAN`

---

#### Tabla: `cfusuari`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODUSER` | varchar(10) | ✗ | - | - |
| `DESCRIP` | varchar(60) | ✓ | NULL | - |
| `CLAVE` | varchar(10) | ✓ | NULL | - |
| `ACCEUSU` | tinyint(4) | ✓ | NULL | - |
| `ACCECON` | tinyint(4) | ✓ | NULL | - |
| `ACCEFOR` | tinyint(4) | ✓ | NULL | - |
| `ACCECIE` | tinyint(4) | ✓ | NULL | - |
| `ACCGAVETA` | tinyint(4) | ✓ | NULL | - |
| `SOLOFAC` | tinyint(4) | ✓ | NULL | - |
| `ACCARC` | tinyint(4) | ✓ | NULL | - |
| `ACCFAC` | tinyint(4) | ✓ | NULL | - |
| `ACCCXC` | tinyint(4) | ✓ | NULL | - |
| `ACCCOM` | tinyint(4) | ✓ | NULL | - |
| `ACCCXP` | tinyint(4) | ✓ | NULL | - |
| `ACCBAN` | tinyint(4) | ✓ | NULL | - |
| `ACCAJU` | tinyint(4) | ✓ | NULL | - |
| `ACTCLIENTE` | tinyint(4) | ✓ | NULL | - |
| `VALCLIENTE` | varchar(25) | ✓ | NULL | - |
| `CREACLIENTE` | tinyint(4) | ✓ | NULL | - |
| `VERESTA` | tinyint(4) | ✓ | NULL | - |
| `VERPRODUCTO` | tinyint(4) | ✓ | NULL | - |
| `REIMPRIMEULT` | tinyint(4) | ✓ | NULL | - |
| `ACTVENDEDOR` | tinyint(4) | ✓ | NULL | - |
| `VALVENDEDOR` | varchar(15) | ✓ | NULL | - |
| `ACTDEPOSITO` | tinyint(4) | ✓ | NULL | - |
| `VALDEPOSITO` | varchar(15) | ✓ | NULL | - |
| `ACTPRECIO` | tinyint(4) | ✓ | NULL | - |
| `VALPRECIO` | tinyint(4) | ✓ | NULL | - |
| `ACTDESCTOPAR` | tinyint(4) | ✓ | NULL | - |
| `ACTAMPLIAR` | tinyint(4) | ✓ | NULL | - |
| `ACTEXISTENCIAS` | tinyint(4) | ✓ | NULL | - |
| `ACTDESCTOGLOBAL` | tinyint(4) | ✓ | NULL | - |
| `ACTCREDITO` | tinyint(4) | ✓ | NULL | - |
| `ACTDIASVENC` | tinyint(4) | ✓ | NULL | - |
| `VALDIASVENC` | tinyint(4) | ✓ | NULL | - |
| `ACTOBSERV` | tinyint(4) | ✓ | NULL | - |
| `ACTESPERA` | tinyint(4) | ✓ | NULL | - |
| `ACTPRECIOSER` | tinyint(4) | ✓ | NULL | - |
| `ACTFACEXI` | tinyint(4) | ✓ | NULL | - |
| `ACTFACCXC` | tinyint(4) | ✓ | NULL | - |
| `ACTNDCXC` | tinyint(4) | ✓ | NULL | - |
| `ACTNCCXC` | tinyint(4) | ✓ | NULL | - |
| `ACTADECXC` | tinyint(4) | ✓ | NULL | - |
| `ACTPAGCXC` | tinyint(4) | ✓ | NULL | - |
| `ACTGIRCXC` | tinyint(4) | ✓ | NULL | - |
| `ACTIMPCXC` | tinyint(4) | ✓ | NULL | - |
| `ACTFACCXP` | tinyint(4) | ✓ | NULL | - |
| `ACTNDCXP` | tinyint(4) | ✓ | NULL | - |
| `ACTNCCXP` | tinyint(4) | ✓ | NULL | - |
| `ACTADECXP` | tinyint(4) | ✓ | NULL | - |
| `ACTPAGCXP` | tinyint(4) | ✓ | NULL | - |
| `ACTGIRCXP` | tinyint(4) | ✓ | NULL | - |
| `ACTIMPCXP` | tinyint(4) | ✓ | NULL | - |
| `ACTNEWPROD` | tinyint(4) | ✓ | NULL | - |
| `ACTDEVVENTAS` | tinyint(4) | ✓ | NULL | - |
| `ACTDEVCOMPRAS` | tinyint(4) | ✓ | NULL | - |
| `ACCREPORTES` | tinyint(4) | ✓ | NULL | - |
| `CLAVEANTERIOR` | varchar(8) | ✓ | NULL | - |
| `VENCE` | tinyint(4) | ✓ | NULL | - |
| `DIASVENCE` | tinyint(4) | ✓ | NULL | - |
| `CONTADORVENCE` | tinyint(4) | ✓ | NULL | - |
| `FECCLAVE` | int(11) | ✓ | NULL | - |
| `ACTIMPFAC` | tinyint(4) | ✓ | NULL | - |
| `MODIFPRECIOS` | tinyint(4) | ✓ | NULL | - |
| `MODIFCOSTOS` | tinyint(4) | ✓ | NULL | - |
| `MODIFEXIS` | tinyint(4) | ✓ | NULL | - |
| `PRECIONE` | tinyint(4) | ✓ | NULL | - |
| `GIRFAC` | tinyint(4) | ✓ | NULL | - |
| `ACCTWIND` | tinyint(4) | ✓ | NULL | - |
| `ACCPRE` | varchar(60) | ✓ | NULL | - |
| `ACCRES` | varchar(60) | ✓ | NULL | - |
| `DEVVENSINFAC` | tinyint(4) | ✓ | NULL | - |
| `DEVVENMAS` | tinyint(4) | ✓ | NULL | - |
| `DEVCOMSINFAC` | tinyint(4) | ✓ | NULL | - |
| `DEVCOMMAS` | tinyint(4) | ✓ | NULL | - |
| `ACCCONSULTAS` | tinyint(4) | ✓ | NULL | - |
| `ACCCONSOLIDAR` | tinyint(4) | ✓ | NULL | - |
| `MUESTRATIPS` | tinyint(4) | ✓ | NULL | - |
| `ADVEXISTENCIAS` | tinyint(4) | ✓ | NULL | - |
| `MUESTRARESUMEN` | tinyint(4) | ✓ | NULL | - |
| `VERPRECIOSCONIVA` | tinyint(4) | ✓ | NULL | - |
| `CAMBIARPRECIO` | tinyint(4) | ✓ | NULL | - |
| `CAMBIARDEPOSITO` | tinyint(4) | ✓ | NULL | - |
| `MAXMIN` | tinyint(4) | ✓ | NULL | - |
| `DETALLEINFO` | tinyint(4) | ✓ | NULL | - |
| `ACTDEPOSITOCOM` | tinyint(4) | ✓ | NULL | - |
| `VALDEPOSITOCOM` | varchar(15) | ✓ | NULL | - |
| `AGREGARBAN` | tinyint(4) | ✓ | NULL | - |
| `MODIFICARBAN` | tinyint(4) | ✓ | NULL | - |
| `ELIMINARBAN` | tinyint(4) | ✓ | NULL | - |
| `ANULARBAN` | tinyint(4) | ✓ | NULL | - |
| `PREGUNTARTOTAL` | tinyint(4) | ✓ | NULL | - |
| `BUSQUEDAS` | tinyint(4) | ✓ | NULL | - |
| `VALCOBRADOR` | varchar(15) | ✓ | NULL | - |
| `ACCCAJA` | tinyint(4) | ✓ | NULL | - |
| `ELIMINACAJA` | tinyint(4) | ✓ | NULL | - |
| `GENERADEP` | tinyint(4) | ✓ | NULL | - |
| `FACPRE` | tinyint(4) | ✓ | NULL | - |
| `FACPED` | tinyint(4) | ✓ | NULL | - |
| `FACESP` | tinyint(4) | ✓ | NULL | - |
| `FACNE` | tinyint(4) | ✓ | NULL | - |
| `FACFAC` | tinyint(4) | ✓ | NULL | - |
| `FACINFO` | tinyint(4) | ✓ | NULL | - |
| `FACADD` | tinyint(4) | ✓ | NULL | - |
| `FACPUT` | tinyint(4) | ✓ | NULL | - |
| `FACDEL` | tinyint(4) | ✓ | NULL | - |
| `PRODEL` | tinyint(4) | ✓ | NULL | - |
| `ACTIVARTELEFONOS` | tinyint(4) | ✓ | NULL | - |
| `HCMACCCONFIGURAR` | tinyint(4) | ✓ | NULL | - |
| `HCMACCCOMUNES` | tinyint(4) | ✓ | NULL | - |
| `HCMACCFACPLA` | tinyint(4) | ✓ | NULL | - |
| `HCMACCCONTRATOS` | tinyint(4) | ✓ | NULL | - |
| `HCMACCFACTURAR` | tinyint(4) | ✓ | NULL | - |
| `HCMACCREPORTES` | tinyint(4) | ✓ | NULL | - |
| `HCMACCATENCIONES` | tinyint(4) | ✓ | NULL | - |
| `HCMCARTAAVAL` | tinyint(4) | ✓ | NULL | - |
| `SERCITAS` | tinyint(4) | ✓ | NULL | - |
| `SERHISTORIAS` | tinyint(4) | ✓ | NULL | - |
| `SERFACTURA` | tinyint(4) | ✓ | NULL | - |
| `SERPRESUP` | tinyint(4) | ✓ | NULL | - |
| `SERDEVFAC` | tinyint(4) | ✓ | NULL | - |
| `CARGACLIRAP` | tinyint(4) | ✓ | NULL | - |
| `PVPCARGACLIRAP` | tinyint(4) | ✓ | NULL | - |
| `ACTUALIZACAJA` | tinyint(4) | ✓ | NULL | - |
| `OBSERVACIONFAC` | tinyint(4) | ✓ | NULL | - |
| `MODIFICAVCTOCXC` | tinyint(4) | ✓ | NULL | - |
| `MODIFICAVCTOCXP` | tinyint(4) | ✓ | NULL | - |
| `VALNIVEL1` | varchar(19) | ✓ | NULL | - |
| `VALNIVEL2` | varchar(19) | ✓ | NULL | - |
| `VALNIVEL3` | varchar(19) | ✓ | NULL | - |
| `CANMAXITEM` | tinyint(4) | ✓ | NULL | - |
| `PORMAXDESPAR` | decimal(5,2) | ✓ | NULL | - |
| `PORMAXDESGLO` | decimal(5,2) | ✓ | NULL | - |
| `MODIFDESCXC` | tinyint(4) | ✓ | NULL | - |
| `MODIFDESCXP` | tinyint(4) | ✓ | NULL | - |
| `INDICARVENDEDOR` | tinyint(4) | ✓ | NULL | - |
| `ACTMOVCAJA` | tinyint(4) | ✓ | NULL | - |
| `ACTMOVCAJAFAC` | tinyint(4) | ✓ | NULL | - |
| `VENTAMENOS` | tinyint(4) | ✓ | NULL | - |
| `VENPORDET` | tinyint(4) | ✓ | NULL | - |
| `TRANINVTRASLADOS` | tinyint(4) | ✓ | NULL | - |
| `TRANINVCAR` | tinyint(4) | ✓ | NULL | - |
| `TRANINVDES` | tinyint(4) | ✓ | NULL | - |
| `TRANINVCAMBIOPVP` | tinyint(4) | ✓ | NULL | - |
| `TRANINVIMPCARDES` | tinyint(4) | ✓ | NULL | - |
| `FACPRESUPUESTO` | tinyint(4) | ✓ | NULL | - |
| `FACPEDIDOSCLIENTE` | tinyint(4) | ✓ | NULL | - |
| `FACNECLI` | tinyint(4) | ✓ | NULL | - |
| `FACFACTURACION` | tinyint(4) | ✓ | NULL | - |
| `FACREIMPFAC` | tinyint(4) | ✓ | NULL | - |
| `FACREIMPNE` | tinyint(4) | ✓ | NULL | - |
| `ACTPVPIVA` | tinyint(4) | ✓ | NULL | - |
| `VENTAMENOSPVP` | tinyint(4) | ✓ | NULL | - |
| `ACCIONPRESUPUESTO` | tinyint(4) | ✓ | NULL | - |
| `MODIFFEC` | tinyint(4) | ✓ | NULL | - |
| `VERCOSTOINFOVENT` | tinyint(4) | ✓ | NULL | - |
| `VERCIERREDIARIO` | tinyint(4) | ✓ | NULL | - |
| `CAMBIAFECCIERRED` | tinyint(4) | ✓ | NULL | - |
| `COTIZAENSOLOFACTURA` | tinyint(4) | ✓ | NULL | - |
| `USALECTORACODIGO` | tinyint(4) | ✓ | NULL | - |
| `CAMPOADDCLIOBLIGA` | tinyint(4) | ✓ | NULL | - |
| `ESTADISENINFOPROD` | tinyint(4) | ✓ | NULL | - |
| `CLIRAPCODZONA` | varchar(4) | ✓ | NULL | - |
| `CLIRAPPERCREDIT` | tinyint(4) | ✓ | NULL | - |
| `CLIRAPMTOCREDI` | decimal(15,2) | ✓ | NULL | - |
| `CLIRAPDIASCRED` | int(11) | ✓ | NULL | - |
| `CLIRAPTIPOCLIENT` | varchar(25) | ✓ | NULL | - |
| `USALECTORACODIGOCOMP` | tinyint(4) | ✓ | NULL | - |
| `ESTADISENINFOPRODCOMP` | tinyint(4) | ✓ | NULL | - |
| `USAFINANCIAMCXP` | tinyint(4) | ✓ | NULL | - |
| `ADVERTIRVENTAFACVENCIDAS` | tinyint(4) | ✓ | NULL | - |
| `PERMITEFACCONVENCIDAS` | tinyint(4) | ✓ | NULL | - |
| `USAOBSERVACOMPRAS` | tinyint(4) | ✓ | NULL | - |
| `ZOMMRPTDEFAULT` | int(11) | ✓ | NULL | - |
| `ALLPVP` | tinyint(4) | ✓ | NULL | - |
| `ACC_DEV_NE_VEN` | tinyint(4) | ✓ | NULL | - |
| `ACC_SOL_PRE_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_ODC_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_NE_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_DEV_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_DEV_NE_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_IMP_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_IMP_NE_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_IMP_ETIQ_COM` | tinyint(4) | ✓ | NULL | - |
| `ACC_TOTALCORTO_FAC` | tinyint(4) | ✓ | NULL | - |
| `ACC_SMS` | tinyint(4) | ✓ | NULL | - |
| `USUARIO_SMS` | varchar(32) | ✓ | NULL | - |
| `CLAVE_SMS` | varchar(32) | ✓ | NULL | - |
| `RAP_COMPRAS` | tinyint(4) | ✓ | NULL | - |
| `RAP_VENTAS` | tinyint(4) | ✓ | NULL | - |
| `AJU_VENTAS` | tinyint(4) | ✓ | NULL | - |
| `ACCADMMAS` | tinyint(4) | ✓ | NULL | - |
| `ACCNOMMAS` | tinyint(4) | ✓ | NULL | - |
| `NOMBRECAMPOSINO` | varchar(19) | ✓ | NULL | - |
| `NOMBRECAMPO1` | varchar(19) | ✓ | NULL | - |
| `NOMBRECAMPO2` | varchar(19) | ✓ | NULL | - |
| `FACTIPPOS` | tinyint(4) | ✓ | NULL | - |
| `PERSONALES_SMS` | tinyint(4) | ✓ | NULL | - |
| `ACTPVPIVACOM` | tinyint(4) | ✓ | NULL | - |
| `ACTPOS800600` | tinyint(4) | ✓ | NULL | - |
| `PUBLICOPRIV` | varchar(19) | ✓ | 'Basico' | - |
| `VERHISTORIAS` | tinyint(4) | ✓ | NULL | - |
| `ACCMODULOESPEC` | tinyint(4) | ✓ | NULL | - |
| `ESPECIALIDAD_ME` | varchar(40) | ✓ | NULL | - |
| `TIPODECITA` | tinyint(4) | ✓ | NULL | - |
| `ACCCONTAB` | tinyint(4) | ✓ | NULL | - |
| `CANAUTOMAT` | tinyint(4) | ✓ | NULL | - |
| `FOTO` | varchar(80) | ✓ | NULL | - |
| `SITAFINUEVO` | tinyint(4) | ✓ | NULL | - |
| `SITAFIACTIVO` | tinyint(4) | ✓ | NULL | - |
| `SITAFIINACTIVO` | tinyint(4) | ✓ | NULL | - |
| `SITAFIEXO` | tinyint(4) | ✓ | NULL | - |
| `MODIFICARPRXPAGO` | tinyint(4) | ✓ | NULL | - |
| `DSCTOIVA` | tinyint(4) | ✓ | NULL | - |
| `ACCBANCOS` | tinyint(4) | ✓ | NULL | - |
| `ACCPROVEEDORES` | tinyint(4) | ✓ | NULL | - |
| `ACCCLIENTES` | tinyint(4) | ✓ | NULL | - |
| `ACCPRODUCTOS` | tinyint(4) | ✓ | NULL | - |
| `ACTIVARCOMORT1` | tinyint(4) | ✓ | NULL | - |
| `ACTIVARCOMORT2` | tinyint(4) | ✓ | NULL | - |
| `USARESTAURANT` | tinyint(4) | ✓ | NULL | - |
| `USAAREA01` | tinyint(4) | ✓ | NULL | - |
| `USAAREA02` | tinyint(4) | ✓ | NULL | - |
| `USAAREA03` | tinyint(4) | ✓ | NULL | - |
| `USAAREA04` | tinyint(4) | ✓ | NULL | - |
| `USACONTROLCOMANDAS` | tinyint(4) | ✓ | NULL | - |
| `USACONFIGURACIONESPACIOS` | tinyint(4) | ✓ | NULL | - |
| `USASERVICIOMESA` | tinyint(4) | ✓ | NULL | - |
| `USACOMANDAS` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeySec01`: `CODUSER` (UNIQUE)
- `KeySec02`: `DESCRIP`

**Constraints:**
- `KeySec01` (UNIQUE): `CODUSER`

---

#### Tabla: `cfusubas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `TIPOMODULO` | varchar(20) | ✗ | - | - |
| `NROSUSCRIPCION` | int(11) | ✗ | - | - |
| `EVENTOSUSCRIPCION` | varchar(60) | ✓ | NULL | - |
| `POR_MAS_MENOS` | tinyint(4) | ✓ | NULL | - |
| `MONTOAVALIDAR` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `SECB_KEYSECB01`: `TIPOMODULO`, `NROSUSCRIPCION` (UNIQUE)

**Constraints:**
- `SECB_KEYSECB01` (UNIQUE): `TIPOMODULO`, `NROSUSCRIPCION`

---

#### Tabla: `cfusudet`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODUSER` | varchar(10) | ✗ | - | - |
| `TIPOMODULO` | varchar(20) | ✗ | - | - |
| `NROSUSCRIPCION` | int(11) | ✗ | - | - |
| `EVENTOSUSCRIPCION` | varchar(60) | ✓ | NULL | - |
| `POR_MAS_MENOS` | tinyint(4) | ✓ | NULL | - |
| `MONTOAVALIDAR` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `SECD_KEYSECD01`: `CODUSER`, `TIPOMODULO`, `NROSUSCRIPCION` (UNIQUE)
- `SECD_KEYSECD02`: `TIPOMODULO`, `NROSUSCRIPCION`, `POR_MAS_MENOS`

**Constraints:**
- `SECD_KEYSECD01` (UNIQUE): `CODUSER`, `TIPOMODULO`, `NROSUSCRIPCION`

---

#### Tabla: `cfusunot`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODUSER` | varchar(10) | ✗ | - | - |
| `DESCRIP` | varchar(60) | ✓ | NULL | - |
| `CLAVE` | varchar(10) | ✓ | NULL | - |
| `CORREOUSU` | varchar(60) | ✓ | NULL | - |
| `TELEFONOUSU` | varchar(60) | ✓ | NULL | - |
| `MEDIA_SMS` | tinyint(4) | ✓ | NULL | - |
| `MEDIA_EMAIL` | tinyint(4) | ✓ | NULL | - |
| `MEDIA_IPHONE` | tinyint(4) | ✓ | NULL | - |
| `NROREGISTRO` | int(11) | ✓ | NULL | - |

**Índices:**
- `SECN_KEYSECN01`: `CODUSER` (UNIQUE)
- `SECN_KEYSECN02`: `DESCRIP`

**Constraints:**
- `SECN_KEYSECN01` (UNIQUE): `CODUSER`

---

#### Tabla: `cfvended`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODVEN` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(40) | ✓ | NULL | - |
| `DIRECC1` | varchar(60) | ✓ | NULL | - |
| `DIRECC2` | varchar(60) | ✓ | NULL | - |
| `NUMTEL` | varchar(40) | ✓ | NULL | - |
| `PORVENBAJO` | decimal(5,2) | ✓ | NULL | - |
| `PORVENP1` | decimal(5,2) | ✓ | NULL | - |
| `PORVENP2` | decimal(5,2) | ✓ | NULL | - |
| `PORVENP3` | decimal(5,2) | ✓ | NULL | - |
| `PORCOBP1` | decimal(5,2) | ✓ | NULL | - |
| `PORCOBP2` | decimal(5,2) | ✓ | NULL | - |
| `PORCOBP3` | decimal(5,2) | ✓ | NULL | - |
| `PORVENSER` | decimal(5,2) | ✓ | NULL | - |
| `PORCOBSER` | decimal(5,2) | ✓ | NULL | - |
| `PORCOBBAJO` | decimal(5,2) | ✓ | NULL | - |
| `PORVENGEN` | decimal(5,2) | ✓ | NULL | - |
| `PORCOBGEN` | decimal(5,2) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |
| `NUMFAX` | varchar(40) | ✓ | NULL | - |
| `DIRCORREO` | varchar(100) | ✓ | NULL | - |
| `CUENTACON` | varchar(22) | ✓ | NULL | - |
| `CUENTATER` | varchar(22) | ✓ | NULL | - |
| `USATABCOBROS` | tinyint(4) | ✓ | NULL | - |
| `TIPOCALCULOCOBRO` | varchar(15) | ✓ | NULL | - |
| `TCR1D` | decimal(15,2) | ✓ | NULL | - |
| `TCR1H` | decimal(15,2) | ✓ | NULL | - |
| `TCR1CAL` | decimal(15,2) | ✓ | NULL | - |
| `TCR2D` | decimal(15,2) | ✓ | NULL | - |
| `TCR2H` | decimal(15,2) | ✓ | NULL | - |
| `TCR2CAL` | decimal(15,2) | ✓ | NULL | - |
| `TCR3D` | decimal(15,2) | ✓ | NULL | - |
| `TCR3H` | decimal(15,2) | ✓ | NULL | - |
| `TCR3CAL` | decimal(15,2) | ✓ | NULL | - |
| `TCR4D` | decimal(15,2) | ✓ | NULL | - |
| `TCR4H` | decimal(15,2) | ✓ | NULL | - |
| `TCR4CAL` | decimal(15,2) | ✓ | NULL | - |
| `TCR5D` | decimal(15,2) | ✓ | NULL | - |
| `TCR5H` | decimal(15,2) | ✓ | NULL | - |
| `TCR5CAL` | decimal(15,2) | ✓ | NULL | - |
| `USATABLAVENTAS` | tinyint(4) | ✓ | NULL | - |
| `TIPOCALCULOVENTA` | varchar(15) | ✓ | NULL | - |
| `TVR1D` | decimal(15,2) | ✓ | NULL | - |
| `TVR1H` | decimal(15,2) | ✓ | NULL | - |
| `TVR1CAL` | decimal(17,2) | ✓ | NULL | - |
| `TVR2D` | decimal(15,2) | ✓ | NULL | - |
| `TVR2H` | decimal(15,2) | ✓ | NULL | - |
| `TVR2CAL` | decimal(17,2) | ✓ | NULL | - |
| `TVR3D` | decimal(15,2) | ✓ | NULL | - |
| `TVR3H` | decimal(15,2) | ✓ | NULL | - |
| `TVR3CAL` | decimal(15,2) | ✓ | NULL | - |
| `TVR4D` | decimal(15,2) | ✓ | NULL | - |
| `TVR4H` | decimal(15,2) | ✓ | NULL | - |
| `TVR4CAL` | decimal(15,2) | ✓ | NULL | - |
| `TVR5D` | decimal(15,2) | ✓ | NULL | - |
| `TVR5H` | decimal(15,2) | ✓ | NULL | - |
| `TVR5CAL` | decimal(15,2) | ✓ | NULL | - |
| `NOMBREFORMATOFAC` | varchar(254) | ✓ | NULL | - |
| `FOTO` | varchar(80) | ✓ | NULL | - |
| `CLAVE` | varchar(64) | ✓ | NULL | - |
| `ESSUPERVISORDEMESAS` | tinyint(4) | ✓ | NULL | - |
| `ESJEFEDECOCINA` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyVen01`: `CODVEN` (UNIQUE)
- `KeyVen02`: `NOMBRE`

**Constraints:**
- `KeyVen01` (UNIQUE): `CODVEN`

---

#### Tabla: `cfzona`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODZON` | varchar(4) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |

**Índices:**
- `KeyZON01`: `CODZON` (UNIQUE)

**Constraints:**
- `KeyZON01` (UNIQUE): `CODZON`

---

#### Tabla: `cierredi`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IDENTIFICADOR` | varchar(35) | ✗ | - | - |
| `TIPTRAN` | varchar(10) | ✓ | NULL | - |
| `FECHA` | int(11) | ✓ | NULL | - |
| `NUMDOC` | decimal(17,0) | ✓ | NULL | - |
| `TOTEFECTIVO` | decimal(17,4) | ✓ | NULL | - |
| `TOTALDEBITO` | decimal(17,4) | ✓ | NULL | - |
| `TOTALCHEQUE` | decimal(17,4) | ✓ | NULL | - |
| `TOTALCREDITO` | decimal(17,4) | ✓ | NULL | - |
| `TOTALOTRO` | decimal(17,4) | ✓ | NULL | - |
| `TIPOMOV` | varchar(2) | ✓ | NULL | - |
| `MONTOMOV` | decimal(17,4) | ✓ | NULL | - |
| `LSTPRODUCTOS` | varchar(1999) | ✓ | NULL | - |

**Índices:**
- `KeyTCD01`: `TIPTRAN`
- `KeyTCD02`: `FECHA`
- `KeyTCD03`: `IDENTIFICADOR` (UNIQUE)

**Constraints:**
- `KeyTCD03` (UNIQUE): `IDENTIFICADOR`

---

#### Tabla: `cjdetall`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CODCAJA` | varchar(15) | ✓ | NULL | - |
| `NUMREF` | varchar(40) | ✓ | NULL | - |
| `FECEMIS` | int(11) | ✓ | NULL | - |
| `FECEMISS` | varchar(10) | ✓ | NULL | - |
| `MONTOCOBRADO` | decimal(17,2) | ✓ | NULL | - |
| `TIPOCOBRO` | tinyint(4) | ✓ | NULL | - |
| `NUMCHETAR` | varchar(20) | ✓ | NULL | - |
| `CODBANCO` | varchar(15) | ✓ | NULL | - |
| `CODTAR` | varchar(15) | ✓ | NULL | - |
| `CODBANCODEP` | varchar(15) | ✓ | NULL | - |
| `REFERENDEP` | varchar(20) | ✓ | NULL | - |
| `MARCADEP` | tinyint(4) | ✓ | NULL | - |
| `DEPOSITADO` | tinyint(4) | ✓ | NULL | - |
| `OTRAPLAZA` | tinyint(4) | ✓ | NULL | - |
| `HORA` | int(11) | ✓ | NULL | - |
| `TIPTRAN` | varchar(10) | ✓ | NULL | - |
| `NUMDOC` | varchar(40) | ✓ | NULL | - |
| `CODIGO` | varchar(25) | ✓ | NULL | - |
| `DESCRIP1` | varchar(60) | ✓ | NULL | - |
| `ESTADOCAJA` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyCAJM01`: `CONTROL` (UNIQUE)
- `KeyCAJM02`: `CODCAJA`, `TIPOCOBRO`, `FECEMIS`
- `KeyCAJM03`: `CODCAJA`, `FECEMIS`

**Constraints:**
- `KeyCAJM01` (UNIQUE): `CONTROL`

---

#### Tabla: `cjheader`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODCAJA` | varchar(15) | ✗ | - | - |
| `MONTOEFE` | decimal(17,2) | ✓ | NULL | - |
| `FECHACORTE` | int(11) | ✓ | NULL | - |
| `HORA` | int(11) | ✓ | NULL | - |

**Índices:**
- `KeyCaj01`: `CODCAJA` (UNIQUE)

**Constraints:**
- `KeyCaj01` (UNIQUE): `CODCAJA`

---

#### Tabla: `clientescr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `Tipo_cedula` | varchar(2) | ✓ | '01' | - |
| `Cedula` | varchar(20) | ✓ | NULL | - |
| `Direccion` | varchar(250) | ✓ | NULL | - |
| `Provincia` | varchar(1) | ✓ | '1' | - |
| `Canton` | varchar(2) | ✓ | '1' | - |
| `Distrito` | varchar(2) | ✓ | '1' | - |
| `Telefono` | varchar(20) | ✓ | NULL | - |
| `Email` | varchar(160) | ✓ | NULL | - |
| `Tipo_venta` | varchar(2) | ✓ | NULL | - |
| `Tipo_doc_exoneracion` | varchar(2) | ✓ | NULL | - |
| `Nro_doc_exoneracion` | varchar(40) | ✓ | NULL | - |
| `Nombre_institucion` | varchar(160) | ✓ | NULL | - |
| `Fecha_doc_exoneracion` | varchar(160) | ✓ | '1900-01-01 00:00:00' | - |
| `Porcentaje_exoneracion` | int(11) | ✓ | 0 | - |
| `Email_adicional_1` | varchar(160) | ✓ | NULL | - |
| `Email_adicional_2` | varchar(160) | ✓ | NULL | - |
| `Email_adicional_3` | varchar(160) | ✓ | NULL | - |
| `Email_adicional_4` | varchar(160) | ✓ | NULL | - |
| `Impuesto` | varchar(2) | ✓ | NULL | - |

---

#### Tabla: `cmpadcli`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IDTABLAADICIONAL` | varchar(29) | ✗ | - | - |
| `CODIGO` | varchar(25) | ✓ | NULL | - |
| `STRING01` | varchar(40) | ✓ | NULL | - |
| `STRING02` | varchar(40) | ✓ | NULL | - |
| `STRING03` | varchar(40) | ✓ | NULL | - |
| `STRING04` | varchar(40) | ✓ | NULL | - |
| `STRING05` | varchar(40) | ✓ | NULL | - |
| `FECHA01` | int(11) | ✓ | NULL | - |
| `FECHA02` | int(11) | ✓ | NULL | - |
| `NUMERO01` | decimal(15,2) | ✓ | NULL | - |
| `NUMERO02` | decimal(15,2) | ✓ | NULL | - |
| `FECULTFACTURA` | int(11) | ✓ | NULL | - |
| `NUMULTDOC` | varchar(10) | ✓ | NULL | - |
| `STRING06` | varchar(40) | ✓ | NULL | - |

**Índices:**
- `KeyCad01`: `IDTABLAADICIONAL` (UNIQUE)
- `KeyCad02`: `CODIGO`
- `KeyCad03`: `STRING01`

**Constraints:**
- `KeyCad01` (UNIQUE): `IDTABLAADICIONAL`

---

#### Tabla: `codubicacioncr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `ID` | int(11) | ✗ | - | - |
| `PROVINCIA_ID` | varchar(2) | ✓ | NULL | - |
| `PROVINCIA` | varchar(25) | ✓ | NULL | - |
| `CANTON_ID` | varchar(2) | ✓ | NULL | - |
| `CANTON` | varchar(25) | ✓ | NULL | - |
| `DISTRITO_ID` | varchar(2) | ✓ | NULL | - |
| `DISTRITO` | varchar(25) | ✓ | NULL | - |

**Índices:**
- `AFCO_KEYAFCO01`: `ID` (UNIQUE)
- `AFCO_KEYAFCO02`: `PROVINCIA`, `CANTON`, `DISTRITO`

**Constraints:**
- `AFCO_KEYAFCO01` (UNIQUE): `ID`

---

#### Tabla: `comandasrestaurante`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IDCOMANDA` | varchar(15) | ✗ | - | - |
| `IdGrupoComandas` | varchar(15) | ✗ | - | - |
| `IDMESA` | varchar(15) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✗ | - | - |
| `DETALLEPRODUCTO` | varchar(125) | ✓ | NULL | - |
| `NOTASPRODUCTO` | varchar(125) | ✓ | NULL | - |
| `ESTADO` | tinyint(4) | ✓ | NULL | - |
| `ComandaFacturada` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `COMANDAS_FKCOMANDA02`: `IDMESA`, `IDCOMANDA` (UNIQUE)
- `COMANDAS_FKCOMANDA03`: `CODPRO`, `IDCOMANDA` (UNIQUE)
- `COMANDAS_PKCOMANDA01`: `IDCOMANDA` (UNIQUE)

**Constraints:**
- `COMANDAS_PKCOMANDA01` (UNIQUE): `IDCOMANDA`
- `COMANDAS_FKCOMANDA02` (UNIQUE): `IDMESA`, `IDCOMANDA`
- `COMANDAS_FKCOMANDA03` (UNIQUE): `CODPRO`, `IDCOMANDA`

---

#### Tabla: `configuracioncr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `Cedula_Fisica` | varchar(2) | ✓ | '01' | - |
| `Cedula_Juridica` | varchar(2) | ✓ | '02' | - |
| `DIMEX` | varchar(2) | ✓ | '03' | - |
| `NITE` | varchar(2) | ✓ | '04' | - |
| `Pasaporte` | varchar(2) | ✓ | '99' | - |
| `Venta_Normal` | varchar(2) | ✓ | '01' | - |
| `Tiquete_Electronico` | varchar(2) | ✓ | '02' | - |
| `Factura_Exportacion` | varchar(2) | ✓ | '03' | - |
| `Compras_Autorizadas` | varchar(2) | ✓ | '01' | - |
| `Ventas_Exentas_Diplomaticos` | varchar(2) | ✓ | '02' | - |
| `Autorizado_Por_Ley` | varchar(2) | ✓ | '03' | - |
| `Exenciones_Hacienda` | varchar(2) | ✓ | '04' | - |
| `Transitorio_V` | varchar(2) | ✓ | '05' | - |
| `Transitorio_IX` | varchar(2) | ✓ | '06' | - |
| `Transitorio_XVII` | varchar(2) | ✓ | '07' | - |
| `Otros_Doc_Exoneracion` | varchar(2) | ✓ | '99' | - |
| `Contribucion_Parafiscal` | varchar(2) | ✓ | '01' | - |
| `Timbre_Cruz_Roja` | varchar(2) | ✓ | '02' | - |
| `Timbre_Cuerpo_Bomberos` | varchar(2) | ✓ | '03' | - |
| `Cobro_De_Tercero` | varchar(2) | ✓ | '04' | - |
| `Costo_Exportacion` | varchar(2) | ✓ | '05' | - |
| `Impuesto_Servicio_10` | varchar(2) | ✓ | '06' | - |
| `Timbre_Colegios_Profesionales` | varchar(2) | ✓ | '07' | - |
| `Otros_Cargos` | varchar(2) | ✓ | '99' | - |
| `Efectivo` | varchar(2) | ✓ | '01' | - |
| `Tarjeta` | varchar(2) | ✓ | '02' | - |
| `Cheque` | varchar(2) | ✓ | '03' | - |
| `Transferencia` | varchar(2) | ✓ | '04' | - |
| `Recaudado` | varchar(2) | ✓ | '05' | - |
| `Otros_Instrumentos` | varchar(2) | ✓ | '99' | - |
| `Impuesto_Valor_Agregado` | varchar(2) | ✓ | '01' | - |
| `Impuesto_Selectivo_Consumo` | varchar(2) | ✓ | '02' | - |
| `Impuesto_Combustibles` | varchar(2) | ✓ | '03' | - |
| `Impuesto_Bebidas_Alcoholicas` | varchar(2) | ✓ | '04' | - |
| `Impuesto_Bebidas_No_Alcoholicas` | varchar(2) | ✓ | '05' | - |
| `Impuesto_Tabaco` | varchar(2) | ✓ | '06' | - |
| `IVA` | varchar(2) | ✓ | '07' | - |
| `IVA_Regimen_Bienes_Usados` | varchar(2) | ✓ | '08' | - |
| `Impuesto_Cemento` | varchar(2) | ✓ | '12' | - |
| `Otros_Impuestos` | varchar(2) | ✓ | '99' | - |

---

#### Tabla: `dcamplia`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `FECHORA` | char(20) | ✗ | - | - |
| `DESAPLIADA` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA2` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA3` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA4` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA5` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA6` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA7` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA8` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA9` | varchar(80) | ✓ | NULL | - |
| `DESAPLIADA10` | varchar(80) | ✓ | NULL | - |

**Índices:**
- `KeyAmp01`: `CONTROL`, `FECHORA` (UNIQUE)

**Constraints:**
- `KeyAmp01` (UNIQUE): `CONTROL`, `FECHORA`

---

#### Tabla: `dcauxili`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `NROSNE` | varchar(255) | ✓ | NULL | - |

**Índices:**
- `KeyCPA01`: `CONTROL` (UNIQUE)

**Constraints:**
- `KeyCPA01` (UNIQUE): `CONTROL`

---

#### Tabla: `dcdetall`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✓ | NULL | - |
| `CANTIDAD` | decimal(17,3) | ✓ | NULL | - |
| `PRECOSUNI` | decimal(17,2) | ✓ | NULL | - |
| `COSTOACT` | decimal(17,2) | ✓ | NULL | - |
| `COSTOPRO` | decimal(17,2) | ✓ | NULL | - |
| `IMPPOR` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIMP` | decimal(17,2) | ✓ | NULL | - |
| `TOTAL` | decimal(17,2) | ✓ | NULL | - |
| `DESCRIP1` | varchar(60) | ✓ | NULL | - |
| `TIPTRAN` | varchar(10) | ✓ | NULL | - |
| `FECEMIS` | int(11) | ✓ | NULL | - |
| `FECEMISS` | varchar(10) | ✓ | NULL | - |
| `PRECIO1` | decimal(17,2) | ✓ | NULL | - |
| `UTILPRECIO1` | decimal(7,2) | ✓ | NULL | - |
| `PRECIO2` | decimal(17,2) | ✓ | NULL | - |
| `UTILPRECIO2` | decimal(7,2) | ✓ | NULL | - |
| `PRECIO3` | decimal(17,2) | ✓ | NULL | - |
| `UTILPRECIO3` | decimal(7,2) | ✓ | NULL | - |
| `MONTOCOS` | decimal(17,2) | ✓ | NULL | - |
| `TIPINV` | tinyint(4) | ✓ | NULL | - |
| `FACCAM1` | decimal(7,2) | ✓ | NULL | - |
| `VALFOB1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFLE1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSEG1` | decimal(17,2) | ✓ | NULL | - |
| `VALORCIF1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOARA1` | decimal(17,2) | ✓ | NULL | - |
| `COSTONAC1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOADU1` | decimal(17,2) | ✓ | NULL | - |
| `PAGOCOM1` | decimal(17,2) | ✓ | NULL | - |
| `GASTOADU1` | decimal(17,2) | ✓ | NULL | - |
| `OTROGAS1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFIN1` | decimal(17,2) | ✓ | NULL | - |
| `NUMPLANILLA` | varchar(30) | ✓ | NULL | - |
| `FACCAM2` | decimal(7,2) | ✓ | NULL | - |
| `VALFOB2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFLE2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSEG2` | decimal(17,2) | ✓ | NULL | - |
| `VALORCIF2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOARA2` | decimal(17,2) | ✓ | NULL | - |
| `COSTONAC2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOADU2` | decimal(17,2) | ✓ | NULL | - |
| `PAGOCOM2` | decimal(17,2) | ✓ | NULL | - |
| `GASTOADU2` | decimal(17,2) | ✓ | NULL | - |
| `OTROGAS2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFIN2` | decimal(17,2) | ✓ | NULL | - |
| `PRECIOE1` | decimal(17,2) | ✓ | NULL | - |
| `PRECIOE2` | decimal(17,2) | ✓ | NULL | - |
| `PRECIOE3` | decimal(17,2) | ✓ | NULL | - |
| `TIPODET` | tinyint(4) | ✓ | NULL | - |
| `TIPPRO` | tinyint(4) | ✓ | NULL | - |
| `TIPREG` | tinyint(4) | ✓ | NULL | - |
| `CODIGO` | varchar(25) | ✓ | NULL | - |
| `COMISVEN` | decimal(17,2) | ✓ | NULL | - |
| `COMISCOB` | decimal(17,2) | ✓ | NULL | - |
| `COMISTIP` | tinyint(4) | ✓ | NULL | - |
| `CODALREC` | varchar(3) | ✓ | NULL | - |
| `CODALENT` | varchar(3) | ✓ | NULL | - |
| `FECHORA` | char(20) | ✗ | - | - |
| `PORDES` | decimal(7,2) | ✓ | NULL | - |
| `MONTODESCUENTO` | decimal(17,2) | ✓ | NULL | - |
| `FHIMPORTAR` | varchar(19) | ✓ | NULL | - |
| `COMPONENTE` | tinyint(4) | ✓ | NULL | - |
| `FHPRODBASE` | varchar(19) | ✓ | NULL | - |
| `CODSER` | varchar(15) | ✓ | NULL | - |
| `PORCOMISION` | decimal(5,2) | ✓ | NULL | - |
| `MONTOCOMISION` | decimal(17,2) | ✓ | NULL | - |
| `DEVUELTA` | tinyint(4) | ✓ | NULL | - |
| `CANTIDADDEV` | decimal(17,2) | ✓ | NULL | - |
| `ORIGEN` | tinyint(4) | ✓ | NULL | - |
| `PRECIO` | tinyint(4) | ✓ | NULL | - |
| `FACTORCAMBIO` | decimal(7,2) | ✓ | NULL | - |
| `SIGNOMONEDA` | varchar(15) | ✓ | NULL | - |
| `IMPPOR2` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIMP2` | decimal(17,2) | ✓ | NULL | - |
| `IMPPOR3` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIMP3` | decimal(17,2) | ✓ | NULL | - |
| `PROCESADO` | tinyint(4) | ✓ | NULL | - |
| `CODIGODEP` | varchar(15) | ✓ | NULL | - |
| `GRUPOINV` | varchar(19) | ✓ | NULL | - |
| `CONLINEA` | tinyint(4) | ✓ | NULL | - |
| `NUMCONTRATO` | varchar(20) | ✓ | NULL | - |
| `NUMTELEFONO` | varchar(20) | ✓ | NULL | - |
| `CODVEN` | varchar(15) | ✓ | NULL | - |
| `PORRETTAR` | decimal(7,2) | ✓ | NULL | - |
| `MONTORETTAR` | decimal(17,2) | ✓ | NULL | - |
| `MESVENC` | int(11) | ✓ | NULL | - |
| `FECHAVENCE` | int(11) | ✓ | NULL | - |
| `LINEAOINV` | varchar(19) | ✓ | NULL | - |
| `CODFABRICANTE` | varchar(19) | ✓ | NULL | - |
| `CENTROCOSTO` | varchar(60) | ✓ | NULL | - |
| `NROSNEDET` | varchar(20) | ✓ | NULL | - |
| `NOMBRE` | varchar(40) | ✓ | NULL | - |
| `PORCOMISDETAIL` | decimal(13,2) | ✓ | NULL | - |
| `MTOCOMISDETAIL` | decimal(13,2) | ✓ | NULL | - |
| `PORDESGLO` | decimal(7,2) | ✓ | NULL | - |
| `MONTODESCUENTOGLO` | decimal(17,2) | ✓ | NULL | - |
| `CANTIDADFAC` | decimal(17,2) | ✓ | NULL | - |
| `PORREC` | decimal(7,2) | ✓ | NULL | - |
| `MONTORECARGA` | decimal(17,2) | ✓ | NULL | - |
| `PORRECARGOGLO` | decimal(7,2) | ✓ | NULL | - |
| `MONTORECARGOGLO` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeyDet01`: `CONTROL`, `FECHORA` (UNIQUE)
- `KeyDet02`: `CODPRO`, `FECEMIS`
- `KeyDet03`: `CONTROL`, `CODPRO`
- `KeyDet04`: `TIPTRAN`, `CODPRO`
- `KeyDet05`: `FECHORA`, `CODPRO` (UNIQUE)
- `KeyDet06`: `CODSER`, `CODPRO`, `FECEMIS`
- `KeyDet07`: `CODPRO`, `CODSER`, `FECEMIS`
- `KeyDet08`: `CODPRO`, `TIPREG`, `TIPTRAN`, `FECEMIS`, `FECHORA`
- `KeyDet09`: `FECEMIS`, `TIPREG`, `TIPTRAN`, `CODPRO`
- `KeyDet10`: `CENTROCOSTO`, `FECEMIS`
- `KeyDet11`: `CENTROCOSTO`, `CODPRO`
- `KeyDet12`: `TIPTRAN`, `PROCESADO`

**Constraints:**
- `KeyDet01` (UNIQUE): `CONTROL`, `FECHORA`
- `KeyDet05` (UNIQUE): `FECHORA`, `CODPRO`

---

#### Tabla: `dcheader`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `TIPREG` | tinyint(4) | ✓ | NULL | - |
| `CODIGO` | varchar(25) | ✓ | NULL | - |
| `TIPTRAN` | varchar(10) | ✓ | NULL | - |
| `NUMREF` | varchar(30) | ✓ | NULL | - |
| `NUMDOC` | varchar(30) | ✓ | NULL | - |
| `DESCRIP1` | varchar(60) | ✓ | NULL | - |
| `DESCRIP2` | varchar(60) | ✓ | NULL | - |
| `FECEMIS` | int(11) | ✓ | NULL | - |
| `FECEMISS` | varchar(10) | ✓ | NULL | - |
| `DIASVEN` | int(11) | ✓ | NULL | - |
| `FECVENC` | int(11) | ✓ | NULL | - |
| `FECVENCS` | varchar(10) | ✓ | NULL | - |
| `MONTOBRU` | decimal(17,2) | ✓ | NULL | - |
| `MONTODES` | decimal(17,2) | ✓ | NULL | - |
| `PORDES` | decimal(7,2) | ✓ | NULL | - |
| `MONTOSUB` | decimal(17,2) | ✓ | NULL | - |
| `MONTOIMP` | decimal(17,2) | ✓ | NULL | - |
| `PORIMP` | decimal(7,2) | ✓ | NULL | - |
| `MONTOPAG` | decimal(17,2) | ✓ | NULL | - |
| `MONTOTOT` | decimal(17,2) | ✓ | NULL | - |
| `MONTOSAL` | decimal(17,2) | ✓ | NULL | - |
| `MONTOEFE` | decimal(17,2) | ✓ | NULL | - |
| `MONTOCHE` | decimal(17,2) | ✓ | NULL | - |
| `MONTOTAR` | decimal(17,2) | ✓ | NULL | - |
| `NUMCHE` | varchar(20) | ✓ | NULL | - |
| `NUMTAR` | varchar(20) | ✓ | NULL | - |
| `NOMBRE` | varchar(100) | ✓ | NULL | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |
| `CONTADOR` | int(11) | ✓ | NULL | - |
| `TOTCONTADOR` | int(11) | ✓ | NULL | - |
| `CONTROLDOC` | varchar(19) | ✓ | NULL | - |
| `MONTOPAGF` | decimal(17,2) | ✓ | NULL | - |
| `RIF` | varchar(25) | ✓ | NULL | - |
| `NIT` | varchar(25) | ✓ | NULL | - |
| `MONTOCOS` | decimal(17,2) | ✓ | NULL | - |
| `TIPODOC` | tinyint(4) | ✓ | NULL | - |
| `CODTAR` | varchar(15) | ✓ | NULL | - |
| `CAMBIO` | decimal(17,2) | ✓ | NULL | - |
| `ODC` | varchar(20) | ✓ | NULL | - |
| `CODVEN` | varchar(15) | ✓ | NULL | - |
| `NUMPRE` | varchar(10) | ✓ | NULL | - |
| `TIPOCLI` | varchar(19) | ✓ | NULL | - |
| `TIPOPRO` | varchar(19) | ✓ | NULL | - |
| `COMISV` | tinyint(4) | ✓ | NULL | - |
| `COMISC` | tinyint(4) | ✓ | NULL | - |
| `MONTORET` | decimal(17,2) | ✓ | NULL | - |
| `PORRET` | decimal(7,2) | ✓ | NULL | - |
| `MONTOPA` | decimal(17,2) | ✓ | NULL | - |
| `COMISVEN` | decimal(17,2) | ✓ | NULL | - |
| `COMISCOB` | decimal(17,2) | ✓ | NULL | - |
| `DIRECCION` | varchar(120) | ✓ | NULL | - |
| `CODALREC` | varchar(3) | ✓ | NULL | - |
| `CODALENT` | varchar(3) | ✓ | NULL | - |
| `CODBANCO` | varchar(15) | ✓ | NULL | - |
| `CONTROLCH` | varchar(19) | ✓ | NULL | - |
| `ACTBANCO` | tinyint(4) | ✓ | NULL | - |
| `MONTODESCUENTO` | decimal(17,2) | ✓ | NULL | - |
| `MARCARE` | tinyint(4) | ✓ | NULL | - |
| `HORA` | int(11) | ✓ | NULL | - |
| `MONTOMANEJO` | decimal(17,2) | ✓ | NULL | - |
| `MONTOINTERES` | decimal(17,2) | ✓ | NULL | - |
| `GIROS` | tinyint(4) | ✓ | NULL | - |
| `MONTOGIROS` | decimal(17,2) | ✓ | NULL | - |
| `CONTROLDEV` | varchar(19) | ✓ | NULL | - |
| `NUMREFDEV` | varchar(20) | ✓ | NULL | - |
| `CODDEV` | varchar(15) | ✓ | NULL | - |
| `DEVUELTA` | tinyint(4) | ✓ | NULL | - |
| `CODUSER` | varchar(10) | ✓ | NULL | - |
| `CONTROLGIR` | varchar(19) | ✓ | NULL | - |
| `TOTALEXENTAS` | decimal(17,2) | ✓ | NULL | - |
| `BASEIMPONIBLE` | decimal(17,2) | ✓ | NULL | - |
| `CODRET` | varchar(15) | ✓ | NULL | - |
| `OTRAPLAZA` | tinyint(4) | ✓ | NULL | - |
| `BASEIMPONIBLEIVA` | decimal(17,2) | ✓ | NULL | - |
| `FACTORCAMBIO` | decimal(7,2) | ✓ | NULL | - |
| `SIGNOMONEDA` | varchar(15) | ✓ | NULL | - |
| `PORRETIMP` | decimal(5,2) | ✓ | NULL | - |
| `MONTORETIMP` | decimal(17,2) | ✓ | NULL | - |
| `NROCONTROLDOC` | varchar(20) | ✓ | NULL | - |
| `NROCOMRET` | varchar(10) | ✓ | NULL | - |
| `MONTOINSTRU1` | decimal(17,2) | ✓ | NULL | - |
| `NUMINSTRU1` | varchar(20) | ✓ | NULL | - |
| `CODBANINSTRU1` | varchar(15) | ✓ | NULL | - |
| `CODTARINSTRU1` | varchar(15) | ✓ | NULL | - |
| `MONTOINSTRU2` | decimal(17,2) | ✓ | NULL | - |
| `NUMINSTRU2` | varchar(20) | ✓ | NULL | - |
| `CODBANINSTRU2` | varchar(15) | ✓ | NULL | - |
| `CODTARINSTRU2` | varchar(15) | ✓ | NULL | - |
| `FUNCION1` | tinyint(4) | ✓ | NULL | - |
| `FUNCION2` | tinyint(4) | ✓ | NULL | - |
| `MONTOIMP2` | decimal(17,2) | ✓ | NULL | - |
| `PORIMP2` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIMP3` | decimal(17,2) | ✓ | NULL | - |
| `PORIMP3` | decimal(7,2) | ✓ | NULL | - |
| `CODCOB` | varchar(15) | ✓ | NULL | - |
| `NROCONTRATO` | varchar(10) | ✓ | NULL | - |
| `CENTROCOSTO` | varchar(60) | ✓ | NULL | - |
| `NOMPACIENTE` | varchar(50) | ✓ | NULL | - |
| `CEDPACIENTE` | varchar(20) | ✓ | NULL | - |
| `DIRPACIENTE` | varchar(50) | ✓ | NULL | - |
| `AFECTALIBRO` | tinyint(4) | ✓ | NULL | - |
| `COMORETIMP` | tinyint(4) | ✓ | NULL | - |
| `CEDTIT` | varchar(20) | ✓ | NULL | - |
| `NOMTIT` | varchar(50) | ✓ | NULL | - |
| `MONTOAPAGARPAC` | decimal(17,2) | ✓ | NULL | - |
| `IDCAJERO` | varchar(10) | ✓ | NULL | - |
| `NOMMED` | varchar(30) | ✓ | NULL | - |
| `NROCLAVE` | varchar(10) | ✓ | NULL | - |
| `FECHAENTREGA` | int(11) | ✓ | NULL | - |
| `TEMP_BASE_IMP` | decimal(17,2) | ✓ | NULL | - |
| `TEMP_PORIMP` | decimal(7,2) | ✓ | NULL | - |
| `MODELOIMP` | varchar(19) | ✓ | NULL | - |
| `SERIALIMP` | varchar(19) | ✓ | NULL | - |
| `COM_FISCAL` | int(11) | ✓ | NULL | - |
| `COM_FISCAL_Z` | int(11) | ✓ | NULL | - |
| `NROCONTROLCOMPRA` | varchar(30) | ✓ | NULL | - |
| `MONTOFLETE` | decimal(17,2) | ✓ | NULL | - |
| `OPERACIONES` | varchar(30) | ✓ | NULL | - |
| `FECULTIMOPAGO` | int(11) | ✓ | NULL | - |
| `FUNCIONTAR` | tinyint(4) | ✓ | NULL | - |
| `FUNCIONINSTRU1` | tinyint(4) | ✓ | NULL | - |
| `FUNCIONINSTRU2` | tinyint(4) | ✓ | NULL | - |
| `IDTABLAADICIONAL` | varchar(29) | ✓ | NULL | - |
| `KILOMETROS` | decimal(15,0) | ✓ | NULL | - |
| `DIASPROXREVIS` | int(11) | ✓ | NULL | - |
| `FECPROXREVIS` | int(11) | ✓ | NULL | - |
| `DIASFIN1` | tinyint(4) | ✓ | NULL | - |
| `PORFIN1` | decimal(5,2) | ✓ | NULL | - |
| `DIASFIN2` | tinyint(4) | ✓ | NULL | - |
| `PORFIN2` | decimal(5,2) | ✓ | NULL | - |
| `DIASFIN3` | tinyint(4) | ✓ | NULL | - |
| `PORFIN3` | decimal(5,2) | ✓ | NULL | - |
| `MONTONCTRANSITO` | decimal(17,2) | ✓ | NULL | - |
| `DIRECCION2` | varchar(40) | ✓ | NULL | - |
| `TELEFCLIEV` | varchar(40) | ✓ | NULL | - |
| `CODRESPCOMP` | varchar(15) | ✓ | NULL | - |
| `NOMRESPCOMP` | varchar(40) | ✓ | NULL | - |
| `DESDEMODULO` | varchar(25) | ✓ | NULL | - |
| `TIPOFACTURA` | varchar(10) | ✓ | NULL | - |
| `FECDOCORIG` | int(11) | ✓ | NULL | - |
| `FECVENCDOCORIG` | int(11) | ✓ | NULL | - |
| `NROSINIESTRO` | varchar(20) | ✓ | NULL | - |
| `TIPOREGIMEN` | tinyint(4) | ✓ | NULL | - |
| `CODCLI` | int(11) | ✓ | NULL | - |
| `NROAUTORIZA` | varchar(20) | ✓ | NULL | - |
| `FECHAAUTORIZA` | int(11) | ✓ | NULL | - |
| `NROPTOEMISION` | varchar(20) | ✓ | NULL | - |
| `NROFACTURARD` | varchar(20) | ✓ | NULL | - |
| `MONTORECARGO` | decimal(17,2) | ✓ | NULL | - |
| `NUMEROSRI` | varchar(40) | ✓ | NULL | - |
| `FECHASRI` | int(11) | ✓ | NULL | - |
| `FECHAVENCESRI` | int(11) | ✓ | NULL | - |
| `NROSERIE` | varchar(20) | ✓ | NULL | - |
| `CORTEX` | varchar(20) | ✓ | NULL | - |
| `PORFLETE` | decimal(7,2) | ✓ | NULL | - |
| `FECHAEMISIONCOMPRA` | int(11) | ✓ | NULL | - |
| `PORIMPR` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIMPR` | decimal(17,2) | ✓ | NULL | - |
| `PORIMPL` | decimal(7,2) | ✓ | NULL | - |
| `MONTOIMPL` | decimal(17,2) | ✓ | NULL | - |
| `BASEIMPONIBLER` | decimal(17,2) | ✓ | NULL | - |
| `BASEIMPONIBLEL` | decimal(17,2) | ✓ | NULL | - |
| `BASEPARARET_ISLR` | decimal(17,2) | ✓ | NULL | - |
| `SUSTRAENDOPARARET_ISLR` | decimal(17,2) | ✓ | NULL | - |
| `CODRET_OTR1` | varchar(15) | ✓ | NULL | - |
| `BASEPARARET_OTR1` | decimal(17,2) | ✓ | NULL | - |
| `MONTORET_OTR1` | decimal(17,2) | ✓ | NULL | - |
| `PORCENTAJERET_OTR1` | decimal(17,2) | ✓ | NULL | - |
| `SUSTRAENDOPARARET_OTR1` | decimal(17,2) | ✓ | NULL | - |
| `TOTALMONTORET_OTR1` | decimal(17,2) | ✓ | NULL | - |
| `CODRET_OTR2` | varchar(15) | ✓ | NULL | - |
| `BASEPARARET_OTR2` | decimal(17,2) | ✓ | NULL | - |
| `MONTORET_OTR2` | decimal(17,2) | ✓ | NULL | - |
| `PORCENTAJERET_OTR2` | decimal(17,2) | ✓ | NULL | - |
| `SUSTRAENDOPARARET_OTR2` | decimal(17,2) | ✓ | NULL | - |
| `TOTALMONTORET_OTR2` | decimal(17,2) | ✓ | NULL | - |
| `feCodigo` | int(11) | ✗ | 0 | - |
| `feResultado` | varchar(200) | ✓ | NULL | - |
| `feMensaje` | varchar(200) | ✓ | NULL | - |
| `feCufe` | varchar(100) | ✓ | NULL | - |
| `feQR` | varchar(600) | ✓ | NULL | - |
| `feDateDGI` | varchar(30) | ✓ | NULL | - |
| `feNroProtocolo` | varchar(60) | ✓ | NULL | - |
| `IdGrupoComandas` | varchar(15) | ✓ | NULL | - |

**Índices:**
- `CPD_KEYCPD20`: `TIPREG`, `FECEMIS`, `CONTROL`
- `Key10`: `MARCARE`, `NUMREF`
- `Keycpd01`: `CONTROL` (UNIQUE)
- `Keycpd02`: `TIPREG`, `CODIGO`, `CONTROLDOC`, `CONTROL`, `FECEMIS`
- `Keycpd03`: `TIPREG`, `CODIGO`, `TIPTRAN`, `NUMREF`, `NUMDOC`, `CONTROL` (UNIQUE)
- `Keycpd04`: `MARCA`, `TIPREG`, `CODIGO`, `NUMREF`
- `Keycpd05`: `CODVEN`, `CODIGO`
- `Keycpd06`: `TIPREG`, `CONTROL`
- `Keycpd07`: `CONTROLCH`, `CONTROL`
- `Keycpd08`: `FECEMIS`, `TIPTRAN`, `TIPREG`
- `Keycpd09`: `TIPTRAN`, `TIPREG`, `FECEMIS`
- `KeyCpd11`: `CONTROLDOC`, `CONTROL`
- `KeyCpd12`: `TIPREG`, `TIPTRAN`, `NUMREF`
- `KeyCpd13`: `NROCONTRATO`, `TIPTRAN`
- `KeyCpd14`: `CENTROCOSTO`, `FECEMIS`
- `KeyCpd15`: `CODIGO`
- `KeyCpd16`: `OPERACIONES`
- `KeyCpd17`: `IDTABLAADICIONAL`
- `KeyCpd18`: `TIPREG`, `CODIGO`, `TIPTRAN`, `DEVUELTA`
- `KeyCpd19`: `TIPODOC`, `FECEMIS`, `TIPTRAN`, `DEVUELTA`, `NUMREF`, `CODIGO`

**Constraints:**
- `Keycpd01` (UNIQUE): `CONTROL`
- `Keycpd03` (UNIQUE): `TIPREG`, `CODIGO`, `TIPTRAN`, `NUMREF`, `NUMDOC`, `CONTROL`

---

#### Tabla: `dcobserv`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `OBS1` | varchar(60) | ✓ | NULL | - |
| `OBS2` | varchar(60) | ✓ | NULL | - |
| `OBS3` | varchar(60) | ✓ | NULL | - |
| `OBS4` | varchar(60) | ✓ | NULL | - |
| `OBS5` | varchar(60) | ✓ | NULL | - |
| `OBS6` | varchar(60) | ✓ | NULL | - |
| `OBS7` | varchar(60) | ✓ | NULL | - |
| `OBS8` | varchar(60) | ✓ | NULL | - |
| `OBS9` | varchar(60) | ✓ | NULL | - |
| `OBS10` | varchar(60) | ✓ | NULL | - |

**Índices:**
- `KeyObs01`: `CONTROL` (UNIQUE)

**Constraints:**
- `KeyObs01` (UNIQUE): `CONTROL`

---

#### Tabla: `dcserial`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✗ | - | - |
| `SERIAL` | varchar(30) | ✗ | - | - |
| `PROCOMPUESTO` | tinyint(4) | ✓ | NULL | - |
| `FECHORA` | char(20) | ✓ | NULL | - |
| `DEVUELTA` | tinyint(4) | ✓ | NULL | - |
| `FECHACOMPRAVENTA` | int(11) | ✓ | NULL | - |
| `MESVENC` | int(11) | ✓ | NULL | - |
| `FECHAVENCE` | int(11) | ✓ | NULL | - |
| `CODIGOPROVCLI` | varchar(15) | ✓ | NULL | - |
| `NUMREF` | varchar(20) | ✓ | NULL | - |

**Índices:**
- `KeyDes01`: `CONTROL`
- `KeyDes02`: `CODPRO`
- `KeyDes03`: `CONTROL`, `CODPRO`, `SERIAL` (UNIQUE)
- `Keydes04`: `FECHORA`, `SERIAL`
- `Keydes05`: `CODPRO`, `SERIAL`
- `Keydes06`: `SERIAL`, `CODPRO`
- `Keydes07`: `NUMREF`
- `Keydes08`: `SERIAL`

**Constraints:**
- `KeyDes03` (UNIQUE): `CONTROL`, `CODPRO`, `SERIAL`

---

#### Tabla: `denominacion`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `NROPRES` | int(11) | ✗ | - | - |
| `DENOMINACION` | varchar(40) | ✗ | - | - |
| `VALOR` | decimal(17,2) | ✗ | - | - |

**Clave Primaria:** `NROPRES`

---

#### Tabla: `encabezado`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `id` | int(10) unsigned | ✗ | - | - |
| `clave` | varchar(50) | ✓ | NULL | - |
| `tipo_documento` | varchar(2) | ✓ | NULL | - |
| `fecha` | datetime | ✓ | '1900-01-01 00:00:00' | - |
| `consecutivo_origen` | varchar(10) | ✗ | - | - |
| `consecutivo_incompleto` | varchar(8) | ✓ | NULL | - |
| `consecutivo_completo` | varchar(20) | ✓ | NULL | - |
| `receptor_incluir` | int(11) | ✓ | NULL | - |
| `receptor_nombre` | varchar(100) | ✓ | NULL | - |
| `receptor_tipo` | varchar(2) | ✓ | NULL | - |
| `receptor_identificacion` | varchar(12) | ✓ | NULL | - |
| `pasaporte` | varchar(20) | ✓ | NULL | - |
| `ubicacion_incluir` | int(11) | ✓ | NULL | - |
| `receptor_provincia` | varchar(2) | ✓ | NULL | - |
| `receptor_canton` | varchar(2) | ✓ | NULL | - |
| `receptor_distrito` | varchar(2) | ✓ | NULL | - |
| `receptor_direccion` | varchar(160) | ✓ | NULL | - |
| `receptor_telefono` | varchar(20) | ✓ | NULL | - |
| `receptor_fax` | varchar(20) | ✓ | NULL | - |
| `receptor_email` | varchar(100) | ✓ | NULL | - |
| `condicion_venta` | varchar(2) | ✓ | NULL | - |
| `plazo_credito` | int(11) | ✓ | 0 | - |
| `medio_pago1` | varchar(2) | ✓ | NULL | - |
| `medio_pago2` | varchar(2) | ✓ | NULL | - |
| `medio_pago3` | varchar(2) | ✓ | NULL | - |
| `medio_pago4` | varchar(2) | ✓ | NULL | - |
| `moneda` | varchar(3) | ✓ | NULL | - |
| `tipo_cambio` | decimal(18,5) | ✓ | 1.00000 | - |
| `ref_tipo_doc` | varchar(2) | ✓ | NULL | - |
| `ref_clave` | varchar(50) | ✓ | NULL | - |
| `ref_fecha` | datetime | ✓ | '1900-01-01 00:00:00' | - |
| `ref_codigo` | varchar(2) | ✓ | NULL | - |
| `ref_razon` | varchar(180) | ✓ | NULL | - |
| `Otros` | text | ✓ | NULL | - |
| `xml` | text | ✓ | NULL | - |
| `estado_envio` | varchar(2) | ✓ | '0' | - |
| `mensaje_envio` | text | ✓ | _utf8mb4'' | - |
| `estado_hacienda` | varchar(2) | ✓ | '0' | - |
| `mensaje_hacienda` | text | ✓ | _utf8mb4'' | - |
| `correos_adicionales` | text | ✓ | NULL | - |
| `Reintentos` | int(11) | ✗ | 0 | - |
| `FechaCE` | datetime | ✓ | '1900-01-01 00:00:00' | - |
| `codigo_actividad` | varchar(6) | ✓ | NULL | - |
| `receptor_direccion_extranjero` | varchar(300) | ✓ | NULL | - |
| `iva_devuelto` | decimal(18,5) | ✓ | 0.00000 | - |

**Clave Primaria:** `id`

---

#### Tabla: `estadomesas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IDMESA` | varchar(15) | ✗ | - | - |
| `IDMOBILIARIO` | varchar(15) | ✗ | - | - |
| `IDMOBILIARIOUNIDO` | varchar(15) | ✗ | - | - |
| `ESTADO` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `EDOMESA_FKMESAMOB`: `IDMOBILIARIO`
- `EDOMESA_FKMESAMOBU`: `IDMOBILIARIOUNIDO`
- `EDOMESA_PKEDOMESA`: `IDMESA` (UNIQUE)

**Constraints:**
- `EDOMESA_PKEDOMESA` (UNIQUE): `IDMESA`

---

#### Tabla: `fecorrelenc`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CONTROLCR` | int(11) | ✓ | NULL | - |
| `ESTATUS` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `FED_KEYFED01`: `CONTROL` (UNIQUE)

**Constraints:**
- `FED_KEYFED01` (UNIQUE): `CONTROL`

---

#### Tabla: `fecorrellin`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CONTROLCR` | int(11) | ✗ | - | - |
| `NUMLINEA` | int(11) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✗ | - | - |
| `ESTATUS` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `FED1_KEY02`: `CONTROL`, `CONTROLCR`, `CODPRO`, `NUMLINEA`
- `FED1_KEYFED01`: `CONTROL`

---

#### Tabla: `fecpbs`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CodCpbs` | varchar(10) | ✗ | - | - |
| `Descrip` | varchar(300) | ✓ | NULL | - |

**Clave Primaria:** `CodCpbs`

---

#### Tabla: `felicense`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `Codigo` | int(11) | ✗ | - | - |
| `CodApp` | varchar(3) | ✓ | NULL | - |
| `Vers` | varchar(20) | ✓ | NULL | - |
| `Nombre` | varchar(100) | ✓ | NULL | - |
| `License` | varchar(100) | ✓ | NULL | - |
| `Seriall` | varchar(100) | ✓ | NULL | - |
| `IDFiscal` | varchar(30) | ✓ | NULL | - |
| `RazonSocial` | varchar(200) | ✓ | NULL | - |
| `Activo` | int(11) | ✓ | NULL | - |

**Clave Primaria:** `Codigo`

---

#### Tabla: `fenotas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CodNota` | varchar(5) | ✗ | - | - |
| `Detalle` | text | ✓ | NULL | - |

**Clave Primaria:** `CodNota`

---

#### Tabla: `feusers`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `UserId` | varchar(15) | ✗ | - | - |
| `Descrip` | varchar(60) | ✗ | 'Usuario' | - |
| `Pwd` | blob | ✓ | NULL | - |

**Clave Primaria:** `UserId`

---

#### Tabla: `hinotas`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `OBSERVACIONES` | text | ✓ | NULL | - |
| `TIPREG` | enum('1','0') | ✗ | - | - |
| `CODIGO` | char(25) | ✗ | '' | - |
| `NOTA` | char(60) | ✓ | '' | - |
| `FECHA` | date | ✗ | - | - |
| `HORA` | int(11) | ✗ | - | - |
| `RECORDAR` | enum('1','0') | ✗ | - | - |
| `FECHARECORDAR` | date | ✓ | NULL | - |

---

#### Tabla: `hiprocli`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `ANIOH` | int(11) | ✗ | - | - |
| `MESH` | tinyint(4) | ✗ | - | - |
| `TIPREG` | tinyint(4) | ✗ | - | - |
| `CODIGO` | varchar(25) | ✗ | - | - |
| `CONTADO` | decimal(17,2) | ✓ | NULL | - |
| `CREDITO` | decimal(17,2) | ✓ | NULL | - |
| `IMPUESTO` | decimal(17,2) | ✓ | NULL | - |
| `COBPAG` | decimal(17,2) | ✓ | NULL | - |
| `DESCUENTOS` | decimal(17,2) | ✓ | NULL | - |
| `DEVOLUCIONES` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSMERCANCIA` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSMERCANCIADEV` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeyHPC01`: `ANIOH`, `MESH`, `TIPREG`, `CODIGO` (UNIQUE)
- `KeyHPC02`: `TIPREG`, `CODIGO`, `ANIOH`, `MESH` (UNIQUE)
- `KeyHPC03`: `CODIGO`, `TIPREG`, `ANIOH`, `MESH` (UNIQUE)

**Constraints:**
- `KeyHPC01` (UNIQUE): `ANIOH`, `MESH`, `TIPREG`, `CODIGO`
- `KeyHPC02` (UNIQUE): `TIPREG`, `CODIGO`, `ANIOH`, `MESH`
- `KeyHPC03` (UNIQUE): `CODIGO`, `TIPREG`, `ANIOH`, `MESH`

---

#### Tabla: `hiproduc`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `ANIOH` | int(11) | ✗ | - | - |
| `MESH` | tinyint(4) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✗ | - | - |
| `CANINVINICIAL` | decimal(17,3) | ✓ | NULL | - |
| `MONTOINVINICIAL` | decimal(17,2) | ✓ | NULL | - |
| `CANCOMPRA` | decimal(17,3) | ✓ | NULL | - |
| `MONTOCOMPRA` | decimal(17,2) | ✓ | NULL | - |
| `CANVENTA` | decimal(17,3) | ✓ | NULL | - |
| `MONTOVENTA` | decimal(17,2) | ✓ | NULL | - |
| `CANDEVCOMPRA` | decimal(17,3) | ✓ | NULL | - |
| `MONTODEVCOMPRA` | decimal(17,2) | ✓ | NULL | - |
| `CANDEVVENTA` | decimal(17,3) | ✓ | NULL | - |
| `MONTODEVVENTA` | decimal(17,2) | ✓ | NULL | - |
| `CANCARGOS` | decimal(17,3) | ✓ | NULL | - |
| `MONTOCARGOS` | decimal(17,2) | ✓ | NULL | - |
| `CANDESCARGOS` | decimal(17,3) | ✓ | NULL | - |
| `MONTODESCARGOS` | decimal(17,2) | ✓ | NULL | - |
| `CANAJUSTESP` | decimal(17,3) | ✓ | NULL | - |
| `MONTOAJUSTESP` | decimal(17,2) | ✓ | NULL | - |
| `CANAJUSTESN` | decimal(17,3) | ✓ | NULL | - |
| `MONTOAJUSTESN` | decimal(17,2) | ✓ | NULL | - |
| `CANNECOMPRA` | decimal(17,3) | ✓ | NULL | - |
| `MONTONECOMPRA` | decimal(17,2) | ✓ | NULL | - |
| `CANNEDEVCOMPRA` | decimal(17,3) | ✓ | NULL | - |
| `MONTONEDEVCOMPRA` | decimal(17,2) | ✓ | NULL | - |
| `CANNEVENTA` | decimal(17,3) | ✓ | NULL | - |
| `MONTONEVENTA` | decimal(17,2) | ✓ | NULL | - |
| `CANNEDEVVENTA` | decimal(17,3) | ✓ | NULL | - |
| `MONTONEDEVVENTA` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeyHpr01`: `ANIOH`, `MESH`, `CODPRO` (UNIQUE)
- `KeyHpr02`: `CODPRO`, `ANIOH`, `MESH` (UNIQUE)

**Constraints:**
- `KeyHpr01` (UNIQUE): `ANIOH`, `MESH`, `CODPRO`
- `KeyHpr02` (UNIQUE): `CODPRO`, `ANIOH`, `MESH`

---

#### Tabla: `hiresume`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `ANIOH` | int(11) | ✗ | - | - |
| `MESH` | tinyint(4) | ✗ | - | - |
| `TIPREG` | tinyint(4) | ✗ | - | - |
| `CONTADO` | decimal(17,2) | ✓ | NULL | - |
| `CREDITO` | decimal(17,2) | ✓ | NULL | - |
| `IMPUESTO` | decimal(17,2) | ✓ | NULL | - |
| `COBPAG` | decimal(17,2) | ✓ | NULL | - |
| `DESCUENTOS` | decimal(17,2) | ✓ | NULL | - |
| `DEVOLUCIONES` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSMERCANCIA` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSMERCANCIADEV` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeyRHPC01`: `ANIOH`, `MESH`, `TIPREG` (UNIQUE)
- `KeyRHPC02`: `TIPREG`, `ANIOH`, `MESH` (UNIQUE)

**Constraints:**
- `KeyRHPC01` (UNIQUE): `ANIOH`, `MESH`, `TIPREG`
- `KeyRHPC02` (UNIQUE): `TIPREG`, `ANIOH`, `MESH`

---

#### Tabla: `igtfconfig`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(11) | ✗ | - | - |
| `VALOR` | varchar(13) | ✓ | NULL | - |
| `TIPOOPERACION` | varchar(1) | ✓ | NULL | - |
| `DESCRIPCION` | varchar(24) | ✓ | NULL | - |
| `CODIGOIMPFISCAL` | varchar(2) | ✓ | NULL | - |

**Clave Primaria:** `CONTROL`

---

#### Tabla: `igtfrecords`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `dcheaderCONTROL` | varchar(19) | ✗ | - | - |
| `baseImponibleGeneral` | decimal(17,2) | ✗ | - | - |
| `porcentajeImpuestoIGTF` | varchar(3) | ✓ | NULL | - |
| `DESCRIPCION` | varchar(24) | ✓ | NULL | - |
| `IGTFEFECTIVOMONEDALOCAL` | decimal(17,2) | ✓ | NULL | - |
| `IGTFCHEQUEMONEDALOCAL` | decimal(17,2) | ✓ | NULL | - |
| `IGTFTARJETAMONEDALOCAL` | decimal(17,2) | ✓ | NULL | - |
| `IGTFOTROMETODOMONEDALOCAL` | decimal(17,2) | ✓ | NULL | - |

---

#### Tabla: `impuestoscr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `Tipo_impuesto` | varchar(2) | ✓ | NULL | - |

---

#### Tabla: `instrumentoscr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `Tipo_medio_pago` | varchar(2) | ✓ | NULL | - |

---

#### Tabla: `ivatribu`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✓ | NULL | - |
| `ID` | int(11) | ✗ | - | - |
| `ETIQUETA` | varchar(40) | ✓ | NULL | - |
| `TIPO` | varchar(1) | ✓ | NULL | - |
| `CODORGH` | varchar(10) | ✓ | NULL | - |
| `VALDEFECTO1` | varchar(80) | ✓ | NULL | - |
| `BUSQUEDAS` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeyCam01`: `ID` (UNIQUE)
- `KeyCam02`: `CODIGO`, `ID` (UNIQUE)
- `KeyCam03`: `CODORGH`
- `KeyCam04`: `CODIGO`, `ETIQUETA` (UNIQUE)

**Constraints:**
- `KeyCam01` (UNIQUE): `ID`
- `KeyCam02` (UNIQUE): `CODIGO`, `ID`
- `KeyCam04` (UNIQUE): `CODIGO`, `ETIQUETA`

---

#### Tabla: `ivatrpro`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODPRO` | varchar(15) | ✗ | - | - |
| `ID` | int(11) | ✗ | - | - |
| `VALOR` | varchar(80) | ✓ | NULL | - |
| `MASCARA` | varchar(9) | ✓ | NULL | - |
| `TIPO` | varchar(1) | ✓ | NULL | - |
| `CODORGD` | varchar(10) | ✓ | NULL | - |
| `CODORGH` | varchar(10) | ✓ | NULL | - |

**Índices:**
- `KeyPca01`: `CODPRO`, `ID` (UNIQUE)
- `KeyPca02`: `ID`, `CODPRO` (UNIQUE)
- `KeyPca03`: `CODORGD`

**Constraints:**
- `KeyPca01` (UNIQUE): `CODPRO`, `ID`
- `KeyPca02` (UNIQUE): `ID`, `CODPRO`

---

#### Tabla: `ivccosto`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CENTROCOSTO` | varchar(60) | ✗ | - | - |

**Índices:**
- `KeyCEN01`: `CENTROCOSTO` (UNIQUE)

**Constraints:**
- `KeyCEN01` (UNIQUE): `CENTROCOSTO`

---

#### Tabla: `ivcompue`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODPRO` | varchar(15) | ✗ | - | - |
| `CODPROPRO` | varchar(15) | ✗ | - | - |
| `CANTIDAD` | decimal(17,3) | ✓ | NULL | - |
| `TIPINV` | tinyint(4) | ✓ | NULL | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |
| `PRECOSUNI` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeyRPP01`: `CODPRO`, `CODPROPRO` (UNIQUE)
- `KeyRPP02`: `CODPROPRO`, `CODPRO` (UNIQUE)

**Constraints:**
- `KeyRPP01` (UNIQUE): `CODPRO`, `CODPROPRO`
- `KeyRPP02` (UNIQUE): `CODPROPRO`, `CODPRO`

---

#### Tabla: `ivdeposi`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(60) | ✓ | NULL | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |
| `RESPONSABLE` | varchar(40) | ✓ | NULL | - |

**Índices:**
- `KeyALM01`: `CODIGO` (UNIQUE)

**Constraints:**
- `KeyALM01` (UNIQUE): `CODIGO`

---

#### Tabla: `ivimport`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODPRO` | varchar(15) | ✗ | - | - |
| `FACCAM1` | decimal(7,2) | ✓ | NULL | - |
| `VALFOB1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFLE1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSEG1` | decimal(17,2) | ✓ | NULL | - |
| `VALORCIF1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOARA1` | decimal(17,2) | ✓ | NULL | - |
| `COSTONAC1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOADU1` | decimal(17,2) | ✓ | NULL | - |
| `PAGOCOM1` | decimal(17,2) | ✓ | NULL | - |
| `GASTOADU1` | decimal(17,2) | ✓ | NULL | - |
| `OTROGAS1` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFIN1` | decimal(17,2) | ✓ | NULL | - |
| `NUMPLANILLA` | varchar(30) | ✓ | NULL | - |
| `FACCAM2` | decimal(7,2) | ✓ | NULL | - |
| `VALFOB2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFLE2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOSEG2` | decimal(17,2) | ✓ | NULL | - |
| `VALORCIF2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOARA2` | decimal(17,2) | ✓ | NULL | - |
| `COSTONAC2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOADU2` | decimal(17,2) | ✓ | NULL | - |
| `PAGOCOM2` | decimal(17,2) | ✓ | NULL | - |
| `GASTOADU2` | decimal(17,2) | ✓ | NULL | - |
| `OTROGAS2` | decimal(17,2) | ✓ | NULL | - |
| `COSTOFIN2` | decimal(17,2) | ✓ | NULL | - |
| `PRECIO1` | decimal(17,2) | ✓ | NULL | - |
| `PRECIO2` | decimal(17,2) | ✓ | NULL | - |
| `PRECIO3` | decimal(17,2) | ✓ | NULL | - |

**Índices:**
- `KeyImp01`: `CODPRO` (UNIQUE)

**Constraints:**
- `KeyImp01` (UNIQUE): `CODPRO`

---

#### Tabla: `ivnivel1`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `NOMBRE` | varchar(100) | ✓ | NULL | - |
| `CONTADOR` | int(11) | ✓ | NULL | - |
| `CLASE` | varchar(10) | ✓ | NULL | - |
| `TIENEHIJOS` | tinyint(4) | ✓ | NULL | - |
| `CUENTAVENTACON` | varchar(22) | ✓ | NULL | - |
| `CUENTAVENTACRE` | varchar(22) | ✓ | NULL | - |
| `CUENTACOMPRACON` | varchar(22) | ✓ | NULL | - |
| `CTAINVREAL` | varchar(22) | ✓ | NULL | - |

**Índices:**
- `KeyDep01`: `CODIGO` (UNIQUE)
- `KeyDep02`: `NOMBRE`
- `KeyDep04`: `TIENEHIJOS`, `CODIGO`

**Constraints:**
- `KeyDep01` (UNIQUE): `CODIGO`

---

#### Tabla: `ivnivel2`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `GRUPOINV` | varchar(19) | ✗ | - | - |

**Índices:**
- `KeyGRU01`: `GRUPOINV` (UNIQUE)

**Constraints:**
- `KeyGRU01` (UNIQUE): `GRUPOINV`

---

#### Tabla: `ivnivel3`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `LINEAINV` | varchar(19) | ✗ | - | - |

**Índices:**
- `KeyLIN01`: `LINEAINV` (UNIQUE)

**Constraints:**
- `KeyLIN01` (UNIQUE): `LINEAINV`

---

#### Tabla: `ivproequ`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODPRO` | varchar(15) | ✓ | NULL | - |
| `CODEQUIVALENCIA` | varchar(15) | ✓ | NULL | - |
| `INDICE` | varchar(25) | ✗ | - | - |

**Índices:**
- `KeyPRE01`: `CODPRO`
- `KeyPRE02`: `INDICE` (UNIQUE)

**Constraints:**
- `KeyPRE02` (UNIQUE): `INDICE`

---

#### Tabla: `ivprorem`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODPRO` | varchar(15) | ✓ | NULL | - |
| `CODREEMPLAZO` | varchar(15) | ✓ | NULL | - |
| `INDICE` | varchar(25) | ✗ | - | - |

**Índices:**
- `KeyPRR01`: `CODPRO`
- `KeyPRR02`: `INDICE` (UNIQUE)

**Constraints:**
- `KeyPRR02` (UNIQUE): `INDICE`

---

#### Tabla: `ivproser`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODPRO` | varchar(15) | ✗ | - | - |
| `CODIGO` | varchar(15) | ✓ | NULL | - |
| `DESCRIP1` | varchar(60) | ✓ | NULL | - |
| `DESCRIP2` | varchar(60) | ✓ | NULL | - |
| `DESCRIP3` | varchar(60) | ✓ | NULL | - |
| `UNIDAD` | varchar(3) | ✓ | NULL | - |
| `COSTOACT` | decimal(17,2) | ✓ | NULL | - |
| `COSTOPRO` | decimal(17,2) | ✓ | NULL | - |
| `PRECIO1` | decimal(17,2) | ✓ | NULL | - |
| `UTILPRECIO1` | decimal(7,2) | ✓ | NULL | - |
| `PRECIO2` | decimal(17,2) | ✓ | NULL | - |
| `UTILPRECIO2` | decimal(7,2) | ✓ | NULL | - |
| `PRECIO3` | decimal(17,2) | ✓ | NULL | - |
| `UTILPRECIO3` | decimal(7,2) | ✓ | NULL | - |
| `EXISTENCIA` | decimal(17,3) | ✓ | NULL | - |
| `EXISTENCIAANT` | decimal(17,3) | ✓ | NULL | - |
| `EXENTO` | tinyint(4) | ✓ | NULL | - |
| `IMPPOR` | decimal(7,2) | ✓ | NULL | - |
| `MOVMES` | tinyint(4) | ✓ | NULL | - |
| `TIPINV` | tinyint(4) | ✓ | NULL | - |
| `TIPPRO` | tinyint(4) | ✓ | NULL | - |
| `COSTOANT` | decimal(17,2) | ✓ | NULL | - |
| `EXIMINIMA` | decimal(17,3) | ✓ | NULL | - |
| `EXIMAXIMA` | decimal(17,3) | ✓ | NULL | - |
| `COSTOEXT` | decimal(17,2) | ✓ | NULL | - |
| `CAMBIOEXT` | decimal(17,2) | ✓ | NULL | - |
| `CODREF` | varchar(25) | ✓ | NULL | - |
| `COSTOPOR` | decimal(7,2) | ✓ | NULL | - |
| `CODPROV` | varchar(15) | ✓ | NULL | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |
| `EXISTENCIA2` | decimal(17,3) | ✓ | NULL | - |
| `EXISTENCIA3` | decimal(17,3) | ✓ | NULL | - |
| `EXISTENCIA4` | decimal(17,3) | ✓ | NULL | - |
| `EXISTENCIA5` | decimal(17,3) | ✓ | NULL | - |
| `USASERIAL` | tinyint(4) | ✓ | NULL | - |
| `CANPEDIDA` | decimal(17,3) | ✓ | NULL | - |
| `CANODC` | decimal(17,3) | ✓ | NULL | - |
| `CANRESERVADA` | decimal(17,3) | ✓ | NULL | - |
| `PROCOMPUESTO` | tinyint(4) | ✓ | NULL | - |
| `FOTO` | varchar(80) | ✓ | NULL | - |
| `USASERVIDOR` | tinyint(4) | ✓ | NULL | - |
| `PORCOMISION` | decimal(7,2) | ✓ | NULL | - |
| `MONTOCOMISION` | decimal(17,2) | ✓ | NULL | - |
| `CODCAT2` | varchar(15) | ✓ | NULL | - |
| `CODCAT3` | varchar(15) | ✓ | NULL | - |
| `CODCAT4` | varchar(15) | ✓ | NULL | - |
| `CODCAT5` | varchar(15) | ✓ | NULL | - |
| `FECCOM` | int(11) | ✓ | NULL | - |
| `CANCOM` | decimal(17,3) | ✓ | NULL | - |
| `FECVEN` | int(11) | ✓ | NULL | - |
| `CANVEN` | decimal(17,3) | ✓ | NULL | - |
| `CONTEO1` | decimal(11,3) | ✓ | NULL | - |
| `CONTEO2` | decimal(11,3) | ✓ | NULL | - |
| `CONTEO3` | decimal(11,3) | ✓ | NULL | - |
| `CONTEO4` | decimal(11,3) | ✓ | NULL | - |
| `CONTEO5` | decimal(11,3) | ✓ | NULL | - |
| `UBICACION1` | varchar(15) | ✓ | NULL | - |
| `UBICACION2` | varchar(15) | ✓ | NULL | - |
| `UBICACION3` | varchar(15) | ✓ | NULL | - |
| `UBICACION4` | varchar(15) | ✓ | NULL | - |
| `UBICACION5` | varchar(15) | ✓ | NULL | - |
| `IMPPOR2` | decimal(7,2) | ✓ | NULL | - |
| `IMPPOR3` | decimal(7,2) | ✓ | NULL | - |
| `IMPPOR4` | decimal(7,2) | ✓ | NULL | - |
| `CUENTAVENTACON` | varchar(22) | ✓ | NULL | - |
| `CUENTAVENTACRE` | varchar(22) | ✓ | NULL | - |
| `CUENTACOMPRACON` | varchar(22) | ✓ | NULL | - |
| `CUENTACOMPRACRE` | varchar(22) | ✓ | NULL | - |
| `CCVENTA` | varchar(24) | ✓ | NULL | - |
| `CCCOMPRA` | varchar(24) | ✓ | NULL | - |
| `CANTEMPAQUE` | decimal(9,3) | ✓ | NULL | - |
| `GRUPOINV` | varchar(19) | ✓ | NULL | - |
| `MONTOCOM1` | decimal(11,2) | ✓ | NULL | - |
| `MONTOCOM2` | decimal(11,2) | ✓ | NULL | - |
| `MONTOCOM3` | decimal(11,2) | ✓ | NULL | - |
| `ACTIVARCOMXMONTO` | tinyint(4) | ✓ | NULL | - |
| `COSTOPROANT` | decimal(17,2) | ✓ | NULL | - |
| `CODIGOPROV` | varchar(15) | ✓ | NULL | - |
| `GARANTIA` | tinyint(4) | ✓ | NULL | - |
| `LINEAINV` | varchar(19) | ✓ | NULL | - |
| `CODFABRICANTE` | varchar(19) | ✓ | NULL | - |
| `PVPPORESCALA` | tinyint(4) | ✓ | NULL | - |
| `DESCALA1` | smallint(6) | ✓ | NULL | - |
| `HESCALA1` | smallint(6) | ✓ | NULL | - |
| `DESCALA2` | smallint(6) | ✓ | NULL | - |
| `HESCALA2` | smallint(6) | ✓ | NULL | - |
| `DESCALA3` | smallint(6) | ✓ | NULL | - |
| `HESCALA3` | smallint(6) | ✓ | NULL | - |
| `CODIGOCLIEN` | varchar(15) | ✓ | NULL | - |
| `NUMULTIMCOMPRA` | varchar(15) | ✓ | NULL | - |
| `NUMULTIMVENTA` | varchar(15) | ✓ | NULL | - |
| `ESCOMISPORCENT` | tinyint(4) | ✓ | NULL | - |
| `ACTIVO` | tinyint(4) | ✓ | NULL | - |
| `LEER_CAN_PRE` | tinyint(4) | ✓ | NULL | - |
| `TIPOMEDIDA` | varchar(20) | ✓ | NULL | - |
| `CAN_DECIMALES_MEDIDA` | tinyint(4) | ✓ | NULL | - |
| `INTEGRADO` | tinyint(4) | ✓ | NULL | - |
| `CABYS` | varchar(13) | ✓ | NULL | - |
| `Partida_arancelaria` | varchar(15) | ✓ | NULL | - |
| `Es_otro_cargo` | smallint(6) | ✓ | NULL | - |
| `Tipo_otro_cargo` | varchar(2) | ✓ | NULL | - |
| `Cedula_tercero` | varchar(12) | ✓ | NULL | - |
| `Nombre_tercero` | varchar(12) | ✓ | NULL | - |
| `Unidad_medidaCR` | varchar(15) | ✓ | NULL | - |

**Índices:**
- `INV_KEYINV13`: `INTEGRADO`, `CODPRO`
- `KeyInv01`: `CODPRO` (UNIQUE)
- `KeyInv02`: `DESCRIP1`
- `KeyInv03`: `CODIGO`, `CODPRO` (UNIQUE)
- `KeyInv04`: `TIPINV`, `CODIGO`, `CODPRO`
- `KeyInv05`: `CODREF`
- `KeyInv06`: `CODIGO`, `CODPRO`
- `KeyInv07`: `GRUPOINV`, `CODPRO`
- `KeyInv08`: `CODIGO`, `GRUPOINV`, `LINEAINV`, `CODPRO`
- `KeyInv11`: `MARCA`, `CODIGO`, `CODPRO`
- `KeyInv12`: `CODFABRICANTE`

**Constraints:**
- `KeyInv01` (UNIQUE): `CODPRO`
- `KeyInv03` (UNIQUE): `CODIGO`, `CODPRO`

---

#### Tabla: `ivserial`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODIGO` | varchar(15) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✗ | - | - |
| `SERIAL` | varchar(30) | ✗ | - | - |
| `MARCA` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `KeySer01`: `SERIAL`
- `KeySer02`: `CODIGO`, `CODPRO`, `SERIAL` (UNIQUE)
- `KeySer03`: `CODPRO`, `CODIGO`, `SERIAL` (UNIQUE)
- `KeySer04`: `MARCA`
- `KeySer05`: `CODPRO`, `SERIAL`
- `KeySer06`: `CODPRO`

**Constraints:**
- `KeySer02` (UNIQUE): `CODIGO`, `CODPRO`, `SERIAL`
- `KeySer03` (UNIQUE): `CODPRO`, `CODIGO`, `SERIAL`

---

#### Tabla: `ivtabdet`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODORGH` | varchar(10) | ✗ | - | - |
| `CODORGD` | varchar(10) | ✗ | - | - |
| `DESCRIP` | varchar(60) | ✓ | NULL | - |

**Índices:**
- `KeyDta01`: `CODORGH`, `CODORGD` (UNIQUE)
- `KeyDta02`: `DESCRIP`
- `KeyDta03`: `CODORGD`

**Constraints:**
- `KeyDta01` (UNIQUE): `CODORGH`, `CODORGD`

---

#### Tabla: `ivtabhea`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODORGH` | varchar(10) | ✗ | - | - |
| `DESCRIP` | varchar(60) | ✓ | NULL | - |

**Índices:**
- `HTA_KEYHTA01`: `CODORGH` (UNIQUE)
- `HTA_KEYHTA02`: `DESCRIP`

**Constraints:**
- `HTA_KEYHTA01` (UNIQUE): `CODORGH`

---

#### Tabla: `linea`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `id_encabezado` | int(10) unsigned | ✗ | - | - |
| `clave` | varchar(50) | ✓ | NULL | - |
| `numero_linea` | int(11) | ✓ | NULL | - |
| `tipo_cod_producto` | varchar(2) | ✓ | NULL | - |
| `codigo_producto` | varchar(20) | ✓ | NULL | - |
| `servicio` | int(11) | ✓ | NULL | - |
| `cantidad` | decimal(16,3) | ✓ | NULL | - |
| `unidad_medida` | varchar(20) | ✓ | NULL | - |
| `detalle` | varchar(200) | ✓ | NULL | - |
| `precio_unitario` | decimal(18,5) | ✓ | NULL | - |
| `monto_total` | decimal(18,5) | ✓ | NULL | - |
| `monto_descuento` | decimal(18,5) | ✓ | 0.00000 | - |
| `naturaleza_descuento` | varchar(80) | ✓ | NULL | - |
| `subtotal` | decimal(18,5) | ✓ | NULL | - |
| `impuesto1_codigo` | varchar(2) | ✓ | NULL | - |
| `impuesto1_porcentaje` | decimal(4,2) | ✓ | 0.00 | - |
| `impuesto1_monto` | decimal(18,5) | ✓ | 0.00000 | - |
| `exoneracion1_incluir` | int(11) | ✓ | 0 | - |
| `exoneracion1_tipo` | varchar(2) | ✓ | NULL | - |
| `exoneracion1_numero_doc` | varchar(40) | ✓ | NULL | - |
| `exoneracion1_institucion` | varchar(160) | ✓ | NULL | - |
| `exoneracion1_fecha_doc` | datetime | ✓ | '1900-01-01 00:00:00' | - |
| `exoneracion1_monto_imp` | decimal(18,5) | ✓ | 0.00000 | - |
| `exoneracion1_porc_compra` | int(11) | ✓ | 0 | - |
| `impuesto2_codigo` | varchar(2) | ✓ | NULL | - |
| `impuesto2_porcentaje` | decimal(4,2) | ✓ | 0.00 | - |
| `impuesto2_monto` | decimal(18,5) | ✓ | 0.00000 | - |
| `exoneracion2_incluir` | int(11) | ✓ | 0 | - |
| `exoneracion2_tipo` | varchar(2) | ✓ | NULL | - |
| `exoneracion2_numero_doc` | varchar(40) | ✓ | NULL | - |
| `exoneracion2_institucion` | varchar(160) | ✓ | NULL | - |
| `exoneracion2_fecha_doc` | datetime | ✓ | '1900-01-01 00:00:00' | - |
| `exoneracion2_monto_imp` | decimal(18,5) | ✓ | 0.00000 | - |
| `exoneracion2_porc_compra` | int(11) | ✓ | 0 | - |
| `monto_total_linea` | decimal(18,5) | ✓ | 0.00000 | - |
| `codigo_hacienda` | varchar(13) | ✓ | NULL | - |
| `partida_arancelaria` | varchar(15) | ✓ | NULL | - |
| `monto_descuento2` | decimal(18,5) | ✓ | 0.00000 | - |
| `naturaleza_descuento2` | varchar(80) | ✓ | NULL | - |
| `monto_descuento3` | decimal(18,5) | ✓ | 0.00000 | - |
| `naturaleza_descuento3` | varchar(80) | ✓ | NULL | - |
| `monto_descuento4` | decimal(18,5) | ✓ | 0.00000 | - |
| `naturaleza_descuento4` | varchar(80) | ✓ | NULL | - |
| `monto_descuento5` | decimal(18,5) | ✓ | 0.00000 | - |
| `naturaleza_descuento5` | varchar(80) | ✓ | NULL | - |
| `base_imponible` | decimal(18,5) | ✓ | 0.00000 | - |
| `factor_iva1` | decimal(5,4) | ✓ | 0.0000 | - |
| `codigo_tarifa1` | varchar(2) | ✓ | NULL | - |
| `factor_iva2` | decimal(5,4) | ✓ | 0.0000 | - |
| `codigo_tarifa2` | varchar(2) | ✓ | NULL | - |
| `monto_impuesto_exportacion1` | decimal(18,5) | ✓ | 0.00000 | - |
| `monto_impuesto_exportacion2` | decimal(18,5) | ✓ | 0.00000 | - |
| `monto_impuesto_neto` | decimal(18,5) | ✓ | 0.00000 | - |
| `unidad_medida_comercial` | varchar(20) | ✓ | NULL | - |

---

#### Tabla: `mobiliariosrestaurante`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `IDMOBILIARIO` | varchar(15) | ✗ | - | - |
| `RUTADESOCUPADA` | varchar(255) | ✓ | NULL | - |
| `RUTAOCUPADA` | varchar(255) | ✓ | NULL | - |
| `RUTAUNIDA` | varchar(255) | ✓ | NULL | - |
| `X_DOUBLE` | int(11) | ✓ | NULL | - |
| `Y_DOUBLE` | int(11) | ✓ | NULL | - |
| `W_DOUBLE` | int(11) | ✓ | NULL | - |
| `H_DOUBLE` | int(11) | ✓ | NULL | - |
| `ESBOTON` | tinyint(4) | ✓ | NULL | - |
| `NUMEROMESA` | smallint(6) | ✓ | NULL | - |
| `CODVEN` | varchar(15) | ✗ | - | - |
| `IDAREA` | varchar(15) | ✗ | - | - |
| `idBoton` | int(11) | ✓ | NULL | - |
| `idImage` | int(11) | ✓ | NULL | - |

**Índices:**
- `MOBILIARIOR_FKMOBCODVEN`: `CODVEN`
- `MOBILIARIOR_FKMOBIDAREA`: `IDAREA`
- `MOBILIARIOR_PKMOBILIARIO`: `IDMOBILIARIO` (UNIQUE)

**Constraints:**
- `MOBILIARIOR_PKMOBILIARIO` (UNIQUE): `IDMOBILIARIO`

---

#### Tabla: `movimientoscaja`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(10) unsigned | ✗ | - | - |
| `CONTROLCAJA` | int(10) unsigned | ✗ | - | - |
| `CONTROLOPERACION` | varchar(19) | ✗ | - | - |
| `DENOMINACION` | varchar(40) | ✗ | - | - |
| `VALOR` | decimal(17,2) | ✗ | - | - |
| `CANTIDAD` | int(11) | ✗ | - | - |
| `OPERACION` | varchar(7) | ✗ | - | - |
| `TIPTRAN` | varchar(10) | ✗ | - | - |
| `FECHAHORA` | timestamp | ✗ | current_timestamp() | - |

**Clave Primaria:** `CONTROL`

---

#### Tabla: `movimientoscajatemp`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | int(10) unsigned | ✗ | - | - |
| `CONTROLCAJA` | int(10) unsigned | ✗ | - | - |
| `DENOMINACION` | varchar(40) | ✗ | - | - |
| `VALOR` | decimal(17,2) | ✗ | - | - |
| `CANTIDAD` | int(11) | ✗ | - | - |

**Clave Primaria:** `CONTROL`

---

#### Tabla: `movprod`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CODPRO` | varchar(15) | ✗ | - | - |
| `TIPINV` | tinyint(4) | ✗ | - | - |
| `FECULTCOMP` | int(11) | ✓ | NULL | - |
| `NUMULTCOMPRA` | varchar(15) | ✓ | NULL | - |
| `CANTULTCOMP` | decimal(13,3) | ✓ | NULL | - |
| `IDPROVEE` | varchar(15) | ✓ | NULL | - |
| `NOMPROVEE` | varchar(60) | ✓ | NULL | - |
| `NOMRESPONS` | varchar(40) | ✓ | NULL | - |
| `FECULTVENT` | int(11) | ✓ | NULL | - |
| `NUMULTVENT` | varchar(15) | ✓ | NULL | - |
| `CANTULTVENT` | decimal(13,3) | ✓ | NULL | - |
| `IDCLIEN` | varchar(15) | ✓ | NULL | - |
| `NOMCLIENTE` | varchar(60) | ✓ | NULL | - |
| `NOMVENDEDOR` | varchar(40) | ✓ | NULL | - |

**Índices:**
- `Key_MPRD01`: `CODPRO`, `TIPINV` (UNIQUE)
- `Key_MPRD02`: `CODPRO`

**Constraints:**
- `Key_MPRD01` (UNIQUE): `CODPRO`, `TIPINV`

---

#### Tabla: `operacio`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `OPERACIONES` | varchar(30) | ✗ | - | - |

**Índices:**
- `KeyOper01`: `OPERACIONES` (UNIQUE)

**Constraints:**
- `KeyOper01` (UNIQUE): `OPERACIONES`

---

#### Tabla: `otros_cargos`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `id_encabezado` | int(10) unsigned | ✗ | - | - |
| `clave` | varchar(50) | ✓ | NULL | - |
| `otc_tipo` | varchar(2) | ✓ | NULL | - |
| `otc_monto` | decimal(18,5) | ✓ | 0.00000 | - |
| `otc_detalle` | varchar(160) | ✓ | NULL | - |
| `otc_porcentaje` | decimal(6,5) | ✓ | 0.00000 | - |
| `otc_nombre` | varchar(100) | ✓ | NULL | - |
| `otc_identificacion` | varchar(12) | ✓ | NULL | - |

---

#### Tabla: `productoscr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✓ | NULL | - |
| `cabys` | varchar(13) | ✓ | NULL | - |
| `Unidad_medida` | varchar(15) | ✓ | NULL | - |
| `Partida_arancelaria` | varchar(15) | ✓ | NULL | - |
| `Descripcion_larga` | varchar(1000) | ✓ | NULL | - |

---

#### Tabla: `servicioscr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `CODPRO` | varchar(15) | ✓ | NULL | - |
| `cabys` | varchar(13) | ✓ | NULL | - |
| `Unidad_medida` | varchar(15) | ✓ | NULL | - |
| `Es_otro_cargo` | smallint(6) | ✓ | NULL | - |
| `Tipo_otro_cargo` | varchar(2) | ✓ | NULL | - |
| `Cedula_tercero` | varchar(12) | ✓ | NULL | - |
| `Nombre_tercero` | varchar(100) | ✓ | NULL | - |
| `Descripcion_larga` | varchar(100) | ✓ | NULL | - |

---

#### Tabla: `tipimpfis`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `MODELOIMPFISCAL` | tinyint(4) | ✗ | - | - |
| `NOMBREIMPFISCAL` | varchar(60) | ✓ | NULL | - |
| `PAISIMPFISCAL` | varchar(60) | ✓ | NULL | - |
| `FABRICANTE` | varchar(60) | ✓ | NULL | - |

**Índices:**
- `TIMP_KEYTIMP01`: `MODELOIMPFISCAL`
- `TIMP_KEYTIMP02`: `NOMBREIMPFISCAL`
- `TIMP_KEYTIMP03`: `PAISIMPFISCAL`
- `TIMP_KEYTIMP04`: `FABRICANTE`

---

#### Tabla: `unidadescr`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `id` | int(10) unsigned | ✗ | - | - |
| `Codigo` | varchar(10) | ✓ | NULL | - |
| `Descripcion` | varchar(60) | ✓ | NULL | - |

**Clave Primaria:** `id`

---

#### Tabla: `usuarios`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `id` | int(11) | ✗ | - | - |
| `username` | varchar(50) | ✗ | - | - |
| `email` | varchar(100) | ✗ | - | - |
| `full_name` | varchar(100) | ✓ | NULL | - |
| `hashed_password` | varchar(255) | ✗ | - | - |
| `is_active` | tinyint(1) | ✓ | NULL | - |
| `is_admin` | tinyint(1) | ✓ | NULL | - |
| `created_at` | datetime | ✓ | NULL | - |
| `updated_at` | datetime | ✓ | NULL | - |

**Clave Primaria:** `id`

**Índices:**
- `ix_usuarios_created_at`: `created_at`
- `ix_usuarios_email`: `email` (UNIQUE)
- `ix_usuarios_id`: `id`
- `ix_usuarios_is_active`: `is_active`
- `ix_usuarios_username`: `username` (UNIQUE)

**Constraints:**
- `ix_usuarios_username` (UNIQUE): `username`
- `ix_usuarios_email` (UNIQUE): `email`

---

#### Tabla: `vehodcd`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `PLACA` | varchar(19) | ✓ | NULL | - |
| `NROSINIESTRO` | varchar(20) | ✓ | NULL | - |
| `NROODC` | varchar(60) | ✓ | NULL | - |
| `CODIGOC` | varchar(25) | ✓ | NULL | - |
| `NUN_POLIZA` | varchar(20) | ✓ | NULL | - |
| `FECHA_ODC` | int(11) | ✓ | NULL | - |
| `CODIGOP` | varchar(15) | ✓ | NULL | - |
| `DIR_DESTINO` | varchar(60) | ✓ | NULL | - |
| `NOMBREANALISTA` | varchar(40) | ✓ | NULL | - |
| `VEH_MARCA` | varchar(30) | ✓ | NULL | - |
| `VEH_VERSION` | varchar(60) | ✓ | NULL | - |
| `CODPRO` | varchar(15) | ✗ | - | - |
| `CANTIDAD` | decimal(17,2) | ✓ | NULL | - |
| `COSTOUNI` | decimal(17,2) | ✓ | NULL | - |
| `ENTREGADO` | tinyint(4) | ✓ | NULL | - |

**Índices:**
- `VEHD_KEYVEHSD01`: `CONTROL`, `CODPRO` (UNIQUE)

**Constraints:**
- `VEHD_KEYVEHSD01` (UNIQUE): `CONTROL`, `CODPRO`

---

#### Tabla: `vehodch`
**Columnas:**
| Columna | Tipo | Nullable | Default | Comentario |
|---------|------|----------|---------|------------|
| `CONTROL` | varchar(19) | ✗ | - | - |
| `PLACA` | varchar(19) | ✓ | NULL | - |
| `NROSINIESTRO` | varchar(20) | ✓ | NULL | - |
| `NROODC` | varchar(60) | ✓ | NULL | - |
| `NUN_POLIZA` | varchar(20) | ✓ | NULL | - |
| `FECHA_ODC` | int(11) | ✓ | NULL | - |
| `DIR_DESTINO` | varchar(60) | ✓ | NULL | - |
| `NOMBREANALISTA` | varchar(40) | ✓ | NULL | - |
| `VEH_MARCA` | varchar(30) | ✓ | NULL | - |
| `VEH_VERSION` | varchar(60) | ✓ | NULL | - |
| `EMP_SOLICITANTE` | varchar(60) | ✓ | NULL | - |
| `EMP_ENVIO` | varchar(60) | ✓ | NULL | - |
| `GUIA_ENVIO` | varchar(20) | ✓ | NULL | - |

**Índices:**
- `VEHH_KEYVEHSH01`: `CONTROL` (UNIQUE)
- `VEHH_KEYVEHSH02`: `PLACA`, `NROSINIESTRO`, `NROODC`
- `VEHH_KEYVEHSH03`: `NROSINIESTRO` (UNIQUE)
- `VEHH_KEYVEHSH04`: `NROODC` (UNIQUE)

**Constraints:**
- `VEHH_KEYVEHSH01` (UNIQUE): `CONTROL`
- `VEHH_KEYVEHSH03` (UNIQUE): `NROSINIESTRO`
- `VEHH_KEYVEHSH04` (UNIQUE): `NROODC`

---

### Funciones (1)

#### Función: `asFnNroItems`
**Retorna:** `int(11)`

---


## Información de Generación

- **Generado por:** DBManager v0.1.0
- **Fecha:** 2026-01-01 20:09:57
- **Este documento fue generado automáticamente. No editar manualmente.**

---

*Documentación técnica de base de datos | DBManager*
