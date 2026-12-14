"""Registro único de fuentes en formato APA 7 (decisión del 2026-12-08, primera revisión del Ing. Gobbe).

Cada etapa crea un Citador, cita en el texto con R.c(clave) -> "(Autor, año)" o R.n(clave) -> "(año)"
(cita narrativa, cuando el autor ya se nombra en la oración) y al final agrega d.referencias(R.lista()).
La lista sale ordenada alfabéticamente, con sangría francesa, título en cursiva y fecha de acceso.

Fechas de acceso: 4 de diciembre de 2026 para los precios tomados en la etapa de Costos; 8 de diciembre de 2026
para el resto (todas las URL se volvieron a abrir ese día).
"""

import unicodedata

AC_COSTOS = "4 de diciembre de 2026"
AC = "8 de diciembre de 2026"
BO = "Boletín Oficial de la República Argentina"


def _web(autor, fecha, titulo, url, acceso=AC, sitio=None, cita=None, anio=None, extra=None):
    runs = [(f"{autor.rstrip('.')}. ({fecha}). ", {}), (titulo, {"i": True})]
    if extra:
        runs.append((f" {extra}", {}))
    runs.append((". ", {}))
    if sitio:
        runs.append((f"{sitio}. ", {}))
    runs += [(f"Recuperado el {acceso} de ", {}), (url, {"link": url})]
    return {"cita": cita or autor, "anio": anio or fecha.split(",")[0], "runs": runs}


def _ley(nombre, anio, dia_mes, titulo, publicacion, url, acceso=AC, boletin=BO):
    runs = [(f"{nombre}. ({anio}, {dia_mes}). ", {}), (titulo, {"i": True}),
            (f". {boletin}, {publicacion}. Recuperado el {acceso} de ", {}), (url, {"link": url})]
    return {"cita": nombre, "anio": anio, "runs": runs}


def _obra(autor, anio, titulo, resto, cita):
    return {"cita": cita, "anio": anio, "runs": [(f"{autor.rstrip('.')}. ({anio}). ", {}), (titulo, {"i": True}),
                                                 (f" {resto}", {})]}


CATEDRA = "Cátedra Proyecto Final, Universidad Tecnológica Nacional, Facultad Regional Delta."
# Material de la cátedra (decisión del usuario, 2026-12-08): va en Referencias, pero en el texto NO se cita
# entre paréntesis (nada de "(Gobbe y Tua, 2026)"); se lo nombra como "la cátedra" y se registra con R.ref().

REFS = {
    # ------------------------------------------------------------ material de cátedra y bibliografía
    "sapag": _obra("Sapag Chain, N. y Sapag Chain, R.", "2008", "Preparación y evaluación de proyectos",
                   "(5.ª ed.). McGraw-Hill Interamericana.", "Sapag Chain y Sapag Chain"),
    "cat_mercado": _obra("Gobbe, J. L. y Tua, D.", "2026", "Estudio de mercado",
                 "[Diapositivas de clase]. " + CATEDRA, "Gobbe y Tua"),
    "cat_riesgos": _obra("Gobbe, J. L. y Tua, D.", "2025", "Análisis de riesgos",
                 "[Diapositivas de clase]. " + CATEDRA, "Gobbe y Tua"),
    "cat_legal": _obra("Gobbe, J. L. y Tua, D.", "2026", "Responsabilidad legal",
                 "[Diapositivas de clase]. " + CATEDRA, "Gobbe y Tua"),
    "cat_inversion": _obra("Gobbe, J. L. y Tua, D.", "2026", "Inversión",
                 "[Diapositivas de clase]. " + CATEDRA, "Gobbe y Tua"),
    "cat_rentabilidad": _obra("Gobbe, J. L. y Tua, D.", "2026", "Rentabilidad",
                 "[Diapositivas de clase]. " + CATEDRA, "Gobbe y Tua"),
    "cat_financiamiento": _obra("Gobbe, J. L. y Tua, D.", "2026", "Financiamiento",
                 "[Diapositivas de clase]. " + CATEDRA, "Gobbe y Tua"),
    "cat_ambiental": _obra("Gobbe, J. L. y Tua, D.", "2025", "Impacto ambiental",
                 "[Diapositivas de clase]. " + CATEDRA, "Gobbe y Tua"),
    "propuesta": _obra("Ancherama, I., Della Vecchia, P. B., González, T. I., Sánchez, A., Trotta, M. y Vázquez, J.",
                       "2026", "Scandalo: propuesta técnica",
                       "[Presentación inédita]. Universidad Tecnológica Nacional, Facultad Regional Delta.",
                       "Ancherama et al."),

    # ------------------------------------------------------------ estadísticas y prensa
    "indec_ipc": _web("Instituto Nacional de Estadística y Censos [INDEC]", "2026, 14 de mayo",
                      "Índice de precios al consumidor (IPC). Abril de 2026",
                      "https://www.indec.gob.ar/uploads/informesdeprensa/ipc_05_2680b692d2f5.pdf",
                      extra="(Informes técnicos, Vol. 10, n.° 117)", cita="INDEC"),
    "lanacion": _web("Giambartolomei, M.", "2017, 24 de diciembre",
                     "Casi el 60% de los locales gastronómicos se concentran en siete barrios porteños",
                     "https://www.lanacion.com.ar/buenos-aires/casi-el-60-de-los-locales-gastronomicos-se-"
                     "concentran-en-siete-barrios-portenos-nid2095107/", sitio="La Nación", cita="Giambartolomei"),
    "turismo_bolsillo": _web("Turismo de Bolsillo", "2026, 28 de julio",
                             "Guía MICHELIN 2026: Buenos Aires consolida su lugar como capital gastronómica",
                             "https://www.turismodebolsillo.com.ar/2026/07/28/guia-michelin-2026-buenos-aires-capital-gastronomica/",
                             acceso="9 de diciembre de 2026"),
    "iapp": _web("Fernández, D.", "2026, 1 de junio",
                 "Se impulsa un nuevo proyecto de reforma del régimen de protección de datos en Argentina",
                 "https://iapp.org/news/a/se-impulsa-un-nuevo-proyecto-de-reforma-del-r-gimen-de-protecci-n-de-"
                 "datos-en-argentina", sitio="International Association of Privacy Professionals", cita="Fernández"),

    # ------------------------------------------------------------ normas
    "ley25326": _ley("Ley 25.326", "2000", "4 de octubre", "Protección de los datos personales", "2 de noviembre de 2000",
                     "https://www.argentina.gob.ar/normativa/nacional/64790/texto"),
    "dec1558": _ley("Decreto 1558/2001", "2001", "29 de noviembre",
                    "Reglamentación de la Ley 25.326 de protección de los datos personales", "3 de diciembre de 2001",
                    "https://www.argentina.gob.ar/normativa/nacional/decreto-1558-2001-70368/texto"),
    "ley26388": _ley("Ley 26.388", "2008", "4 de junio", "Modificación del Código Penal (delitos informáticos)",
                     "25 de junio de 2008", "https://www.argentina.gob.ar/normativa/nacional/ley-26388-141790/texto"),
    "ley11723": _ley("Ley 11.723", "1933", "26 de septiembre", "Régimen legal de la propiedad intelectual",
                     "30 de septiembre de 1933", "https://www.argentina.gob.ar/normativa/nacional/ley-11723-42755/texto"),
    "ley22362": _ley("Ley 22.362", "1980", "26 de diciembre", "Marcas y designaciones", "2 de enero de 1981",
                     "https://www.argentina.gob.ar/normativa/nacional/18803/texto"),
    "ley24240": _ley("Ley 24.240", "1993", "22 de septiembre", "Defensa del consumidor", "15 de octubre de 1993",
                     "https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/texto"),
    "ccyc": _ley("Ley 26.994", "2014", "1 de octubre", "Código Civil y Comercial de la Nación", "8 de octubre de 2014",
                 "https://www.argentina.gob.ar/normativa/nacional/235975/texto"),
    "ley19550": _ley("Ley 19.550", "1972", "3 de abril", "Ley General de Sociedades", "25 de abril de 1972",
                     "https://www.argentina.gob.ar/normativa/nacional/ley-19550-25553"),
    "ley25675": _ley("Ley 25.675", "2002", "6 de noviembre", "Ley General del Ambiente", "28 de noviembre de 2002",
                     "https://www.argentina.gob.ar/normativa/nacional/ley-25675-79980/texto"),
    "ley14321": _ley("Ley 14.321", "2011", "22 de noviembre",
                     "Gestión sustentable de residuos de aparatos eléctricos y electrónicos (RAEE)",
                     "15 de diciembre de 2011", "https://normas.gba.gob.ar/ar-b/ley/2011/14321/11491",
                     boletin="Boletín Oficial de la Provincia de Buenos Aires"),
    "ley6392": _ley("Ley 6.392", "2020", "10 de diciembre", "Régimen de promoción de las tecnologías de la información y de las comunicaciones en el Distrito Tecnológico de la Ciudad Autónoma de Buenos Aires",
                    "8 de enero de 2021", "https://boletinoficial.buenosaires.gob.ar/normativaba/norma/539130",
                    acceso="9 de diciembre de 2026", boletin="Boletín Oficial de la Ciudad de Buenos Aires"),
    "iso14001": _web("International Organization for Standardization [ISO]", "2015",
                     "ISO 14001:2015. Environmental management systems — Requirements with guidance for use",
                     "https://www.iso.org/standard/60857.html", cita="ISO"),
    "iso14001_2026": _web("International Organization for Standardization [ISO]", "2026",
                          "ISO 14001:2026. Environmental management systems — Requirements with guidance for use",
                          "https://www.iso.org/standard/14001", cita="ISO"),
    "aaip": _web("Agencia de Acceso a la Información Pública [AAIP]", "s.f.",
                 "Trámites ante el Registro Nacional de Bases de Datos Personales",
                 "https://www.argentina.gob.ar/aaip/datospersonales/tramites", sitio="Argentina.gob.ar", cita="AAIP"),
    "aaip_responsable": _web("Agencia de Acceso a la Información Pública [AAIP]", "s.f.",
                             "Inscribir un responsable de bases de datos personales privadas",
                             "https://www.argentina.gob.ar/servicio/inscribir-un-responsable-de-bases-de-datos-"
                             "personales-privadas", sitio="Argentina.gob.ar", cita="AAIP",
                             acceso="14 de diciembre de 2026"),
    "aaip_base": _web("Agencia de Acceso a la Información Pública [AAIP]", "s.f.",
                      "Registrar bases de datos personales privadas",
                      "https://www.argentina.gob.ar/registrar-bases-de-datos-personales-privadas",
                      sitio="Argentina.gob.ar", cita="AAIP", acceso="14 de diciembre de 2026"),

    "padron_caba": _web("Indicadores AR", "s.f.-a", "Empresas de servicios de expendio de comidas y bebidas en establecimientos con servicio de mesa y/o en mostrador n.c.p. en Ciudad Autónoma de Buenos Aires: padrón",
                        "https://indicadores.ar/empresas/sector/561019/caba", cita="Indicadores AR", anio="s.f.-a"),
    "padron_pba": _web("Indicadores AR", "s.f.-b", "Empresas de servicios de expendio de comidas y bebidas en establecimientos con servicio de mesa y/o en mostrador n.c.p. en Buenos Aires: padrón",
                       "https://indicadores.ar/empresas/sector/servicios-de-expendio-de-comidas-y-bebidas-en-establecimientos-con-servicio-de-mesa-y-o-en-mostrador-n-c-p/buenos-aires", cita="Indicadores AR", anio="s.f.-b"),
    "cpciba_honorarios": _web("Consejo Profesional de Ciencias Informáticas de la Provincia de Buenos Aires", "2026",
                              "Tabla de referencia de honorarios: actualización diciembre 2026",
                              "https://plataforma.cpciba.org.ar/autogestion/honorarios", acceso="9 de diciembre de 2026",
                              cita="Consejo Profesional de Ciencias Informáticas de la Provincia de Buenos Aires"),
    "marketman": _web("MarketMan", "s.f.", "Pricing", "https://www.marketman.com/pricing"),
    "haddock": _web("Haddock", "s.f.", "El software definitivo para la gestión de restaurantes",
                    "https://www.haddock.app"),

    # ------------------------------------------------------------ precios (Costos)
    "bna": _web("Banco de la Nación Argentina", "s.f.", "Cotización de divisas", "https://www.bna.com.ar/Personas",
                acceso=AC_COSTOS),
    "ml": _web("Mercado Libre Argentina", "s.f.", "Notebooks", "https://www.mercadolibre.com.ar",
               acceso=AC_COSTOS, extra="[Publicación de venta consultada por el equipo]"),
    "vercel": _web("Vercel", "s.f.", "Vercel pricing: Hobby, Pro, and Enterprise plans", "https://vercel.com/pricing",
                   acceso=AC_COSTOS),
    "render": _web("Render", "s.f.", "Pricing", "https://render.com/pricing", acceso=AC_COSTOS),
    "supabase_precios": _web("Supabase", "s.f.", "Pricing & fees", "https://supabase.com/pricing", acceso=AC_COSTOS),
    "nic": _web("NIC Argentina", "s.f.", "Aranceles de registro de dominios", "https://nic.ar", acceso=AC_COSTOS),
    "deepseek_precios": _web("DeepSeek", "s.f.", "Models & pricing",
                             "https://api-docs.deepseek.com/quick_start/pricing", acceso=AC_COSTOS,
                             sitio="DeepSeek API Docs"),
    "inpi": _web("Instituto Nacional de la Propiedad Industrial [INPI]", "s.f.", "Aranceles",
                 "https://portaltramites.inpi.gob.ar/InfoPortal/Aranceles", acceso=AC_COSTOS, cita="INPI"),
    "figma": _web("Figma", "s.f.", "Plans & pricing", "https://www.figma.com/pricing", acceso=AC_COSTOS),

    "whatsapp": _web("WhatsApp", "s.f.", "Cómo usar la función de clic para chatear",
                     "https://faq.whatsapp.com/5913398998672934", sitio="Servicio de ayuda de WhatsApp"),
    "brevo": _web("Brevo", "s.f.", "Pricing plans", "https://www.brevo.com/pricing/"),

    # ------------------------------------------------------------ servicios y software
    "deepseek_priv": _web("DeepSeek", "2026, 10 de febrero", "DeepSeek privacy policy",
                          "https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html"),
    "deepseek_tos": _web("DeepSeek", "2026, 29 de abril", "DeepSeek open platform terms of service",
                         "https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html"),
    "supa_regiones": _web("Supabase", "s.f.", "Available regions", "https://supabase.com/docs/guides/platform/regions",
                          sitio="Supabase Docs"),
    "supa_backups": _web("Supabase", "s.f.", "Database backups", "https://supabase.com/docs/guides/platform/backups",
                         sitio="Supabase Docs"),
    "supa_s3": _web("Supabase", "s.f.", "S3 compatibility",
                    "https://supabase.com/docs/guides/storage/s3/compatibility", sitio="Supabase Docs"),
    "supa_google": _web("Supabase", "s.f.", "Sign in with Google",
                        "https://supabase.com/docs/guides/auth/social-sign-in/auth-google", sitio="Supabase Docs",
                        acceso="9 de diciembre de 2026"),
    "iso_29148": _web("International Organization for Standardization", "2018",
                      "ISO/IEC/IEEE 29148:2018. Systems and software engineering — Life cycle processes — "
                      "Requirements engineering", "https://www.iso.org/standard/72089.html", cita="ISO",
                      acceso="9 de diciembre de 2026"),
    "uml": _web("Object Management Group", "2017", "OMG Unified Modeling Language (OMG UML), versión 2.5.1",
                "https://www.omg.org/spec/UML/2.5.1", cita="Object Management Group", acceso="9 de diciembre de 2026"),
    "supa_jwt": _web("Supabase", "s.f.", "JSON Web Token (JWT)", "https://supabase.com/docs/guides/auth/jwts",
                     sitio="Supabase Docs"),
    "angular": _web("Google", "s.f.", "Angular", "https://github.com/angular/angular", sitio="GitHub",
                    extra="[Software]"),
    "spring": _web("Spring Projects", "s.f.", "Spring Boot", "https://github.com/spring-projects/spring-boot", sitio="GitHub",
                   extra="[Software]"),
    "postgresql": _web("The PostgreSQL Global Development Group", "s.f.", "PostgreSQL license",
                       "https://www.postgresql.org/about/licence/", cita="PostgreSQL Global Development Group"),
    "doctr": _web("Mindee", "s.f.", "docTR: Document Text Recognition", "https://github.com/mindee/doctr",
                  sitio="GitHub", extra="[Software]"),
    "pdfminer": _web("pdfminer.six contributors", "s.f.", "pdfminer.six", "https://github.com/pdfminer/pdfminer.six",
                     sitio="GitHub", extra="[Software]", cita="pdfminer.six contributors"),
    "tesseract": _web("Tesseract OCR contributors", "s.f.", "Tesseract open source OCR engine",
                      "https://github.com/tesseract-ocr/tesseract", sitio="GitHub", extra="[Software]",
                      cita="Tesseract OCR contributors"),
    # Diseño (2026-12-14)
    "gof": _obra("Gamma, E., Helm, R., Johnson, R. y Vlissides, J.", "1994", "Design patterns: Elements of reusable "
                 "object-oriented software", "Addison-Wesley.", "Gamma et al."),
    "fowler_peaa": _obra("Fowler, M.", "2002", "Patterns of enterprise application architecture", "Addison-Wesley.",
                         "Fowler"),
    "chen": {"cita": "Chen", "anio": "1976", "runs": [("Chen, P. P. (1976). The entity-relationship model: Toward a "
                                                         "unified view of data. ", {}),
                                                        ("ACM Transactions on Database Systems, 1", {"i": True}),
                                                        ("(1), 9-36.", {})]},
    "pg_select": _web("The PostgreSQL Global Development Group", "s.f.", "SELECT", "https://www.postgresql.org/docs/"
                      "current/sql-select.html", sitio="PostgreSQL 19 Documentation",
                      cita="PostgreSQL Global Development Group", acceso="14 de diciembre de 2026"),
    "ms_multitenant": _web("Microsoft", "2026, 27 de agosto", "Multitenant SaaS patterns: Azure SQL Database",
                           "https://learn.microsoft.com/en-us/azure/azure-sql/database/saas-tenancy-app-design-"
                           "patterns", sitio="Microsoft Learn", acceso="14 de diciembre de 2026"),
    "angular_di": _web("Google", "s.f.", "Dependency injection in Angular", "https://angular.dev/guide/di",
                       sitio="Angular", acceso="14 de diciembre de 2026"),
    "spring_eventos": _web("Spring Projects", "s.f.", "Additional capabilities of the ApplicationContext",
                           "https://docs.spring.io/spring-framework/reference/core/beans/context-introduction.html",
                           sitio="Spring Framework Reference Documentation", acceso="14 de diciembre de 2026"),
    # Arquitectura (2026-12-14)
    "supa_rls": _web("Supabase", "s.f.", "Row Level Security", "https://supabase.com/docs/guides/database/postgres/"
                     "row-level-security", sitio="Supabase Docs", acceso="14 de diciembre de 2026"),
    "supa_limites": _web("Supabase", "s.f.", "Auth rate limits", "https://supabase.com/docs/guides/auth/rate-limits",
                         sitio="Supabase Docs", acceso="14 de diciembre de 2026"),
    "supa_hooks": _web("Supabase", "s.f.", "Auth hooks", "https://supabase.com/docs/guides/auth/auth-hooks",
                       sitio="Supabase Docs", acceso="14 de diciembre de 2026"),
    "supa_smtp": _web("Supabase", "s.f.", "Send emails with custom SMTP",
                      "https://supabase.com/docs/guides/auth/auth-smtp", sitio="Supabase Docs",
                      acceso="14 de diciembre de 2026"),
    "render_lenguajes": _web("Render", "s.f.", "Supported languages", "https://render.com/docs/language-support",
                             sitio="Render Docs", acceso="14 de diciembre de 2026"),
    "render_deploys": _web("Render", "s.f.", "Deploying on Render", "https://render.com/docs/deploys",
                           sitio="Render Docs", acceso="14 de diciembre de 2026"),
    "render_free": _web("Render", "s.f.", "Deploy for free", "https://render.com/docs/free", sitio="Render Docs",
                        acceso="14 de diciembre de 2026"),
    "bass": _obra("Bass, L., Clements, P. y Kazman, R.", "2012", "Software architecture in practice",
                  "(3.ª ed.). Addison-Wesley.", "Bass et al."),
    "kruchten": {"cita": "Kruchten", "anio": "1995", "runs": [("Kruchten, P. B. (1995). The 4+1 view model of "
                                                                 "architecture. ", {}),
                                                                ("IEEE Software, 12", {"i": True}),
                                                                ("(6), 42-50.", {})]},
    "junit": _web("The JUnit Team", "s.f.", "JUnit", "https://junit.org/", acceso="14 de diciembre de 2026"),
    "mockito": _web("Mockito", "s.f.", "Mockito framework site", "https://site.mockito.org/",
                    acceso="14 de diciembre de 2026"),
    "pytest": _web("pytest-dev", "s.f.", "pytest: helps you write better programs", "https://docs.pytest.org/en/"
                   "stable/", acceso="14 de diciembre de 2026"),
    "angular_testing": _web("Google", "s.f.", "Unit testing", "https://angular.dev/guide/testing", sitio="Angular",
                            acceso="14 de diciembre de 2026"),
    "github_actions": _web("GitHub", "s.f.", "GitHub Actions billing",
                           "https://docs.github.com/en/billing/concepts/product-billing/github-actions",
                           sitio="GitHub Docs", acceso="14 de diciembre de 2026"),
    "playwright": _web("Microsoft", "s.f.", "Playwright: Fast and reliable end-to-end testing for modern web apps",
                       "https://playwright.dev/", acceso="14 de diciembre de 2026"),
    "postman": _web("Postman", "s.f.", "Write scripts to test API response data in Postman",
                    "https://learning.postman.com/docs/tests-and-scripts/write-scripts/test-scripts/",
                    sitio="Postman Docs", acceso="14 de diciembre de 2026"),
}


def _orden(ref):
    texto = "".join(t for t, _ in ref["runs"]).lower()
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()


def letras_globales(claves):
    """Letras APA (s.f.-a, s.f.-b…) para un conjunto de fuentes: solo donde coinciden autor y año, en el orden
    alfabético de la lista. Las usa el documento integrador, que tiene una única lista de Referencias."""
    grupos = {}
    for k in sorted(claves, key=lambda k: _orden(REFS[k])):
        grupos.setdefault((REFS[k]["cita"], REFS[k]["anio"]), []).append(k)
    return {k: "abcdefghijklmnopqrstuvwxyz"[i] for g in grupos.values() if len(g) > 1 for i, k in enumerate(g)}


class Citador:
    """Registra las fuentes citadas en una etapa y arma su lista de referencias."""

    # El integrador fija estas dos para todo el documento: letras comunes y registro de las fuentes usadas.
    LETRAS_GLOBALES = None
    REGISTRO = None

    def __init__(self, letras=None):
        """letras: {clave: "a"} para distinguir obras del mismo autor y año en esta etapa (APA: s.f.-a, s.f.-b).
        Las letras se asignan siguiendo el orden alfabético de los títulos."""
        self.usadas = []
        self.letras = Citador.LETRAS_GLOBALES if Citador.LETRAS_GLOBALES is not None else (letras or {})

    def _usar(self, clave):
        if clave not in REFS:
            raise KeyError(f"Referencia inexistente: {clave}")
        if clave not in self.usadas:
            self.usadas.append(clave)
        if Citador.REGISTRO is not None:
            Citador.REGISTRO.add(clave)
        r = REFS[clave]
        if clave in self.letras:
            letra = self.letras[clave]
            primero = r["runs"][0][0].replace(f"({r['anio']}", f"({r['anio']}-{letra}", 1)
            r = {**r, "anio": f"{r['anio']}-{letra}", "runs": [(primero, r["runs"][0][1])] + r["runs"][1:]}
        return r

    def c(self, *claves):
        """Cita parentética: (Autor, año; Autor, año)."""
        return "(" + "; ".join(f"{r['cita']}, {r['anio']}" for r in map(self._usar, claves)) + ")"

    def n(self, clave):
        """Cita narrativa (el autor ya aparece en la oración): (año)."""
        return f"({self._usar(clave)['anio']})"

    def ref(self, *claves):
        """Registra fuentes para la lista de Referencias sin poner cita en el texto (material de la cátedra)."""
        for k in claves:
            self._usar(k)
        return ""

    def lista(self):
        return [self._usar(k)["runs"] for k in sorted(self.usadas, key=lambda k: _orden(REFS[k]))]
