#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3cd827ad

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_sbv_theories.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Data.SBV's characters, strings, lists, sets, regular expressions, and floating point
numbers. What they do to known values is checked everywhere; the properties that the sbv package's
documentation proves need Z3.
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



import math  #7 (line in Coconut source)
import shutil  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

import prelude.Data.SBV.Char as C  #13 (line in Coconut source)
import prelude.Data.SBV.List as L  #14 (line in Coconut source)
import prelude.Data.SBV.RegExp as R  #15 (line in Coconut source)
import prelude.Data.SBV.Set as Set  #16 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import ErrorCall  #19 (line in Coconut source)
from prelude.Copilot.Core import Float  #20 (line in Coconut source)
from prelude.Data.SBV import literal  #21 (line in Coconut source)
from prelude.Data.SBV import proveWith  #21 (line in Coconut source)
from prelude.Data.SBV import SBV  #21 (line in Coconut source)
from prelude.Data.SBV import SChar  #21 (line in Coconut source)
from prelude.Data.SBV import SDouble  #21 (line in Coconut source)
from prelude.Data.SBV import SFloat  #21 (line in Coconut source)
from prelude.Data.SBV import SInteger  #21 (line in Coconut source)
from prelude.Data.SBV import sNot  #21 (line in Coconut source)
from prelude.Data.SBV import sOr  #21 (line in Coconut source)
from prelude.Data.SBV import z3  #21 (line in Coconut source)
from prelude.Data.SBV import _coconut_op_U2e_U3c_U3d_U3e  #24 (line in Coconut source)
from prelude.Data.SBV import _coconut_op_U2e_U3d_U3e  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.SBV.Core.Floating")  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Data.SBV.Core.Floating import *  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Data.Word import Word8  #26 (line in Coconut source)
from prelude.Data.Word import Word16  #26 (line in Coconut source)
from prelude.tests.helpers import raised  #27 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    SString = _coconut.TypeAliasType("SString", 'SBV[str]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    SString = _coconut_type_alias('SString', 'SBV[str]', _coconut.globals())  #29 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    Ints = _coconut.TypeAliasType("Ints", 'SBV[_coconut.typing.Sequence[int]]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Ints = _coconut_type_alias('Ints', 'SBV[_coconut.typing.Sequence[int]]', _coconut.globals())  #30 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    IntSet = _coconut.TypeAliasType("IntSet", 'SBV[frozenset[int]]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    IntSet = _coconut_type_alias('IntSet', 'SBV[frozenset[int]]', _coconut.globals())  #31 (line in Coconut source)


_z3 = pytest.mark.skipif(shutil.which("z3") is None, reason="Z3 isn't installed")  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def known(x: SBV[T.Any]) -> T.Any:  #36 (line in Coconut source)
    """What a value that should be known is."""  #37 (line in Coconut source)
    if x.op == "literal":  #38 (line in Coconut source)
        return x.info  #38 (line in Coconut source)
    return _coconut_tail_call_of(pytest.fail)(f"{x} isn't known")  #38 (line in Coconut source)


# Known values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(known)  #36 (line in Coconut source)


def test_lists():  #44 (line in Coconut source)
    xs: T.Any = literal([1, 2, 3])  #45 (line in Coconut source)
    empty = L.nil(literal(1).kind)  #46 (line in Coconut source)
    assert show(L.snoc(L.snoc(xs, 4), 5)) == "[1,2,3,4,5] :: [SInteger]"  #47 (line in Coconut source)
    assert show(L.cons(literal(0), xs)) == "[0,1,2,3] :: [SInteger]"  #48 (line in Coconut source)
    assert known(L.length(xs)) == 3  #49 (line in Coconut source)
    assert [known(L.null(x)) for x in (xs, empty)] == [False, True]  #50 (line in Coconut source)
    assert [known(f(xs)) for f in (L.head, L.last, L.tail, L.init)] == [  #51 (line in Coconut source)
        1,  #52 (line in Coconut source)
        3,  #53 (line in Coconut source)
        (2, 3),  #54 (line in Coconut source)
        (1, 2)]  #55 (line in Coconut source)
    assert [known(L.take(n, xs)) for n in (-1, 2, 9)] == [(), (1, 2), (1, 2, 3)]  #57 (line in Coconut source)
    assert [known(L.drop(n, xs)) for n in (-1, 2, 9)] == [(1, 2, 3), (3,), ()]  #58 (line in Coconut source)
    assert [known(L.elem(n, xs)) for n in (2, 5)] == [True, False]  #59 (line in Coconut source)
    assert known(L.list_(literal(0), lambda h, _: h, empty)) == 0  #60 (line in Coconut source)
    assert known(L.list_(literal(0), lambda h, _: h, xs)) == 1  #61 (line in Coconut source)
    assert known(L.implode([literal(1), literal(2)])) == (1, 2)  #62 (line in Coconut source)
    assert L.elemAt(xs, 7).op == "nth"  #63 (line in Coconut source)



def test_strings():  #66 (line in Coconut source)
    hello = literal("hello")  #67 (line in Coconut source)
    assert known(L.append(hello, " world")) == "hello world"  #68 (line in Coconut source)
    assert known(L.subList(hello, 1, 3)) == "ell"  #69 (line in Coconut source)
    assert (  #70 (line in Coconut source)
        [known(L.subList(hello, i, n)) for i, n in [(-1, 3), (2, -1), (9, 2)]]  #71 (line in Coconut source)
        == ["",] * 3)  #72 (line in Coconut source)
    assert known(L.replace(hello, "l", "L")) == "heLlo"  #74 (line in Coconut source)
    assert known(L.replace(hello, "", "!")) == "!hello"  #75 (line in Coconut source)
    assert [known(L.indexOf(hello, x)) for x in ("l", "x", "")] == [2, -1, 0]  #76 (line in Coconut source)
    assert known(L.offsetIndexOf(hello, "l", 3)) == 3  #77 (line in Coconut source)
    assert [known(L.strToNat(literal(x))) for x in ("042", "", "-1", "1a")] == [  #78 (line in Coconut source)
        42,  #79 (line in Coconut source)
        -1,  #80 (line in Coconut source)
        -1,  #81 (line in Coconut source)
        -1]  #82 (line in Coconut source)
    assert [known(L.natToStr(literal(n))) for n in (42, -1)] == ["42", ""]  #84 (line in Coconut source)
    assert known(L.isPrefixOf("he", hello)) and known(L.isSuffixOf("lo", hello))  #85 (line in Coconut source)
    assert known(L.head(hello)) == "h"  #86 (line in Coconut source)



def test_characters():  #89 (line in Coconut source)
    assert [known(C.digitToInt(literal_char(c))) for c in "09afAFg"] == [  #90 (line in Coconut source)
        0,  #91 (line in Coconut source)
        9,  #92 (line in Coconut source)
        10,  #93 (line in Coconut source)
        15,  #94 (line in Coconut source)
        10,  #95 (line in Coconut source)
        15,  #96 (line in Coconut source)
        -1]  #97 (line in Coconut source)
    assert [known(C.intToDigit(literal(n))) for n in (0, 9, 10, 15, 16)] == [  #99 (line in Coconut source)
        "0",  #100 (line in Coconut source)
        "9",  #101 (line in Coconut source)
        "a",  #102 (line in Coconut source)
        "f",  #103 (line in Coconut source)
        " "]  #104 (line in Coconut source)
    assert known(C.toUpperL1(literal_char("é"))) == "É"  #106 (line in Coconut source)
    assert known(C.toLowerL1(literal_char("Z"))) == "z"  #107 (line in Coconut source)
    assert known(C.ord(literal_char("A"))) == 65  #108 (line in Coconut source)
    assert known(C.isSpaceL1(literal_char("\xa0")))  #109 (line in Coconut source)
    assert not known(C.isAlphaL1(literal_char("1")))  #110 (line in Coconut source)



@_coconut_tco  #113 (line in Coconut source)
def literal_char(c: str) -> SChar:  #113 (line in Coconut source)
    return _coconut_tail_call_of(L.head)(literal(c))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(literal_char)  #113 (line in Coconut source)


def test_sets():  #116 (line in Coconut source)
    some = Set.fromList(int, [5, 5, 5, 12, 12, 3])  #117 (line in Coconut source)
    rest = Set.complement(some)  #118 (line in Coconut source)
    assert show(some) == "{12,3,5} :: {SInteger}"  #119 (line in Coconut source)
    assert show(Set.full(int)) == "U :: {SInteger}"  #120 (line in Coconut source)
    assert show(rest) == "U - {12,3,5} :: {SInteger}"  #121 (line in Coconut source)
    assert known(Set.empty(int) == Set.complement(Set.full(int)))  #122 (line in Coconut source)
    assert known(Set.insert(5, rest)) == known(  #123 (line in Coconut source)
        Set.complement(Set.fromList(int, [3, 12])))  #124 (line in Coconut source)
    assert known(Set.delete(5, some)) == {3, 12}  #126 (line in Coconut source)
    assert [known(Set.member(n, rest)) for n in (3, 4)] == [False, True]  #127 (line in Coconut source)
    assert known(Set.isFull(Set.union(some, rest)))  #128 (line in Coconut source)
    assert known(Set.disjoint(some, rest))  #129 (line in Coconut source)
    assert known(Set.difference(Set.full(int), rest)) == {3, 5, 12}  #130 (line in Coconut source)
    assert known(Set.isSubsetOf(some, Set.complement(Set.fromList(int, [4,]))))  #131 (line in Coconut source)
    assert not known(Set.isProperSubsetOf(some, some))  #132 (line in Coconut source)
    # (sets of only a few things are always the things in them)
    assert known(Set.complement(Set.fromList(bool, [True,]))) == {False}  #134 (line in Coconut source)



def test_set_algebra():  #137 (line in Coconut source)
    regular = [Set.fromList(int, xs) for xs in ([], [1,], [1, 2], [2, 3])]  #138 (line in Coconut source)
    sets = [*regular, *map(Set.complement, regular)]  #139 (line in Coconut source)
    inside = lambda x: [known(Set.member(n, x)) for n in range(5)]  #140 (line in Coconut source)
    cases: T.Any = [  #141 (line in Coconut source)
        (Set.union, lambda a, b: a or b),  #142 (line in Coconut source)
        (Set.intersection, lambda a, b: a and b),  #143 (line in Coconut source)
        (Set.difference, lambda a, b: a and not b)]  #144 (line in Coconut source)
    assert all(  #146 (line in Coconut source)
        (inside(f(x, y)) == [g(a, b) for a, b in zip(inside(x), inside(y))]  #147 (line in Coconut source)
        for f, g in cases for x in sets for y in sets))  #148 (line in Coconut source)



def test_regular_expressions():  #152 (line in Coconut source)
    found = lambda s, r: known(R.match(s, r))  #153 (line in Coconut source)
    assert (  #154 (line in Coconut source)
        show(R.newline)  #155 (line in Coconut source)
        == r'(re.union (str.to_re "\n") (str.to_re "\r") (str.to_re "\f"))')  #156 (line in Coconut source)
    assert show(R.asciiLower) == '(re.range "a" "z")'  #158 (line in Coconut source)
    assert not found("a", R.All() * "b")  #159 (line in Coconut source)
    assert found("ab", R.Diff(R.Literal("ab"), R.Literal("a")) * R.Opt(R.Literal("b")))  #160 (line in Coconut source)
    assert not found("ab", R.Inter(R.Literal("a"), R.Literal("ab")) * R.All())  #161 (line in Coconut source)
    assert [found(s, R.floating) for s in ("1.5", "1e+3", "1.5e3", "15", ".5")] == [  #162 (line in Coconut source)
        True, True, True, False, False]  #163 (line in Coconut source)
    assert found("x1'", R.identifier) and not found("X", R.identifier)  #165 (line in Coconut source)
    assert found("0xfF", R.hexadecimal) and not found("0x", R.hexadecimal)  #166 (line in Coconut source)
    assert found("a" * 500, R.KStar(R.KStar(R.Literal("a"))))  #167 (line in Coconut source)
    assert found("aab", ~R.Literal("a") - "b")  #168 (line in Coconut source)
    assert found("aaa", R.Literal("a")**3)  #169 (line in Coconut source)
    assert (isinstance)(raised(lambda: show(R.Loop(3, 2, R.digit))), ErrorCall)  #170 (line in Coconut source)



def test_rounding():  #173 (line in Coconut source)
    third: T.Any = [  #174 (line in Coconut source)
        known(fpDiv(mode, literal(1.0), literal(3.0)))  #175 (line in Coconut source)
        for mode in (sRNE, sRTZ, sRTP, sRTN)]  #176 (line in Coconut source)
    assert third[0] == third[1] == third[3] == 1 / 3  #178 (line in Coconut source)
    assert third[2] == math.nextafter(1 / 3, 1)  #179 (line in Coconut source)
    assert [  #180 (line in Coconut source)
        [known(fpRoundToIntegral(mode, literal(x))) for x in (2.5, -2.5, 3.5)]  #181 (line in Coconut source)
        for mode in (sRNE, sRNA, sRTP, sRTN, sRTZ)  #182 (line in Coconut source)
        ] == [[2, -2, 4], [3, -3, 4], [3, -2, 4], [2, -3, 3], [2, -2, 3]]  #183 (line in Coconut source)
    # (x * x - 1 has digits that only an operation that's rounded once has)
    x = 1 + 2.0**-30  #185 (line in Coconut source)
    assert known(fpFMA(sRNE, literal(x), x, -1.0)) == 2.0**-29 + 2.0**-60  #186 (line in Coconut source)
    assert known(fpSqrt(sRTP, literal(2.0))) > known(fpSqrt(sRTN, literal(2.0)))  #187 (line in Coconut source)
    assert known(toSFloat(sRTP, literal(0.1))) > known(toSFloat(sRTN, literal(0.1)))  #188 (line in Coconut source)
    assert known(fpIsNegativeZero(fpAdd(sRTN, literal(1.0), -1.0)))  #189 (line in Coconut source)
    assert known(fpMul(sRTZ, literal(1e300), 1e300)) == 1.7976931348623157e308  #190 (line in Coconut source)
    assert known(fpIsInfinite(fpMul(sRNE, literal(1e300), 1e300)))  #191 (line in Coconut source)
    assert known(fpIsNaN(fpDiv(sRNE, literal(0.0), 0.0)))  #192 (line in Coconut source)



def test_kinds_of_numbers():  #195 (line in Coconut source)
    nans = [literal(x) for x in (math.nan, 0.0, -0.0, 5e-324, 1.0, -math.inf)]  #196 (line in Coconut source)
    assert [known(fpIsPoint(x)) for x in nans] == [False, True, True, True, True, False]  #197 (line in Coconut source)
    assert [known(fpIsSubnormal(x)) for x in nans] == [  #198 (line in Coconut source)
        False,  #199 (line in Coconut source)
        False,  #200 (line in Coconut source)
        False,  #201 (line in Coconut source)
        True,  #202 (line in Coconut source)
        False,  #203 (line in Coconut source)
        False]  #204 (line in Coconut source)
    assert [known(fpIsNegative(x)) for x in nans] == [  #206 (line in Coconut source)
        False,  #207 (line in Coconut source)
        False,  #208 (line in Coconut source)
        True,  #209 (line in Coconut source)
        False,  #210 (line in Coconut source)
        False,  #211 (line in Coconut source)
        True]  #212 (line in Coconut source)
    assert known(fpIsEqualObject(nans[0], nans[0])) and not known(nans[0] == nans[0])  #214 (line in Coconut source)
    assert not known(fpIsEqualObject(nans[1], nans[2])) and known(nans[1] == nans[2])  #215 (line in Coconut source)



def test_bits():  #218 (line in Coconut source)
    assert known(sDoubleAsSWord64(literal(1.0))) == 0x3FF0000000000000  #219 (line in Coconut source)
    assert known(sWord64AsSDouble(sDoubleAsSWord64(literal(-2.5)))) == -2.5  #220 (line in Coconut source)
    numbers = [-math.inf, -2.5, -5e-324, 0.0, 5e-324, 1.0, 3.5, math.inf]  #221 (line in Coconut source)
    ordered = [sDoubleAsComparableSWord64(literal(x)) for x in numbers]  #222 (line in Coconut source)
    assert sorted(map(known, ordered)) == list(map(known, ordered))  #223 (line in Coconut source)
    assert [known(sComparableSWord64AsSDouble(x)) for x in ordered] == numbers  #224 (line in Coconut source)
    assert known(fromSDouble(sRNE, int, literal(2.5))) == 2  #225 (line in Coconut source)
    assert known(fromSDouble(sRTP, Word8, literal(2.5))) == 3  #226 (line in Coconut source)


# What Haskell's documentation proves, with Z3:



def _coconut_lambda_0(a: SBV[_coconut.typing.Sequence[Word16]], b: SBV[_coconut.typing.Sequence[Word16]]):  #233 (line in Coconut source)
    return (L.length(a) + L.length(b) == L.length(L.append(a, b)))  #233 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #232 (line in Coconut source)




def _coconut_lambda_1(a: SString, b: SString):  #232 (line in Coconut source)
    return (L.length(a) + L.length(b) == L.length(L.append(a, b)))  #232 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_2(a: SString):  #239 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(L.null(a), (a == literal("")))  #239 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2)  #232 (line in Coconut source)




def _coconut_lambda_3(x: SInteger, a: Ints):  #232 (line in Coconut source)
    return L.tail(L.cons(x, a)) == a  #232 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #232 (line in Coconut source)




def _coconut_lambda_4(x: SChar, a: SString):  #232 (line in Coconut source)
    return L.tail(L.cons(x, a)) == a  #232 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_5(a: Ints):  #243 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(sNot(L.null(a)), (L.cons(L.head(a), L.tail(a)) == a))  #243 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5)  #232 (line in Coconut source)




def _coconut_lambda_6(x: SChar, a: SString):  #245 (line in Coconut source)
    return L.init(L.snoc(a, x)) == a  #245 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6)  #232 (line in Coconut source)




def _coconut_lambda_7(x: SInteger, a: Ints):  #246 (line in Coconut source)
    return L.last(L.snoc(a, x)) == x  #246 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7)  #232 (line in Coconut source)




def _coconut_lambda_8(a: SInteger, b: SInteger, c: SInteger):  #247 (line in Coconut source)
    return (L.elemAt(L.implode([a, b, c]), 1) == b)  #248 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_9(x: SInteger, a: Ints):  #250 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(L.elem(x, a), (L.length(a) >= 1))  #250 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_10(a: SString, b: SString, c: SString):  #251 (line in Coconut source)
    return _coconut_tail_call_of(L.isInfixOf)(b, L.concat([a, b, c]))  #252 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_11(a: SString, b: SString):  #255 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(L.isPrefixOf(a, b), (L.take(L.length(a), b) == a))  #255 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11)  #232 (line in Coconut source)




def _coconut_lambda_12(a: SString, n: SInteger):  #257 (line in Coconut source)
    return (L.append(L.take(n, a), L.drop(n, a)) == a)  #258 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_13(n: SInteger):  #261 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(((n >= 0) & (n < 10)), (L.length(L.natToStr(n)) == 1))  #261 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_13)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_14(c: SChar):  #263 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(R.match(c, R.digit), C.isDigit(c))  #263 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_15(c: SChar):  #264 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(C.isHexDigit(c), (C.digitToInt(c) >= 0))  #264 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15)  #232 (line in Coconut source)




def _coconut_lambda_16(c: SChar):  #266 (line in Coconut source)
    return C.toUpperL1(C.toLowerL1(C.toUpperL1(c))) == C.toUpperL1(c)  #266 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16)  #232 (line in Coconut source)




def _coconut_lambda_17(c: SChar):  #268 (line in Coconut source)
    return C.chr(C.ord(c)) == c  #268 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_17)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_18(a: SString):  #269 (line in Coconut source)
    return _coconut_tail_call_of(R.match)(a, R.everything)  #269 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_18)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_19(a: SString):  #270 (line in Coconut source)
    return _coconut_tail_call_of(sNot)(R.match(a, R.nothing))  #270 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_19)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_20(a: SString):  #271 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(R.match(a, R.anyChar), (L.length(a) == 1))  #271 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_20)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_21(a: SString):  #273 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(R.match(a, R.exactly("LITERAL")), (a == literal("LITERAL")))  #273 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_21)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_22(c: SChar):  #275 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(R.match(c, R.oneOf("ABCD")), C.elem(c, "ABCD"))  #275 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_22)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_23(c: SChar):  #276 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(R.match(c, R.whiteSpace), C.isSpaceL1(c))  #276 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_23)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_24(c: SChar):  #278 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(R.match(c, R.punctuation), C.isPunctuationL1(c))  #278 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_24)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_25(a: SString):  #281 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(R.match(a, R.octal), sOr([L.isPrefixOf(x, a) for x in ("0o", "0O")]))  #281 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_25)  #232 (line in Coconut source)




def _coconut_lambda_26(s: IntSet):  #283 (line in Coconut source)
    return Set.complement(Set.complement(s)) == s  #283 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_26)  #232 (line in Coconut source)




def _coconut_lambda_27(x: SInteger, y: SInteger, s: IntSet):  #284 (line in Coconut source)
    return (Set.insert(x, Set.insert(y, s)) == Set.insert(y, Set.insert(x, s)))  #285 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_27)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_28(x: SInteger, s: IntSet):  #288 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(Set.notMember(x, s), (Set.delete(x, Set.insert(x, s)) == s))  #288 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_28)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_29(x: SInteger, s: IntSet):  #290 (line in Coconut source)
    return _coconut_tail_call_of(Set.isSubsetOf)(s, Set.insert(x, s))  #290 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_29)  #232 (line in Coconut source)




def _coconut_lambda_30(a: IntSet, b: IntSet):  #291 (line in Coconut source)
    return Set.union(a, b) == Set.union(b, a)  #291 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_30)  #232 (line in Coconut source)




def _coconut_lambda_31(a: IntSet, b: IntSet, c: IntSet):  #292 (line in Coconut source)
    return (Set.intersection(a, Set.union(b, c))  #293 (line in Coconut source)
            == Set.union(Set.intersection(a, b), Set.intersection(a, c)))  #294 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_31)  #232 (line in Coconut source)




def _coconut_lambda_32(a: IntSet, b: IntSet):  #297 (line in Coconut source)
    return (Set.difference(a, b) == Set.intersection(a, Set.complement(b)))  #297 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_32)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_33(x: SFloat):  #300 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(sNot(fpIsNaN(x)), (fpAbs(x) >= literal(Float(0))))  #300 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_33)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_34(x: SFloat):  #303 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(fpIsPoint(x), (fpRoundToIntegral(sRTZ, fpRoundToIntegral(sRTP, x)) == (  #303 (line in Coconut source)
                fpRoundToIntegral(sRTP, x))))  #304 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_34)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_35(x: SDouble):  #307 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(sNot(fpIsNaN(x)), fpIsEqualObject(sWord64AsSDouble(sDoubleAsSWord64(x)), x))  #308 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_35)  #232 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _coconut_lambda_36(x: SFloat, y: SFloat):  #310 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(((x < y) & sNot(fpIsNaN(x) | fpIsNaN(y))), (  #311 (line in Coconut source)
                sFloatAsComparableSWord32(x) < sFloatAsComparableSWord32(y)))  #312 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_36)  #232 (line in Coconut source)




_PROVED: T.Mapping[str, T.Any] = _coconut_frozendict({"length": (_coconut_lambda_0),  #232 (line in Coconut source)
    "length of strings": (_coconut_lambda_1),  #236 (line in Coconut source)
    "null": (_coconut_lambda_2),  #239 (line in Coconut source)
    "tail": (_coconut_lambda_3),  #240 (line in Coconut source)
    "tail of strings": (_coconut_lambda_4),  #241 (line in Coconut source)
    "head and tail": (_coconut_lambda_5),  #242 (line in Coconut source)
    "init": (_coconut_lambda_6),  #245 (line in Coconut source)
    "last": (_coconut_lambda_7),  #246 (line in Coconut source)
    "implode": (_coconut_lambda_8),  #247 (line in Coconut source)
    "elem": (_coconut_lambda_9),  #250 (line in Coconut source)
    "infix": (_coconut_lambda_10),  #251 (line in Coconut source)
    "prefix": (_coconut_lambda_11),  #254 (line in Coconut source)
    "take and drop": (_coconut_lambda_12),  #257 (line in Coconut source)
    "numbers": (_coconut_lambda_13),  #260 (line in Coconut source)
    "digits": (_coconut_lambda_14),  #263 (line in Coconut source)
    "digits' values": (_coconut_lambda_15),  #264 (line in Coconut source)
    "upper": (_coconut_lambda_16),  #265 (line in Coconut source)
    "ord": (_coconut_lambda_17),  #268 (line in Coconut source)
    "everything": (_coconut_lambda_18),  #269 (line in Coconut source)
    "nothing": (_coconut_lambda_19),  #270 (line in Coconut source)
    "any character": (_coconut_lambda_20),  #271 (line in Coconut source)
    "exactly": (_coconut_lambda_21),  #272 (line in Coconut source)
    "one of": (_coconut_lambda_22),  #275 (line in Coconut source)
    "white space": (_coconut_lambda_23),  #276 (line in Coconut source)
    "punctuation": (_coconut_lambda_24),  #277 (line in Coconut source)
    "octal": (_coconut_lambda_25),  #280 (line in Coconut source)
    "complement": (_coconut_lambda_26),  #283 (line in Coconut source)
    "insert": (_coconut_lambda_27),  #284 (line in Coconut source)
    "delete": (_coconut_lambda_28),  #287 (line in Coconut source)
    "subset": (_coconut_lambda_29),  #290 (line in Coconut source)
    "union": (_coconut_lambda_30),  #291 (line in Coconut source)
    "distributes": (_coconut_lambda_31),  #292 (line in Coconut source)
    "difference": (_coconut_lambda_32),  #296 (line in Coconut source)
    "absolute value": (_coconut_lambda_33),  #299 (line in Coconut source)
    "integral": (_coconut_lambda_34),  #302 (line in Coconut source)
    "bits": (_coconut_lambda_35),  #307 (line in Coconut source)
    "order of bits": (_coconut_lambda_36)})  #310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


@_z3  #318 (line in Coconut source)
@pytest.mark.parametrize("name", list(_PROVED))  #319 (line in Coconut source)
def test_proved(name):  #320 (line in Coconut source)
    assert show(unIO(proveWith(z3, _PROVED[name]))) == "Q.E.D."  #321 (line in Coconut source)



@_z3  #324 (line in Coconut source)
def test_refuted():  #325 (line in Coconut source)
    def _coconut_lambda_37(x: SFloat, y: SFloat, z: SFloat):  #326 (line in Coconut source)
        return x + (y + z) == (x + y) + z  #326 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_37, None, lambda: {"SFloat": lambda: SFloat})  #326 (line in Coconut source)



    associative = _coconut_lambda_37  #326 (line in Coconut source)
    assert show(unIO(proveWith(z3, associative))).startswith("Falsifiable")  #327 (line in Coconut source)
    def _coconut_lambda_38(x: SInteger, s: IntSet):  #328 (line in Coconut source)
        return Set.delete(x, Set.insert(x, s)) == s  #328 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_38, None, lambda: {"SInteger": lambda: SInteger, "IntSet": lambda: IntSet})  #328 (line in Coconut source)



    deleted = _coconut_lambda_38  #328 (line in Coconut source)
    assert show(unIO(proveWith(z3, deleted))).startswith("Falsifiable")  #329 (line in Coconut source)
