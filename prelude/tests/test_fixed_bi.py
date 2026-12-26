#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x897c3530

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_fixed_bi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Fixed's types, Bifoldable, Bitraversable, Foldable1, and Functor.Classes' Read functions."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
import copy  #4 (line in Coconut source)
import pickle  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import prelude.Data.Bifoldable as B  #8 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import lt  #9 (line in Coconut source)
from prelude import show  #9 (line in Coconut source)
from prelude import read  #9 (line in Coconut source)
from prelude import succ  #9 (line in Coconut source)
from prelude import fromEnum  #9 (line in Coconut source)
from prelude import toEnum  #9 (line in Coconut source)
from prelude import truncate  #9 (line in Coconut source)
from prelude import round  #9 (line in Coconut source)
from prelude import compare  #9 (line in Coconut source)
from prelude import IO  #24 (line in Coconut source)
from prelude import unIO  #24 (line in Coconut source)
from prelude import properFraction  #24 (line in Coconut source)
from prelude import negate  #24 (line in Coconut source)
from prelude import abs  #24 (line in Coconut source)
from prelude import toRational  #24 (line in Coconut source)
from prelude.Data.Bitraversable import bimapAccumL  #25 (line in Coconut source)
from prelude.Data.Bitraversable import bimapAccumR  #25 (line in Coconut source)
from prelude.Data.Bitraversable import bimapAccumM  #25 (line in Coconut source)
from prelude.Data.Bitraversable import biforAccumM  #25 (line in Coconut source)
from prelude.Data.Bitraversable import biforM  #25 (line in Coconut source)
from prelude.Data.Bitraversable import bimapDefault  #25 (line in Coconut source)
from prelude.Data.Bitraversable import bifoldMapDefault  #25 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #34 (line in Coconut source)
from prelude.Data.Fixed import Uni  #34 (line in Coconut source)
from prelude.Data.Fixed import Deci  #34 (line in Coconut source)
from prelude.Data.Fixed import Centi  #34 (line in Coconut source)
from prelude.Data.Fixed import Milli  #34 (line in Coconut source)
from prelude.Data.Fixed import Pico  #34 (line in Coconut source)
from prelude.Data.Fixed import resolution  #34 (line in Coconut source)
from prelude.Data.Fixed import showFixed  #34 (line in Coconut source)
from prelude.Data.Fixed import mod_  #34 (line in Coconut source)
from prelude.Data.Fixed import div_  #34 (line in Coconut source)
from prelude.Data.Fixed import divMod_  #34 (line in Coconut source)
from prelude.Data.Foldable1 import foldrMapM1  #47 (line in Coconut source)
from prelude.Data.Foldable1 import foldlMapM1  #47 (line in Coconut source)
from prelude.Data.Functor.Classes import readsData  #48 (line in Coconut source)
from prelude.Data.Functor.Classes import readsUnaryWith  #48 (line in Coconut source)
from prelude.Data.Functor.Classes import readsBinaryWith  #48 (line in Coconut source)
from prelude.Data.Functor.Classes import readData  #48 (line in Coconut source)
from prelude.Data.Functor.Classes import readUnaryWith  #48 (line in Coconut source)
from prelude.Data.Functor.Classes import readBinaryWith  #48 (line in Coconut source)
from prelude.Data.Functor.Classes import readsPrec1  #48 (line in Coconut source)
from prelude.base.read import readsPrec  #57 (line in Coconut source)
from prelude.Text.Read import readPrec  #58 (line in Coconut source)
from prelude.Text.Read import readPrec_to_S  #58 (line in Coconut source)
from prelude.tests.helpers import raised  #59 (line in Coconut source)


class Dozenths(Fixed):  #62 (line in Coconut source)
    __resolution__ = 12  #63 (line in Coconut source)


def test_Fixed_arithmetic() -> None:  #66 (line in Coconut source)
    assert Centi(3.14) * 2 == Centi(6.28) == 2 * Centi(3.14)  #67 (line in Coconut source)
    assert Centi(10) / 3 == Centi(3.33)  #68 (line in Coconut source)
    assert 1 / Centi(3) == Centi(0.33)  #69 (line in Coconut source)
    # results round down, not toward zero
    assert Centi(-10) / 3 == Centi(-3.34)  #71 (line in Coconut source)
    assert Centi(0.05) * Centi(0.5) == Centi(0.02)  #72 (line in Coconut source)
    assert Centi(1) - 0.29 == Centi(0.71)  #73 (line in Coconut source)
    assert 1 - Centi(0.29) == Centi(0.71)  #74 (line in Coconut source)
    assert Centi(0.1) + Centi(0.2) == Centi(0.3)  #75 (line in Coconut source)
    assert sum([Centi(0.1),] * 10) == 1  #76 (line in Coconut source)
    assert all(  #77 (line in Coconut source)
        (type(x) is Centi  #78 (line in Coconut source)
        for x in (  #79 (line in Coconut source)
            Centi(1) + 1, 1 + Centi(1), -Centi(1), abs(Centi(-1)), negate(Centi(1)))))  #80 (line in Coconut source)
    assert abs(Centi(-1.5)) == Centi(1.5)  #83 (line in Coconut source)
    # precisions don't mix without converting
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Centi(1) + Milli(1))), TypeError)  #85 (line in Coconut source)
    assert Centi(Milli(1.239)) == Centi(1.23)  #86 (line in Coconut source)
    # the number is the one that's written, not the nearest float
    assert Centi(0.29) == Centi("0.29") == Centi.MkFixed(29)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Fixed_arithmetic)  #66 (line in Coconut source)


def test_Fixed_is_a_Rational() -> None:  #91 (line in Coconut source)
    assert toRational(Centi(0.25)) == Fraction(1, 4)  #92 (line in Coconut source)
    assert truncate(Centi(-1.5)) == -1  #93 (line in Coconut source)
    assert properFraction(Centi(3.75))[0] == 3  #94 (line in Coconut source)
    assert round(Deci(2.5)) == 2  #95 (line in Coconut source)
    assert float(Centi(1.25)) == 1.25  #96 (line in Coconut source)
    assert compare(Centi(1), Centi(2)) == lt  #97 (line in Coconut source)
    assert mod_(Centi(5.5), 2) == Centi(1.5)  #98 (line in Coconut source)
    assert div_(Centi(5.5), 2) == 2  #99 (line in Coconut source)
    assert divMod_(Centi(-5.5), Centi(2)) == (-3, Centi(0.5))  #100 (line in Coconut source)
    assert hash(Centi(0.5)) == hash(0.5)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Fixed_is_a_Rational)  #91 (line in Coconut source)


def test_Fixed_show_read_enum() -> None:  #104 (line in Coconut source)
    assert show(Centi(3.1)) == "3.10"  #105 (line in Coconut source)
    assert show(Uni(3.9)) == "3"  #106 (line in Coconut source)
    assert show(Just(Centi(-3.1))) == "Just (-3.10)"  #107 (line in Coconut source)
    assert show(Centi(-0.05)) == "-0.05"  #108 (line in Coconut source)
    assert show(Pico(1)) == "1.000000000000"  #109 (line in Coconut source)
    assert repr(Centi(2)) == "Centi(2.00)"  #110 (line in Coconut source)
    assert f"${Centi(2)}" == "$2.00"  #111 (line in Coconut source)
    assert showFixed(True, Milli(1.5)) == "1.5"  #112 (line in Coconut source)
    assert show(Dozenths(1) / 12) == "0.09"  #113 (line in Coconut source)
    assert read("3.14", Centi) == Centi(3.14)  #114 (line in Coconut source)
    assert type(read("3", Centi)) is Centi  #115 (line in Coconut source)
    assert succ(Centi(1)) == Centi(1.01)  #116 (line in Coconut source)
    assert fromEnum(Centi(1.25)) == 125  #117 (line in Coconut source)
    assert toEnum(125, Centi) == Centi(1.25)  #118 (line in Coconut source)
    assert resolution(Centi) == 100 == resolution(Centi(1))  #119 (line in Coconut source)
    assert (  #120 (line in Coconut source)
        pickle.loads(pickle.dumps(Centi(1.25)))  #121 (line in Coconut source)
        == copy.deepcopy(Centi(1.25))  #122 (line in Coconut source)
        == Centi(1.25))  #123 (line in Coconut source)
    assert type(pickle.loads(pickle.dumps(Centi(1.25)))) is Centi  #125 (line in Coconut source)
    assert type(pickle.loads(pickle.dumps(Dozenths(1) / 12))) is Dozenths  #126 (line in Coconut source)
    assert pickle.loads(pickle.dumps(Dozenths(1) / 12)) == Dozenths(1) / 12  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Fixed_show_read_enum)  #104 (line in Coconut source)


def test_Bifoldable() -> None:  #130 (line in Coconut source)
    assert B.bifold(("ab", "cd")) == "abcd"  #131 (line in Coconut source)
    assert B.bifoldr1((_coconut_minus), (10, 3)) == 7  #132 (line in Coconut source)
    assert B.bifoldl1((_coconut_minus), (10, 3)) == 7  #133 (line in Coconut source)
    assert B.bimaximum((1, 5)) == 5 == B.bimaximumBy(compare, (5, 1))  #134 (line in Coconut source)
    assert B.biminimum((1, 5)) == 1 == B.biminimumBy(compare, (5, 1))  #135 (line in Coconut source)
    assert list(B.biconcat(([1,], [2, 3]))) == [1, 2, 3]  #136 (line in Coconut source)
    assert list(B.biconcatMap(lambda x: [x,], lambda x: [x, x], (1, 2))) == [1, 2, 2]  #137 (line in Coconut source)
    assert B.biand((True, True)) and not B.biand((True, False))  #138 (line in Coconut source)
    assert B.bior((False, True)) and not B.bior(Left(False))  #139 (line in Coconut source)
    assert B.bifind((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (1, 2)) == Just(2)  #140 (line in Coconut source)
    assert B.bifind((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), (1, 2)) == nothing  #141 (line in Coconut source)
    assert B.binotElem(3, (1, 2))  #142 (line in Coconut source)
    assert B.biasum((nothing, Just(2))) == Just(2)  #143 (line in Coconut source)
    assert (  #144 (line in Coconut source)
        B.bifoldlM(lambda acc, x: Just(acc + x), lambda acc, x: Just(acc * x), 1, (2, 3))  #145 (line in Coconut source)
        == Just(9))  #146 (line in Coconut source)
    assert (  #148 (line in Coconut source)
        B.bifoldrM(lambda x, acc: Just(acc + x), lambda x, acc: Just(acc * x), 1, (2, 3))  #149 (line in Coconut source)
        == Just(5))  #150 (line in Coconut source)
    log: T.List[T.Any] = []  #152 (line in Coconut source)
    record = (lambda x: IO(lambda: log.append(x)))  # NOQA (recording the order of effects)  #153 (line in Coconut source)
    unIO(B.bitraverse_(record, _coconut_base_compose(str, (record, 0, False)), (1, 2)))  #154 (line in Coconut source)
    unIO(B.bifor_(Right(3), record, _coconut_base_compose(str, (record, 0, False))))  #155 (line in Coconut source)
    unIO(B.bisequence_((record("a"), record("b"))))  #156 (line in Coconut source)
    assert log == [1, "2", "3", "a", "b"]  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bifoldable)  #130 (line in Coconut source)


def test_Bitraversable() -> None:  #160 (line in Coconut source)
    step = lambda acc, x: (acc + x, acc)  #161 (line in Coconut source)
    assert bimapAccumL(step, step, 0, (1, 2)) == (3, (0, 1))  #162 (line in Coconut source)
    assert bimapAccumR(step, step, 0, (1, 2)) == (3, (2, 0))  #163 (line in Coconut source)
    assert bimapAccumR(step, step, 10, Left(1)) == (11, Left(10))  #164 (line in Coconut source)
    halve = lambda acc, x: Just((acc + x // 2, x // 2)) if x % 2 == 0 else nothing  #165 (line in Coconut source)
    assert bimapAccumM(halve, halve, 0, (4, 6)) == Just((5, (2, 3)))  #166 (line in Coconut source)
    assert biforAccumM(0, (4, 5), halve, halve) == nothing  #167 (line in Coconut source)
    assert biforM((1, 2), lambda x: [x, -x], lambda x: [x,]) == [(1, 2), (-1, 2)]  #168 (line in Coconut source)
    assert bimapDefault((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), str, (1, 2)) == (2, "2")  #169 (line in Coconut source)
    assert bimapDefault((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), str, Right(2)) == Right("2")  #170 (line in Coconut source)
    assert bifoldMapDefault(lambda x: [x,], lambda x: [x, x], (1, 2)) == [1, 2, 2]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bitraversable)  #160 (line in Coconut source)


def test_Foldable1_monadic() -> None:  #174 (line in Coconut source)
    trace = lambda acc, x: Just(f"({acc}{x})")  #175 (line in Coconut source)
    assert foldlMapM1(_coconut_base_compose(str, (Just, 0, False)), trace, [1, 2, 3]) == Just("((12)3)")  #176 (line in Coconut source)
    assert foldrMapM1(_coconut_base_compose(str, (Just, 0, False)), trace, [1, 2, 3]) == Just("(1(23))")  #177 (line in Coconut source)
    assert foldlMapM1(lambda _: nothing, trace, [1, 2, 3]) == nothing  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Foldable1_monadic)  #174 (line in Coconut source)


class One(_coconut.NamedTuple("One", [("x", 'T.Any')])):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('x',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        x: T.Any  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #181 (line in Coconut source)
class Two(_coconut.NamedTuple("Two", [("x", 'T.Any'), ("y", 'T.Any')])):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('x', 'y')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        x: T.Any  #182 (line in Coconut source)
        y: T.Any  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #182 (line in Coconut source)


def test_read_helpers() -> None:  #185 (line in Coconut source)
    reader = (lambda name: lambda s: [  #186 (line in Coconut source)
        *readsUnaryWith(readsPrec, "One", One, name, s),  #187 (line in Coconut source)
        *readsBinaryWith(readsPrec, readsPrec, "Two", Two, name, s)])  #188 (line in Coconut source)
    assert readsData(reader, 0, "One 1 rest") == [(One(1), " rest"),]  #190 (line in Coconut source)
    assert readsData(reader, 0, "(Two 1 (Just 2))") == [(Two(1, Just(2)), ""),]  #191 (line in Coconut source)
    assert readsData(reader, 11, "One 1") == []  #192 (line in Coconut source)
    assert readsData(reader, 11, "(One 1)") == [(One(1), ""),]  #193 (line in Coconut source)
    assert readsData(reader, 0, "Three 1") == []  #194 (line in Coconut source)
    assert readPrec_to_S(readData(readUnaryWith(readPrec, "One", One)), 0)("One 5") == [  #195 (line in Coconut source)
        (One(5), ""),]  #196 (line in Coconut source)
    assert (  #198 (line in Coconut source)
        readPrec_to_S(readData(readBinaryWith(readPrec, readPrec, "Two", Two)), 0)(  #199 (line in Coconut source)
            "(Two 5 6)")  #200 (line in Coconut source)
        == [(Two(5, 6), ""),])  #202 (line in Coconut source)
    assert readsPrec1(0, "Just 3") == [(Just(3), ""),]  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read_helpers)  #185 (line in Coconut source)
