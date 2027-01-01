#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a7924b9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_table_layout.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Text.Layout.Table, many of which are from table-layout's own tests and README."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import Left  #5 (line in Coconut source)
from prelude.base.types import Right  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.Data.Default import def_  #6 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Layout.Table")  # NOQA (all of it is tested)  #7 (line in Coconut source)
from prelude.Text.Layout.Table import *  # NOQA (all of it is tested)  #7 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #7 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import buildCell  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import dropBoth  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import dropLeft  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import dropRight  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import measureAlignment  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import visibleLength  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Cell.Formatted import cataFormatted  #11 (line in Coconut source)
from prelude.Text.Layout.Table.Cell.Formatted import formatted  #11 (line in Coconut source)
from prelude.Text.Layout.Table.Cell.Formatted import mapAffix  #11 (line in Coconut source)
from prelude.Text.Layout.Table.Cell.Formatted import plain  #11 (line in Coconut source)
from prelude.Text.Layout.Table.Cell.WideString import WideString  #17 (line in Coconut source)
from prelude.Text.Layout.Table.Justify import Line  #18 (line in Coconut source)
from prelude.Text.Layout.Table.Justify import concatPadLine  #18 (line in Coconut source)
from prelude.Text.Layout.Table.Justify import dimorphicSummands  #18 (line in Coconut source)
from prelude.Text.Layout.Table.Justify import fitWords  #18 (line in Coconut source)
from prelude.Text.Layout.Table.Justify import mixedDimorphicSummandsBy  #18 (line in Coconut source)
from prelude.Text.Layout.Table.Pandoc import pandocPipeTableLines  #21 (line in Coconut source)
from prelude.Text.Layout.Table.Vertical import vPad  #22 (line in Coconut source)
from prelude.Text.Layout.Table.Vertical import vPadAll  #22 (line in Coconut source)


custom = doubleCutMark("<..", "..>")  #25 (line in Coconut source)
uneven = doubleCutMark("<", "-->")  #26 (line in Coconut source)
colon: T.Any = charAlign(":")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def built(mark: CutMark, mod: T.Any) -> str:  #30 (line in Coconut source)
    return _coconut_tail_call_of(buildCellMod)(mark, mod)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(built)  #30 (line in Coconut source)


def test_trimming():  #33 (line in Coconut source)
    assert built(custom, trim(left, custom, 1, "aa")) == ">"  #34 (line in Coconut source)
    assert built(custom, trim(right, custom, 1, "aa")) == "<"  #35 (line in Coconut source)
    assert built(custom, trim(right, custom, 3, "aa")) == "aa"  #36 (line in Coconut source)
    cases = [  #37 (line in Coconut source)
        (left, 5, "12..>"),  #38 (line in Coconut source)
        (right, 5, "<..90"),  #39 (line in Coconut source)
        (center, 8, "<..56..>"),  #40 (line in Coconut source)
        (center, 9, "<..567890"),  #41 (line in Coconut source)
        (center, 4, "<..>")]  #42 (line in Coconut source)
    assert [built(custom, trimOrPad(p, custom, n, "1234567890")) for p, n, _ in cases] == [  #44 (line in Coconut source)
        s for _, _, s in cases]  #45 (line in Coconut source)
    assert [built(noCutMark, pad(p, 5, "ab")) for p in [left, center, right]] == [  #47 (line in Coconut source)
        "ab   ",  #48 (line in Coconut source)
        " ab  ",  #49 (line in Coconut source)
        "   ab"]  #50 (line in Coconut source)
    between = _coconut_partial(trimOrPadBetween, left, noCutMark, 2, 4)  #52 (line in Coconut source)
    assert [built(noCutMark, between(s)) for s in ["a", "abc", "abcde"]] == [  #53 (line in Coconut source)
        "a ",  #54 (line in Coconut source)
        "abc",  #55 (line in Coconut source)
        "abcd"]  #56 (line in Coconut source)



def test_alignment():  #60 (line in Coconut source)
    info = deriveAlignInfo(colon, "abc:42")  #61 (line in Coconut source)
    assert info == AlignInfo(3, Just(2))  #62 (line in Coconut source)
    assert [built(noCutMark, align(colon, info, s)) for s in ["c:4", "x", ":x"]] == [  #63 (line in Coconut source)
        "  c:4 ", "  x   ", "   :x "]  #64 (line in Coconut source)
    even, late = (  #66 (line in Coconut source)
        deriveAlignInfo(colon, "     :     "), deriveAlignInfo(colon, "       :   "))  #67 (line in Coconut source)
    cases = [  #69 (line in Coconut source)
        (even, left, 6, "ab:42", "   ..>"),  #70 (line in Coconut source)
        (even, left, 6, "abcd:42", " ab..>"),  #71 (line in Coconut source)
        (even, left, 5, "32", "   32"),  #72 (line in Coconut source)
        (even, right, 6, "ab:1234", "<..34 "),  #73 (line in Coconut source)
        (even, right, 6, "ab:12", "<..   "),  #74 (line in Coconut source)
        (even, center, 6, "abcd:12", "<..12 "),  #75 (line in Coconut source)
        (even, center, 6, "ab:12", "ab:12 "),  #76 (line in Coconut source)
        (late, center, 6, "abcd:12", "abc..>"),  #77 (line in Coconut source)
        (late, center, 6, "ab:12", "  a..>"),  #78 (line in Coconut source)
        (even, center, 4, "abcdef:12345", "<..>"),  #79 (line in Coconut source)
        (deriveAlignInfo(colon, "abc"), left, 2, "abc", ".>")]  #80 (line in Coconut source)
    assert [built(custom, alignFixed(p, custom, n, colon, ai, s)) for ai, p, n, s, _ in cases] == [  #82 (line in Coconut source)
        s for _, _, _, _, s in cases]  #83 (line in Coconut source)
    assert built(uneven, alignFixed(left, uneven, 5, colon, even, "x:y")) == "  -->"  #85 (line in Coconut source)



def test_fixed_widths():  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def fits(s: str, n: int) -> bool:  #89 (line in Coconut source)
        return _coconut_tail_call_of(all)(  #89 (line in Coconut source)
            (len(built(mark, func(p, mark))) == n  #90 (line in Coconut source)
            for p in [left, right, center]  #91 (line in Coconut source)
            for mark in [noCutMark, ellipsisCutMark, custom, uneven]  #92 (line in Coconut source)
            for func in [  #93 (line in Coconut source)
                _coconut_complex_partial(trimOrPad, {2: n, 3: s}, 4, ()),  #94 (line in Coconut source)
                _coconut_complex_partial(alignFixed, {2: n, 3: colon, 4: AlignInfo(4, Just(5)), 5: s}, 6, ())]))  #95 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fits, None, lambda: {"str": lambda: str, "int": lambda: int, "bool": lambda: bool})  #89 (line in Coconut source)


    assert all(  #99 (line in Coconut source)
        (fits(s, n) for n in range(1, 13)  #100 (line in Coconut source)
        for s in [  #101 (line in Coconut source)
            "",  #102 (line in Coconut source)
            ":",  #103 (line in Coconut source)
            "a:",  #104 (line in Coconut source)
            ":b",  #105 (line in Coconut source)
            "abcd:efghi",  #106 (line in Coconut source)
            "abcd",  #107 (line in Coconut source)
            "ab:c",  #108 (line in Coconut source)
            "abcdefghijkl",  #109 (line in Coconut source)
            "abcd:"]))  #110 (line in Coconut source)



def test_cells():  #115 (line in Coconut source)
    assert [visibleLength(x) for x in ["abc", 12, 1.5, nothing, Just("ab"), Left("a"), Right(7)]] == [  #116 (line in Coconut source)
        3, 2, 3, 0, 2, 1, 1]  #117 (line in Coconut source)
    assert [buildCell(x) for x in [12, nothing, Just("ab"), Left("a")]] == [  #119 (line in Coconut source)
        "12",  #120 (line in Coconut source)
        "",  #121 (line in Coconut source)
        "ab",  #122 (line in Coconut source)
        "a"]  #123 (line in Coconut source)
    assert buildCell(adjustCell(2, 1, adjustCell(-1, 0, "abc"))) == " abc "  #125 (line in Coconut source)
    assert buildCell(adjustCell(1, 1, nothing)) == "  "  #126 (line in Coconut source)
    assert buildCell(dropBoth(1, 1, "abcd")) == "bc"  #127 (line in Coconut source)
    assert buildCell(dropBoth(3, 3, "abcd")) == ""  #128 (line in Coconut source)
    assert measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), adjustCell(1, -1, "abc")) == AlignInfo(2, Just(0))  #129 (line in Coconut source)
    assert measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), adjustCell(-2, 0, "abc")) == AlignInfo(1, nothing)  #130 (line in Coconut source)
    assert measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: "."}, 2, ())), 1.25) == AlignInfo(1, Just(2))  #131 (line in Coconut source)



def test_formatted():  #134 (line in Coconut source)
    example = formatted(  #135 (line in Coconut source)
        "XXX", (mappended)(plain("Hello"), formatted("Z", plain("there"), "W")), "YYY")  #136 (line in Coconut source)
    assert buildCell(example) == "XXXHelloZthereWYYY"  #138 (line in Coconut source)
    assert [buildCell(dropLeft(n, example)) for n in [0, 3, 8, 20]] == [  #139 (line in Coconut source)
        "XXXHelloZthereWYYY", "XXXloZthereWYYY", "XXXZreWYYY", "XXXZWYYY"]  #140 (line in Coconut source)
    assert [buildCell(dropRight(n, example)) for n in [0, 3, 8, 20]] == [  #142 (line in Coconut source)
        "XXXHelloZthereWYYY", "XXXHelloZthWYYY", "XXXHeZWYYY", "XXXZWYYY"]  #143 (line in Coconut source)
    assert visibleLength(example) == 10  #145 (line in Coconut source)
    assert [measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ())), example) for c in "ehq"] == [  #146 (line in Coconut source)
        AlignInfo(1, Just(8)), AlignInfo(6, Just(3)), AlignInfo(10, nothing)]  #147 (line in Coconut source)
    assert buildCell(mapAffix(str.lower, const("|"), example)) == "xxxHellozthere||"  #149 (line in Coconut source)
    assert buildCell(fmap(str.upper, example)) == "XXXHELLOZTHEREWYYY"  #150 (line in Coconut source)
    assert cataFormatted(0, sum, len, lambda p, n, s: len(p) + n + len(s), example) == 18  #151 (line in Coconut source)
    red = lambda s: formatted("<", plain(s), ">")  #152 (line in Coconut source)
    assert gridString([defColSpec, numCol], [["Jim", "1203"], ["Jane", "523"], ["Jack", red("-959000")]]) == (  #153 (line in Coconut source)
        "Jim     1203\nJane     523\nJack <-959000>")  #154 (line in Coconut source)



@_coconut_tco  #158 (line in Coconut source)
def mappended(a: T.Any, b: T.Any) -> T.Any:  #158 (line in Coconut source)
    return _coconut_tail_call_of(a.__mappend__)(b)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappended)  #158 (line in Coconut source)


def test_wide_strings():  #161 (line in Coconut source)
    wide, narrow = WideString("㐀㐁㐂"), WideString("Bien sûr!")  #162 (line in Coconut source)
    assert buildCell(wide) == "㐀㐁㐂"  #163 (line in Coconut source)
    assert [visibleLength(x) for x in [wide, narrow]] == [6, 9]  #164 (line in Coconut source)
    assert measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: "㐁"}, 2, ())), wide) == AlignInfo(2, Just(2))  #165 (line in Coconut source)
    assert measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ())), wide) == AlignInfo(6, nothing)  #166 (line in Coconut source)
    assert measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: "n"}, 2, ())), narrow) == AlignInfo(3, Just(5))  #167 (line in Coconut source)
    assert measureAlignment((_coconut_complex_partial(_coconut.operator.eq, {1: "r"}, 2, ())), narrow) == AlignInfo(7, Just(1))  #168 (line in Coconut source)
    assert [buildCell(dropLeft(n, wide)) for n in [2, 3]] == ["㐁㐂", " 㐂"]  #169 (line in Coconut source)
    assert buildCell(dropLeft(7, narrow)) == "r!"  #170 (line in Coconut source)
    assert buildCell(dropLeft(1, WideString("㐀\u0308㐁"))) == " 㐁"  #171 (line in Coconut source)
    assert [buildCell(dropRight(n, wide)) for n in [2, 3]] == ["㐀㐁", "㐀 "]  #172 (line in Coconut source)
    assert [buildCell(dropRight(n, narrow)) for n in [3, 2]] == ["Bien s", "Bien sû"]  #173 (line in Coconut source)
    assert gridLines([fixedCol(3, left),], [[wide,], [WideString("a"),]]) == ["㐀…", "a  "]  #174 (line in Coconut source)



def test_justify():  #177 (line in Coconut source)
    assert fitWords(5, ["test",]) == [Line(4, 1, ["test",]),]  #178 (line in Coconut source)
    assert fitWords(3, ["a", "b", "c", "d"]) == [  #179 (line in Coconut source)
        Line(3, 2, ["a", "b"]),  #180 (line in Coconut source)
        Line(3, 2, ["c", "d"])]  #181 (line in Coconut source)
    assert fitWords(2, ["a", "b"]) == [Line(1, 1, ["a",]), Line(1, 1, ["b",])]  #183 (line in Coconut source)
    assert justify(3, ["not", "now"]) == ["not", "now"]  #184 (line in Coconut source)
    assert justify(10, ["not", "now"]) == ["not now",]  #185 (line in Coconut source)
    assert justify(3, list("abcde")) == ["a b", "c d", "e"]  #186 (line in Coconut source)
    assert justify(3, []) == []  #187 (line in Coconut source)
    assert concatPadLine(9, Line(8, 3, ["It", "is", "on"])) == "It  is on"  #188 (line in Coconut source)
    assert concatPadLine(13, Line(11, 4, ["It", "is", "on", "us"])) == "It  is on  us"  #189 (line in Coconut source)
    assert dimorphicSummands(7, 3) == [3, 2, 2]  #190 (line in Coconut source)
    assert dimorphicSummands(7, 0) == []  #191 (line in Coconut source)
    assert mixedDimorphicSummandsBy(ident, 11, 4) == [3, 2, 3, 3]  #192 (line in Coconut source)
    assert mixedDimorphicSummandsBy(ident, 9, 4) == [3, 2, 2, 2]  #193 (line in Coconut source)



def test_grids():  #196 (line in Coconut source)
    rows = [["top left", "top right"], ["bottom left", "bottom right"]]  #197 (line in Coconut source)
    assert gridString([column(expand, left), column(expand, right)], rows) == (  #198 (line in Coconut source)
        "top left       top right\nbottom left bottom right")  #199 (line in Coconut source)
    numbers = [["1.2",], ["100.5",], ["0.037",], ["5000.00001",]]  #201 (line in Coconut source)
    assert gridLines([numCol,], numbers) == [  #202 (line in Coconut source)
        "   1.2    ", " 100.5    ", "   0.037  ", "5000.00001"]  #203 (line in Coconut source)

    def widths(spec: LenSpec, position: Position=left) -> T.Any:  #206 (line in Coconut source)
        return [  #207 (line in Coconut source)
            cell  #208 (line in Coconut source)
            for row in grid(  #209 (line in Coconut source)
                [column(spec, position, noAlign, noCutMark),],  #210 (line in Coconut source)
                [["A long string",], ["Short",]])  #211 (line in Coconut source)
            for cell in row]  #213 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(widths, None, lambda: {"LenSpec": lambda: LenSpec, "Position": lambda: Position, "T": lambda: T})  #206 (line in Coconut source)


    assert widths(expandUntil(8)) == ["A long s", "Short   "]  #216 (line in Coconut source)
    assert widths(expandUntil(8), right) == ["g string", "   Short"]  #217 (line in Coconut source)
    assert widths(fixedUntil(15)) == ["A long string  ", "Short          "]  #218 (line in Coconut source)
    assert widths(fixedUntil(8)) == widths(expand) == widths(expandBetween(3, 20))  #219 (line in Coconut source)
    assert widths(expandBetween(3, 6)) == widths(fixed(6)) == ["A long", "Short "]  #220 (line in Coconut source)
    assert widths(expandBetween(14, 20)) == widths(fixed(14))  #221 (line in Coconut source)
    assert grid(cycle([defColSpec,]), []) == []  #222 (line in Coconut source)
    assert concatGrid(2, [["a", "b"], ["c", "d"]]) == "a  b\nc  d"  #223 (line in Coconut source)
    assert altLines([str.upper, str.lower], ["Ab", "Ab", "Ab"]) == ["AB", "ab", "AB"]  #224 (line in Coconut source)
    assert checkeredCells(str.upper, str.lower, [["Ab",] * 2,] * 2) == [  #225 (line in Coconut source)
        ["AB", "ab"],  #226 (line in Coconut source)
        ["ab", "AB"]]  #227 (line in Coconut source)



def test_columns():  #231 (line in Coconut source)
    assert vPad(0, [top, center, bottom], [[1,], [2,], [3,]]) == [[1,], [2,], [3,]]  #232 (line in Coconut source)
    assert vPadAll(0, center, [[1,], [1, 2, 3, 4]]) == [[0, 1, 0, 0], [1, 2, 3, 4]]  #233 (line in Coconut source)
    assert colsAsRows([bottom, top], [["a",], ["b", "c"]]) == [  #234 (line in Coconut source)
        [nothing, Just("b")], [Just("a"), Just("c")]]  #235 (line in Coconut source)
    assert colsAsRowsAll(top, [["a",], ["b", "c"]]) == [  #237 (line in Coconut source)
        [Just("a"), Just("b")], [nothing, Just("c")]]  #238 (line in Coconut source)
    info = AlignInfo(2, Just(1))  #240 (line in Coconut source)
    aligned = deriveColModInfosFromGrid([numCol,], [["12.3",],])[0]  #241 (line in Coconut source)
    assert widthCMI(aligned) == 4  #242 (line in Coconut source)
    assert [widthCMI(ensureWidthCMI(9, p, aligned)) for p in [left, center, right]] == [  #243 (line in Coconut source)
        9,  #244 (line in Coconut source)
        9,  #245 (line in Coconut source)
        9]  #246 (line in Coconut source)
    assert widthCMI(unalignedCMI(ensureWidthOfCMI("abcdef", left, aligned))) == 6  #248 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        widthCMI(  #250 (line in Coconut source)
            ensureWidthCMI(  #251 (line in Coconut source)
                9, left, deriveColModInfosFromColumns([fixedCol(3, left),], [["a",],])[0]))  #252 (line in Coconut source)
        == 3)  #255 (line in Coconut source)
    assert columnModifier(right, noCutMark, aligned)("1.5") == " 1.5"  #257 (line in Coconut source)
    assert widthAI(info) == 4  #258 (line in Coconut source)



def shown(table: T.Any) -> str:  #261 (line in Coconut source)
    return "\n" + tableString(table) + "\n"  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #261 (line in Coconut source)


def test_tables():  #264 (line in Coconut source)
    assert shown(headerlessTableS(  #265 (line in Coconut source)
        [defColSpec, numCol], unicodeRoundS, [rowG(["Jack", "184.74"]), rowG(["Jane", "162.2"])]  #266 (line in Coconut source)
        )) == """
╭──────┬────────╮
│ Jack │ 184.74 │
├──────┼────────┤
│ Jane │ 162.2  │
╰──────┴────────╯
"""  #273 (line in Coconut source)
    assert shown(columnHeaderTableS(  #274 (line in Coconut source)
        [fixedLeftCol(10), column(fixed(10), center, dotAlign)],  #275 (line in Coconut source)
        unicodeS,  #276 (line in Coconut source)
        titlesH(["Text", "Number"]),  #277 (line in Coconut source)
        [rowG(["A very long text", "0.42000000"]), rowG(["Short text", "100200.5"])]  #278 (line in Coconut source)
        )) == """
┌────────────┬────────────┐
│    Text    │   Number   │
╞════════════╪════════════╡
│ A very lo… │   0.42000… │
├────────────┼────────────┤
│ Short text │ …00.5      │
└────────────┴────────────┘
"""  #287 (line in Coconut source)
    text = "Lorem ipsum dolor sit amet, consectetur adipisici elit"  #288 (line in Coconut source)
    assert shown(columnHeaderTableS(  #289 (line in Coconut source)
        [fixedLeftCol(20), numCol],  #290 (line in Coconut source)
        asciiS,  #291 (line in Coconut source)
        titlesH(["Text", "Length"]),  #292 (line in Coconut source)
        [colsAllG(center, [justifyText(20, text), [str(len(text)),]]),]  #293 (line in Coconut source)
        )) == """
+----------------------+--------+
|         Text         | Length |
+----------------------+--------+
| Lorem   ipsum  dolor |        |
| sit            amet, |     54 |
| consectetur          |        |
| adipisici elit       |        |
+----------------------+--------+
"""  #303 (line in Coconut source)
    assert tableLines(simpleTableS(asciiRoundS, [])) == [".-.", "'-'"]  #304 (line in Coconut source)
    assert tableLines(simpleTableS(withoutBorders(asciiS), [rowsG([["a", 1], ["b", 2]]), rowG(["c", 3])])) == [  #305 (line in Coconut source)
        " a | 1 ", " b | 2 ", "---+---", " c | 3 "]  #306 (line in Coconut source)



def test_both_headers():  #310 (line in Coconut source)
    assert shown(fullTableS(  #311 (line in Coconut source)
        cycle([defColSpec,]),  #312 (line in Coconut source)
        unicodeBoldHeaderS,  #313 (line in Coconut source)
        fullH(cycle([headerColumn(right),]), ["1", "Two"]),  #314 (line in Coconut source)
        titlesH(["a", "Second"]),  #315 (line in Coconut source)
        [rowsG([["x", "y"], ["z", "w"]]), rowG(["long", "v"])]  #316 (line in Coconut source)
        )) == """
┏━━━━━┳━━━━━━┳━━━━━━━━┓
┃     ┃  a   ┃ Second ┃
┣━━━━━╋━━━━━━╇━━━━━━━━┩
┃   1 ┃ x    │ y      │
┃     ┃ z    │ w      │
┣━━━━━╉──────┼────────┤
┃ Two ┃ long │ v      │
┗━━━━━┹──────┴────────┘
"""  #326 (line in Coconut source)
    assert shown(fullTableS(  #327 (line in Coconut source)
        [defColSpec, defColSpec], withRoundCorners(unicodeS), titlesH(["r",]), noneH, [rowG(["x", "y"]),]  #328 (line in Coconut source)
        )) == """
╭───╥───┬───╮
│ r ║ x │ y │
╰───╨───┴───╯
"""  #333 (line in Coconut source)



class _coconut_union_Sep(_coconut.union_base):  #336 (line in Coconut source)
    __slots__ = ()  #336 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Big], _coconut.typing.Type[Small], _coconut.typing.Type[Tiny]], ...]]'  #336 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sep]]'  #336 (line in Coconut source)
    else:  #336 (line in Coconut source)
        _coconut_union_variants = ('Big', 'Small', 'Tiny')  #336 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Sep = _coconut.class_named(_coconut_py_str('Sep'))(_coconut_union_Sep)  #336 (line in Coconut source)
class Big(_coconut_union_Sep, _coconut.collections.namedtuple("Big", ()), _coconut.union_variant):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ()  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)

class Small(_coconut_union_Sep, _coconut.collections.namedtuple("Small", ()), _coconut.union_variant):  #338 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ()  #338 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)

class Tiny(_coconut_union_Sep, _coconut.collections.namedtuple("Tiny", ()), _coconut.union_variant):  #339 (line in Coconut source)
    __slots__ = ()  #339 (line in Coconut source)
    _coconut_is_data = True  #339 (line in Coconut source)
    __match_args__ = ()  #339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #339 (line in Coconut source)
    def __eq__(self, other):  #339 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #339 (line in Coconut source)
    def __hash__(self):  #339 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #339 (line in Coconut source)
    if not TYPE_CHECKING:  #339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #339 (line in Coconut source)



if TYPE_CHECKING:  #336 (line in Coconut source)
    Sep: _coconut.typing.TypeAlias = Big | Small | Tiny  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    _coconut_union_Sep.__union_variants__ = (Big, Small, Tiny)  #336 (line in Coconut source)
    _coconut_union_Sep.__union__ = _coconut_union_Sep  #336 (line in Coconut source)
    Sep = _coconut_union_Sep  #336 (line in Coconut source)

if TYPE_CHECKING:  #342 (line in Coconut source)
    def lines(sep: Sep) -> (_coconut.typing.Tuple[LineStyle, LineStyle]):  #342 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #342 (line in Coconut source)
            if _coconut.isinstance(sep, Big) or _coconut.isinstance(sep, Small) or _coconut.isinstance(sep, Tiny):  #342 (line in Coconut source)
                pass  #342 (line in Coconut source)
            else:  #342 (line in Coconut source)
                _coconut.match_must_be_total(sep)  #342 (line in Coconut source)
        if _coconut.isinstance(sep, Big):  #344 (line in Coconut source)
            return (HeavyLine(), HeavyLine())  #344 (line in Coconut source)
        if _coconut.isinstance(sep, Small):  #345 (line in Coconut source)
            return (SingleLine(), DashLine())  #345 (line in Coconut source)
        if _coconut.isinstance(sep, Tiny):  #346 (line in Coconut source)
            return (SingleLine(), NoLine())  #346 (line in Coconut source)


        raise _coconut.NotImplementedError  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    @_coconut_match_params('1 sep', {"sep": 'Sep', "return": '(_coconut.typing.Tuple[LineStyle, LineStyle])'})  #342 (line in Coconut source)
    def lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #342 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
        if not _coconut_match_check_0:  #344 (line in Coconut source)
            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Big if TYPE_CHECKING or _coconut_type(Big) is _coconut_type else _coconut_checkable(Big)):  #344 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Big and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Big, 'Big', 0)  #344 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_0 = True  #344 (line in Coconut source)
            if _coconut_match_check_0:  #344 (line in Coconut source)

                return (HeavyLine(), HeavyLine())  #344 (line in Coconut source)

        if not _coconut_match_check_0:  #345 (line in Coconut source)
            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Small if TYPE_CHECKING or _coconut_type(Small) is _coconut_type else _coconut_checkable(Small)):  #345 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Small and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Small, 'Small', 0)  #345 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_0 = True  #345 (line in Coconut source)
            if _coconut_match_check_0:  #345 (line in Coconut source)

                return (SingleLine(), DashLine())  #345 (line in Coconut source)

        if not _coconut_match_check_0:  #346 (line in Coconut source)
            if _coconut_match_args_len == 1:  #346 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Tiny if TYPE_CHECKING or _coconut_type(Tiny) is _coconut_type else _coconut_checkable(Tiny)):  #346 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Tiny and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, Tiny, 'Tiny', 0)  #346 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_0 = True  #346 (line in Coconut source)
            if _coconut_match_check_0:  #346 (line in Coconut source)

                return (SingleLine(), NoLine())  #346 (line in Coconut source)



        if _coconut_match_check_0 is False:  #342 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lines', _coconut_match_args, _coconut_match_kwargs)  #342 (line in Coconut source)




def test_separators_of_your_own():  #349 (line in Coconut source)
    style = inheritStyleHeaderGroup(  #350 (line in Coconut source)
        makeLineSolid, ident, _coconut_base_compose(lines, (_coconut.operator.itemgetter((0)), 0, False)), _coconut_base_compose(lines, (_coconut.operator.itemgetter((1)), 0, False)), unicodeS)  #351 (line in Coconut source)
    titles: T.Any = [  #353 (line in Coconut source)
        fullSepH(Small(), cycle([defHeaderColSpec,]), ["A", "B"]),  #354 (line in Coconut source)
        fullSepH(Tiny(), cycle([defHeaderColSpec,]), ["C", "D"]),  #355 (line in Coconut source)
        headerH(defHeaderColSpec, "E")]  #356 (line in Coconut source)
    header = groupH(Big(), titles)  #358 (line in Coconut source)
    assert flattenHeader(header) == [  #359 (line in Coconut source)
        Right("A"),  #360 (line in Coconut source)
        Left(Small()),  #361 (line in Coconut source)
        Right("B"),  #362 (line in Coconut source)
        Left(Big()),  #363 (line in Coconut source)
        Right("C"),  #364 (line in Coconut source)
        Left(Tiny()),  #365 (line in Coconut source)
        Right("D"),  #366 (line in Coconut source)
        Left(Big()),  #367 (line in Coconut source)
        Right("E")]  #368 (line in Coconut source)
    assert shown(fullTableS(  #370 (line in Coconut source)
        cycle([defColSpec,]),  #371 (line in Coconut source)
        style,  #372 (line in Coconut source)
        fullSepH(DashLine(), cycle([headerColumn(right),]), ["1", "2"]),  #373 (line in Coconut source)
        header,  #374 (line in Coconut source)
        [rowG(list("abcde")), rowG(list("fghij"))]  #375 (line in Coconut source)
        )) == """
┌───╥───┬───┰───┬───┰───┐
│   ║ A │ B ┃ C │ D ┃ E │
╞═══╬═══╪═══╋═══╧═══╋═══╡
│ 1 ║ a ┆ b ┃ c   d ┃ e │
├───╫┄┄┄┼┄┄┄╂┄┄┄┄┄┄┄╂┄┄┄┤
│ 2 ║ f ┆ g ┃ h   i ┃ j │
└───╨───┴───┸───────┸───┘
"""  #384 (line in Coconut source)



def test_line_styles():  #387 (line in Coconut source)
    styles = [  #388 (line in Coconut source)
        NoLine(), SingleLine(), HeavyLine(), DoubleLine(), DashLine(), HeavyDashLine(),  #389 (line in Coconut source)
        Dash4Line(), HeavyDash4Line(), Dash2Line(), HeavyDash2Line()]  #390 (line in Coconut source)
    assert "".join(map(unicodeHorizontal, styles)) == "─━═┄┅┈┉╌╍"  #392 (line in Coconut source)
    assert "".join(map(unicodeVertical, styles)) == "│┃║┆┇┊┋╎╏"  #393 (line in Coconut source)
    assert "".join(map(_coconut_base_compose(makeLineBold, (unicodeVertical, 0, False)), styles)) == "┃┃║┇┇┋┋╏╏"  #394 (line in Coconut source)
    assert "".join(map(_coconut_base_compose(makeLineLight, (unicodeVertical, 0, False)), styles)) == "││║┆┆┊┊╎╎"  #395 (line in Coconut source)
    assert "".join(map(_coconut_base_compose(makeLineDashed, (unicodeVertical, 0, False)), styles)) == "┆┇║┆┇┊┋╎╏"  #396 (line in Coconut source)
    assert "".join(map(_coconut_base_compose(makeLineSolid, (unicodeVertical, 0, False)), styles)) == "│┃║│┃│┃│┃"  #397 (line in Coconut source)
    main = styles[:4]  #398 (line in Coconut source)
    assert (  #399 (line in Coconut source)
        "".join([unicodeJoinString(h, v) for h in main for v in main])  #400 (line in Coconut source)
        == " │┃║─┼╂╫━┿╋╋═╪╋╬")  #401 (line in Coconut source)
    assert (  #403 (line in Coconut source)
        "".join([unicodeJoinString4(NoLine(), h, NoLine(), v) for h in main for v in main])  #404 (line in Coconut source)
        == " ╷╻╻╶┌┎╓╺┍┏┏╺╒┏╔")  #405 (line in Coconut source)
    assert [asciiJoinString(h, v) for h in main for v in main] == [  #407 (line in Coconut source)
        " ",  #408 (line in Coconut source)
        "|",  #409 (line in Coconut source)
        "|",  #410 (line in Coconut source)
        "||",  #411 (line in Coconut source)
        "-",  #412 (line in Coconut source)
        "+",  #413 (line in Coconut source)
        "+",  #414 (line in Coconut source)
        "++",  #415 (line in Coconut source)
        "-",  #416 (line in Coconut source)
        "+",  #417 (line in Coconut source)
        "+",  #418 (line in Coconut source)
        "++",  #419 (line in Coconut source)
        "=",  #420 (line in Coconut source)
        "+",  #421 (line in Coconut source)
        "+",  #422 (line in Coconut source)
        "++"]  #423 (line in Coconut source)
    s, d, no = SingleLine(), DoubleLine(), NoLine()  #425 (line in Coconut source)
    rounded = [  #426 (line in Coconut source)
        (no, s, no, s),  #427 (line in Coconut source)
        (s, no, d, no),  #428 (line in Coconut source)
        (s, no, s, s),  #429 (line in Coconut source)
        (no, d, d, d),  #430 (line in Coconut source)
        (d, d, s, s),  #431 (line in Coconut source)
        (s, s, d, s),  #432 (line in Coconut source)
        (d, no, s, d),  #433 (line in Coconut source)
        (no, s, s, d),  #434 (line in Coconut source)
        (no, s, no, no)]  #435 (line in Coconut source)
    assert [roundedAsciiJoinString4(*lines) for lines in rounded] == [  #437 (line in Coconut source)
        ".",  #438 (line in Coconut source)
        "''",  #439 (line in Coconut source)
        ":",  #440 (line in Coconut source)
        "::",  #441 (line in Coconut source)
        ":",  #442 (line in Coconut source)
        "++",  #443 (line in Coconut source)
        ":",  #444 (line in Coconut source)
        "+",  #445 (line in Coconut source)
        "."]  #446 (line in Coconut source)
    assert roundedAsciiJoinString(s, no) == "-"  #448 (line in Coconut source)
    assert def_(LineStyle) == SingleLine()  #449 (line in Coconut source)



def test_styles():  #452 (line in Coconut source)
    rows = [rowG(["a", "b"]), rowG(["c", "d"])]  #453 (line in Coconut source)
    corners = [tableLines(simpleTableS(style, rows)) for style in [  #454 (line in Coconut source)
        asciiS,  #455 (line in Coconut source)
        asciiRoundS,  #456 (line in Coconut source)
        asciiDoubleS,  #457 (line in Coconut source)
        unicodeS,  #458 (line in Coconut source)
        unicodeRoundS,  #459 (line in Coconut source)
        unicodeBoldS,  #460 (line in Coconut source)
        unicodeBoldStripedS,  #461 (line in Coconut source)
        unicodeDoubleFrameS]]  #462 (line in Coconut source)
    assert [lines[0] + lines[2] + lines[-1] for lines in corners] == [  #464 (line in Coconut source)
        "+---+---++---+---++---+---+",  #465 (line in Coconut source)
        ".---.---.:---+---:'---'---'",  #466 (line in Coconut source)
        "+---+---++---+---++---+---+",  #467 (line in Coconut source)
        "┌───┬───┐├───┼───┤└───┴───┘",  #468 (line in Coconut source)
        "╭───┬───╮├───┼───┤╰───┴───╯",  #469 (line in Coconut source)
        "┏━━━┯━━━┓┠───┼───┨┗━━━┷━━━┛",  #470 (line in Coconut source)
        "┏━━━┯━━━┓┃───│───┃┗━━━┷━━━┛",  #471 (line in Coconut source)
        "╔═══╤═══╗╟───┼───╢╚═══╧═══╝"]  #472 (line in Coconut source)
    assert [tableLines(simpleTableS(without(asciiS), rows)) for without in [  #474 (line in Coconut source)
        withoutTopBorder, withoutBottomBorder, withoutLeftBorder, withoutRightBorder  #475 (line in Coconut source)
        ]] == [  #476 (line in Coconut source)
        ["| a | b |", "+---+---+", "| c | d |", "+---+---+"],  #477 (line in Coconut source)
        ["+---+---+", "| a | b |", "+---+---+", "| c | d |"],  #478 (line in Coconut source)
        ["---+---+", " a | b |", "---+---+", " c | d |", "---+---+"],  #479 (line in Coconut source)
        ["+---+---", "| a | b ", "+---+---", "| c | d ", "+---+---"]]  #480 (line in Coconut source)
    plain_groups = inheritStyle(const(NoLine()), const(NoLine()), asciiS)  #482 (line in Coconut source)
    assert tableLines(simpleTableS(plain_groups, rows)) == [  #483 (line in Coconut source)
        "+------+", "| a  b |", "| c  d |", "+------+"]  #484 (line in Coconut source)



def test_headers():  #488 (line in Coconut source)
    header = titlesH(["a", "b"])  #489 (line in Coconut source)
    assert headerContents(header) == [(defHeaderColSpec, "a"), (defHeaderColSpec, "b")]  #490 (line in Coconut source)
    zipped = zipHeader(0, [1,], header)  #491 (line in Coconut source)
    assert [title for _, title in headerContents(zipped)] == [(1, "a"), (0, "b")]  #492 (line in Coconut source)
    assert flattenHeader(noneSepH(NoLine())) == []  #493 (line in Coconut source)
    assert flattenHeader(fmap(str.upper, header)) == [  #494 (line in Coconut source)
        Right("A"),  #495 (line in Coconut source)
        Left(SingleLine()),  #496 (line in Coconut source)
        Right("B")]  #497 (line in Coconut source)



def test_pandoc():  #501 (line in Coconut source)
    assert pandocPipeTableLines(  #502 (line in Coconut source)
        [defColSpec, numCol, column(expand, center)],  #503 (line in Coconut source)
        titlesH(["Name", "Number", "x"]),  #504 (line in Coconut source)
        [["Jack", "184.74", "a"], ["Jane", "1162.2", "b"]]  #505 (line in Coconut source)
        ) == [  #506 (line in Coconut source)
        "|Name|Number |x |",  #507 (line in Coconut source)
        "|:---|------:|::|",  #508 (line in Coconut source)
        "|Jack| 184.74|a |",  #509 (line in Coconut source)
        "|Jane|1162.2 |b |"]  #510 (line in Coconut source)
    assert pandocPipeTableLines([defColSpec,], noneH, [["abc",],]) == ["|:--|", "|abc|"]  #512 (line in Coconut source)
