#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37aed85b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_parsec2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Parsec's token streams, parser state, positions, errors, Text.Parsec.Perm, and its submodules."""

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

import prelude.Text.Parsec.ByteString as PB  #5 (line in Coconut source)
import prelude.Text.ParserCombinators.Parsec as P2  #6 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Either  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import lt  #7 (line in Coconut source)
from prelude import eq  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #8 (line in Coconut source)
from prelude.Text.Parsec.Char import char  #9 (line in Coconut source)
from prelude.Text.Parsec.Char import digit  #9 (line in Coconut source)
from prelude.Text.Parsec.Char import anyChar  #9 (line in Coconut source)
from prelude.Text.Parsec.Char import letter  #9 (line in Coconut source)
from prelude.Text.Parsec.Char import spaces  #9 (line in Coconut source)
from prelude.Text.Parsec.Char import string  #9 (line in Coconut source)
from prelude.Text.Parsec.Combinator import eof  #10 (line in Coconut source)
from prelude.Text.Parsec.Combinator import many1  #10 (line in Coconut source)
from prelude.Text.Parsec.Combinator import sepBy  #10 (line in Coconut source)
from prelude.Text.Parsec.Combinator import anyToken  #10 (line in Coconut source)
from prelude.Text.Parsec.Combinator import parserTraced  #10 (line in Coconut source)
from prelude.Text.Parsec.Combinator import notFollowedBy  #10 (line in Coconut source)
from prelude.Text.Parsec.Combinator import option  #10 (line in Coconut source)
from prelude.Text.Parsec.Error import Expect  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import Msg  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import UnExpect  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import ParseError  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import addErrorMessage  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import errorMessages  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import mergeError  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import newErrorMessage  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import newErrorUnknown  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import setErrorMessage  #19 (line in Coconut source)
from prelude.Text.Parsec.Error import setErrorPos  #19 (line in Coconut source)
from prelude.Text.Parsec.Language import haskell  #32 (line in Coconut source)
from prelude.Text.Parsec.Perm import permute  #33 (line in Coconut source)
from prelude.Text.Parsec.Perm import PermParser  #33 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U24_U24_U3e  #33 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U24_U3f_U3e  #33 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U7c_U7c_U3e  #33 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U7c_U3f_U3e  #33 (line in Coconut source)
from prelude.Text.Parsec.Pos import SourcePos  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import incSourceColumn  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import incSourceLine  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import initialPos  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import newPos  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import setSourceColumn  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import setSourceLine  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import setSourceName  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import updatePosChar  #41 (line in Coconut source)
from prelude.Text.Parsec.Pos import updatePosString  #41 (line in Coconut source)
from prelude.Text.Parsec.Prim import Parsec  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import State  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import getInput  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import getParserState  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import getPosition  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import getState  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import many  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import manyAccum  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import parse  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserBind  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserFail  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserPlus  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserReturn  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import parsecMap  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import putState  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import runParser  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import setInput  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import setParserState  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import setPosition  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import token  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import tokenPrim  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import tokens  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import try_  #53 (line in Coconut source)
from prelude.Text.Parsec.Prim import updateParserState  #53 (line in Coconut source)
from prelude.Text.ParserCombinators.Parsec.Error import messageCompare  #79 (line in Coconut source)
from prelude.Text.ParserCombinators.Parsec.Error import messageEq  #79 (line in Coconut source)


def failure(result: Either[ParseError, T.Any]) -> str:  #82 (line in Coconut source)
    _coconut_match_to_0 = result  #83 (line in Coconut source)
    _coconut_match_check_0 = False  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #83 (line in Coconut source)
        e = _coconut_sentinel  #83 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Left):  #83 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #83 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #83 (line in Coconut source)
            _coconut_match_check_0 = True  #83 (line in Coconut source)
    if _coconut_match_check_0:  #83 (line in Coconut source)
        e = _coconut_match_set_name_e  #83 (line in Coconut source)
    if _coconut_match_check_0:  #83 (line in Coconut source)
        return str(e)  #84 (line in Coconut source)
    elif TYPE_CHECKING:  #84 (line in Coconut source)
        try: assert not _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #84 (line in Coconut source)
        finally: pass  #84 (line in Coconut source)
    raise AssertionError(result)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #82 (line in Coconut source)


def test_positions() -> None:  #88 (line in Coconut source)
    pos = initialPos("f")  #89 (line in Coconut source)
    assert (  #90 (line in Coconut source)
        pos == newPos("f", 1, 1)  #91 (line in Coconut source)
        and incSourceColumn(incSourceLine(pos, 2), 3) == SourcePos("f", 3, 4))  #92 (line in Coconut source)
    assert setSourceName(setSourceLine(setSourceColumn(pos, 5), 6), "g") == SourcePos(  #94 (line in Coconut source)
        "g", 6, 5)  #95 (line in Coconut source)
    assert updatePosString(pos, "ab\ncd\te") == SourcePos("f", 2, 10) and updatePosChar(pos, "\t") == SourcePos(  #97 (line in Coconut source)
        "f", 1, 9)  #98 (line in Coconut source)
    assert updatePosString(SourcePos("f", 2, 3), "ab") == SourcePos("f", 2, 5)  #100 (line in Coconut source)


# A lexer's tokens, with where they came from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_positions)  #88 (line in Coconut source)


class Tok(_coconut.NamedTuple("Tok", [("pos", 'SourcePos'), ("kind", 'str'), ("value", 'T.Any')])):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('pos', 'kind', 'value')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        pos: SourcePos  #106 (line in Coconut source)
        kind: str  #106 (line in Coconut source)
        value: T.Any  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, kind, value,) = _coconut.data_field_getters(3)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pos', 'kind', 'value'))  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def lexeme(kind: str, p: Parsec[T.Any]) -> Parsec[Tok]:  #109 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))(getPosition.__bind__(lambda pos: p.__fmap__(lambda x: Tok(pos, kind, x))), spaces)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexeme)  #109 (line in Coconut source)


lexer: Parsec[T.List[Tok]] = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(spaces, many((_coconut_op_U3c_U7c_U3e)(  #113 (line in Coconut source)
    lexeme("number", many1(digit).__fmap__(lambda ds: int("".join(ds)))),  #114 (line in Coconut source)
    lexeme("symbol", (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(char("+"), char("(")), char(")")))))),  #115 (line in Coconut source)
    eof)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def tok(kind: str, value: T.Any=None) -> Parsec[T.Any]:  #119 (line in Coconut source)
    return _coconut_tail_call_of(token)(  #120 (line in Coconut source)
        lambda t: repr(t.value),  #121 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.pos) if TYPE_CHECKING else _coconut.operator.attrgetter("pos")),  #122 (line in Coconut source)
        lambda t: Just(t.value) if t.kind == kind and value in (None, t.value) else nothing)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tok)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def total() -> Parsec[int]:  #127 (line in Coconut source)
    return _coconut_tail_call_of(tok("number").__bind__)(  #128 (line in Coconut source)
        lambda n: option(n, tok("symbol", "+").__bind__(lambda _: total().__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ()))))))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #127 (line in Coconut source)


def test_parsing_a_list_of_tokens() -> None:  #133 (line in Coconut source)
    _coconut_match_to_1 = parse(lexer, "sum", "1 + 20\n + 300")  #134 (line in Coconut source)
    _coconut_match_check_1 = False  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #134 (line in Coconut source)
        toks = _coconut_sentinel  #134 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Right):  #134 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #134 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_1[0]  #134 (line in Coconut source)
            _coconut_match_check_1 = True  #134 (line in Coconut source)
    if _coconut_match_check_1:  #134 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #134 (line in Coconut source)
    if _coconut_match_check_1:  #134 (line in Coconut source)
        assert parse((_coconut_op_U3c_U2a)(total(), eof), "sum", toks) == Right(321)  #135 (line in Coconut source)
        # an error is at the token's position in the source, not its index in the list
        assert (  #137 (line in Coconut source)
            failure(parse((_coconut_op_U3c_U2a)(total(), eof), "sum", toks[:4]))  #138 (line in Coconut source)
            == '"sum" (line 2, column 2):\nunexpected end of input')  #139 (line in Coconut source)
        assert failure(parse((_coconut_op_U3c_U2a)(total(), eof), "sum", [*toks, toks[0]])).startswith(  #141 (line in Coconut source)
            '"sum" (line 1, column 1):\nunexpected Tok (')  #142 (line in Coconut source)
        backtracks = (_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(tok("number"), tok("number"))), tok("number"))  #144 (line in Coconut source)
        assert parse(backtracks, "", toks) == Right(1)  #145 (line in Coconut source)
        return  #146 (line in Coconut source)
    raise AssertionError("the lexer failed")  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsing_a_list_of_tokens)  #133 (line in Coconut source)


def test_token_primitives() -> None:  #150 (line in Coconut source)
    # any type can be a token; here the "column" is just the number of tokens
    small = tokenPrim(  #152 (line in Coconut source)
        str, lambda pos, *_: incSourceColumn(pos, 1), lambda n: Just(n) if n < 10 else nothing)  #153 (line in Coconut source)
    assert parse((_coconut_op_U3c_U2a)(many(small), eof), "", [1, 2, 3]) == Right([1, 2, 3])  #155 (line in Coconut source)
    assert failure(parse((_coconut_op_U3c_U2a)(many(small), eof), "", [1, 2, 30])).startswith(  #156 (line in Coconut source)
        "(line 1, column 3):\nunexpected 30")  #157 (line in Coconut source)
    pair = tokens(show_ints, lambda pos, toks: incSourceColumn(pos, len(toks)), [1, 2])  #159 (line in Coconut source)
    assert parse((_coconut_op_U2a_U3e)(pair, getPosition), "", [1, 2]) == Right(SourcePos("", 1, 3))  #160 (line in Coconut source)
    # as with string, a partial match consumes input
    assert (  #162 (line in Coconut source)
        failure(parse((_coconut_op_U3c_U7c_U3e)(pair, parserReturn([])), "", [1, 3]))  #163 (line in Coconut source)
        == "(line 1, column 1):\nunexpected 3\nexpecting 1 2")  #164 (line in Coconut source)
    assert parse((_coconut_op_U3c_U7c_U3e)(pair, parserReturn([])), "", [4,]) == Right([])  #166 (line in Coconut source)
    assert parse((_coconut_op_U2a_U3e)(anyToken, notFollowedBy(anyToken)), "", [(1, 2),]) == Right(())  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_token_primitives)  #150 (line in Coconut source)


def show_ints(ns: T.Any) -> str:  #170 (line in Coconut source)
    return " ".join(map(str, ns))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_ints)  #170 (line in Coconut source)


def test_setting_the_state() -> None:  #173 (line in Coconut source)
    # the input can be replaced in the middle of parsing, and the position goes on from there
    macro = (_coconut_op_U2a_U3e)(char("$"), getInput.__bind__(lambda rest: setInput("xy" + rest)))  #175 (line in Coconut source)
    expand = many((_coconut_op_U3c_U7c_U3e)(letter, ((_coconut_op_U2a_U3e)(macro, letter))))  #176 (line in Coconut source)
    assert parse((_coconut_op_U3c_U2a)(expand, eof), "", "a$b") == Right(["a", "x", "y", "b"])  #177 (line in Coconut source)
    assert failure(parse((_coconut_op_U3c_U2a)(expand, eof), "", "a$1")).startswith(  #178 (line in Coconut source)
        '(line 1, column 5):\nunexpected \'1\'')  #179 (line in Coconut source)
    moved = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("a"), setPosition(newPos("other", 10, 1))), char("b")), getPosition)  #181 (line in Coconut source)
    assert parse(moved, "f", "ab") == Right(SourcePos("other", 10, 2))  #182 (line in Coconut source)
    # try_ and <|> go back to the input and position from before they were set
    assert parse((_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(moved, parserFail("no"))), ((_coconut_op_U2a_U3e)(anyChar, getPosition))), "f", "ab") == Right(  #184 (line in Coconut source)
        SourcePos("f", 1, 2))  #185 (line in Coconut source)
    assert parse((_coconut_op_U2a_U3e)(char("a"), getParserState), "f", "ab") == Right(  #187 (line in Coconut source)
        State("b", SourcePos("f", 1, 2), ()))  #188 (line in Coconut source)
    changed = (_coconut_op_U2a_U3e)(setParserState(State("12", initialPos("g"), 5)), many(digit).__bind__(  #190 (line in Coconut source)
        lambda ds: getState.__fmap__(lambda u: (ds, u))))  #191 (line in Coconut source)
    assert runParser(changed, 0, "f", "") == Right((["1", "2"], 5))  #193 (line in Coconut source)
    bumped = (_coconut_op_U2a_U3e)(updateParserState(lambda s: s._replace(stateUser=s.stateUser + 1)), getState)  #194 (line in Coconut source)
    assert runParser((_coconut_op_U2a_U3e)(putState(1), bumped), 0, "", "") == Right(2)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_setting_the_state)  #173 (line in Coconut source)


def test_prim_and_tracing(capsys: T.Any) -> None:  #198 (line in Coconut source)
    assert parse(manyAccum(lambda x, xs: [x,] + xs, digit), "", "123") == Right(  #199 (line in Coconut source)
        ["3", "2", "1"])  #200 (line in Coconut source)
    ds = parserBind(digit, lambda d: parserPlus(parsecMap((_coconut_left_section(_coconut.operator.add, d)), letter), parserReturn(d)))  #202 (line in Coconut source)
    assert [parse(ds, "", s) for s in ("1a", "1")] == [Right("1a"), Right("1")]  #203 (line in Coconut source)
    traced = (_coconut_op_U3c_U7c_U3e)(parserTraced("digit", digit), parserTraced("letter", letter))  #204 (line in Coconut source)
    assert parse(traced, "", "a") == Right("a")  #205 (line in Coconut source)
    assert capsys.readouterr().err == 'digit: "a"\ndigit backtracked\nletter: "a"\n'  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prim_and_tracing)  #198 (line in Coconut source)


def test_errors() -> None:  #209 (line in Coconut source)
    pos = initialPos("f")  #210 (line in Coconut source)
    err = newErrorMessage(UnExpect("x"), pos)  #211 (line in Coconut source)
    both = addErrorMessage(Expect("y"), err)  #212 (line in Coconut source)
    assert str(both) == '"f" (line 1, column 1):\nunexpected x\nexpecting y'  #213 (line in Coconut source)
    assert errorMessages(setErrorMessage(Expect("z"), both)) == [  #214 (line in Coconut source)
        UnExpect("x"), Expect("z")]  #215 (line in Coconut source)
    further = setErrorPos(incSourceLine(pos, 1), err)  #217 (line in Coconut source)
    assert mergeError(err, further) == further == mergeError(further, err)  #218 (line in Coconut source)
    assert mergeError(newErrorUnknown(incSourceLine(pos, 1)), err) == err  #219 (line in Coconut source)
    assert errorMessages(mergeError(err, newErrorMessage(Msg("m"), pos))) == [  #220 (line in Coconut source)
        UnExpect("x"), Msg("m")]  #221 (line in Coconut source)
    assert (  #223 (line in Coconut source)
        (messageCompare(UnExpect("b"), Expect("a")), messageCompare(Msg("b"), Msg("a")))  #224 (line in Coconut source)
        == (lt, eq))  #225 (line in Coconut source)
    assert messageEq(Msg("b"), Msg("a"))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #209 (line in Coconut source)


def test_permutations() -> None:  #230 (line in Coconut source)
    # the example in Text.Parsec.Perm's documentation
    test = permute(  #232 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3f_U3e)((_coconut_op_U3c_U7c_U7c_U3e)((_coconut_op_U3c_U24_U3f_U3e)((lambda a, b, c: ("".join(a), b, c)),  #233 (line in Coconut source)
        ("", many1(char("a")))),  #234 (line in Coconut source)
        char("b")),  #235 (line in Coconut source)
        ("_", char("c"))))  #236 (line in Coconut source)
    assert [parse((_coconut_op_U3c_U2a)(test, eof), "", s) for s in ("b", "ab", "cbaa", "aacb")] == [  #238 (line in Coconut source)
        Right(("", "b", "_")),  #239 (line in Coconut source)
        Right(("a", "b", "_")),  #240 (line in Coconut source)
        Right(("aa", "b", "c")),  #241 (line in Coconut source)
        Right(("aa", "b", "c"))]  #242 (line in Coconut source)
    assert "expecting" in failure(parse(test, "", "aac")) and failure(parse((_coconut_op_U3c_U2a)(test, eof), "", "bb")).startswith(  #244 (line in Coconut source)
        "(line 1, column 2)")  #245 (line in Coconut source)
    required: PermParser = ((_coconut_op_U3c_U7c_U7c_U3e)((_coconut_op_U3c_U24_U24_U3e)(max, digit), digit))  #247 (line in Coconut source)
    assert parse(permute(required), "", "37") == Right("7")  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutations)  #230 (line in Coconut source)


def test_other_modules(tmp_path: T.Any) -> None:  #251 (line in Coconut source)
    path = tmp_path / "input"  #252 (line in Coconut source)
    path.write_bytes(b"1,\xe9")  #253 (line in Coconut source)
    assert unIO(PB.parseFromFile(sepBy(anyChar, char(",")), str(path))) == Right(  #254 (line in Coconut source)
        ["1", "\xe9"])  #255 (line in Coconut source)
    assert parse(string("ab"), "", b"abc") == Right("ab")  #257 (line in Coconut source)
    path.write_text("12")  #258 (line in Coconut source)
    assert unIO(P2.parseFromFile(P2.many1(P2.digit), str(path))) == Right(["1", "2"])  #259 (line in Coconut source)
    assert P2.pzero is P2.parserZero, TYPE_CHECKING or _coconut_assert_msg('P2.pzero is P2.parserZero', 'P2.pzero', P2.pzero, 'P2.parserZero', P2.parserZero)  #260 (line in Coconut source)
    assert (  #261 (line in Coconut source)
        parse(  #262 (line in Coconut source)
            haskell.parens(haskell.commaSep(haskell.integer)), "", "( 1, 2 {- two -} )")  #263 (line in Coconut source)
        == Right([1, 2]))  #265 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_modules)  #251 (line in Coconut source)
