window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"]],
    displayMath: [["\\[", "\\]"]],
    processEscapes: true,
    processEnvironments: true,
    packages: {'[+]': ['ams', 'boldsymbol', 'color']}
  },
  options: {
    processHtmlClass: "arithmatex",
    ignoreHtmlClass: "no-mathjax"
  },
  startup: {
    typeset: true
  }
};

document$.subscribe(() => {
  if (typeof MathJax !== 'undefined') {
    MathJax.typesetPromise();
  }
});
