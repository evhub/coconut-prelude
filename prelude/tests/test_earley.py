#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5b8fbea

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_earley.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

import itertools  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #2 (line in Coconut source)
import pytest  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import empty  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #5 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #5 (line in Coconut source)
from prelude.Control.Applicative import many  #18 (line in Coconut source)
from prelude.Control.Applicative import optional  #18 (line in Coconut source)
from prelude.Control.Applicative import some  #18 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #19 (line in Coconut source)
from prelude.Control.Exception import NonTermination  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.Text.Earley import Ended  #22 (line in Coconut source)
from prelude.Text.Earley import Grammar  #22 (line in Coconut source)
from prelude.Text.Earley import Parsed  #22 (line in Coconut source)
from prelude.Text.Earley import Prod  #22 (line in Coconut source)
from prelude.Text.Earley import Report  #22 (line in Coconut source)
from prelude.Text.Earley import allParses  #22 (line in Coconut source)
from prelude.Text.Earley import exactly  #22 (line in Coconut source)
from prelude.Text.Earley import fullParses  #22 (line in Coconut source)
from prelude.Text.Earley import generator  #22 (line in Coconut source)
from prelude.Text.Earley import language  #22 (line in Coconut source)
from prelude.Text.Earley import list_  #22 (line in Coconut source)
from prelude.Text.Earley import named  #22 (line in Coconut source)
from prelude.Text.Earley import namedToken  #22 (line in Coconut source)
from prelude.Text.Earley import nonterminal  #22 (line in Coconut source)
from prelude.Text.Earley import parser  #22 (line in Coconut source)
from prelude.Text.Earley import report  #22 (line in Coconut source)
from prelude.Text.Earley import rule  #22 (line in Coconut source)
from prelude.Text.Earley import satisfy  #22 (line in Coconut source)
from prelude.Text.Earley import terminal  #22 (line in Coconut source)
from prelude.Text.Earley import token  #22 (line in Coconut source)
from prelude.Text.Earley import upTo  #22 (line in Coconut source)
from prelude.Text.Earley import _coconut_op_U3c_U3f_U3e  #45 (line in Coconut source)
from prelude.Text.Earley.Mixfix import LeftAssoc  #46 (line in Coconut source)
from prelude.Text.Earley.Mixfix import NonAssoc  #46 (line in Coconut source)
from prelude.Text.Earley.Mixfix import RightAssoc  #46 (line in Coconut source)
from prelude.Text.Earley.Mixfix import mixfixExpression  #46 (line in Coconut source)
from prelude.Text.Earley.Mixfix import mixfixExpressionSeparate  #46 (line in Coconut source)
from prelude.Data.Char import isAlpha  #53 (line in Coconut source)
from prelude.Data.Char import isDigit  #53 (line in Coconut source)
from prelude.Data.Char import isSpace  #53 (line in Coconut source)


class Add(_coconut.collections.namedtuple("Add", ('left', 'right'))):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('left', 'right')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class Mul(_coconut.collections.namedtuple("Mul", ('left', 'right'))):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('left', 'right')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)



@_coconut_tco  #60 (line in Coconut source)
def in_space(p):  #60 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(many(satisfy(isSpace)), p)  #60 (line in Coconut source)



@_coconut_tco  #63 (line in Coconut source)
def sign(c):  #63 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(in_space(token(c)), c)  #63 (line in Coconut source)



number = (_coconut_op_U3c_U3f_U3e)(in_space((_coconut_op_U3c_U24_U3e)(int, ((_coconut_op_U3c_U24_U3e)("".join, some(satisfy(isDigit)))))), "number")  #66 (line in Coconut source)
name = (_coconut_op_U3c_U3f_U3e)(in_space((_coconut_op_U3c_U24_U3e)("".join, some(satisfy(isAlpha)))), "name")  #67 (line in Coconut source)


@nonterminal  #70 (line in Coconut source)
@_coconut_tco  #71 (line in Coconut source)
def factor() -> Prod:  #71 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))((_coconut_op_U3c_U7c_U3e)(number, name), ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(sign("("), total), sign(")"))))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factor)  #70 (line in Coconut source)


@nonterminal  #74 (line in Coconut source)
@_coconut_tco  #75 (line in Coconut source)
def product_() -> Prod:  #75 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, Mul), product_), sign("*")), factor), factor)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product_)  #74 (line in Coconut source)


@nonterminal  #78 (line in Coconut source)
@_coconut_tco  #79 (line in Coconut source)
def total() -> Prod:  #79 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, Add), total), sign("+")), product_), product_)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #78 (line in Coconut source)


def test_expressions():  #82 (line in Coconut source)
    parse = parser(total)  #83 (line in Coconut source)
    assert fullParses(parse, "1 + x*(2+3) + 4")[0] == [  #84 (line in Coconut source)
        Add(Add(1, Mul("x", Add(2, 3))), 4),]  #85 (line in Coconut source)
    found, ending = fullParses(parse, "1 +")  #87 (line in Coconut source)
    assert found == [] and ending.position == 3 and ending.unconsumed == ""  #88 (line in Coconut source)
    assert set(ending.expected) == {"number", "name", "("}  #89 (line in Coconut source)
    assert allParses(parse, "1+2*3")[0] == [  #90 (line in Coconut source)
        (1, 1), (Add(1, 2), 3), (Add(1, Mul(2, 3)), 5)]  #91 (line in Coconut source)
    assert report(parse, "1+2 3") == Report(4, [], "3")  #93 (line in Coconut source)
    # (the results are only made when they're needed)
    assert report(parser((_coconut_op_U3c_U24_U3e)((lambda _: 1 / 0), total)), "1+2").position == 3  #95 (line in Coconut source)



def test_all_ways():  #98 (line in Coconut source)
    @nonterminal  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def expr():  #100 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, Add), expr), namedToken("+")), expr), token("x"))  #101 (line in Coconut source)


    found, ending = fullParses(parser(expr), "x+x+x")  #103 (line in Coconut source)
    assert sorted(map(str, found)) == sorted(  #104 (line in Coconut source)
        map(str, [Add("x", Add("x", "x")), Add(Add("x", "x"), "x")]))  #105 (line in Coconut source)
    assert ending == Report(5, ["+",], "")  #107 (line in Coconut source)
    # Catalan's numbers
    counts = [len(fullParses(parser(expr), "+".join("x" * n))[0]) for n in range(1, 8)]  #109 (line in Coconut source)
    assert counts == [1, 1, 2, 5, 14, 42, 132]  #110 (line in Coconut source)



@nonterminal  #113 (line in Coconut source)
@_coconut_tco  #114 (line in Coconut source)
def very_ambiguous() -> Prod:  #114 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)(None,  #115 (line in Coconut source)
        token("b"))), ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24)(None,  #116 (line in Coconut source)
        very_ambiguous), very_ambiguous))), ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24)(None,  #117 (line in Coconut source)
        very_ambiguous), very_ambiguous), very_ambiguous)))),  #118 (line in Coconut source)
        "s")  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(very_ambiguous)  #113 (line in Coconut source)


def test_very_ambiguous():  #122 (line in Coconut source)
    assert len(fullParses(parser(very_ambiguous), "b" * 8)[0]) == 2871  #123 (line in Coconut source)
    assert report(parser(very_ambiguous), "bbb") == Report(3, ["s",], "")  #124 (line in Coconut source)
    gen = generator(very_ambiguous, "b")  #125 (line in Coconut source)
    assert [len(exactly(n, gen)) for n in range(8)] == [  #126 (line in Coconut source)
        len(fullParses(parser(very_ambiguous), "b" * n)[0]) for n in range(8)]  #127 (line in Coconut source)



in_a_row: Prod = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (_coconut_comma_op)), optional(namedToken("a"))), namedToken("b"))  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


@pytest.mark.parametrize("prod", [in_a_row, rule(in_a_row)])  #134 (line in Coconut source)
def test_optional(prod):  #135 (line in Coconut source)
    assert fullParses(parser(prod), "b") == ([(nothing, "b"),], Report(1, [], ""))  #136 (line in Coconut source)
    assert fullParses(parser(prod), "ab") == ([(Just("a"), "b"),], Report(2, [], ""))  #137 (line in Coconut source)
    assert list(language(generator(prod, "ab"))) == [  #138 (line in Coconut source)
        ((nothing, "b"), ["b",]), ((Just("a"), "b"), ["a", "b"])]  #139 (line in Coconut source)



@pytest.mark.parametrize(  #143 (line in Coconut source)
    "prod", [optional(namedToken("a")), rule(optional(namedToken("a")))])  #144 (line in Coconut source)
def test_only_optional(prod):  #146 (line in Coconut source)
    assert fullParses(parser(prod), "") == ([nothing,], Report(0, ["a",], ""))  #147 (line in Coconut source)
    assert fullParses(parser(prod), "a") == ([Just("a"),], Report(1, [], ""))  #148 (line in Coconut source)
    assert list(language(generator(prod, "ab"))) == [(nothing, []), (Just("a"), ["a",])]  #149 (line in Coconut source)



def test_nothing():  #152 (line in Coconut source)
    assert allParses(parser(T.cast(Prod, empty)), "abc") == ([], Report(0, [], "abc"))  #153 (line in Coconut source)
    assert list(language(generator(T.cast(Prod, empty), "abc"))) == []  #154 (line in Coconut source)
    no_items = (_coconut_op_U3c_U2a)(many(T.cast(Prod, (_coconut_op_U2a_U3e)(token("a"), empty))), pure("blah"))  #155 (line in Coconut source)
    assert allParses(parser(no_items), "bc") == ([([], 0),], Report(0, [], "bc"))  #156 (line in Coconut source)
    assert (  #157 (line in Coconut source)
        upTo(0, generator(rule(lambda: pure(1)), ""))  #158 (line in Coconut source)
        == upTo(1, generator(pure(1), ""))  #159 (line in Coconut source)
        == [(1, []),])  #160 (line in Coconut source)
    assert (  #162 (line in Coconut source)
        exactly(1, generator(pure(1), "")) == exactly(-1, generator(pure(1), "")) == [])  #163 (line in Coconut source)



def test_empty_rules():  #167 (line in Coconut source)
    # what matches nothing gives each of its results once
    bit = nonterminal(lambda: (_coconut_op_U3c_U7c_U3e)(pure(0), pure(1)))  #169 (line in Coconut source)
    pair = nonterminal(lambda: (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (_coconut_comma_op)), ((_coconut_op_U3c_U7c_U3e)(bit, ((_coconut_op_U3c_U24)(2, token("a")))))), bit))  #170 (line in Coconut source)
    assert sorted(fullParses(parser(pair), "")[0]) == [(0, 0), (0, 1), (1, 0), (1, 1)]  #171 (line in Coconut source)
    assert sorted(fullParses(parser(pair), "a")[0]) == [(2, 0), (2, 1)]  #172 (line in Coconut source)
    # rules that only have results without input by way of each other
    first = nonterminal(lambda: (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U2a)(second, token("x")), pure(1)))  #174 (line in Coconut source)
    second = nonterminal(lambda: (_coconut_op_U3c_U7c_U3e)(first, pure(2)))  #175 (line in Coconut source)
    assert sorted(fullParses(parser(second), "")[0]) == [1, 2]  #176 (line in Coconut source)
    assert sorted(fullParses(parser(second), "x")[0]) == [1, 2]  #177 (line in Coconut source)



def test_no_end():  #180 (line in Coconut source)
    maybes = nonterminal(lambda: (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #181 (line in Coconut source)
        _coconut_partial(_coconut_partial, (lambda x, xs: [x, *xs])), optional(token("a"))), maybes), pure([])))  #182 (line in Coconut source)
    assert report(parser(maybes), "aaa") == Report(3, [], "")  #184 (line in Coconut source)
    with pytest.raises(NonTermination):  #185 (line in Coconut source)
        fullParses(parser(maybes), "aaa")  #186 (line in Coconut source)



def test_input():  #189 (line in Coconut source)
    # any sequence of tokens, or an iterable without an end
    words = (_coconut_op_U3c_U2a)(some(satisfy(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")))), token("."))  #191 (line in Coconut source)
    assert fullParses(parser(words), "to be .".split()) == (  #192 (line in Coconut source)
        [["to", "be"],], Report(3, [], []))  #193 (line in Coconut source)
    endless = itertools.chain("ab", itertools.repeat("."))  #195 (line in Coconut source)
    found, ending = allParses(parser(words), endless)  #196 (line in Coconut source)
    assert found == [(["a", "b"], 3),] and ending.position == 3  #197 (line in Coconut source)
    assert list(_coconut_iter_getitem(ending.unconsumed, _coconut.slice(None, 2))) == [".", "."]  #198 (line in Coconut source)
    assert (  #199 (line in Coconut source)
        fullParses(parser(terminal(lambda t: Just(t * 2) if t > 2 else nothing)), (3,))  #200 (line in Coconut source)
        == ([6,], Report(1, [], ())))  #201 (line in Coconut source)
    assert fullParses(parser((_coconut_op_U3c_U3e)(list_("abc"), list_("de"))), "abcde")[0] == ["abcde",]  #203 (line in Coconut source)



def test_steps():  #206 (line in Coconut source)
    _coconut_case_match_to_0 = parser(some(token("a")))("aab")  #207 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_match_set_name_results = _coconut_sentinel  #208 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #208 (line in Coconut source)
        _coconut_match_set_name_following = _coconut_sentinel  #208 (line in Coconut source)
        results = _coconut_sentinel  #208 (line in Coconut source)
        rest = _coconut_sentinel  #208 (line in Coconut source)
        following = _coconut_sentinel  #208 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Parsed):  #208 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Parsed, 'Parsed', 4)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[1] == 1):  #208 (line in Coconut source)
            _coconut_match_set_name_results = _coconut_match_temp_0[0]  #208 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[2]  #208 (line in Coconut source)
            _coconut_match_set_name_following = _coconut_match_temp_0[3]  #208 (line in Coconut source)
            _coconut_case_match_check_0 = True  #208 (line in Coconut source)
    if _coconut_case_match_check_0:  #208 (line in Coconut source)
        results = _coconut_match_set_name_results  #208 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #208 (line in Coconut source)
        following = _coconut_match_set_name_following  #208 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
        assert results() == [["a",],] and rest() == "ab"  #209 (line in Coconut source)
        second = following()  #210 (line in Coconut source)
        assert (isinstance)(second, Parsed) and second is following()  #211 (line in Coconut source)
        assert second.next() == Ended(Report(2, [], "b"))  #212 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #213 (line in Coconut source)
        assert False  #214 (line in Coconut source)



def test_grammar():  #217 (line in Coconut source)
    @do  #218 (line in Coconut source)
    async def lists() -> Grammar[Prod[T.List[str]]]:  #219 (line in Coconut source)
        item = await rule((_coconut_op_U3c_U7c_U3e)(namedToken("a"), namedToken("b")))  #220 (line in Coconut source)
        items = await mfix(  #221 (line in Coconut source)
            lambda xs: rule(lambda: (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (lambda x, rest: [x, *rest])), item), xs()), pure([]))))  #222 (line in Coconut source)
        return pure(named(items, "items"))  #224 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lists, None, lambda: {"Grammar": lambda: Grammar, "Prod": lambda: Prod, "T": lambda: T, "str": lambda: str})  #218 (line in Coconut source)


    text = "ababbbaaabaa"  #226 (line in Coconut source)
    assert fullParses(parser(lists()), text)[0] == [list(text),]  #227 (line in Coconut source)
    assert len(upTo(4, generator(lists(), "ab"))) == 31  #228 (line in Coconut source)
    found = [  #229 (line in Coconut source)
        ("".join(x), "".join(ts)) for x, ts in _coconut_iter_getitem(language(generator(lists(), "ab")), _coconut.slice(None, 1000))]  #230 (line in Coconut source)
    assert len(set(found)) == 1000 and all((x == ts for x, ts in found))  #232 (line in Coconut source)



def test_long():  #235 (line in Coconut source)
    xs = nonterminal(lambda: (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (lambda _, n: n + 1)), token("a")), xs), pure(0)))  #236 (line in Coconut source)
    assert fullParses(parser(xs), "a" * 5000)[0] == [5000,]  #237 (line in Coconut source)
    ends = nonterminal(lambda: (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #238 (line in Coconut source)
        _coconut_partial(_coconut_partial, (lambda _, n: n + 1)), token("a")), ends), ((_coconut_op_U3c_U24)(0, token("b")))))  #239 (line in Coconut source)
    assert fullParses(parser(ends), "a" * 5000 + "b")[0] == [5000,]  #241 (line in Coconut source)
    assert fullParses(parser(many(token("a"))), "a" * 5000)[0] == [["a",] * 5000,]  #242 (line in Coconut source)
    assert fullParses(parser(list_("ab" * 3000)), "ab" * 3000)[0] == ["ab" * 3000,]  #243 (line in Coconut source)
    nested = nonterminal(lambda: (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(token("("), nested), token(")")), token("x")))  #244 (line in Coconut source)
    assert fullParses(parser(nested), "(" * 3000 + "x" + ")" * 3000)[0] == ["x",]  #245 (line in Coconut source)



@_coconut_tco  #248 (line in Coconut source)
def ways(text, rules, line):  #248 (line in Coconut source)
    """Every way to match a line of a grammar, found by trying all of them."""  #249 (line in Coconut source)
    while True:  #248 (line in Coconut source)
        if not line:  #250 (line in Coconut source)
            return 0 + (not text)  #251 (line in Coconut source)
        first, *rest = line  #252 (line in Coconut source)
        if first.islower():  #253 (line in Coconut source)
            if text[:1] == first:  #254 (line in Coconut source)
                try:  #254 (line in Coconut source)
                    _coconut_tre_check_0 = ways is _coconut_recursive_func_0  #254 (line in Coconut source)
                except _coconut.NameError:  #254 (line in Coconut source)
                    _coconut_tre_check_0 = False  #254 (line in Coconut source)
                if _coconut_tre_check_0:  #254 (line in Coconut source)
                    (text, rules, line,) = (text[1:], rules, rest,)  #254 (line in Coconut source)
                    continue  #254 (line in Coconut source)
                else:  #254 (line in Coconut source)
                    return _coconut_tail_call_of(ways)(text[1:], rules, rest)  #254 (line in Coconut source)
            return 0  #254 (line in Coconut source)
        begin = [  #255 (line in Coconut source)
            sum((ways(text[:i], rules, option) for option in rules[first]))  #256 (line in Coconut source)
            for i in range(len(text) + 1)]  #257 (line in Coconut source)
        return sum((n * ways(text[i:], rules, rest) for i, n in enumerate(begin) if n))  #259 (line in Coconut source)
        return None  #248 (line in Coconut source)


_coconut_recursive_func_0 = ways  #248 (line in Coconut source)


@pytest.mark.parametrize(  #262 (line in Coconut source)
    "rules", [  #263 (line in Coconut source)
        {"S": ["aS", "b", "Ab"], "A": ["", "a", "aA"]},  #265 (line in Coconut source)
        {"S": ["AB", "BA"], "A": ["", "aA"], "B": ["", "bB", "b"]},  #266 (line in Coconut source)
        {"S": ["aSbC", "", "C"], "C": ["", "a", "cC"]},  #267 (line in Coconut source)
        {"S": ["CaC", "bS", "cS"], "C": ["D", "ab", ""], "D": ["", "b"]},  #268 (line in Coconut source)
        {"S": ["bSa", "b", "Aa"], "A": ["b", "ab", "aAb", "aS"]}])  #269 (line in Coconut source)
def test_against_trying_everything(rules):  #272 (line in Coconut source)
    def line_of(line):  #273 (line in Coconut source)
        return reduce(  #273 (line in Coconut source)
            lambda q, c: (_coconut_op_U3c_U2a)(q, (prods[c] if c.isupper() else token(c))), line, pure(line))  #274 (line in Coconut source)


    def options_of(key):  #277 (line in Coconut source)
        return reduce(lambda p, line: (_coconut_op_U3c_U7c_U3e)(p, line_of(line)), rules[key], empty)  #277 (line in Coconut source)


    prods = {key: nonterminal(_coconut_partial(options_of, key)) for key in rules}  #279 (line in Coconut source)
    for_all = [(  #280 (line in Coconut source)
            text,  #282 (line in Coconut source)
            len(fullParses(parser(prods["S"]), text)[0]),  #283 (line in Coconut source)
            sum((ways(text, rules, line) for line in rules["S"])))  #284 (line in Coconut source)
        for n in range(6) for text in map("".join, itertools.product("abc", repeat=n))]  #286 (line in Coconut source)
    assert [(text, found) for text, found, _ in for_all] == [  #288 (line in Coconut source)
        (text, every) for text, _, every in for_all]  #289 (line in Coconut source)
    assert any((every > 1 for _, _, every in for_all))  #291 (line in Coconut source)



class App(_coconut.collections.namedtuple("App", ('func', 'args'))):  #294 (line in Coconut source)
    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('func', 'args')  #294 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, args,) = _coconut.data_field_getters(2)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)



if_else = [Just("if"), nothing, Just("then"), nothing, Just("else"), nothing]  #297 (line in Coconut source)
prefix = [Just("prefix"), nothing]  #298 (line in Coconut source)
postfix = [nothing, Just("postfix")]  #299 (line in Coconut source)
infix1 = [nothing, Just("infix1"), nothing]  #300 (line in Coconut source)
infix2 = [nothing, Just("infix2"), nothing]  #301 (line in Coconut source)
closed = [Just("["), nothing, Just("]")]  #302 (line in Coconut source)

rows = [  #304 (line in Coconut source)
    [(if_else, RightAssoc()),],  #305 (line in Coconut source)
    [(prefix, RightAssoc()),],  #306 (line in Coconut source)
    [(postfix, LeftAssoc()),],  #307 (line in Coconut source)
    [(infix1, LeftAssoc()),],  #308 (line in Coconut source)
    [(infix2, RightAssoc()),],  #309 (line in Coconut source)
    [(closed, NonAssoc()),]]  #310 (line in Coconut source)


def tokens_of(holey):  #314 (line in Coconut source)
    return [part.__fmap__(token) for part in holey]  #314 (line in Coconut source)



mixfix = mixfixExpression(  #317 (line in Coconut source)
    [[(tokens_of(x), assoc) for x, assoc in row] for row in rows], namedToken("x"), App)  #318 (line in Coconut source)


@pytest.mark.parametrize(  #322 (line in Coconut source)
    "text, expected", [  #323 (line in Coconut source)
        ("if x then x else x", App(if_else, ["x", "x", "x"])),  #325 (line in Coconut source)
        ("prefix x postfix", App(prefix, [App(postfix, ["x",]),])),  #326 (line in Coconut source)
        ("x infix1 x infix2 x", App(infix1, ["x", App(infix2, ["x", "x"])])),  #327 (line in Coconut source)
        ("x infix1 x infix1 x", App(infix1, [App(infix1, ["x", "x"]), "x"])),  #328 (line in Coconut source)
        ("x infix2 x infix2 x", App(infix2, ["x", App(infix2, ["x", "x"])])),  #329 (line in Coconut source)
        ("[ if x then x else x ]", App(closed, [App(if_else, ["x", "x", "x"]),]))])  #330 (line in Coconut source)
def test_mixfix(text, expected):  #333 (line in Coconut source)
    found, ending = fullParses(parser(mixfix), text.split())  #334 (line in Coconut source)
    assert found == [expected,] and ending.unconsumed == []  #335 (line in Coconut source)



@pytest.mark.parametrize(  #338 (line in Coconut source)
    "assoc, text, expected", [  #339 (line in Coconut source)
        (LeftAssoc(), "+ + 5 6 7", []),  #341 (line in Coconut source)
        (LeftAssoc(), "+ 5 + 6 7", []),  #342 (line in Coconut source)
        (LeftAssoc(), "+ 5 6", [Add("5", "6"),]),  #343 (line in Coconut source)
        (RightAssoc(), "+ + 5 6 7", [Add(Add("5", "6"), "7"),]),  #344 (line in Coconut source)
        (RightAssoc(), "+ 5 + 6 7", [Add("5", Add("6", "7")),]),  #345 (line in Coconut source)
        (NonAssoc(), "+ + 5 6 7", [Add(Add("5", "6"), "7"),]),  #346 (line in Coconut source)
        (NonAssoc(), "+ 5 6", [Add("5", "6"),])])  #347 (line in Coconut source)
def test_holes_in_a_row(assoc, text, expected):  #350 (line in Coconut source)
    plus = [Just(token("+")), nothing, nothing]  #351 (line in Coconut source)
    grammar = mixfixExpressionSeparate(  #352 (line in Coconut source)
        [[(plus, assoc, lambda _, xs: Add(*xs)),],], satisfy(_coconut_partial((_coconut.operator.ne), "+")))  #353 (line in Coconut source)
    assert fullParses(parser(grammar), text.split())[0] == expected  #355 (line in Coconut source)
