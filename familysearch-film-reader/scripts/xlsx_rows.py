"""Shared helper for the .xlsx status scripts: rewrite a sheet's rows from a list
of snapshots, so that values, styles, comments and hyperlinks move together
(openpyxl's insert_rows/delete_rows leave hyperlinks and comments behind)."""
import copy
from openpyxl.comments import Comment


def snap(ws, r, ncol):
    cells = []
    for c in range(1, ncol + 1):
        cell = ws.cell(r, c)
        cells.append(dict(
            v=cell.value,
            style=copy.copy(cell._style) if cell.has_style else None,
            hl=cell.hyperlink.target if cell.hyperlink is not None else None,
            cm=(cell.comment.text, cell.comment.author, cell.comment.width, cell.comment.height)
            if cell.comment else None,
        ))
    return dict(cells=cells, height=ws.row_dimensions[r].height)


def last_row(ws, ncol):
    last = 0
    for r in range(1, ws.max_row + 1):
        if any(ws.cell(r, c).value is not None for c in range(1, ncol + 1)):
            last = r
    return last


def rewrite(ws, start, rows, ncol, old_end):
    """Write snapshot rows from row `start`; clear what is left up to old_end."""
    end = max(old_end, start + len(rows) - 1)
    for r in range(start, end + 1):
        for c in range(1, ncol + 1):
            cell = ws.cell(r, c)
            cell.value = None
            cell.hyperlink = None
            cell.comment = None
            cell.style = 'Normal'
        ws.row_dimensions[r].height = None
    for i, item in enumerate(rows):
        r = start + i
        for c, d in enumerate(item['cells'], start=1):
            cell = ws.cell(r, c)
            cell.value = d['v']
            if d['style'] is not None:
                cell._style = copy.copy(d['style'])
            if d.get('fill') is not None:
                cell.fill = d['fill']
            if d['hl']:
                cell.hyperlink = d['hl']
            if d['cm']:
                t, a, w, h = d['cm']
                cm = Comment(t, a or '')
                if w: cm.width = w
                if h: cm.height = h
                cell.comment = cm
        if item.get('height') is not None:
            ws.row_dimensions[r].height = item['height']


def cell_snap(value=None, style=None, fill=None, comment=None, link=None):
    """A snapshot cell built from scratch; `style` is another snapshot cell to copy
    the font/border/alignment from; `fill` overrides the fill."""
    st = copy.copy(style['style']) if style and style['style'] is not None else None
    return dict(v=value, style=st, hl=link, cm=(comment, '', 144, 79) if comment else None,
                fill=fill)
