"""
Servicio para enriquecer el análisis del CV con información de URLs
(GitHub, Portfolio, Website, etc.)
"""
import aiohttp
import asyncio
import ipaddress
import socket
from urllib.parse import urlparse
from bs4 import BeautifulSoup
from typing import Dict, List, Optional
import logging
import re
from app.models.schemas import CVAnalysis

logger = logging.getLogger(__name__)

# Dominios permitidos explícitamente para enrichment
ALLOWED_DOMAINS = {
    "github.com",
    "api.github.com",
    "linkedin.com",
    "www.linkedin.com",
}

# Rangos de IP privados/internos que deben ser bloqueados (SSRF protection)
BLOCKED_IP_RANGES = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("169.254.0.0/16"),
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("::1/128"),
    ipaddress.ip_network("fc00::/7"),
    ipaddress.ip_network("fe80::/10"),
]


def _validate_url(url: str) -> str:
    """
    Valida que una URL sea segura para hacer requests.

    - Solo permite esquema https
    - Bloquea IPs privadas/internas (SSRF protection)
    - Para dominios no allowlisted, solo permite https genérico

    Returns:
        La URL validada

    Raises:
        ValueError si la URL no es segura
    """
    parsed = urlparse(url)

    # Solo permitir HTTPS
    if parsed.scheme != "https":
        raise ValueError(f"Solo se permiten URLs con esquema HTTPS, recibido: {parsed.scheme}")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL sin hostname válido")

    # Resolver hostname a IP y verificar que no sea privada/interna
    try:
        addr_infos = socket.getaddrinfo(hostname, None)
        for addr_info in addr_infos:
            ip = ipaddress.ip_address(addr_info[4][0])
            for blocked_range in BLOCKED_IP_RANGES:
                if ip in blocked_range:
                    raise ValueError(
                        f"URL apunta a una dirección IP privada/interna bloqueada: {hostname}"
                    )
    except socket.gaierror:
        raise ValueError(f"No se pudo resolver el hostname: {hostname}")

    return url


def _is_allowed_domain(url: str) -> bool:
    """Verifica si el dominio de la URL está en la lista de permitidos"""
    parsed = urlparse(url)
    hostname = parsed.hostname or ""
    return hostname in ALLOWED_DOMAINS


class URLEnrichmentService:
    """
    Servicio para extraer información adicional de URLs del candidato
    (GitHub, portfolio, website)
    """

    def __init__(self):
        self.timeout = aiohttp.ClientTimeout(total=10)  # 10 segundos máximo por URL
        self.user_agent = "IAgentek-Talent-Matcher/1.0 (Contact: azull.samael@gmail.com)"

    async def enrich_from_urls(self, cv_analysis: CVAnalysis) -> Dict:
        """
        Enriquece el análisis del CV con datos de URLs públicas

        Args:
            cv_analysis: Análisis del CV que contiene URLs

        Returns:
            Diccionario con datos enriquecidos:
            {
                'additional_skills': List[str],
                'projects': List[Dict],
                'github_stats': Dict,
                'portfolio_info': Dict
            }
        """
        enriched_data = {
            'additional_skills': [],
            'projects': [],
            'github_stats': {},
            'portfolio_info': {},
            'total_new_skills': 0
        }

        tasks = []

        # GitHub
        if cv_analysis.github:
            tasks.append(self._enrich_from_github(cv_analysis.github, enriched_data))

        # Portfolio
        if cv_analysis.portfolio:
            tasks.append(self._enrich_from_portfolio(cv_analysis.portfolio, enriched_data))

        # Website
        if cv_analysis.website:
            tasks.append(self._enrich_from_website(cv_analysis.website, enriched_data))

        # Ejecutar todas las tareas en paralelo
        if tasks:
            logger.info(f"Enriqueciendo con {len(tasks)} URL(s)...")
            await asyncio.gather(*tasks, return_exceptions=True)

            # Deduplicar skills
            enriched_data['additional_skills'] = list(set(enriched_data['additional_skills']))
            enriched_data['total_new_skills'] = len(enriched_data['additional_skills'])

            logger.info(f"Enrichment completado: {enriched_data['total_new_skills']} skills adicionales")

        return enriched_data

    async def _enrich_from_github(self, github_url: str, enriched_data: Dict):
        """
        Extrae datos de GitHub usando su API pública
        """
        try:
            # Validar URL
            _validate_url(github_url)

            # Extraer username de la URL
            match = re.search(r'github\.com/([^/]+)', github_url)
            if not match:
                logger.warning(f"No se pudo extraer username de GitHub: {github_url}")
                return

            username = match.group(1)
            logger.info(f"Analizando GitHub: {username}")

            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                # 1. Obtener info del usuario
                user_url = f"https://api.github.com/users/{username}"
                # Validate the constructed API URL too
                _validate_url(user_url)
                headers = {'User-Agent': self.user_agent}

                async with session.get(user_url, headers=headers) as response:
                    if response.status != 200:
                        logger.warning(f"GitHub API error: {response.status}")
                        return

                    user_data = await response.json()

                # 2. Obtener repos (top 10 más recientes)
                repos_url = f"https://api.github.com/users/{username}/repos?sort=updated&per_page=10"
                _validate_url(repos_url)

                async with session.get(repos_url, headers=headers) as response:
                    if response.status != 200:
                        logger.warning(f"GitHub repos API error: {response.status}")
                        return

                    repos_data = await response.json()

                # Extraer lenguajes/tecnologías
                languages = []
                projects = []

                for repo in repos_data:
                    if repo.get('language'):
                        languages.append(repo['language'])

                    # Agregar proyecto si tiene descripción
                    if repo.get('description'):
                        projects.append({
                            'name': repo['name'],
                            'description': repo['description'][:200],
                            'language': repo.get('language', 'N/A'),
                            'stars': repo.get('stargazers_count', 0),
                            'url': repo['html_url']
                        })

                # Agregar a enriched_data
                enriched_data['additional_skills'].extend(languages)
                enriched_data['projects'].extend(projects[:5])  # Top 5 proyectos
                enriched_data['github_stats'] = {
                    'public_repos': user_data.get('public_repos', 0),
                    'followers': user_data.get('followers', 0),
                    'bio': user_data.get('bio', ''),
                    'languages': list(set(languages))
                }

                logger.info(f"GitHub: {len(languages)} lenguajes, {len(projects)} proyectos")

        except asyncio.TimeoutError:
            logger.warning(f"Timeout al acceder a GitHub: {github_url}")
        except ValueError as e:
            logger.warning(f"URL de GitHub bloqueada por validación: {e}")
        except Exception as e:
            logger.warning(f"Error en GitHub enrichment: {e}")

    async def _enrich_from_portfolio(self, portfolio_url: str, enriched_data: Dict):
        """
        Extrae información de un portfolio personal usando web scraping
        """
        try:
            # Validar URL (SSRF protection)
            _validate_url(portfolio_url)

            logger.info(f"Analizando Portfolio: {portfolio_url}")

            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                headers = {'User-Agent': self.user_agent}

                async with session.get(portfolio_url, headers=headers) as response:
                    if response.status != 200:
                        logger.warning(f"Portfolio HTTP {response.status}")
                        return

                    html = await response.text()

            # Parsear HTML (usando html.parser built-in de Python)
            soup = BeautifulSoup(html, 'html.parser')

            # Extraer texto
            text = soup.get_text(separator=' ', strip=True)

            # Buscar tecnologías comunes
            tech_patterns = [
                'Python', 'JavaScript', 'TypeScript', 'Java', 'C#', 'C\\+\\+', 'PHP', 'Ruby', 'Go', 'Rust',
                'React', 'Angular', 'Vue', 'Next\\.js', 'Node\\.js', 'Django', 'Flask', 'FastAPI', 'Spring',
                'PostgreSQL', 'MySQL', 'MongoDB', 'Redis', 'Elasticsearch',
                'Docker', 'Kubernetes', 'AWS', 'Azure', 'GCP',
                'Git', 'GitHub', 'GitLab', 'CI/CD',
                'Machine Learning', 'Deep Learning', 'TensorFlow', 'PyTorch', 'scikit-learn',
                'HTML', 'CSS', 'Tailwind', 'Bootstrap', 'Sass',
                'API', 'REST', 'GraphQL', 'WebSocket',
                'Agile', 'Scrum', 'Kanban'
            ]

            techs_found = []
            for tech in tech_patterns:
                if re.search(rf'\b{tech}\b', text, re.IGNORECASE):
                    techs_found.append(tech.replace('\\', ''))  # Limpiar escapes regex

            # Buscar secciones de proyectos
            projects = []
            project_sections = soup.find_all(['div', 'section', 'article'],
                                            class_=re.compile(r'project|portfolio|work', re.I))

            for section in project_sections[:5]:  # Max 5 proyectos
                title = section.find(['h1', 'h2', 'h3', 'h4'])
                desc = section.find(['p', 'div'], class_=re.compile(r'desc|summary', re.I))

                if title:
                    projects.append({
                        'name': title.get_text(strip=True)[:100],
                        'description': desc.get_text(strip=True)[:200] if desc else '',
                        'source': 'portfolio'
                    })

            # Agregar a enriched_data
            enriched_data['additional_skills'].extend(techs_found)
            enriched_data['projects'].extend(projects)
            enriched_data['portfolio_info'] = {
                'technologies_found': len(techs_found),
                'projects_found': len(projects)
            }

            logger.info(f"Portfolio: {len(techs_found)} tecnologías, {len(projects)} proyectos")

        except asyncio.TimeoutError:
            logger.warning(f"Timeout al acceder a Portfolio: {portfolio_url}")
        except ValueError as e:
            logger.warning(f"URL de Portfolio bloqueada por validación: {e}")
        except Exception as e:
            logger.warning(f"Error en Portfolio enrichment: {e}")

    async def _enrich_from_website(self, website_url: str, enriched_data: Dict):
        """
        Extrae información de un website personal (similar a portfolio)
        """
        # Validate URL before delegating
        try:
            _validate_url(website_url)
        except ValueError as e:
            logger.warning(f"URL de Website bloqueada por validación: {e}")
            return

        # Similar a _enrich_from_portfolio, pero más genérico
        await self._enrich_from_portfolio(website_url, enriched_data)
