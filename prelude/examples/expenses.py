#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x19eb3bc4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/expenses.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A trip's expenses as a spreadsheet (Codec.Xlsx), with what everybody has paid
added up by formulas and drawn in a chart:

    python -m prelude.examples.expenses trip.csv trip.xlsx

where trip.csv has the columns day, who, what, and amount. Once it's been
looked through, corrected, and added to in Excel or LibreOffice, this tells
who has to pay whom for everyone to have paid the same:

    python -m prelude.examples.expenses trip.xlsx
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude.Codec.Xlsx import Anchor  #17 (line in Coconut source)
from prelude.Codec.Xlsx import BarChart  #17 (line in Coconut source)
from prelude.Codec.Xlsx import BarSeries  #17 (line in Coconut source)
from prelude.Codec.Xlsx import Cell  #17 (line in Coconut source)
from prelude.Codec.Xlsx import CellDouble  #17 (line in Coconut source)
from prelude.Codec.Xlsx import CellText  #17 (line in Coconut source)
from prelude.Codec.Xlsx import ChartSpace  #17 (line in Coconut source)
from prelude.Codec.Xlsx import Color  #17 (line in Coconut source)
from prelude.Codec.Xlsx import ColumnsProperties  #17 (line in Coconut source)
from prelude.Codec.Xlsx import DataLblProps  #17 (line in Coconut source)
from prelude.Codec.Xlsx import Drawing  #17 (line in Coconut source)
from prelude.Codec.Xlsx import Fill  #17 (line in Coconut source)
from prelude.Codec.Xlsx import FillPattern  #17 (line in Coconut source)
from prelude.Codec.Xlsx import Font  #17 (line in Coconut source)
from prelude.Codec.Xlsx import OneCellAnchor  #17 (line in Coconut source)
from prelude.Codec.Xlsx import Pane  #17 (line in Coconut source)
from prelude.Codec.Xlsx import ShapeProperties  #17 (line in Coconut source)
from prelude.Codec.Xlsx import SheetView  #17 (line in Coconut source)
from prelude.Codec.Xlsx import UserNumberFormat  #17 (line in Coconut source)
from prelude.Codec.Xlsx import Xlsx  #17 (line in Coconut source)
from prelude.Codec.Xlsx import atSheet  #17 (line in Coconut source)
from prelude.Codec.Xlsx import cmSize2D  #17 (line in Coconut source)
from prelude.Codec.Xlsx import dateFromNumber  #17 (line in Coconut source)
from prelude.Codec.Xlsx import dateToNumber  #17 (line in Coconut source)
from prelude.Codec.Xlsx import fromXlsx  #17 (line in Coconut source)
from prelude.Codec.Xlsx import graphic  #17 (line in Coconut source)
from prelude.Codec.Xlsx import minimalStyleSheet  #17 (line in Coconut source)
from prelude.Codec.Xlsx import simpleCellFormula  #17 (line in Coconut source)
from prelude.Codec.Xlsx import solidRgb  #17 (line in Coconut source)
from prelude.Codec.Xlsx import toRows  #17 (line in Coconut source)
from prelude.Codec.Xlsx import toXlsx  #17 (line in Coconut source)
from prelude.Codec.Xlsx import unqMarker  #17 (line in Coconut source)
from prelude.Codec.Xlsx import wsColumnsProperties  #17 (line in Coconut source)
from prelude.Codec.Xlsx import wsDrawing  #17 (line in Coconut source)
from prelude.Codec.Xlsx import wsSheetViews  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Formatted import Format  #54 (line in Coconut source)
from prelude.Codec.Xlsx.Formatted import FormattedCell  #54 (line in Coconut source)
from prelude.Codec.Xlsx.Formatted import formatWorkbook  #54 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e  #55 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #55 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3f_U7e  #55 (line in Coconut source)
from prelude.Control.Lens import mapped  #56 (line in Coconut source)
import prelude.Data.ByteString as B  #57 (line in Coconut source)
import prelude.Data.Csv as C  #58 (line in Coconut source)
from prelude.Data.List import nub  #59 (line in Coconut source)
import prelude.Data.Map as Map  #60 (line in Coconut source)
from prelude.Data.Time import Day  #61 (line in Coconut source)
from prelude.Data.Time import UTCTime  #61 (line in Coconut source)
from prelude.Data.Time import defaultTimeLocale  #61 (line in Coconut source)
from prelude.Data.Time import parseTimeM  #61 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #61 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import getPOSIXTime  #68 (line in Coconut source)
from prelude.System.Environment import getArgs  #69 (line in Coconut source)
from prelude.System.Exit import die  #70 (line in Coconut source)
from prelude.Text.Printf import printfString  #71 (line in Coconut source)


class Expense(_coconut.NamedTuple("Expense", [("day", 'Day'), ("who", 'str'), ("what", 'str'), ("amount", 'float')])):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('day', 'who', 'what', 'amount')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        day: Day  #74 (line in Coconut source)
        who: str  #74 (line in Coconut source)
        what: str  #74 (line in Coconut source)
        amount: float  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (day, who, what, amount,) = _coconut.data_field_getters(4)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('day', 'who', 'what', 'amount'))  #74 (line in Coconut source)


# From a file with commas in it:


class Line(_coconut.NamedTuple("Line", [("day", 'str'), ("who", 'str'), ("what", 'str'), ("amount", 'float')])):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('day', 'who', 'what', 'amount')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        day: str  #80 (line in Coconut source)
        who: str  #80 (line in Coconut source)
        what: str  #80 (line in Coconut source)
        amount: float  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (day, who, what, amount,) = _coconut.data_field_getters(4)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('day', 'who', 'what', 'amount'))  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def expenses_in(csv: bytes) -> Either[str, T.List[Expense]]:  #83 (line in Coconut source)
    """The expenses in a CSV file, or what's wrong with it."""  #84 (line in Coconut source)
    return _coconut_tail_call_of(C.decodeByName(Line, csv).__bind__)(lambda found: mapM(expense_in, found[1]))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expenses_in)  #83 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def expense_in(line: Line) -> Either[str, Expense]:  #88 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #89 (line in Coconut source)
        Left(f"{line.day!r} isn't a day, such as 2027-01-31"),  #90 (line in Coconut source)
        lambda day: Right(Expense(day, line.who, line.what, line.amount)),  #91 (line in Coconut source)
        parseTimeM(Day, True, defaultTimeLocale, "%Y-%m-%d", line.day))  #92 (line in Coconut source)


# To a workbook:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(expense_in)  #88 (line in Coconut source)


heading = Format(  #98 (line in Coconut source)
    font=Font(bold=True, color=Color(rgb="FFFFFFFF")),  #99 (line in Coconut source)
    fill=Fill(FillPattern("solid", fgColor=Color(rgb="FF305496"))))  #100 (line in Coconut source)
money = Format(numberFormat=UserNumberFormat("#,##0.00"))  #102 (line in Coconut source)
date = Format(numberFormat=UserNumberFormat("yyyy-mm-dd"))  #103 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def table(  #106 (line in Coconut source)
    headings: _coconut.typing.Sequence[str],  #107 (line in Coconut source)
    rows: _coconut.typing.Sequence[_coconut.typing.Sequence[FormattedCell]]) -> Map.Map[(_coconut.typing.Tuple[int, int]), FormattedCell]:  #108 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #110 (line in Coconut source)
        (i, j): cell  #111 (line in Coconut source)
        for i, row in enumerate([[text_cell(x, heading) for x in headings], *rows], 1)  #112 (line in Coconut source)
        for j, cell in enumerate(row, 1)})  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #106 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def text_cell(text: str, format_: Format=Format()) -> FormattedCell:  #117 (line in Coconut source)
    return _coconut_tail_call_of(FormattedCell)(Cell(value=CellText(text)), format_)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text_cell)  #117 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def workbook(expenses: _coconut.typing.Sequence[Expense]) -> Xlsx:  #121 (line in Coconut source)
    people = nub([x.who for x in expenses])  #122 (line in Coconut source)
    lines = [[  #123 (line in Coconut source)
            FormattedCell(Cell(value=CellDouble(day_number(x.day))), date),  #125 (line in Coconut source)
            text_cell(x.who),  #126 (line in Coconut source)
            text_cell(x.what),  #127 (line in Coconut source)
            FormattedCell(Cell(value=CellDouble(x.amount)), money)  #128 (line in Coconut source)
        ] for x in expenses]  #129 (line in Coconut source)
    # (all of the two columns, so that what's added later counts too)
    sums = [  #132 (line in Coconut source)
        [text_cell(who), FormattedCell(Cell(formula=simpleCellFormula(  #133 (line in Coconut source)
            f"SUMIF(Expenses!B:B,A{i},Expenses!D:D)"))  #134 (line in Coconut source)
        , money)] for i, who in enumerate(people, 2)]  #135 (line in Coconut source)
    # (a bar for each of them, with their name above it)
    chart = ChartSpace(charts=[BarChart("col", [  #138 (line in Coconut source)
        BarSeries(  #139 (line in Coconut source)
            f"Paid!$A${i}", ShapeProperties(fill=solidRgb("257DE0")),  #140 (line in Coconut source)
            DataLblProps(showSerName=True), f"Paid!$B${i}:$B${i}"  #141 (line in Coconut source)
        ) for i, _ in enumerate(people, 2)]),])  #142 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3f_U7e)(  #144 (line in Coconut source)
        (_coconut_forward_compose(wsDrawing, mapped, atSheet("Paid"))), Drawing([  #159 (line in Coconut source)
            Anchor(  #160 (line in Coconut source)
                OneCellAnchor(unqMarker((3, 0), (0, 0)), cmSize2D(12, 8)),  #161 (line in Coconut source)
                graphic(1, chart)),]))))(((_coconut_op_U25_U7e)(  #162 (line in Coconut source)
        (_coconut_forward_compose(mapped, atSheet("Expenses"))), (_coconut_base_compose(((_coconut_op_U3f_U7e)(  #149 (line in Coconut source)
                # (the first row stays where it is when the others are scrolled)
                wsSheetViews,  #152 (line in Coconut source)
                [SheetView(pane=Pane(ySplit=1, topLeftCell="A2", state="frozen")),])), (((_coconut_op_U2e_U7e)(  #153 (line in Coconut source)
            wsColumnsProperties, [  #155 (line in Coconut source)
                ColumnsProperties(1, 2, 12), ColumnsProperties(3, 3, 30)])), 0, False)))))(  #156 (line in Coconut source)
        formatWorkbook([  #145 (line in Coconut source)
            ("Expenses", table(["Day", "Who", "What", "Amount"], lines)),  #146 (line in Coconut source)
            ("Paid", table(["Who", "Paid"], sums))],  #147 (line in Coconut source)
        minimalStyleSheet)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(workbook)  #121 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def day_number(day: Day) -> float:  #168 (line in Coconut source)
    return _coconut_tail_call_of(dateToNumber)(  #168 (line in Coconut source)
        Xlsx().dateBase, UTCTime(day, secondsToDiffTime(0)))  #169 (line in Coconut source)


# And back:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(day_number)  #168 (line in Coconut source)


def expenses_from(xlsx: Xlsx) -> T.List[Expense]:  #176 (line in Coconut source)
    """The rows of the first sheet that have everything."""  #177 (line in Coconut source)
    return [  #178 (line in Coconut source)
        Expense(  #179 (line in Coconut source)
            dateFromNumber(xlsx.dateBase, day.number).utctDay,  #180 (line in Coconut source)
            who.text,  #181 (line in Coconut source)
            what.text,  #182 (line in Coconut source)
            amount.number)  #183 (line in Coconut source)
        for _, cells in toRows(xlsx.sheets[0][1].cells)  #185 (line in Coconut source)
        for day, who, what, amount in [  #186 (line in Coconut source)
            [dict(cells).get(i, Cell()).value for i in range(1, 5)],] if  #187 (line in Coconut source)
        (isinstance)(day, CellDouble) and (isinstance)(who, CellText) and  #189 (line in Coconut source)
        (isinstance)(what, CellText) and (isinstance)(amount, CellDouble)]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expenses_from)  #176 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def payments(expenses: _coconut.typing.Sequence[Expense]) -> T.List[(_coconut.typing.Tuple[str, str, float])]:  #194 (line in Coconut source)
    """Who has to pay whom how much, with the fewest payments that are easy to find."""  #195 (line in Coconut source)
    paid = Map.fromListWith((_coconut.operator.add), [(x.who, round(x.amount * 100)) for x in expenses])  #196 (line in Coconut source)
    share = sum(paid.values()) / max(1, len(paid))  #197 (line in Coconut source)
    return _coconut_tail_call_of(settle)([(round(cents - share), who) for who, cents in paid.items()])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(payments)  #194 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    def settle(balances: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]) -> T.List[(_coconut.typing.Tuple[str, str, float])]:  #201 (line in Coconut source)
        """The one who owes the most pays the one who's owed the most, and so on."""  #201 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((balances,)))  #204 (line in Coconut source)
        if (_coconut.isinstance(balances, _coconut.abc.Sequence) and not _coconut.isinstance(balances, (_coconut.str, _coconut.bytes)) and _coconut.len(balances) == 0 or _coconut.isinstance(balances, _coconut.abc.Sequence) and not _coconut.isinstance(balances, (_coconut.str, _coconut.bytes)) and _coconut.len(balances) == 1):  #204 (line in Coconut source)
            return []  #204 (line in Coconut source)
        (least, payer), *others, (most, receiver) = sorted(balances)  #206 (line in Coconut source)
        cents = min(-least, most)  #207 (line in Coconut source)
        if cents <= 0:  #208 (line in Coconut source)
            return []  #209 (line in Coconut source)
        rest = [(least + cents, payer), *others, (most - cents, receiver)]  #210 (line in Coconut source)
        return [(payer, receiver, cents / 100), *settle([x for x in rest if x[0] != 0])]  #211 (line in Coconut source)


# The program:


else:  #201 (line in Coconut source)
    @_coconut_match_params('0 balances', {"balances": '_coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]', "return": 'T.List[(_coconut.typing.Tuple[str, str, float])]'})  #201 (line in Coconut source)
    def settle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """The one who owes the most pays the one who's owed the most, and so on."""  #201 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_0:  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_0 = True  #204 (line in Coconut source)
            _coconut_match_temp_1 = False  #204 (line in Coconut source)
            _coconut_match_temp_2 = False  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                _coconut_match_check_0 = False  #204 (line in Coconut source)
                if not _coconut_match_check_0:  #204 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #204 (line in Coconut source)
                        _coconut_match_temp_1 = True  #204 (line in Coconut source)

                if not _coconut_match_check_0:  #204 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0  #204 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #204 (line in Coconut source)
                        _coconut_match_temp_2 = True  #204 (line in Coconut source)

            if _coconut_match_check_0:  #204 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_1 or _coconut_match_temp_2):  #204 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([] or [_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)

                return []  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("balances" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("balances")  #205 (line in Coconut source)
                _coconut_match_set_name_balances = _coconut_match_temp_4  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                balances = _coconut_match_set_name_balances  #205 (line in Coconut source)

                (least, payer), *others, (most, receiver) = sorted(balances)  #206 (line in Coconut source)
                cents = min(-least, most)  #207 (line in Coconut source)
                if cents <= 0:  #208 (line in Coconut source)
                    return []  #209 (line in Coconut source)
                rest = [(least + cents, payer), *others, (most - cents, receiver)]  #210 (line in Coconut source)
                return [(payer, receiver, cents / 100), *settle([x for x in rest if x[0] != 0])]  #211 (line in Coconut source)






        if _coconut_match_check_0 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def settle', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




@do  #217 (line in Coconut source)
@_coconut_lazy_annotated  #218 (line in Coconut source)
async def make(csv: str, xlsx: str) -> IO[Unit]:  #218 (line in Coconut source)
    _coconut_case_match_to_0 = expenses_in(await B.readFile(csv))  #219 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #220 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #220 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #220 (line in Coconut source)
        problem = _coconut.unmatched  #220 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #220 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #220 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_5[0]  #220 (line in Coconut source)
            _coconut_case_match_check_0 = True  #220 (line in Coconut source)
    if _coconut_case_match_check_0:  #220 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #220 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #220 (line in Coconut source)
        return die(f"{csv}: {problem}")  #221 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #222 (line in Coconut source)
            _coconut_match_set_name_expenses = _coconut.unmatched  #222 (line in Coconut source)
            expenses = _coconut.unmatched  #222 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #222 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #222 (line in Coconut source)
                _coconut_match_set_name_expenses = _coconut_match_temp_6[0]  #222 (line in Coconut source)
                _coconut_case_match_check_0 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_0:  #222 (line in Coconut source)
            expenses = _coconut_match_set_name_expenses  #222 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #222 (line in Coconut source)
            now = await getPOSIXTime  #223 (line in Coconut source)
            return B.writeFile(xlsx, fromXlsx(now, workbook(expenses)))  #224 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #219 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #219 (line in Coconut source)
                _coconut.match_already_handled()  #219 (line in Coconut source)
            else:  #219 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #219 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #219 (line in Coconut source)


@do  #227 (line in Coconut source)
@_coconut_lazy_annotated  #228 (line in Coconut source)
async def main() -> IO[Unit]:  #228 (line in Coconut source)
    _coconut_case_match_to_1 = await getArgs  #229 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #230 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #230 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #230 (line in Coconut source)
            _coconut_match_set_name_xlsx = _coconut.unmatched  #230 (line in Coconut source)
            xlsx = _coconut.unmatched  #230 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #230 (line in Coconut source)
            _coconut_match_set_name_xlsx = _coconut_case_match_to_1[0]  #230 (line in Coconut source)
            _coconut_case_match_check_1 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_1:  #230 (line in Coconut source)
            xlsx = _coconut_match_set_name_xlsx  #230 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #230 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [xlsx]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #230 (line in Coconut source)
        contents = await B.readFile(xlsx)  #231 (line in Coconut source)
        return mapM_(  #232 (line in Coconut source)
            lambda payment: putStrLn(printfString("%s pays %s %.2f", *payment)),  #233 (line in Coconut source)
            payments(expenses_from(toXlsx(contents))))  #234 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #236 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #236 (line in Coconut source)
                _coconut_match_set_name_csv = _coconut.unmatched  #236 (line in Coconut source)
                _coconut_match_set_name_xlsx = _coconut.unmatched  #236 (line in Coconut source)
                csv = _coconut.unmatched  #236 (line in Coconut source)
                xlsx = _coconut.unmatched  #236 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #236 (line in Coconut source)
                _coconut_match_set_name_csv = _coconut_case_match_to_1[0]  #236 (line in Coconut source)
                _coconut_match_set_name_xlsx = _coconut_case_match_to_1[1]  #236 (line in Coconut source)
                _coconut_case_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_case_match_check_1:  #236 (line in Coconut source)
                csv = _coconut_match_set_name_csv  #236 (line in Coconut source)
                xlsx = _coconut_match_set_name_xlsx  #236 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #236 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [csv, xlsx]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #236 (line in Coconut source)
            return make(csv, xlsx)  #237 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #238 (line in Coconut source)
        return die("usage: expenses CSV XLSX, or expenses XLSX")  #239 (line in Coconut source)



if __name__ == "__main__":  #242 (line in Coconut source)
    unIO(main())  #243 (line in Coconut source)
