#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc97d46e4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_readprec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.ParserCombinators.ReadPrec, Text.Read.Lex, and Text.Read's ReadPrec interface."""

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
from fractions import Fraction  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import do  #6 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #7 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #7 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24_U3e  #7 (line in Coconut source)
from prelude.Control.Applicative import many  #8 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #9 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #10 (line in Coconut source)
from prelude.Text.Read import readPrec  #11 (line in Coconut source)
from prelude.Text.Read import readListPrec  #11 (line in Coconut source)
from prelude.Text.Read import readPrec_to_S  #11 (line in Coconut source)
from prelude.Text.Read import readS_to_Prec  #11 (line in Coconut source)
from prelude.Text.Read import lexP  #11 (line in Coconut source)
from prelude.Text.Read import expectP  #11 (line in Coconut source)
from prelude.Text.Read import parens  #11 (line in Coconut source)
from prelude.Text.Read import prec  #11 (line in Coconut source)
from prelude.Text.Read import step  #11 (line in Coconut source)
from prelude.Text.Read import reset  #11 (line in Coconut source)
from prelude.Text.Read import get  #11 (line in Coconut source)
from prelude.Text.Read import look  #11 (line in Coconut source)
from prelude.Text.Read import pfail  #11 (line in Coconut source)
from prelude.Text.Read import choice  #11 (line in Coconut source)
from prelude.Text.Read import Char  #11 (line in Coconut source)
from prelude.Text.Read import String  #11 (line in Coconut source)
from prelude.Text.Read import Punc  #11 (line in Coconut source)
from prelude.Text.Read import Ident  #11 (line in Coconut source)
from prelude.Text.Read import Symbol  #11 (line in Coconut source)
from prelude.Text.Read import Number  #11 (line in Coconut source)
from prelude.Text.Read import EOF  #11 (line in Coconut source)
from prelude.Text.Read import _coconut_op_U2b_U2b_U2b  #34 (line in Coconut source)
from prelude.Text.Read import _coconut_op_U3c_U2b_U2b  #34 (line in Coconut source)
from prelude.Text.Read.Lex import hsLex  #35 (line in Coconut source)
from prelude.Text.Read.Lex import expect  #35 (line in Coconut source)
from prelude.Text.Read.Lex import numberToInteger  #35 (line in Coconut source)
from prelude.Text.Read.Lex import numberToRational  #35 (line in Coconut source)
from prelude.Text.Read.Lex import readHexP  #35 (line in Coconut source)
from prelude.Text.Read.Lex import isSymbolChar  #35 (line in Coconut source)


class V(_coconut.collections.namedtuple("V", ('x',))):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('x',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)



#: readPrec for "data V = V Int" written as GHC derives it
readV: ReadPrec = parens(prec(10, (_coconut_op_U2a_U3e)(expectP(Ident("V")), ((_coconut_op_U3c_U24_U3e)(V, step(readPrec))))))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


class Plus(_coconut.collections.namedtuple("Plus", ('x', 'y'))):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('x', 'y')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)



@do  #55 (line in Coconut source)
def _plus() -> T.Generator[T.Any, T.Any, Plus]:  #56 (line in Coconut source)
    x = yield step(readPrec)  #57 (line in Coconut source)
    yield expectP(Symbol(":+:"))  #58 (line in Coconut source)
    y = yield step(readPrec)  #59 (line in Coconut source)
    return Plus(x, y)  #60 (line in Coconut source)


#: an infix constructor of precedence 6

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #55 (line in Coconut source)


readPlus: ReadPrec = parens(prec(6, _plus()))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


def test_derived_style_reader() -> None:  #67 (line in Coconut source)
    assert readPrec_to_S(readV, 0)("V 3") == [(V(3), ""),]  #68 (line in Coconut source)
    assert readPrec_to_S(readV, 0)("((V (Just 2)))") == [(V(Just(2)), ""),]  #69 (line in Coconut source)
    assert readPrec_to_S(readV, 11)("V 3") == []  #70 (line in Coconut source)
    assert readPrec_to_S(readV, 11)("(V 3)") == [(V(3), ""),]  #71 (line in Coconut source)
    assert readPrec_to_S(readV, 0)("V") == []  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_derived_style_reader)  #67 (line in Coconut source)


def test_do_notation_and_infix() -> None:  #75 (line in Coconut source)
    assert readPrec_to_S(readPlus, 0)("1 :+: 2") == [(Plus(1, 2), ""),]  #76 (line in Coconut source)
    assert readPrec_to_S(readPlus, 7)("1 :+: 2") == []  #77 (line in Coconut source)
    assert readPrec_to_S(readPlus, 7)("(1 :+: 2)") == [(Plus(1, 2), ""),]  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_notation_and_infix)  #75 (line in Coconut source)


def test_precedence_combinators() -> None:  #81 (line in Coconut source)
    assert readPrec_to_S(prec(10, readPrec), 11)("Just 5") == []  #82 (line in Coconut source)
    assert readPrec_to_S(readPrec, 0)("Just 5 rest") == [(Just(5), " rest"),]  #83 (line in Coconut source)
    assert readPrec_to_S(step(readPrec), 10)("Just 5") == []  #84 (line in Coconut source)
    assert readPrec_to_S(reset(step(readPrec)), 10)("Just 5") == [(Just(5), ""),]  #85 (line in Coconut source)
    assert readPrec_to_S(readListPrec, 0)("[1,2]") == [([1, 2], ""),]  #86 (line in Coconut source)
    assert readPrec_to_S(readS_to_Prec(lambda n: lambda s: [(n, s),]), 4)("x") == [(4, "x"),]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_precedence_combinators)  #81 (line in Coconut source)


def test_choice_and_primitives() -> None:  #90 (line in Coconut source)
    assert readPrec_to_S(get, 0)("ab") == [("a", "b"),]  #91 (line in Coconut source)
    assert readPrec_to_S(look, 0)("ab") == [("ab", "ab"),]  #92 (line in Coconut source)
    assert readPrec_to_S(pfail, 0)("ab") == []  #93 (line in Coconut source)
    one = expectP(Ident("a"))  #94 (line in Coconut source)
    assert len(readPrec_to_S((_coconut_op_U2b_U2b_U2b)(one, one), 0)("a")) == 2  #95 (line in Coconut source)
    assert len(readPrec_to_S((_coconut_op_U3c_U2b_U2b)(one, one), 0)("a")) == 1  #96 (line in Coconut source)
    assert len(readPrec_to_S(choice([one, pfail, one]), 0)("a")) == 2  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choice_and_primitives)  #90 (line in Coconut source)


def test_lexemes() -> None:  #100 (line in Coconut source)
    tokens = readPrec_to_S(many(lexP), 0)("'a' \"bc\" 12 1.5 -> +. foo , _ ")[-1]  #101 (line in Coconut source)
    assert tokens == ([  #102 (line in Coconut source)
            Char("a"),  #104 (line in Coconut source)
            String("bc"),  #105 (line in Coconut source)
            Number(12),  #106 (line in Coconut source)
            Number(1.5),  #107 (line in Coconut source)
            Punc("->"),  #108 (line in Coconut source)
            Symbol("+."),  #109 (line in Coconut source)
            Ident("foo"),  #110 (line in Coconut source)
            Punc(","),  #111 (line in Coconut source)
            Ident("_"),  #112 (line in Coconut source)
            EOF()],  #113 (line in Coconut source)
        "")  #115 (line in Coconut source)
    assert readP_to_S(hsLex, "  foo bar") == [("foo", " bar"),]  #117 (line in Coconut source)
    assert readP_to_S(expect(Punc("(")), "( x") == [((), " x"),]  #118 (line in Coconut source)
    assert readP_to_S(expect(Punc("(")), "x") == []  #119 (line in Coconut source)
    assert numberToInteger(Number(3)) == Just(3)  #120 (line in Coconut source)
    assert numberToInteger(Number(1.5)) == nothing  #121 (line in Coconut source)
    assert numberToRational(Number(1.1)) == Fraction(11, 10)  #122 (line in Coconut source)
    assert readP_to_S(readHexP, "ff!") == [(255, "!"),]  #123 (line in Coconut source)
    assert isSymbolChar("+") and not isSymbolChar("a")  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lexemes)  #100 (line in Coconut source)


def test_lazy_readp():  #127 (line in Coconut source)
    import prelude.Text.ParserCombinators.ReadP as R  #128 (line in Coconut source)
    nested: T.Any = R.lazy(  #129 (line in Coconut source)
        lambda: (R.choice2)(R.munch1(str.isdigit), R.between(  #130 (line in Coconut source)
            R.char("["), R.char("]"), nested)))  #131 (line in Coconut source)
    assert readP_to_S((_coconut_op_U3c_U2a)(nested, R.eof), "[[12]]") == [("12", ""),]  #134 (line in Coconut source)
