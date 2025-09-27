# created by grrchen and released under the LGPLv3 :-)

# Standard library imports.
from browser import document, window, console, ajax
import javascript


# Related third party imports.

# Local application/library specific imports.

search_params = window.URLSearchParams.new(window.location.search)

BOOL_MAPPING = {"true": True, "false": False}

def to_bool(v):
    t = type(v)
    if t is bool:
        return v
    elif t is str:
        return BOOL_MAPPING.get(v.lower())
    elif t is int:
        return v == True


template_cache: dict = {}

def load_template(url, onok=None, onerror=None):
    template_doc = None
    status: int = 0
    from_cache: bool = False
    def on_complete(req):
        nonlocal template_doc
        nonlocal status
        status = req.status
        if req.status == 200 or req.status == 0:
            template = req.text
            dom_parser = window.DOMParser.new()
            template_doc = dom_parser.parseFromString(template, 'text/html')
        else:
            console.error(req.status)
            if onok is not None:
                onerror(req.status)
    template_node = template_cache.get(url, None)
    if template_node is None:
        response = ajax.get(url, blocking=True, oncomplete=on_complete)
        from_cache = True
        if status == 200:
            template_node = template_doc.querySelector("template")
            template_cache[url] = template_node
            document.body.appendChild(template_node)
    if status == 200 or from_cache:
        if onok is not None:
            onok(template_node)


async def load_template_async(url):
    response = await window.fetch(url)
    if response.status == 200 or response.status == 0:
        template = await response.text()
        dom_parser = window.DOMParser.new()
        template_doc = dom_parser.parseFromString(template, 'text/html')
        template_node = template_doc.querySelector("template")
        document.body.appendChild(template_node)


def get_theme():
    theme = search_params.get("theme")
    if theme is javascript.NULL:
        theme = "default"
    return theme

