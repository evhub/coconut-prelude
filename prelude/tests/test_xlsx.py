#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7c7edbb

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_xlsx.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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

import io as _io  #1 (line in Coconut source)
import zipfile as _zipfile  #2 (line in Coconut source)
if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
import pytest  #4 (line in Coconut source)

from prelude.base.classes import liftIO  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx")  # NOQA (all of it is tested)  #10 (line in Coconut source)
from prelude.Codec.Xlsx import *  # NOQA (all of it is tested)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #10 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Formatted")  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Formatted import *  # NOQA (all of it is tested)  #11 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import Row  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import SheetItem  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import XlsxM  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import collectItems  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import countRowsInSheet  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import getWorkbookInfo  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import makeIndex  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import makeIndexFromName  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import readSheet  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import runXlsxM  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import SheetWriteSettings  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import WriteXlsxConfig  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import defaultSettings  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import setNameInfosAndConduits  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import sharedStrings  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import sharedStringsStream  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import writeXlsx  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import writeXlsxMultipleSheets  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import writeXlsxWithConfig  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.Stream import writeXlsxWithSharedStrings  #16 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3f_U7e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #21 (line in Coconut source)
from prelude.Control.Lens import view  #21 (line in Coconut source)
from prelude.Data.Conduit import fuseBoth  #22 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #22 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #22 (line in Coconut source)
from prelude.Data.Conduit.Combinators import fold  #23 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #23 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #23 (line in Coconut source)
from prelude.Data.Time import UTCTime  #24 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #24 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #24 (line in Coconut source)
from prelude.tests.helpers import raised  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def through(xlsx: Xlsx) -> Xlsx:  #28 (line in Coconut source)
    return _coconut_tail_call_of(toXlsx)(fromXlsx(0, xlsx))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #28 (line in Coconut source)


def sheet_through(sheet: Worksheet) -> Worksheet:  #31 (line in Coconut source)
    return through(Xlsx([("Sheet1", sheet),])).sheets[0][1]  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sheet_through)  #31 (line in Coconut source)


def parts(contents: bytes) -> T.Dict[str, str]:  #35 (line in Coconut source)
    _coconut_where_archive_0 = _zipfile.ZipFile(_io.BytesIO(contents))  #40 (line in Coconut source)


    return {  #36 (line in Coconut source)
        info.filename: _coconut_where_archive_0.read(info).decode("utf-8", "replace")  #37 (line in Coconut source)
        for info in _coconut_where_archive_0.infolist()}  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parts)  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def cells(*rows: T.List[T.Any]) -> CellMap:  #43 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #44 (line in Coconut source)
        (i, j): Cell(value=CellText(x) if (isinstance)(x, str) else CellDouble(x))  #45 (line in Coconut source)
        for i, row in enumerate(rows, 1) for j, x in enumerate(row, 1)  #46 (line in Coconut source)
        if x is not None})  #47 (line in Coconut source)


# Places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cells)  #43 (line in Coconut source)


def test_columns():  #54 (line in Coconut source)
    assert [columnIndexToText(i) for i in (1, 26, 27, 52, 702, 703)] == [  #55 (line in Coconut source)
        "A",  #56 (line in Coconut source)
        "Z",  #57 (line in Coconut source)
        "AA",  #58 (line in Coconut source)
        "AZ",  #59 (line in Coconut source)
        "ZZ",  #60 (line in Coconut source)
        "AAA"]  #61 (line in Coconut source)
    assert [textToColumnIndex(columnIndexToText(i)) for i in range(1, 2000)] == list(  #63 (line in Coconut source)
        range(1, 2000))  #64 (line in Coconut source)



def test_references():  #68 (line in Coconut source)
    assert singleCellRef((2, 4)) == "D2"  #69 (line in Coconut source)
    assert singleCellRef_((RowAbs(2), ColumnRel(4))) == "D$2"  #70 (line in Coconut source)
    assert fromSingleCellRef("D2") == Just((2, 4))  #71 (line in Coconut source)
    assert fromSingleCellRef_("$D$2") == Just((RowAbs(2), ColumnAbs(4)))  #72 (line in Coconut source)
    assert [fromSingleCellRef(s) for s in ("", "D", "2", "2D", "D2:E3")] == [nothing,] * 5  #73 (line in Coconut source)
    assert mkRange((2, 4), (6, 8)) == "D2:H6"  #74 (line in Coconut source)
    assert mkRange((2, 4), (2, 4)) == "D2:D2"  #75 (line in Coconut source)
    assert fromRange("D2:H6") == Just(((2, 4), (6, 8)))  #76 (line in Coconut source)
    assert fromRange("D2") == nothing  #77 (line in Coconut source)
    place = (RowRel(1), ColumnRel(2))  #78 (line in Coconut source)
    assert mkForeignSingleCellRef("My sheet", place) == "'My sheet'!B1"  #79 (line in Coconut source)
    assert fromForeignSingleCellRef("'It''s'!B1") == Just(("It's", place))  #80 (line in Coconut source)
    assert mkForeignRange("Other", place, place) == "'Other'!B1:B1"  #81 (line in Coconut source)
    assert fromForeignRange("'O'!A1:B2") == Just(  #82 (line in Coconut source)
        ("O", ((RowRel(1), ColumnRel(1)), (RowRel(2), ColumnRel(2)))))  #83 (line in Coconut source)



def test_dates():  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def day(y: int, m: int, d: int, hours: int=0) -> UTCTime:  #88 (line in Coconut source)
        return _coconut_tail_call_of(UTCTime)(fromGregorian(y, m, d), secondsToDiffTime(hours * 3600))  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(day, None, lambda: {"int": lambda: int, "UTCTime": lambda: UTCTime})  #88 (line in Coconut source)


    noon = day(2021, 3, 4, 12)  #91 (line in Coconut source)
    assert dateToNumber(DateBase1900(), noon) == 44259.5  #92 (line in Coconut source)
    assert dateFromNumber(DateBase1900(), 44259.5) == noon  #93 (line in Coconut source)
    assert dateFromNumber(DateBase1904(), dateToNumber(DateBase1904(), noon)) == noon  #94 (line in Coconut source)
    # (Excel thinks that there was a 29 February 1900)
    assert dateToNumber(DateBase1900(), day(1900, 2, 28)) == 59  #96 (line in Coconut source)
    assert dateToNumber(DateBase1900(), day(1900, 3, 1)) == 61  #97 (line in Coconut source)


# Cells:



def test_cell_values():  #103 (line in Coconut source)
    values = [  #104 (line in Coconut source)
        CellText("just a text, fließen, русский <> и & \"in quotes\""),  #105 (line in Coconut source)
        CellText(""),  #106 (line in Coconut source)
        CellText("  spaces\n\tand lines\r\n "),  #107 (line in Coconut source)
        CellText("_x0041_ and \x01"),  #108 (line in Coconut source)
        CellDouble(42.4567),  #109 (line in Coconut source)
        CellDouble(123456789012345),  #110 (line in Coconut source)
        CellDouble(1e-300),  #111 (line in Coconut source)
        CellDouble(-0.5),  #112 (line in Coconut source)
        CellBool(True), CellBool(False), CellError("#DIV/0!"), CellError("#N/A"),  #113 (line in Coconut source)
        CellRich([  #114 (line in Coconut source)
            RichTextRun("Just "),  #115 (line in Coconut source)
            RichTextRun("example", RunProperties(  #116 (line in Coconut source)
                bold=True, italic=True, size=10, font="Arial", fontFamily="swiss",  #117 (line in Coconut source)
                color=Color(rgb="FF000080"), underline="double", vertAlign="superscript"))])]  #118 (line in Coconut source)
    sheet = Worksheet(  #122 (line in Coconut source)
        cells=frozendict({(1, i): Cell(value=x) for i, x in enumerate(values, 1)}))  #123 (line in Coconut source)
    got = sheet_through(sheet)  #125 (line in Coconut source)
    assert [got.cells[1, i].value for i, _ in enumerate(values, 1)] == values  #126 (line in Coconut source)



def test_formulas():  #129 (line in Coconut source)
    sheet = Worksheet(  #130 (line in Coconut source)
        cells=frozendict({  #131 (line in Coconut source)
            (1, 1): Cell(value=CellDouble(1)),  #132 (line in Coconut source)
            (2, 1): Cell(formula=simpleCellFormula("A1+1<>3"), value=CellBool(True)),  #133 (line in Coconut source)
            (3, 1): Cell(formula=simpleCellFormula("1/0"), value=CellError("#DIV/0!")),  #134 (line in Coconut source)
            (4, 1): Cell(formula=simpleCellFormula('A1&"x"'), value=CellText("1x")),  #135 (line in Coconut source)
            (5, 1): Cell(formula=sharedFormulaByIndex(0)),  #136 (line in Coconut source)
            (5, 2): Cell(formula=sharedFormulaByIndex(0)),  #137 (line in Coconut source)
            (6, 1): Cell(formula=CellFormula(NormalFormula("NOW()"), calculate=True))}),  #138 (line in Coconut source)
        sharedFormulas=frozendict({0: SharedFormulaOptions("A5:B5", "A1")}))  #140 (line in Coconut source)
    assert sheet_through(sheet) == sheet  #142 (line in Coconut source)



def test_comments():  #145 (line in Coconut source)
    sheet = Worksheet(cells=frozendict({  #146 (line in Coconut source)
        (2, 4): Cell(  #147 (line in Coconut source)
            value=CellText("value"), comment=Comment("simple comment", "bob", True)),  #148 (line in Coconut source)
        (10, 7): Cell(comment=Comment(  #150 (line in Coconut source)
            [RichTextRun("Look ma!", RunProperties(bold=True)), RichTextRun(" Blue")],  #151 (line in Coconut source)
            "alice",  #152 (line in Coconut source)
            False)),  #153 (line in Coconut source)
        (11, 4): Cell(comment=Comment("another", "bob", True))}))  #155 (line in Coconut source)
    assert sheet_through(sheet) == sheet  #157 (line in Coconut source)



def test_rows():  #160 (line in Coconut source)
    table = cells(["a", "b"], ["c",])  #161 (line in Coconut source)
    assert toRows(table) == [  #162 (line in Coconut source)
        (1, [(1, Cell(value=CellText("a"))), (2, Cell(value=CellText("b")))]),  #163 (line in Coconut source)
        (2, [(1, Cell(value=CellText("c"))),])]  #164 (line in Coconut source)
    assert fromRows(toRows(table)) == table  #166 (line in Coconut source)


# Sheets:



def test_sheet_options():  #172 (line in Coconut source)
    sheet = Worksheet(  #173 (line in Coconut source)
        columnsProperties=[  #174 (line in Coconut source)
            ColumnsProperties(1, 10, 15, 1),  #175 (line in Coconut source)
            ColumnsProperties(11, 11, hidden=True)],  #176 (line in Coconut source)
        rowPropertiesMap=frozendict({  #178 (line in Coconut source)
            1: RowProperties(CustomHeight(50), 3),  #179 (line in Coconut source)
            4: RowProperties(AutomaticHeight(12.5), hidden=True)}),  #180 (line in Coconut source)
        cells=cells(["a", 1], ["b", 2]),  #182 (line in Coconut source)
        merges=["A1:B1", "B2:E10"],  #183 (line in Coconut source)
        sheetViews=[  #184 (line in Coconut source)
            SheetView(rightToLeft=True, topLeftCell="B5"),  #185 (line in Coconut source)
            SheetView(  #186 (line in Coconut source)
                view="pageBreakPreview", workbookViewId=5,  #187 (line in Coconut source)
                pane=Pane(1, 2, "B3", "bottomRight", "frozen"),  #188 (line in Coconut source)
                selection=[  #189 (line in Coconut source)
                    Selection(activeCell="C2", pane="bottomRight"),  #190 (line in Coconut source)
                    Selection(activeCellId=1, sqref=("A3:A10", "B1:G3"))])],  #191 (line in Coconut source)
        pageSetup=PageSetup(  #195 (line in Coconut source)
            blackAndWhite=True, copies=2, errors="dash", orientation="landscape"),  #196 (line in Coconut source)
        conditionalFormattings=frozendict({  #198 (line in Coconut source)
            ("A1:B3",): [  #199 (line in Coconut source)
                CfRule(ContainsBlanks(), 1),  #200 (line in Coconut source)
                CfRule(ContainsText("foo"), 2, 3, True),  #201 (line in Coconut source)
                CfRule(CellIs(OpBetween("A1", "B10")), 3),  #202 (line in Coconut source)
                CfRule(CellIs(OpNotEqual("7")), 3)],  #203 (line in Coconut source)
            ("C1:C10", "E1"): [  #205 (line in Coconut source)
                CfRule(x, 3) for x in (  #206 (line in Coconut source)
                    ContainsErrors(), DoesNotContainErrors(), DoesNotContainBlanks(),  #207 (line in Coconut source)
                    DoesNotContainText("x"),  #208 (line in Coconut source)
                    BeginsWith("b"),  #209 (line in Coconut source)
                    EndsWith("e"),  #210 (line in Coconut source)
                    Expression("A1>2"),  #211 (line in Coconut source)
                    AboveAverage("inclusive", 2), BelowAverage("exclusive"),  #212 (line in Coconut source)
                    BottomNPercent(5), BottomNValues(6), TopNPercent(7), TopNValues(8),  #213 (line in Coconut source)
                    DuplicateValues(), UniqueValues(), InTimePeriod("lastWeek"))],  #214 (line in Coconut source)
            ("D1",): [  #217 (line in Coconut source)
                CfRule(  #218 (line in Coconut source)
                    ColorScale2(  #219 (line in Coconut source)
                        CfvMin(), Color(rgb="FFFF0000"), CfPercent(50), Color(theme=2))),  #220 (line in Coconut source)
                CfRule(ColorScale3(  #223 (line in Coconut source)
                    CfValue(1), Color(rgb="FFFF0000"), CfPercentile(40), Color(theme=2),  #224 (line in Coconut source)
                    CfvMax(), Color(rgb="FF00FF00"))),  #225 (line in Coconut source)
                CfRule(dataBarWithColor(Color(rgb="FF0000FF"))),  #227 (line in Coconut source)
                CfRule(  #228 (line in Coconut source)
                    IconSet(  #229 (line in Coconut source)
                        IconSetOptions(  #230 (line in Coconut source)
                            "5Arrows", [CfPercent(x) for x in (0, 20, 40, 60, 80)])))]}),  #231 (line in Coconut source)
        autoFilter=AutoFilter("A1:E10", frozendict({  #237 (line in Coconut source)
            1: Filters([FilterValue("a"), FilterValue("ZZZ")], True),  #238 (line in Coconut source)
            2: CustomFiltersAnd(  #239 (line in Coconut source)
                CustomFilter("greaterThanOrEqual", "0"), CustomFilter("lessThan", "42")),  #240 (line in Coconut source)
            3: TopNFilter(EdgeFilterOptions(5)),  #242 (line in Coconut source)
            4: ACustomFilter(CustomFilter("equal", "x"))})),  #243 (line in Coconut source)
        tables=[  #245 (line in Coconut source)
            Table(  #246 (line in Coconut source)
                "Table1",  #247 (line in Coconut source)
                "A1:B2",  #248 (line in Coconut source)
                [TableColumn("a"), TableColumn("1")],  #249 (line in Coconut source)
                "Table1",  #250 (line in Coconut source)
                AutoFilter("A1:B2")),],  #251 (line in Coconut source)
        protection=fullSheetProtection._replace(  #254 (line in Coconut source)
            scenarios=False, password=legacyPassword("hard password")),  #255 (line in Coconut source)
        state="hidden")  #257 (line in Coconut source)
    got = sheet_through(sheet)  #259 (line in Coconut source)
    assert (  #260 (line in Coconut source)
        [name for name in sheet._fields if getattr(got, name) != getattr(sheet, name)]  #261 (line in Coconut source)
        == [])  #262 (line in Coconut source)



def test_data_validations():  #266 (line in Coconut source)
    kinds = [  #267 (line in Coconut source)
        ValidationTypeNone(),  #268 (line in Coconut source)
        ValidationTypeCustom("A1>1"),  #269 (line in Coconut source)
        ValidationTypeDate(ValGreaterThan("1")),  #270 (line in Coconut source)
        ValidationTypeDecimal(ValBetween("1", "2.5")),  #271 (line in Coconut source)
        ValidationTypeList(ListExpression(["aaaa", "bbbb", "cccc"])),  #272 (line in Coconut source)
        ValidationTypeList(RangeExpression("'Other sheet'!A1:B3")),  #273 (line in Coconut source)
        ValidationTypeTextLength(ValNotEqual("5")),  #274 (line in Coconut source)
        ValidationTypeTime(ValNotBetween("0", "0.5")),  #275 (line in Coconut source)
        ValidationTypeWhole(ValLessThanOrEqual("IF(A1, 1, 2)"))]  #276 (line in Coconut source)
    sheet = Worksheet(dataValidations=frozendict({  #278 (line in Coconut source)
        (f"A{i}",): DataValidation(  #279 (line in Coconut source)
            kind, allowBlank=True, error="wrong", errorStyle="warning", errorTitle="t",  #280 (line in Coconut source)
            prompt="say", promptTitle="p", showInputMessage=True  #281 (line in Coconut source)
        ) for i, kind in enumerate(kinds, 1)}))  #282 (line in Coconut source)
    assert sheet_through(sheet) == sheet  #284 (line in Coconut source)



def test_legacy_password():  #287 (line in Coconut source)
    # (what Excel has for it too)
    assert legacyPassword("hard password") == "f351"  #289 (line in Coconut source)


# Drawings:



@_coconut_tco  #295 (line in Coconut source)
def line_chart() -> ChartSpace:  #295 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def shape(color: str) -> ShapeProperties:  #296 (line in Coconut source)
        return _coconut_tail_call_of(ShapeProperties)(  #297 (line in Coconut source)
            fill=solidRgb(color), outline=LineProperties(solidRgb(color), 28800))  #298 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shape, None, lambda: {"str": lambda: str, "ShapeProperties": lambda: ShapeProperties})  #296 (line in Coconut source)


    return _coconut_tail_call_of(ChartSpace)(  #301 (line in Coconut source)
        title=ChartTitle(  #302 (line in Coconut source)
            TextBody([  #303 (line in Coconut source)
                    TextParagraph(  #305 (line in Coconut source)
                        [TextRun("Line chart title", TextCharacterProperties(True)),]),])),  #306 (line in Coconut source)
        charts=[  #311 (line in Coconut source)
            LineChart("standard", [  #312 (line in Coconut source)
                LineSeries(  #313 (line in Coconut source)
                    "$A$1",  #314 (line in Coconut source)
                    shape("0000FF"),  #315 (line in Coconut source)
                    DataMarker("none"),  #316 (line in Coconut source)
                    DataLblProps(showVal=True),  #317 (line in Coconut source)
                    "$B$1:$D$1",  #318 (line in Coconut source)
                    False),  #319 (line in Coconut source)
                LineSeries(  #321 (line in Coconut source)
                    "$A$2",  #322 (line in Coconut source)
                    shape("FF0000"),  #323 (line in Coconut source)
                    DataMarker("square", 7),  #324 (line in Coconut source)
                    None,  #325 (line in Coconut source)
                    "$B$2:$D$2",  #326 (line in Coconut source)
                    True)],  #327 (line in Coconut source)
            False, False),],  #329 (line in Coconut source)
        legend=Legend("bottom", False),  #331 (line in Coconut source)
        dispBlanksAs="gap")  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line_chart)  #295 (line in Coconut source)


def test_drawings():  #336 (line in Coconut source)
    sheet = Worksheet(drawing=Drawing([  #337 (line in Coconut source)
        Anchor(  #338 (line in Coconut source)
            TwoCellAnchor(  #339 (line in Coconut source)
                unqMarker((0, 0), (0, 0)), unqMarker((12, 1), (3, 4)), "absolute"),  #340 (line in Coconut source)
            picture(1, FileInfo("dummy.png", "image/png", b"fake contents")),  #342 (line in Coconut source)
            ClientData(False)),  #343 (line in Coconut source)
        Anchor(  #345 (line in Coconut source)
            OneCellAnchor(  #346 (line in Coconut source)
                Marker(1, UnqCoordinate(5), 2, UniversalMeasure("cm", 1.5)),  #347 (line in Coconut source)
                cmSize2D(4, 3)),  #348 (line in Coconut source)
            graphic(2, line_chart())),  #350 (line in Coconut source)
        Anchor(  #352 (line in Coconut source)
            AbsoluteAnchor(unqPoint2D(100, 200), positiveSize2D(300, 400)),  #353 (line in Coconut source)
            picture(3, FileInfo("dummy.png", "image/png", b"fake contents")))]))  #354 (line in Coconut source)
    got = sheet_through(sheet)  #357 (line in Coconut source)
    assert got == sheet, TYPE_CHECKING or _coconut_assert_msg('got == sheet', 'got', got, 'sheet', sheet)  #358 (line in Coconut source)
    assert got.drawing is not None, TYPE_CHECKING or _coconut_assert_msg('got.drawing is not None', 'got.drawing', got.drawing)  #359 (line in Coconut source)
    assert [file.filename for _, file in extractPictures(got.drawing)] == [  #360 (line in Coconut source)
        "dummy.png",  #361 (line in Coconut source)
        "dummy.png"]  #362 (line in Coconut source)



def test_charts():  #366 (line in Coconut source)
    props = ShapeProperties(fill=solidRgb("000088"))  #367 (line in Coconut source)
    charts: _coconut.typing.Sequence[Chart] = [  #368 (line in Coconut source)
        AreaChart([AreaSeries("$A$1", props, None, "$B$1:$D$1"),], "stacked"),  #369 (line in Coconut source)
        BarChart("col", [BarSeries("$A$1", props, None, "$B$1:$D$1"),], "clustered"),  #370 (line in Coconut source)
        PieChart([  #371 (line in Coconut source)
                PieSeries(  #373 (line in Coconut source)
                    "$A$1",  #374 (line in Coconut source)
                    props,  #375 (line in Coconut source)
                    [DataPoint(DataMarker("none"), props),],  #376 (line in Coconut source)
                    None,  #377 (line in Coconut source)
                    "$B$1:$D$1"),]),  #378 (line in Coconut source)
        ScatterChart("marker", [  #382 (line in Coconut source)
            ScatterSeries(  #383 (line in Coconut source)
                "$A$2", props, DataMarker("square"), None, "$B$1:$D$1", "$B$2:$D$2", None),]),  #384 (line in Coconut source)
        *line_chart().charts]  #387 (line in Coconut source)
    assert [  #389 (line in Coconut source)
        chartSpaceFromElement(  #390 (line in Coconut source)
            _element(chartSpaceToDocument(ChartSpace(charts=[x,])))  #391 (line in Coconut source)
        ).charts  #392 (line in Coconut source)
        for x in charts  #393 (line in Coconut source)
        ] == [[x,] for x in charts]  #394 (line in Coconut source)



@_coconut_tco  #397 (line in Coconut source)
def _element(contents: bytes) -> T.Any:  #397 (line in Coconut source)
    from xml.etree import ElementTree as _coconut_where__ET_0  #399 (line in Coconut source)


    # Pivot tables:


    return _coconut_tail_call_of(_coconut_where__ET_0.fromstring)(contents)  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #397 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def pivot_cells() -> CellMap:  #405 (line in Coconut source)
    return _coconut_tail_call_of(cells)(  #406 (line in Coconut source)
        ["Color", "Year", "Price", "Count"],  #407 (line in Coconut source)
        ["green", 2012, 12.23, 17],  #408 (line in Coconut source)
        ["white", 2011, 73.99, 21],  #409 (line in Coconut source)
        ["red", 2012, 10.19, 172],  #410 (line in Coconut source)
        ["white", 2012, 34.99, 49])  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pivot_cells)  #405 (line in Coconut source)


def test_pivot_tables():  #415 (line in Coconut source)
    table = PivotTable(  #416 (line in Coconut source)
        name="PivotTable1", srcSheet="Source", srcRef="A1:D5", location="A3:D12",  #417 (line in Coconut source)
        fields=[  #418 (line in Coconut source)
            PivotFieldInfo("Color", False, "ascending", [CellText("green"),]),  #419 (line in Coconut source)
            PivotFieldInfo("Year"),  #420 (line in Coconut source)
            PivotFieldInfo("Price", False),  #421 (line in Coconut source)
            PivotFieldInfo("Count", False)],  #422 (line in Coconut source)
        rowFields=[FieldPosition("Color"), DataPosition()],  #424 (line in Coconut source)
        columnFields=[FieldPosition("Year"),],  #425 (line in Coconut source)
        dataFields=[  #426 (line in Coconut source)
            DataField("Price", "Sum of field Price"),  #427 (line in Coconut source)
            DataField("Count", "Most", "maximum")],  #428 (line in Coconut source)
        columnGrandTotals=False)  #430 (line in Coconut source)
    xlsx = Xlsx([  #432 (line in Coconut source)
            ("Source", Worksheet(cells=pivot_cells())),  #434 (line in Coconut source)
            ("P", Worksheet(pivotTables=[table,]))])  #435 (line in Coconut source)
    assert through(xlsx) == xlsx  #438 (line in Coconut source)
    definition = parts(fromXlsx(0, xlsx))["xl/pivotTables/pivotTable1.xml"]  #439 (line in Coconut source)
    assert '<item x="1"/><item x="2"/><item t="default"/>' in definition, TYPE_CHECKING or _coconut_assert_msg('\'<item x="1"/><item x="2"/><item t="default"/>\' in definition', 'definition', definition)  #440 (line in Coconut source)


# Workbooks:



def test_workbook():  #446 (line in Coconut source)
    xlsx = Xlsx(  #447 (line in Coconut source)
        sheets=[  #448 (line in Coconut source)
            ("List", Worksheet(cells=cells(["a",]))),  #449 (line in Coconut source)
            ("It's & <2>", Worksheet(state="veryHidden"))],  #450 (line in Coconut source)
        styles=renderStyleSheet(minimalStyleSheet),  #452 (line in Coconut source)
        definedNames=[("SampleName", None, "A10:A20"), ("Local", "0", "List!$A$1")],  #453 (line in Coconut source)
        customProperties=frozendict({  #454 (line in Coconut source)
            "some_prop": VtInt(42), "text": VtLpwstr("a <b>"), "bool": VtBool(False),  #455 (line in Coconut source)
            "decimal": VtDecimal(1.234), "blob": VtBlob(b"\0\1\2")}),  #456 (line in Coconut source)
        dateBase=DateBase1904())  #458 (line in Coconut source)
    assert through(xlsx) == xlsx  #460 (line in Coconut source)



def test_style_sheet():  #463 (line in Coconut source)
    sheet = minimalStyleSheet._replace(  #464 (line in Coconut source)
        dxfs=[  #465 (line in Coconut source)
            Dxf(font=Font(bold=True, size=12)),  #466 (line in Coconut source)
            Dxf(fill=Fill(FillPattern(bgColor=Color(rgb="FFFF0000")))),  #467 (line in Coconut source)
            Dxf(  #468 (line in Coconut source)
                numFmt=NumFmt(164, "0.000"), alignment=Alignment("center", wrapText=True))],  #469 (line in Coconut source)
        numFmts=frozendict({164: "0.000"}),  #472 (line in Coconut source)
        borders=[  #473 (line in Coconut source)
            *minimalStyleSheet.borders,  #474 (line in Coconut source)
            Border(  #475 (line in Coconut source)
                diagonalUp=True,  #476 (line in Coconut source)
                left=BorderStyle("thin", Color(theme=1)),  #477 (line in Coconut source)
                bottom=BorderStyle("double"))],  #478 (line in Coconut source)
        cellXfs=[  #481 (line in Coconut source)
            *minimalStyleSheet.cellXfs,  #482 (line in Coconut source)
            CellXf(  #483 (line in Coconut source)
                applyNumberFormat=True, numFmtId=164, protection=Protection(locked=False))])  #484 (line in Coconut source)
    assert parseStyleSheet(renderStyleSheet(sheet)) == Right(sheet)  #488 (line in Coconut source)
    assert (isinstance)(parseStyleSheet(b"<nope/>"), Left)  #489 (line in Coconut source)



def test_errors():  #492 (line in Coconut source)
    good = fromXlsx(0, Xlsx([("A", Worksheet(cells=cells(["a",]))),]))  #493 (line in Coconut source)

    @_coconut_tco  #495 (line in Coconut source)
    def changed(name: str, func: _coconut.typing.Callable[[bytes], _coconut.typing.Optional[bytes]]) -> bytes:  #495 (line in Coconut source)
        out = _io.BytesIO()  #496 (line in Coconut source)
        with _zipfile.ZipFile(_io.BytesIO(good)) as old, _zipfile.ZipFile(  #497 (line in Coconut source)
            out, "w"  #498 (line in Coconut source)
            ) as new:  #499 (line in Coconut source)
            consume(  #500 (line in Coconut source)
                (new.writestr(x, contents) for x in old.namelist()  #501 (line in Coconut source)
                if (  #502 (line in Coconut source)
                    (contents := func(old.read(x)) if x == name else old.read(x))  #503 (line in Coconut source)
                    is not None)))  #504 (line in Coconut source)
        return _coconut_tail_call_of(out.getvalue)()  #507 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(changed, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #495 (line in Coconut source)


    @_coconut_tco  #509 (line in Coconut source)
    def problem(contents: bytes) -> T.Any:  #509 (line in Coconut source)
        return _coconut_tail_call_of((type))(  #512 (line in Coconut source)
            (T.cast)(T.Any,  #511 (line in Coconut source)
            toXlsxEither(contents).x))  #510 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"bytes": lambda: bytes, "T": lambda: T})  #509 (line in Coconut source)


    assert problem(b"nope") is InvalidZipArchive  #515 (line in Coconut source)
    assert toXlsxEither(changed("xl/workbook.xml", lambda _: None)) == Left(  #516 (line in Coconut source)
        MissingFile("xl/workbook.xml"))  #517 (line in Coconut source)
    assert (  #519 (line in Coconut source)
        problem(changed("xl/worksheets/sheet1.xml", _coconut.operator.methodcaller("replace", b"<sheetData>", b"<")))  #520 (line in Coconut source)
        is InvalidFile)  #521 (line in Coconut source)
    assert (isinstance)(raised(lambda: toXlsx(b"nope")), InvalidZipArchive)  #523 (line in Coconut source)



def test_content_types():  #526 (line in Coconut source)
    contents = fromXlsx(0, Xlsx([("A", Worksheet(cells=cells(["a",]))),]))  #527 (line in Coconut source)
    files = parts(contents)  #528 (line in Coconut source)
    assert all(  #529 (line in Coconut source)
        (name in ("[Content_Types].xml",) or f'PartName="/{name}"' in files[  #530 (line in Coconut source)
            "[Content_Types].xml"]  #531 (line in Coconut source)
        for name in files))  #533 (line in Coconut source)


# Formatting:



def test_formatted():  #540 (line in Coconut source)
    bold = Format(font=Font(bold=True))  #541 (line in Coconut source)
    percent = Format(numberFormat=StdNumberFormat("percent"))  #542 (line in Coconut source)
    exact = Format(numberFormat=fmtDecimalsZeroes(4))  #543 (line in Coconut source)
    table = {  #544 (line in Coconut source)
        (1, 1): FormattedCell(Cell(value=CellText("Title")), bold, colSpan=2),  #545 (line in Coconut source)
        (2, 1): FormattedCell(Cell(value=CellDouble(0.5)), percent),  #546 (line in Coconut source)
        (2, 2): FormattedCell(Cell(value=CellDouble(0.25)), exact),  #547 (line in Coconut source)
        (3, 1): FormattedCell(Cell(value=CellDouble(1)), percent)}  #548 (line in Coconut source)
    result = formatted(table, minimalStyleSheet)  #550 (line in Coconut source)
    assert result.merges == ["A1:B1",]  #551 (line in Coconut source)
    style = lambda place: T.cast(int, result.cellMap[place].style)  #552 (line in Coconut source)
    assert style((2, 1)) == style((3, 1)) != style((2, 2))  #553 (line in Coconut source)
    xfs = result.styleSheet.cellXfs  #554 (line in Coconut source)
    assert xfs[style((1, 1))].fontId == len(result.styleSheet.fonts) - 1  #555 (line in Coconut source)
    assert list(result.styleSheet.numFmts.values()) == ["0.0000",]  #556 (line in Coconut source)
    back = toFormattedCells(result.cellMap, result.merges, result.styleSheet)  #557 (line in Coconut source)
    assert back[1, 1].colSpan == 2  #558 (line in Coconut source)
    assert back[2, 1].format.numberFormat == StdNumberFormat("percent")  #559 (line in Coconut source)
    assert back[2, 2].format.numberFormat == exact.numberFormat  #560 (line in Coconut source)
    assert formatted(back, minimalStyleSheet).cellMap == result.cellMap  #561 (line in Coconut source)



def test_conditionally_formatted():  #564 (line in Coconut source)
    red = Dxf(font=Font(color=Color(rgb="FFFF0000")))  #565 (line in Coconut source)
    result = conditionallyFormatted({  #566 (line in Coconut source)
        "A1:A5": [  #567 (line in Coconut source)
            FormattedCondFmt(ContainsErrors(), red),  #568 (line in Coconut source)
            FormattedCondFmt(ContainsBlanks(), Dxf())],  #569 (line in Coconut source)
        "B1": [FormattedCondFmt(UniqueValues(), red),]}  #571 (line in Coconut source)
        , minimalStyleSheet)  #572 (line in Coconut source)
    assert list(result.styleSheet.dxfs) == [red, Dxf()]  #573 (line in Coconut source)
    assert result.formattings[("B1",)] == [CfRule(UniqueValues(), 0),]  #574 (line in Coconut source)



def test_format_workbook():  #577 (line in Coconut source)
    xlsx = formatWorkbook([(  #578 (line in Coconut source)
            "One", {  #580 (line in Coconut source)
                (1, 1): FormattedCell(  #582 (line in Coconut source)
                    Cell(value=CellDouble(1)), Format(font=Font(bold=True)))}), (  #583 (line in Coconut source)
            "Two", {  #588 (line in Coconut source)
                (1, 1): FormattedCell(  #590 (line in Coconut source)
                    Cell(value=CellDouble(1)), Format(font=Font(italic=True)))})]  #591 (line in Coconut source)
        , minimalStyleSheet)  #595 (line in Coconut source)
    styles = [sheet.cells[1, 1].style for _, sheet in xlsx.sheets]  #596 (line in Coconut source)
    assert len(set(styles)) == 2  #597 (line in Coconut source)
    assert through(xlsx) == xlsx  #598 (line in Coconut source)


# Lenses:



def test_lenses():  #604 (line in Coconut source)
    made = (((_coconut_op_U3f_U7e)(  #605 (line in Coconut source)
        (_coconut_forward_compose(wsPageSetup, ixSheet("S"))), PageSetup(copies=2)))(((_coconut_op_U3f_U7e)(  #611 (line in Coconut source)
        atSheet("T"), Worksheet()))(((_coconut_op_U3f_U7e)(  #610 (line in Coconut source)
        (_coconut_forward_compose(cellValueAtXY((1, 2)), ixSheet("S"))), CellText("x")))(((_coconut_op_U3f_U7e)(  #609 (line in Coconut source)
        (_coconut_forward_compose(cellValueAt((1, 2)), ixSheet("S"))), CellDouble(42)))(((_coconut_op_U3f_U7e)(  #608 (line in Coconut source)
        atSheet("S"), Worksheet()))(  #607 (line in Coconut source)
        Xlsx()))))))  #606 (line in Coconut source)
    assert [name for name, _ in made.sheets] == ["S", "T"]  #613 (line in Coconut source)
    sheet = made.sheets[0][1]  #614 (line in Coconut source)
    assert sheet.cells == cells([None, 42], ["x",])  #615 (line in Coconut source)
    assert sheet.pageSetup == PageSetup(copies=2)  #616 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(made, (_coconut_forward_compose(cellValue, ixCellXY((2, 1)), ixSheet("S")))) == Just(  #617 (line in Coconut source)
        Just(CellDouble(42)))  #618 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(made, (_coconut_forward_compose(wsCells, ixSheet("None")))) == nothing  #620 (line in Coconut source)
    assert view(cellValueAtRC((9, 9)), sheet) == nothing  #621 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(atSheet("S"), nothing))(made)).sheets == [("T", Worksheet()),]  #622 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(cellValueAtRC((1, 2)), nothing))(sheet)).cells == cells([], ["x",])  #623 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(sheet, wsDrawing) == nothing  #624 (line in Coconut source)


# Streams:



@pytest.fixture  #630 (line in Coconut source)
@_coconut_lazy_annotated  #631 (line in Coconut source)
def book(tmp_path: T.Any) -> str:  #631 (line in Coconut source)
    path = str(tmp_path / "book.xlsx")  #632 (line in Coconut source)
    first = Worksheet(cells=cells(["a", "b"], ["a", None, 3], [], [0.1 + 0.2,]))  #633 (line in Coconut source)
    xlsx = Xlsx([  #634 (line in Coconut source)
            ("Sheet1", first),  #636 (line in Coconut source)
            ("my Sheet 2", Worksheet(cells=cells(["c",]), state="hidden"))])  #637 (line in Coconut source)
    with open(path, "wb") as file:  #640 (line in Coconut source)
        file.write(fromXlsx(0, xlsx))  #641 (line in Coconut source)
    return path  #642 (line in Coconut source)



def test_stream_read(book):  #645 (line in Coconut source)
    @do  #646 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"XlsxM": lambda: not TYPE_CHECKING and XlsxM, "T": lambda: not TYPE_CHECKING and T})  #647 (line in Coconut source)
    async def act() -> XlsxM[T.Any]:  #647 (line in Coconut source)
        info = await getWorkbookInfo  #648 (line in Coconut source)
        index: T.Any = await makeIndexFromName("SHEET1")  #649 (line in Coconut source)
        items = await collectItems(index.x)  #650 (line in Coconut source)
        rows = await countRowsInSheet(index.x)  #651 (line in Coconut source)
        missing = await makeIndexFromName("Nope")  #652 (line in Coconut source)
        none = await readSheet(makeIndex(77), (lambda _: pure(())))  #653 (line in Coconut source)
        return pure((info, items, rows, missing, none))  #654 (line in Coconut source)


    info, items, rows, missing, none = (unIO)(runXlsxM(book, act()))  #656 (line in Coconut source)
    assert [(x.name, x.sheetId, x.state) for x in info.sheets] == [  #657 (line in Coconut source)
        ("Sheet1", 1, "visible"), ("my Sheet 2", 2, "hidden")]  #658 (line in Coconut source)
    with open(book, "rb") as file:  #660 (line in Coconut source)
        sheet = toXlsx(file.read()).sheets[0][1]  #661 (line in Coconut source)
    assert items == [  #662 (line in Coconut source)
        SheetItem(1, Row(i, frozendict(inside))) for i, inside in toRows(sheet.cells)]  #663 (line in Coconut source)
    assert (rows, missing, none) == (Just(3), nothing, False)  #665 (line in Coconut source)



def test_stream_callback(book):  #668 (line in Coconut source)
    seen: T.List[int] = []  #669 (line in Coconut source)

    @_coconut_tco  #671 (line in Coconut source)
    def note(item: SheetItem) -> IO[None]:  #671 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: seen.append(item.row.rowIndex))  # NOQA (checks the order)  #672 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"SheetItem": lambda: SheetItem, "IO": lambda: IO})  #671 (line in Coconut source)


    assert unIO(runXlsxM(book, readSheet(makeIndex(1), note))) is True  #674 (line in Coconut source)
    assert seen == [1, 2, 4]  #675 (line in Coconut source)
    # only as far as what it does lets it
    assert (isinstance)(raised(lambda: unIO(runXlsxM(  #677 (line in Coconut source)
        book,  #678 (line in Coconut source)
        readSheet(  #679 (line in Coconut source)
            makeIndex(1),  #680 (line in Coconut source)
            lambda item: note(item) if item.row.rowIndex < 2 else IO(lambda: 1 / 0))))),  #681 (line in Coconut source)
        ZeroDivisionError)  #683 (line in Coconut source)
    assert seen == [1, 2, 4, 1]  #684 (line in Coconut source)



def test_stream_errors(tmp_path):  #687 (line in Coconut source)
    path = tmp_path / "bad.xlsx"  #688 (line in Coconut source)
    path.write_bytes(b"nope")  #689 (line in Coconut source)
    assert (  #690 (line in Coconut source)
        (isinstance)(  #692 (line in Coconut source)
        raised(lambda: unIO(runXlsxM(str(path), getWorkbookInfo))),  #691 (line in Coconut source)
        InvalidZipArchive))  #692 (line in Coconut source)



def big() -> T.List[Row]:  #696 (line in Coconut source)
    return [  #697 (line in Coconut source)
        Row(i, {  #698 (line in Coconut source)
            1: Cell(value=CellText("the same")), 2: Cell(value=CellText(f"text {i}")),  #699 (line in Coconut source)
            3: Cell(value=CellDouble(i / 3)), 5: Cell(value=CellBool(i % 2 == 0))  #700 (line in Coconut source)
        }) for i in range(1, 513)]  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(big)  #696 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def written(stream: T.Any) -> bytes:  #705 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(runConduit((_coconut_op_U2e_U7c)(stream, fold)))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(written)  #705 (line in Coconut source)


def rows_of(contents: bytes, i: int=0) -> T.List[Row]:  #708 (line in Coconut source)
    return [Row(n, dict(inside)) for n, inside in toRows(toXlsx(contents).sheets[i][1].cells)]  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows_of)  #708 (line in Coconut source)


def test_stream_write():  #712 (line in Coconut source)
    size, contents = unIO(  #713 (line in Coconut source)
        runConduit(fuseBoth(writeXlsx(defaultSettings, yieldMany(big())), fold)))  #714 (line in Coconut source)
    assert rows_of(contents) == big()  #716 (line in Coconut source)
    assert size == len(contents)  #717 (line in Coconut source)
    assert _zipfile.ZipFile(_io.BytesIO(contents)).testzip() is None  #718 (line in Coconut source)
    assert parts(contents)["xl/sharedStrings.xml"].count("the same") == 1  #719 (line in Coconut source)
    # the same conduit can run again
    again = writeXlsx(defaultSettings, yieldMany(big()))  #721 (line in Coconut source)
    assert written(again) == written(again) == contents  #722 (line in Coconut source)



def test_stream_shared_strings():  #725 (line in Coconut source)
    strings = (_coconut_op_U2e_U7c)(yieldMany(big()[:2]), sharedStrings)  #726 (line in Coconut source)
    assert unIO(runConduit(strings)) == {"the same": 0, "text 1": 1, "text 2": 2}  #727 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany(big()[:2]), sharedStringsStream), sinkList))) == [  #728 (line in Coconut source)
        ("the same", 0), ("text 1", 1), ("text 2", 2)]  #729 (line in Coconut source)
    given = (written)(writeXlsxWithSharedStrings(  #731 (line in Coconut source)
        defaultSettings, {"the same": 0}, [("S", yieldMany(big()[:2])),]))  #732 (line in Coconut source)
    assert rows_of(given) == big()[:2]  #734 (line in Coconut source)
    assert "text 1" not in parts(given)["xl/sharedStrings.xml"]  #735 (line in Coconut source)



def test_stream_settings():  #738 (line in Coconut source)
    settings = SheetWriteSettings(  #739 (line in Coconut source)
        [SheetView(showGridLines=False),], [ColumnsProperties(1, 2, 30),],  #740 (line in Coconut source)
        {1: RowProperties(CustomHeight(20))}, renderStyleSheet(minimalStyleSheet))  #741 (line in Coconut source)
    got = toXlsx(written(writeXlsxMultipleSheets(settings, [  #743 (line in Coconut source)
        ("A", yieldMany(big()[:1])), ("B", yieldMany(big()[:3]))])))  #744 (line in Coconut source)
    assert [name for name, _ in got.sheets] == ["A", "B"]  #746 (line in Coconut source)
    assert got.styles == settings.styles, TYPE_CHECKING or _coconut_assert_msg('got.styles == settings.styles', 'got.styles', got.styles, 'settings.styles', settings.styles)  #747 (line in Coconut source)
    assert [  #748 (line in Coconut source)
        (sheet.sheetViews, sheet.columnsProperties, sheet.rowPropertiesMap)  #749 (line in Coconut source)
        for _, sheet in got.sheets  #750 (line in Coconut source)
        ] == [(settings.sheetView, settings.columnProperties, settings.rowProperties),] * 2  #751 (line in Coconut source)
    config = setNameInfosAndConduits(  #752 (line in Coconut source)
        [(("H", "hidden"), yieldMany([])),], WriteXlsxConfig())  #753 (line in Coconut source)
    assert (  #755 (line in Coconut source)
        [sheet.state for _, sheet in toXlsx(written(writeXlsxWithConfig(config))).sheets]  #756 (line in Coconut source)
        == ["hidden",])  #757 (line in Coconut source)



def test_stream_through(book):  #761 (line in Coconut source)
    @do  #762 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"XlsxM": lambda: not TYPE_CHECKING and XlsxM, "bytes": lambda: not TYPE_CHECKING and bytes})  #763 (line in Coconut source)
    async def copy() -> XlsxM[bytes]:  #763 (line in Coconut source)
        items = await collectItems(makeIndex(1))  #764 (line in Coconut source)
        stream = writeXlsx(defaultSettings, yieldMany([item.row for item in items]))  #765 (line in Coconut source)
        return liftIO(runConduit((_coconut_op_U2e_U7c)(stream, fold)))  #766 (line in Coconut source)


    with open(book, "rb") as file:  #768 (line in Coconut source)
        assert rows_of(unIO(runXlsxM(book, copy()))) == rows_of(file.read())  #769 (line in Coconut source)
