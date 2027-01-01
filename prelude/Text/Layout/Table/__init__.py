#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa760b102

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Text/Layout/Table/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table (the table-layout package): text in columns, as grids and as
tables with lines, headers, and cells of several lines.

    putStrLn(gridString([defColSpec, numCol], [["Jack", "184.74"], ["Jane", "1162.2"]]))

    Jack  184.74
    Jane 1162.2

    putStrLn(tableString(columnHeaderTableS(
        [fixedLeftCol(10), column(fixed(10), center, dotAlign)],
        unicodeS,
        titlesH(["Text", "Number"]),
        [rowG(["A very long text", "0.42000000"]), rowG(["Short text", "100200.5"])],
    )))

    ┌────────────┬────────────┐
    │    Text    │   Number   │
    ╞════════════╪════════════╡
    │ A very lo… │   0.42000… │
    ├────────────┼────────────┤
    │ Short text │ …00.5      │
    └────────────┴────────────┘

A column has a width (expand, fixed, expandUntil, ...), a position, a character
to line its cells up by, if there is one, and a mark for where something was cut
off. A row group is several rows without lines between them; colsAllG makes one
from columns, such as of lines from justifyText. Styles are in
prelude.Text.Layout.Table.Style, and what can be in a cell in
prelude.Text.Layout.Table.Cell.

A table's separators are LineStyles, or a type of your own that inheritStyle
gives a meaning to; then use fullSepH and noneSepH for its headers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #36 (line in Coconut source)
    import typing as T  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    try:  #36 (line in Coconut source)
        T = _coconut.typing  #36 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #36 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #36 (line in Coconut source)

from prelude.base.types import Left  #38 (line in Coconut source)
from prelude.base.types import Nothing  #38 (line in Coconut source)
from prelude.Data.List import transpose  #39 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import AlignInfo  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import adjustCell  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import align  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import alignFixed  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import buildCellMod  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import pad  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import trim  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import trimOrPad  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import trimOrPadBetween  #40 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import widthAI  #40 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import ColModInfo  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import columnModifier  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import deriveAlignInfo  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import deriveColModInfoFromColumn  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import deriveColModInfosFromColumns  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import deriveColModInfosFromGrid  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import ensureWidthCMI  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import ensureWidthOfCMI  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import fitTitlesCMI  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import headerCellModifier  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import unalignedCMI  #52 (line in Coconut source)
from prelude.Text.Layout.Table.ColumnModifier import widthCMI  #52 (line in Coconut source)
from prelude.Text.Layout.Table.Justify import justify  #66 (line in Coconut source)
from prelude.Text.Layout.Table.Justify import justifyText  #66 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Layout.Table.LineStyle")  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import *  # NOQA (re-exported)  #67 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #67 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.Layout.Table.Spec")  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import *  # NOQA (re-exported)  #68 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #68 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Text.Layout.Table.Style")  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.Text.Layout.Table.Style import *  # NOQA (re-exported)  #69 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.Text.Layout.Table.Vertical import colsAsRows  #70 (line in Coconut source)
from prelude.Text.Layout.Table.Vertical import colsAsRowsAll  #70 (line in Coconut source)


# Grids:


def grid(specs: _coconut.typing.Iterable[ColSpec], rows: _coconut.typing.Iterable[Row[T.Any]]) -> T.List[T.List[str]]:  #76 (line in Coconut source)
    """
    grid :: Cell a => [ColSpec] -> [Row a] -> [Row String]
    -- rows whose cells are as wide as the others in their columns
    """  #80 (line in Coconut source)
    _coconut_where_cells_0 = list(map(list, rows))  #82 (line in Coconut source)
    _coconut_where_cols_0 = [spec for spec, _ in zip(specs, range(max([0, *map(len, _coconut_where_cells_0)])))]  #83 (line in Coconut source)
    _coconut_where_modifiers_0 = [  #84 (line in Coconut source)
        columnModifier(spec.position, spec.cutMark, cmi)  #85 (line in Coconut source)
        for spec, cmi in zip(_coconut_where_cols_0, deriveColModInfosFromGrid(_coconut_where_cols_0, _coconut_where_cells_0))]  #86 (line in Coconut source)


    return [[modify(cell) for modify, cell in zip(_coconut_where_modifiers_0, row)] for row in _coconut_where_cells_0]  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(grid)  #76 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def gridLines(specs: _coconut.typing.Iterable[ColSpec], rows: _coconut.typing.Iterable[Row[T.Any]]) -> T.List[str]:  #90 (line in Coconut source)
    """
    gridLines :: Cell a => [ColSpec] -> [Row a] -> [String]
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(list)(map(_coconut_partial(concatRow, 1), grid(specs, rows)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridLines)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def gridString(specs: _coconut.typing.Iterable[ColSpec], rows: _coconut.typing.Iterable[Row[T.Any]]) -> str:  #97 (line in Coconut source)
    """
    gridString :: Cell a => [ColSpec] -> [Row a] -> String
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(concatLines)(gridLines(specs, rows))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridString)  #97 (line in Coconut source)


def concatLines(lines: _coconut.typing.Iterable[str]) -> str:  #104 (line in Coconut source)
    """
    concatLines :: StringBuilder b => [b] -> b
    -- (without a newline at the end)
    """  #108 (line in Coconut source)
    return "\n".join(lines)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatLines)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def concatRow(n: int, row: Row[str]) -> str:  #112 (line in Coconut source)
    """
    concatRow :: StringBuilder b => Int -> Row b -> b
    -- with n spaces between its cells
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of((" " * n).join)(row)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatRow)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def concatGrid(n: int, rows: _coconut.typing.Iterable[Row[str]]) -> str:  #120 (line in Coconut source)
    """
    concatGrid :: StringBuilder b => Int -> [Row b] -> b
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(concatLines)(map(_coconut_partial(concatRow, n), rows))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatGrid)  #120 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #127 (line in Coconut source)

def altLines(funcs: T.List[_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]], lines: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_B_0]:  #127 (line in Coconut source)
    """
    altLines :: [a -> b] -> [a] -> [b]
    -- the functions take turns, such as to color every other line
    """  #131 (line in Coconut source)
    return [func(line) for func, line in zip(cycle(funcs), lines)]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altLines)  #127 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #135 (line in Coconut source)

def checkeredCells(f: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1], rows: _coconut.typing.Iterable[Row[_coconut_typevar_A_1]]) -> T.List[T.List[_coconut_typevar_B_1]]:  #135 (line in Coconut source)
    """
    checkeredCells :: (a -> b) -> (a -> b) -> [[a]] -> [[b]]
    """  #138 (line in Coconut source)
    return [altLines(funcs, row) for funcs, row in zip(cycle([[f, g], [g, f]]), rows)]  #139 (line in Coconut source)


# Row groups from columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkeredCells)  #135 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def colsG(positions: _coconut.typing.Iterable[Position], columns: _coconut.typing.Iterable[Col[_coconut_typevar_A_2]]) -> RowGroup[_coconut_typevar_A_2]:  #145 (line in Coconut source)
    """
    colsG :: [Position V] -> [Col a] -> RowGroup a
    -- where each column is, if it's shorter than the others
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(rowsG)(T.cast(T.Any, colsAsRows(positions, columns)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colsG)  #145 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def colsAllG(position: Position, columns: _coconut.typing.Iterable[Col[_coconut_typevar_A_3]]) -> RowGroup[_coconut_typevar_A_3]:  #153 (line in Coconut source)
    """
    colsAllG :: Position V -> [Col a] -> RowGroup a
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(colsG)(cycle([position,]), columns)  #157 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colsAllG)  #153 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _spread(  #163 (line in Coconut source)
    header: HeaderSpec[T.Any, T.Any],  #164 (line in Coconut source)
    n: int,  #165 (line in Coconut source)
    row: _coconut.typing.Sequence[T.Any],  #166 (line in Coconut source)
    missing: T.Any  #167 (line in Coconut source)
    ) -> T.List[T.Any]:  #168 (line in Coconut source)
    """n things with a header's separators between them."""  #169 (line in Coconut source)
    _coconut_where_full_0 = (  #171 (line in Coconut source)
        fullSepH(header.sep, cycle([defHeaderColSpec,]), [None,] * n)  #172 (line in Coconut source)
        if (isinstance)(header, NoneHS)  #173 (line in Coconut source)
        else header)  #174 (line in Coconut source)


    return _coconut_tail_call_of((flattenHeader))(fmap((_coconut.operator.itemgetter((0))), zipHeader(missing, row, _coconut_where_full_0)))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spread)  #163 (line in Coconut source)


def _repeated(symbol: str, width: int) -> str:  #178 (line in Coconut source)
    """A line of a symbol that can be several characters long."""  #179 (line in Coconut source)
    return ((symbol or " ") * width)[:width]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #178 (line in Coconut source)


def _detail_line(  #183 (line in Coconut source)
    space: str,  #184 (line in Coconut source)
    header_space: str,  #185 (line in Coconut source)
    l: str,  #186 (line in Coconut source)
    r: str,  #187 (line in Coconut source)
    header_sep: str,  #188 (line in Coconut source)
    header: _coconut.typing.Optional[str],  #189 (line in Coconut source)
    cells: _coconut.typing.Sequence[str]  #190 (line in Coconut source)
    ) -> str:  #191 (line in Coconut source)
    return (  #192 (line in Coconut source)
        l  #193 (line in Coconut source)
        + ("" if header is None else header_space + header + header_space + header_sep)  #194 (line in Coconut source)
        + "".join([space + cell for cell in cells])  #195 (line in Coconut source)
        + space  #196 (line in Coconut source)
        + r)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detail_line)  #183 (line in Coconut source)


def tableLines(table: TableSpec[T.Any, T.Any, T.Any]) -> T.List[str]:  #201 (line in Coconut source)
    """
    tableLines :: (Cell a, Cell r, Cell c) => TableSpec rowSep colSep r c a -> [String]
    """  #204 (line in Coconut source)
    style, groups = table.tableStyle, table.rowGroups  #205 (line in Coconut source)
    row_titles, col_titles = (  #206 (line in Coconut source)
        headerContents(table.rowHeader), headerContents(table.colHeader))  #207 (line in Coconut source)
    no_row_header = (isinstance)(table.rowHeader, NoneHS)  #209 (line in Coconut source)
    no_col_header = (isinstance)(table.colHeader, NoneHS)  #210 (line in Coconut source)

    # the columns, which there are as many of as in the first row
    columns = transpose([row for group in groups for row in group.rows])  #213 (line in Coconut source)
    n_columns = len(groups[0].rows[0]) if groups and groups[0].rows else 0  #214 (line in Coconut source)
    specs = [spec for spec, _ in zip(table.colSpecs, columns)]  #215 (line in Coconut source)
    derived = deriveColModInfosFromColumns(specs, columns)  #216 (line in Coconut source)
    cmis = derived if no_col_header else fitTitlesCMI(  #217 (line in Coconut source)
        [title for _, title in col_titles], [spec.position for spec in specs], derived)  #218 (line in Coconut source)
    widths = [widthCMI(cmi) for cmi in cmis]  #220 (line in Coconut source)
    row_header_cmi = None if no_row_header else deriveColModInfoFromColumn(  #221 (line in Coconut source)
        defColSpec, [title for _, title in row_titles])  #222 (line in Coconut source)
    blank = None if row_header_cmi is None else " " * widthCMI(row_header_cmi)  #224 (line in Coconut source)

    def between(render: _coconut.typing.Callable[[T.Any], str], cells: _coconut.typing.Sequence[str]) -> T.List[str]:  #226 (line in Coconut source)
        """Cells with what's rendered for the separators between them, if they're drawn."""  #227 (line in Coconut source)

        def drawn(sep: T.Any) -> str:  #229 (line in Coconut source)
            in_header, in_group = style.headerC(sep), style.groupC(sep)  #230 (line in Coconut source)
            return (render(sep) or " " * max(len(in_header), len(in_group))) if (  #231 (line in Coconut source)
                in_header or in_group  #232 (line in Coconut source)
                ) else ""  #233 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"T": lambda: T, "str": lambda: str})  #229 (line in Coconut source)


        return [  #235 (line in Coconut source)
            drawn(x.x) if (isinstance)(x, Left) else x.x  #236 (line in Coconut source)
            for x in _spread(table.colHeader, n_columns, cells, "")]  #237 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(between, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str})  #226 (line in Coconut source)


    def line(  #240 (line in Coconut source)
        across: str,  #241 (line in Coconut source)
        header_across: str,  #242 (line in Coconut source)
        l: str,  #243 (line in Coconut source)
        r: str,  #244 (line in Coconut source)
        header_sep: str,  #245 (line in Coconut source)
        render: _coconut.typing.Callable[[T.Any], str]  #246 (line in Coconut source)
        ) -> T.List[str]:  #247 (line in Coconut source)
        """A line between rows, unless there's nothing in it."""  #248 (line in Coconut source)
        return [  #249 (line in Coconut source)
            _detail_line(  #250 (line in Coconut source)
                across,  #251 (line in Coconut source)
                header_across,  #252 (line in Coconut source)
                l,  #253 (line in Coconut source)
                r,  #254 (line in Coconut source)
                header_sep,  #255 (line in Coconut source)
                None if blank is None else _repeated(header_across, len(blank)),  #256 (line in Coconut source)
                between(render, [_repeated(across, width) for width in widths])),  #257 (line in Coconut source)
            ] if across or header_across else []  #259 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(line, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T})  #240 (line in Coconut source)


    @_coconut_tco  #261 (line in Coconut source)
    def content(  #261 (line in Coconut source)
        l: str,  #262 (line in Coconut source)
        r: str,  #263 (line in Coconut source)
        header_sep: str,  #264 (line in Coconut source)
        header: _coconut.typing.Optional[str],  #265 (line in Coconut source)
        cells: _coconut.typing.Sequence[str],  #266 (line in Coconut source)
        render: _coconut.typing.Callable[[T.Any], str]  #267 (line in Coconut source)
        ) -> str:  #268 (line in Coconut source)
        return _coconut_tail_call_of(_detail_line)(" ", " ", l, r, header_sep, header, between(render, cells))  #269 (line in Coconut source)

    # the groups of rows
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(content, None, lambda: {"str": lambda: str,  #261 (line in Coconut source)
        "_coconut": lambda: _coconut, "T": lambda: T})  #267 (line in Coconut source)


    modifiers = [  #272 (line in Coconut source)
        (width, columnModifier(spec.position, spec.cutMark, cmi))  #273 (line in Coconut source)
        for width, spec, cmi in zip(widths, specs, cmis)]  #274 (line in Coconut source)

    def group_lines(titled: T.Any) -> T.List[str]:  #277 (line in Coconut source)
        group, title = titled  #278 (line in Coconut source)
        header_cells = [None,] if row_header_cmi is None or title is None else [  #279 (line in Coconut source)
            headerCellModifier(title[0], noCutMark, row_header_cmi)(title[1]),]  #280 (line in Coconut source)
        return [  #282 (line in Coconut source)
            content(  #283 (line in Coconut source)
                style.groupL if no_row_header else style.rowHeaderLeftV,  #284 (line in Coconut source)
                style.groupR,  #285 (line in Coconut source)
                style.rowHeaderSepV,  #286 (line in Coconut source)
                header, [  #287 (line in Coconut source)
                    " " * width if (isinstance)(cell, Nothing) else modify(cell)  #289 (line in Coconut source)
                    for (width, modify), cell in zip(modifiers, row)],  #290 (line in Coconut source)
                style.groupC  #292 (line in Coconut source)
            ) for header, row in zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: header_cells), lambda: cycle([blank,])))), group.rows)]  #293 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(group_lines, None, lambda: {"T": lambda: T, "str": lambda: str})  #277 (line in Coconut source)


    empty_group: RowGroup[T.Any] = rowG([])  #296 (line in Coconut source)
    titled_groups = [(group, None) for group in groups] if no_row_header else list(  #297 (line in Coconut source)
        zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: groups), lambda: cycle([empty_group,])))), row_titles))  #298 (line in Coconut source)

    @_coconut_tco  #301 (line in Coconut source)
    def group_sep(sep: T.Any) -> T.List[str]:  #301 (line in Coconut source)
        return _coconut_tail_call_of(line)(  #301 (line in Coconut source)
            style.groupSepH(sep),  #302 (line in Coconut source)
            style.rowHeaderC(sep),  #303 (line in Coconut source)
            style.groupSepLC(sep) if no_row_header else style.rowHeaderLeftC(sep),  #304 (line in Coconut source)
            style.groupSepRC(sep),  #305 (line in Coconut source)
            style.rowHeaderSepC(sep, sep),  #306 (line in Coconut source)
            _coconut_partial(style.groupSepC, sep))  #307 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(group_sep, None, lambda: {"T": lambda: T, "str": lambda: str})  #301 (line in Coconut source)


    body = [  #310 (line in Coconut source)
        text  #311 (line in Coconut source)
        for x in _spread(  #312 (line in Coconut source)
            table.rowHeader, len(groups), list(map(group_lines, titled_groups)), [])  #313 (line in Coconut source)
        for text in (group_sep(x.x) if (isinstance)(x, Left) else x.x)]  #315 (line in Coconut source)
    bottom = line(  #317 (line in Coconut source)
        style.groupBottomH,  #318 (line in Coconut source)
        style.rowHeaderB,  #319 (line in Coconut source)
        style.groupBottomL if no_row_header else style.rowHeaderLeftB,  #320 (line in Coconut source)
        style.groupBottomR,  #321 (line in Coconut source)
        style.rowHeaderSepBC,  #322 (line in Coconut source)
        style.groupBottomC)  #323 (line in Coconut source)
    if no_col_header:  #325 (line in Coconut source)
        return [  #326 (line in Coconut source)
            *line(  #327 (line in Coconut source)
                style.groupTopH,  #328 (line in Coconut source)
                style.rowHeaderT,  #329 (line in Coconut source)
                style.groupTopL if no_row_header else style.rowHeaderLeftT,  #330 (line in Coconut source)
                style.groupTopR,  #331 (line in Coconut source)
                style.rowHeaderSepTC,  #332 (line in Coconut source)
                style.groupTopC),  #333 (line in Coconut source)
            *body,  #335 (line in Coconut source)
            *bottom]  #336 (line in Coconut source)
    return [  #338 (line in Coconut source)
        *line(  #339 (line in Coconut source)
            style.headerTopH,  #340 (line in Coconut source)
            style.bothHeadersT,  #341 (line in Coconut source)
            style.headerTopL if no_row_header else style.bothHeadersTL,  #342 (line in Coconut source)
            style.headerTopR,  #343 (line in Coconut source)
            style.bothHeadersTR,  #344 (line in Coconut source)
            style.headerTopC),  #345 (line in Coconut source)
        content(  #347 (line in Coconut source)
            style.headerL,  #348 (line in Coconut source)
            style.headerR,  #349 (line in Coconut source)
            style.bothHeadersR,  #350 (line in Coconut source)
            blank, [  #351 (line in Coconut source)
                headerCellModifier(head, spec.cutMark, cmi)(title)  #353 (line in Coconut source)
                for (head, title), spec, cmi in zip(col_titles, specs, cmis)],  #354 (line in Coconut source)
            style.headerC),  #356 (line in Coconut source)
        *line(  #358 (line in Coconut source)
            style.headerSepH,  #359 (line in Coconut source)
            style.bothHeadersB,  #360 (line in Coconut source)
            style.headerSepLC if no_row_header else style.bothHeadersBL,  #361 (line in Coconut source)
            style.headerSepRC,  #362 (line in Coconut source)
            style.bothHeadersBR,  #363 (line in Coconut source)
            lambda sep: style.headerSepC(sep, sep)),  #364 (line in Coconut source)
        *body,  #366 (line in Coconut source)
        *bottom]  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableLines)  #201 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def tableString(table: TableSpec[T.Any, T.Any, T.Any]) -> str:  #371 (line in Coconut source)
    """
    tableString :: (Cell a, Cell r, Cell c) => TableSpec rowSep colSep r c a -> String
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(concatLines)(tableLines(table))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableString)  #371 (line in Coconut source)


__all__ = [  #378 (line in Coconut source)
    "grid",  #379 (line in Coconut source)
    "gridLines",  #380 (line in Coconut source)
    "gridString",  #381 (line in Coconut source)
    "concatLines",  #382 (line in Coconut source)
    "concatRow",  #383 (line in Coconut source)
    "concatGrid",  #384 (line in Coconut source)
    "altLines",  #385 (line in Coconut source)
    "checkeredCells",  #386 (line in Coconut source)
    "colsG",  #387 (line in Coconut source)
    "colsAllG",  #388 (line in Coconut source)
    "tableLines",  #389 (line in Coconut source)
    "tableString",  #390 (line in Coconut source)
    "AlignInfo",  #391 (line in Coconut source)
    "adjustCell",  #392 (line in Coconut source)
    "align",  #393 (line in Coconut source)
    "alignFixed",  #394 (line in Coconut source)
    "buildCellMod",  #395 (line in Coconut source)
    "pad",  #396 (line in Coconut source)
    "trim",  #397 (line in Coconut source)
    "trimOrPad",  #398 (line in Coconut source)
    "trimOrPadBetween",  #399 (line in Coconut source)
    "widthAI",  #400 (line in Coconut source)
    "ColModInfo",  #401 (line in Coconut source)
    "columnModifier",  #402 (line in Coconut source)
    "deriveAlignInfo",  #403 (line in Coconut source)
    "deriveColModInfosFromColumns",  #404 (line in Coconut source)
    "deriveColModInfosFromGrid",  #405 (line in Coconut source)
    "ensureWidthCMI",  #406 (line in Coconut source)
    "ensureWidthOfCMI",  #407 (line in Coconut source)
    "unalignedCMI",  #408 (line in Coconut source)
    "widthCMI",  #409 (line in Coconut source)
    "justify",  #410 (line in Coconut source)
    "justifyText",  #411 (line in Coconut source)
    "colsAsRows",  #412 (line in Coconut source)
    "colsAsRowsAll",  #413 (line in Coconut source)
    "Row",  #414 (line in Coconut source)
    "Col",  #415 (line in Coconut source)
    "Position",  #416 (line in Coconut source)
    "Start",  #417 (line in Coconut source)
    "Center",  #418 (line in Coconut source)
    "End",  #419 (line in Coconut source)
    "left",  #420 (line in Coconut source)
    "right",  #421 (line in Coconut source)
    "center",  #422 (line in Coconut source)
    "top",  #423 (line in Coconut source)
    "bottom",  #424 (line in Coconut source)
    "beginning",  #425 (line in Coconut source)
    "LenSpec",  #426 (line in Coconut source)
    "expand",  #427 (line in Coconut source)
    "fixed",  #428 (line in Coconut source)
    "expandUntil",  #429 (line in Coconut source)
    "fixedUntil",  #430 (line in Coconut source)
    "expandBetween",  #431 (line in Coconut source)
    "OccSpec",  #432 (line in Coconut source)
    "AlignSpec",  #433 (line in Coconut source)
    "noAlign",  #434 (line in Coconut source)
    "predAlign",  #435 (line in Coconut source)
    "charAlign",  #436 (line in Coconut source)
    "dotAlign",  #437 (line in Coconut source)
    "CutMark",  #438 (line in Coconut source)
    "noCutMark",  #439 (line in Coconut source)
    "singleCutMark",  #440 (line in Coconut source)
    "doubleCutMark",  #441 (line in Coconut source)
    "ellipsisCutMark",  #442 (line in Coconut source)
    "ColSpec",  #443 (line in Coconut source)
    "column",  #444 (line in Coconut source)
    "defColSpec",  #445 (line in Coconut source)
    "numCol",  #446 (line in Coconut source)
    "fixedCol",  #447 (line in Coconut source)
    "fixedLeftCol",  #448 (line in Coconut source)
    "HeaderColSpec",  #449 (line in Coconut source)
    "headerColumn",  #450 (line in Coconut source)
    "defHeaderColSpec",  #451 (line in Coconut source)
    "HeaderSpec",  #452 (line in Coconut source)
    "GroupHS",  #453 (line in Coconut source)
    "HeaderHS",  #454 (line in Coconut source)
    "NoneHS",  #455 (line in Coconut source)
    "noneSepH",  #456 (line in Coconut source)
    "noneH",  #457 (line in Coconut source)
    "fullSepH",  #458 (line in Coconut source)
    "fullH",  #459 (line in Coconut source)
    "titlesH",  #460 (line in Coconut source)
    "groupH",  #461 (line in Coconut source)
    "headerH",  #462 (line in Coconut source)
    "zipHeader",  #463 (line in Coconut source)
    "flattenHeader",  #464 (line in Coconut source)
    "headerContents",  #465 (line in Coconut source)
    "RowGroup",  #466 (line in Coconut source)
    "rowsG",  #467 (line in Coconut source)
    "rowG",  #468 (line in Coconut source)
    "TableSpec",  #469 (line in Coconut source)
    "simpleTableS",  #470 (line in Coconut source)
    "headerlessTableS",  #471 (line in Coconut source)
    "columnHeaderTableS",  #472 (line in Coconut source)
    "fullTableS",  #473 (line in Coconut source)
    "TableStyle",  #474 (line in Coconut source)
    "asciiS",  #475 (line in Coconut source)
    "asciiRoundS",  #476 (line in Coconut source)
    "asciiDoubleS",  #477 (line in Coconut source)
    "unicodeS",  #478 (line in Coconut source)
    "unicodeBoldHeaderS",  #479 (line in Coconut source)
    "unicodeRoundS",  #480 (line in Coconut source)
    "unicodeBoldS",  #481 (line in Coconut source)
    "unicodeBoldStripedS",  #482 (line in Coconut source)
    "unicodeDoubleFrameS",  #483 (line in Coconut source)
    "withoutBorders",  #484 (line in Coconut source)
    "withoutTopBorder",  #485 (line in Coconut source)
    "withoutBottomBorder",  #486 (line in Coconut source)
    "withoutLeftBorder",  #487 (line in Coconut source)
    "withoutRightBorder",  #488 (line in Coconut source)
    "withRoundCorners",  #489 (line in Coconut source)
    "inheritStyle",  #490 (line in Coconut source)
    "inheritStyleHeaderGroup",  #491 (line in Coconut source)
    "asciiTableStyleFromSpec",  #492 (line in Coconut source)
    "roundedAsciiTableStyleFromSpec",  #493 (line in Coconut source)
    "unicodeTableStyleFromSpec",  #494 (line in Coconut source)
    "tableStyleFromSpec",  #495 (line in Coconut source)
    "TableStyleSpec",  #496 (line in Coconut source)
    "simpleTableStyleSpec",  #497 (line in Coconut source)
    "setTableStyleSpecSeparator",  #498 (line in Coconut source)
    "LineStyle",  #499 (line in Coconut source)
    "NoLine",  #500 (line in Coconut source)
    "SingleLine",  #501 (line in Coconut source)
    "HeavyLine",  #502 (line in Coconut source)
    "DoubleLine",  #503 (line in Coconut source)
    "DashLine",  #504 (line in Coconut source)
    "HeavyDashLine",  #505 (line in Coconut source)
    "Dash4Line",  #506 (line in Coconut source)
    "HeavyDash4Line",  #507 (line in Coconut source)
    "Dash2Line",  #508 (line in Coconut source)
    "HeavyDash2Line",  #509 (line in Coconut source)
    "makeLineBold",  #510 (line in Coconut source)
    "makeLineLight",  #511 (line in Coconut source)
    "makeLineDashed",  #512 (line in Coconut source)
    "makeLineSolid",  #513 (line in Coconut source)
    "asciiHorizontal",  #514 (line in Coconut source)
    "asciiVertical",  #515 (line in Coconut source)
    "asciiJoinString",  #516 (line in Coconut source)
    "asciiJoinString4",  #517 (line in Coconut source)
    "roundedAsciiJoinString",  #518 (line in Coconut source)
    "roundedAsciiJoinString4",  #519 (line in Coconut source)
    "unicodeHorizontal",  #520 (line in Coconut source)
    "unicodeVertical",  #521 (line in Coconut source)
    "unicodeJoinString",  #522 (line in Coconut source)
    "unicodeJoinString4"]  #523 (line in Coconut source)
