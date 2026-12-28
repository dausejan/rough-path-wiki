"""MkDocs plugin for alpha-style citations with per-page bibliographies.

- Inline: \\cite{key} -> [Label] clickable link
- Per-page: "References" section at bottom with only cited entries
- Full bibliography page: all entries sorted by label
"""

import re
import os
import glob
import unicodedata
from mkdocs.plugins import BasePlugin
from mkdocs.config import config_options
from pybtex.database import parse_file, BibliographyData


def clean_latex(text):
    """Remove LaTeX escapes, commands, and convert accents to unicode."""
    if not text:
        return ''
    
    accent_map = {
        "'a": "á", "'e": "é", "'i": "í", "'o": "ó", "'u": "ú", "'y": "ý",
        "'A": "Á", "'E": "É", "'I": "Í", "'O": "Ó", "'U": "Ú",
        "`a": "à", "`e": "è", "`i": "ì", "`o": "ò", "`u": "ù",
        "`A": "À", "`E": "È", "`I": "Ì", "`O": "Ò", "`U": "Ù",
        "^a": "â", "^e": "ê", "^i": "î", "^o": "ô", "^u": "û",
        "^A": "Â", "^E": "Ê", "^I": "Î", "^O": "Ô", "^U": "Û",
        '"a': "ä", '"e': "ë", '"i': "ï", '"o': "ö", '"u': "ü", '"y': "ÿ",
        '"A': "Ä", '"E': "Ë", '"I': "Ï", '"O': "Ö", '"U': "Ü",
        "~a": "ã", "~o": "õ", "~n": "ñ",
        "~A": "Ã", "~O": "Õ", "~N": "Ñ",
        "ca": "ç", "cC": "Ç",
    }
    
    for latex, unicode_char in accent_map.items():
        pattern = r"\\" + re.escape(latex[0]) + r"\{?" + re.escape(latex[1]) + r"\}?"
        text = re.sub(pattern, unicode_char, text)
    
    text = re.sub(r'\\([&%#_$])', r'\1', text)
    text = text.replace('---', '—').replace('--', '–')
    text = re.sub(r'\\[a-zA-Z]+\*?', '', text)
    text = re.sub(r'\\(.)', r'\1', text)
    text = text.replace('{', '').replace('}', '')
    text = text.replace('~', ' ')
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def normalize_surname(surname):
    normalized = unicodedata.normalize('NFD', surname)
    ascii_only = ''.join(c for c in normalized if unicodedata.category(c) != 'Mn')
    return ''.join(c for c in ascii_only if c.isalpha())


def generate_alpha_label(entry):
    persons = entry.persons.get('author', [])
    year = clean_latex(entry.fields.get('year', '????'))
    if not persons:
        return f"XXX{year}"
    
    surnames = []
    for person in persons:
        last = person.last_names
        if last:
            raw = ''.join(last)
        else:
            first = person.first_names
            raw = ''.join(first) if first else 'X'
        surnames.append(normalize_surname(clean_latex(raw)))
    
    n = len(surnames)
    if n == 1:
        label = surnames[0][:3].capitalize()
    elif n == 2:
        label = surnames[0][0].upper() + surnames[1][0].upper()
    elif n == 3:
        label = ''.join(s[0].upper() for s in surnames[:3])
    else:
        label = ''.join(s[0].upper() for s in surnames[:3]) + '+'
    
    return f"{label}{year}"


def format_entry_html(entry):
    """Format a BibTeX entry as HTML string."""
    authors = []
    for p in entry.persons.get('author', []):
        first = clean_latex(' '.join(p.first_names))
        last = clean_latex(' '.join(p.last_names))
        if first and not first.endswith('.') and len(first.replace(' ', '')) <= 2:
            first = first + '.'
        name = f"{first} {last}".strip()
        if name:
            authors.append(name)
    
    if len(authors) == 0:
        author_str = ''
    elif len(authors) == 1:
        author_str = authors[0]
    else:
        author_str = ', '.join(authors[:-1]) + ' and ' + authors[-1]
    
    title = clean_latex(entry.fields.get('title', 'Untitled'))
    journal = clean_latex(entry.fields.get('journal', ''))
    publisher = clean_latex(entry.fields.get('publisher', ''))
    venue = journal or publisher
    volume = clean_latex(entry.fields.get('volume', ''))
    number = clean_latex(entry.fields.get('number', ''))
    pages = clean_latex(entry.fields.get('pages', ''))
    year = clean_latex(entry.fields.get('year', ''))
    doi = clean_latex(entry.fields.get('doi', ''))
    
    parts = []
    if author_str:
        parts.append(author_str)
    parts.append(f"<em>{title}</em>")
    if venue:
        venue_str = venue
        if volume:
            venue_str += f", {volume}"
            if number:
                venue_str += f"({number})"
        if pages:
            venue_str += f":{pages}"
        parts.append(venue_str)
    if year:
        parts.append(year)
    if doi:
        parts.append(f"doi:{doi}")
    
    return '. '.join(parts) + '.'


class AlphaCitationsPlugin(BasePlugin):
    config_scheme = (
        ('bib_dir', config_options.Dir(exists=True, required=True)),
        ('bibliography_page', config_options.Type(str, default='bibliography/references/')),
    )

    def __init__(self):
        self.labels = {}
        self.entries = {}
        self.formatted = {}
        self.key_to_anchor = {}
        self.page_citations = {}  # page_url -> list of cited keys (in order of first citation)

    def on_config(self, config):
        bib_dir = self.config['bib_dir']
        if not os.path.isabs(bib_dir):
            bib_dir = os.path.normpath(os.path.join(
                os.path.dirname(config['config_file_path']), bib_dir
            ))
        bib_files = glob.glob(os.path.join(bib_dir, '*.bib'))
        if not bib_files:
            return config
        merged = BibliographyData()
        for bib_file in bib_files:
            data = parse_file(bib_file)
            for key, entry in data.entries.items():
                merged.entries[key] = entry
        for key, entry in merged.entries.items():
            self.labels[key] = generate_alpha_label(entry)
            self.entries[key] = entry
            self.formatted[key] = format_entry_html(entry)
            self.key_to_anchor[key] = f"ref-{key}"
        return config

    def on_page_markdown(self, markdown, page, config, files):
        bib_url = self.config['bibliography_page'].rstrip('/')
        page_key = page.url
        
        # Track citations on this page
        cited_keys = []
        
        def replace_cite(match):
            keys_str = match.group(1)
            keys = [k.strip() for k in keys_str.split(',')]
            parts = []
            for key in keys:
                if key in self.labels:
                    label = self.labels[key]
                    anchor = self.key_to_anchor[key]
                    url = f"/{bib_url}/#{anchor}"
                    parts.append(f'<a href="{url}" class="cite-link">[{label}]</a>')
                    if key not in cited_keys:
                        cited_keys.append(key)
                else:
                    parts.append(f'<span style="color:red">[{key}?]</span>')
            return ''.join(parts)
        
        result = re.sub(r'\\cite\{([^}]+)\}', replace_cite, markdown)
        
        # Store cited keys for this page
        if cited_keys:
            self.page_citations[page_key] = cited_keys
        
        return result

    def on_post_page(self, output, page, config):
        page_key = page.url
        
        # Full bibliography page
        if 'bibliography/references' in page_key:
            html_parts = ['<div class="alpha-bibliography">']
            sorted_keys = sorted(self.labels.keys(), key=lambda k: self.labels[k])
            for key in sorted_keys:
                label = self.labels[key]
                text = self.formatted[key]
                anchor = self.key_to_anchor[key]
                html_parts.append(
                    f'<div class="bib-entry" id="{anchor}">'
                    f'<span class="bib-label">[{label}]</span> '
                    f'<span class="bib-text">{text}</span>'
                    f'</div>'
                )
            html_parts.append('</div>')
            bib_html = '\n'.join(html_parts)
            output = output.replace('<p>{{ BIBLIOGRAPHY }}</p>', bib_html)
            output = output.replace('{{ BIBLIOGRAPHY }}', bib_html)
            return output
        
        # Per-page bibliography: inject before </article> or at end of content
        cited = self.page_citations.get(page_key, [])
        if not cited:
            return output
        
        # Build per-page references section
        ref_parts = ['<div class="page-references">', '<h2 class="page-references-title">References</h2>']
        for key in cited:
            if key in self.labels:
                label = self.labels[key]
                text = self.formatted[key]
                ref_parts.append(
                    f'<div class="page-ref-entry">'
                    f'<span class="page-ref-label">[{label}]</span> '
                    f'<span class="page-ref-text">{text}</span>'
                    f'</div>'
                )
        ref_parts.append('</div>')
        refs_html = '\n'.join(ref_parts)
        
        # Inject before the closing </article> tag or before footer
        # MkDocs Material wraps content in <article class="md-content__inner">
        if '</article>' in output:
            output = output.replace('</article>', refs_html + '\n</article>', 1)
        elif '<footer' in output:
            output = output.replace('<footer', refs_html + '\n<footer', 1)
        else:
            # Fallback: append before </body>
            output = output.replace('</body>', refs_html + '\n</body>', 1)
        
        return output
