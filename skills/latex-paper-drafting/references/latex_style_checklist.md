# LaTeX Academic Style Checklist

## Typography & Syntax
- Use LaTeX commands instead of raw Unicode symbols in math/prose where compilation may break (e.g., `--` for en-dash in number ranges `10--20`, `---` for em-dash, `\,` for thin spaces).
- Keep non-breaking spaces before references: `Figure~\ref{fig:arch}`, `Table~\ref{tab:main}`, `Section~\ref{sec:method}`, `Equation~\eqref{eq:loss}`, and citations `~\cite{...}`.
- Ensure all math operators are upright (`\log`, `\exp`, `\max`, `\min`, `\operatorname{softmax}`) and text inside math uses `\text{...}`.

## Tables (`booktabs`)
- Never use `\hline` or vertical borders `|c|c|`.
- Structure tables with `\toprule`, `\midrule`, `\bottomrule`.
- Place table captions **above** the `tabular` body for IEEE/ACM/NeurIPS conventions (verify venue style).
- Place figure captions **below** the `\includegraphics` graphic.

## Citations & Cross-References
- Use `\citep{}` for parenthetical citations and `\citet{}` for textual citations when `natbib` is active (or `\cite{}` in IEEEtran).
- Never cite unverified keys or leave `\todo{cite}` placeholders unnoticed in final drafts.
