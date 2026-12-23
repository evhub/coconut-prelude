#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x35ac3c8d

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_parsec2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Parsec's token streams, parser state, positions, errors, Text.Parsec.Perm, and its submodules."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.Text.Parsec.Error import Expect  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import Msg  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import UnExpect  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import ParseError  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import addErrorMessage  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import errorMessages  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import mergeError  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import newErrorMessage  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import newErrorUnknown  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import setErrorMessage  #11 (line in Coconut source)
from prelude.Text.Parsec.Error import setErrorPos  #11 (line in Coconut source)
from prelude.Text.Parsec.Language import haskell  #24 (line in Coconut source)
from prelude.Text.Parsec.Perm import permute  #25 (line in Coconut source)
from prelude.Text.Parsec.Perm import PermParser  #25 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U24_U24_U3e  #25 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U24_U3f_U3e  #25 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U7c_U7c_U3e  #25 (line in Coconut source)
from prelude.Text.Parsec.Perm import _coconut_op_U3c_U7c_U3f_U3e  #25 (line in Coconut source)
from prelude.Text.Parsec.Pos import SourcePos  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import incSourceColumn  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import incSourceLine  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import initialPos  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import newPos  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import setSourceColumn  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import setSourceLine  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import setSourceName  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import updatePosChar  #26 (line in Coconut source)
from prelude.Text.Parsec.Pos import updatePosString  #26 (line in Coconut source)
from prelude.Text.Parsec.Prim import Parsec  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import State  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import getInput  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import getParserState  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import getPosition  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import getState  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import many  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import manyAccum  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import parse  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserBind  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserFail  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserPlus  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import parserReturn  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import parsecMap  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import putState  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import runParser  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import setInput  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import setParserState  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import setPosition  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import token  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import tokenPrim  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import tokens  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import try_  #38 (line in Coconut source)
from prelude.Text.Parsec.Prim import updateParserState  #38 (line in Coconut source)
from prelude.Text.ParserCombinators.Parsec.Error import messageCompare  #64 (line in Coconut source)
from prelude.Text.ParserCombinators.Parsec.Error import messageEq  #64 (line in Coconut source)


def failure(result: Either[ParseError, T.Any]) -> str:  #67 (line in Coconut source)
    _coconut_match_to_0 = result  #68 (line in Coconut source)
    _coconut_match_check_0 = False  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #68 (line in Coconut source)
        e = _coconut_sentinel  #68 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Left):  #68 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #68 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #68 (line in Coconut source)
            _coconut_match_check_0 = True  #68 (line in Coconut source)
    if _coconut_match_check_0:  #68 (line in Coconut source)
        e = _coconut_match_set_name_e  #68 (line in Coconut source)
    if _coconut_match_check_0:  #68 (line in Coconut source)
        return str(e)  #69 (line in Coconut source)
    elif TYPE_CHECKING:  #69 (line in Coconut source)
        try: assert not _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #69 (line in Coconut source)
        finally: pass  #69 (line in Coconut source)
    raise AssertionError(result)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #67 (line in Coconut source)


def test_positions() -> None:  #73 (line in Coconut source)
    pos = initialPos("f")  #74 (line in Coconut source)
    assert pos == newPos("f", 1, 1) and incSourceColumn(incSourceLine(pos, 2), 3) == SourcePos("f", 3, 4)  #75 (line in Coconut source)
    assert setSourceName(setSourceLine(setSourceColumn(pos, 5), 6), "g") == SourcePos("g", 6, 5)  #76 (line in Coconut source)
    assert updatePosString(pos, "ab\ncd\te") == SourcePos("f", 2, 10) and updatePosChar(pos, "\t") == SourcePos(  #77 (line in Coconut source)
        "f", 1, 9)  #78 (line in Coconut source)
    assert updatePosString(SourcePos("f", 2, 3), "ab") == SourcePos("f", 2, 5)  #80 (line in Coconut source)


# A lexer's tokens, with where they came from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_positions)  #73 (line in Coconut source)


class Tok(_coconut.typing.NamedTuple("Tok", [("pos", 'SourcePos'), ("kind", 'str'), ("value", 'T.Any')])):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('pos', 'kind', 'value')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        pos: SourcePos  #86 (line in Coconut source)
        kind: str  #86 (line in Coconut source)
        value: T.Any  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, kind, value,) = _coconut.data_field_getters(3)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pos', 'kind', 'value'))  #86 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def lexeme(kind: str, p: Parsec[T.Any]) -> Parsec[Tok]:  #89 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))(getPosition.__bind__(lambda pos: p.__fmap__(lambda x: Tok(pos, kind, x))), spaces)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexeme)  #89 (line in Coconut source)


lexer: Parsec[T.List[Tok]] = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(spaces, many((_coconut_op_U3c_U7c_U3e)(  #93 (line in Coconut source)
    lexeme("number", many1(digit).__fmap__(lambda ds: int("".join(ds)))),  #94 (line in Coconut source)
    lexeme("symbol", (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(char("+"), char("(")), char(")")))))),  #95 (line in Coconut source)
    eof)  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def tok(kind: str, value: T.Any=None) -> Parsec[T.Any]:  #99 (line in Coconut source)
    return _coconut_tail_call_of(token)(lambda t: repr(t.value), ((lambda _coconut_obj: _coconut_obj.pos) if TYPE_CHECKING else _coconut.operator.attrgetter("pos")), lambda t: Just(t.value) if t.kind == kind and value in (None, t.value) else nothing)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tok)  #99 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def total() -> Parsec[int]:  #103 (line in Coconut source)
    return _coconut_tail_call_of(tok("number").__bind__)(lambda n: option(n, tok("symbol", "+").__bind__(lambda _: total().__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ()))))))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #103 (line in Coconut source)


def test_parsing_a_list_of_tokens() -> None:  #107 (line in Coconut source)
    _coconut_match_to_1 = parse(lexer, "sum", "1 + 20\n + 300")  #108 (line in Coconut source)
    _coconut_match_check_1 = False  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #108 (line in Coconut source)
        toks = _coconut_sentinel  #108 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Right):  #108 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #108 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_1[0]  #108 (line in Coconut source)
            _coconut_match_check_1 = True  #108 (line in Coconut source)
    if _coconut_match_check_1:  #108 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #108 (line in Coconut source)
    if _coconut_match_check_1:  #108 (line in Coconut source)
        assert parse((_coconut_op_U3c_U2a)(total(), eof), "sum", toks) == Right(321)  #109 (line in Coconut source)
# an error is at the token's position in the source, not its index in the list
        assert failure(parse((_coconut_op_U3c_U2a)(total(), eof), "sum", toks[:4])) == '"sum" (line 2, column 2):\nunexpected end of input'  #111 (line in Coconut source)
        assert failure(parse((_coconut_op_U3c_U2a)(total(), eof), "sum", [*toks, toks[0]])).startswith(  #112 (line in Coconut source)
            '"sum" (line 1, column 1):\nunexpected Tok (')  #113 (line in Coconut source)
        backtracks = (_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(tok("number"), tok("number"))), tok("number"))  #115 (line in Coconut source)
        assert parse(backtracks, "", toks) == Right(1)  #116 (line in Coconut source)
        return  #117 (line in Coconut source)
    raise AssertionError("the lexer failed")  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsing_a_list_of_tokens)  #107 (line in Coconut source)


def test_token_primitives() -> None:  #121 (line in Coconut source)
# any type can be a token; here the "column" is just the number of tokens
    small = tokenPrim(str, lambda pos, *_: incSourceColumn(pos, 1), lambda n: Just(n) if n < 10 else nothing)  #123 (line in Coconut source)
    assert parse((_coconut_op_U3c_U2a)(many(small), eof), "", [1, 2, 3]) == Right([1, 2, 3])  #124 (line in Coconut source)
    assert failure(parse((_coconut_op_U3c_U2a)(many(small), eof), "", [1, 2, 30])).startswith("(line 1, column 3):\nunexpected 30")  #125 (line in Coconut source)
    pair = tokens(show_ints, lambda pos, toks: incSourceColumn(pos, len(toks)), [1, 2])  #126 (line in Coconut source)
    assert parse((_coconut_op_U2a_U3e)(pair, getPosition), "", [1, 2]) == Right(SourcePos("", 1, 3))  #127 (line in Coconut source)
# as with string, a partial match consumes input
    assert failure(parse((_coconut_op_U3c_U7c_U3e)(pair, parserReturn([])), "", [1, 3])) == "(line 1, column 1):\nunexpected 3\nexpecting 1 2"  #129 (line in Coconut source)
    assert parse((_coconut_op_U3c_U7c_U3e)(pair, parserReturn([])), "", [4,]) == Right([])  #130 (line in Coconut source)
    assert parse((_coconut_op_U2a_U3e)(anyToken, notFollowedBy(anyToken)), "", [(1, 2),]) == Right(())  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_token_primitives)  #121 (line in Coconut source)


def show_ints(ns: T.Any) -> str:  #134 (line in Coconut source)
    return " ".join(map(str, ns))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_ints)  #134 (line in Coconut source)


def test_setting_the_state() -> None:  #137 (line in Coconut source)
# the input can be replaced in the middle of parsing, and the position goes on from there
    macro = (_coconut_op_U2a_U3e)(char("$"), getInput.__bind__(lambda rest: setInput("xy" + rest)))  #139 (line in Coconut source)
    expand = many((_coconut_op_U3c_U7c_U3e)(letter, ((_coconut_op_U2a_U3e)(macro, letter))))  #140 (line in Coconut source)
    assert parse((_coconut_op_U3c_U2a)(expand, eof), "", "a$b") == Right(["a", "x", "y", "b"])  #141 (line in Coconut source)
    assert failure(parse((_coconut_op_U3c_U2a)(expand, eof), "", "a$1")).startswith('(line 1, column 5):\nunexpected \'1\'')  #142 (line in Coconut source)
    moved = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("a"), setPosition(newPos("other", 10, 1))), char("b")), getPosition)  #143 (line in Coconut source)
    assert parse(moved, "f", "ab") == Right(SourcePos("other", 10, 2))  #144 (line in Coconut source)
# try_ and <|> go back to the input and position from before they were set
    assert parse((_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(moved, parserFail("no"))), ((_coconut_op_U2a_U3e)(anyChar, getPosition))), "f", "ab") == Right(  #146 (line in Coconut source)
        SourcePos("f", 1, 2))  #147 (line in Coconut source)
    assert parse((_coconut_op_U2a_U3e)(char("a"), getParserState), "f", "ab") == Right(State("b", SourcePos("f", 1, 2), ()))  #149 (line in Coconut source)
    changed = (_coconut_op_U2a_U3e)(setParserState(State("12", initialPos("g"), 5)), many(digit).__bind__(  #150 (line in Coconut source)
        lambda ds: getState.__fmap__(lambda u: (ds, u))))  #151 (line in Coconut source)
    assert runParser(changed, 0, "f", "") == Right((["1", "2"], 5))  #153 (line in Coconut source)
    bumped = (_coconut_op_U2a_U3e)(updateParserState(lambda s: s._replace(stateUser=s.stateUser + 1)), getState)  #154 (line in Coconut source)
    assert runParser((_coconut_op_U2a_U3e)(putState(1), bumped), 0, "", "") == Right(2)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_setting_the_state)  #137 (line in Coconut source)


def test_prim_and_tracing(capsys: T.Any) -> None:  #158 (line in Coconut source)
    assert parse(manyAccum(lambda x, xs: [x,] + xs, digit), "", "123") == Right(["3", "2", "1"])  #159 (line in Coconut source)
    ds = parserBind(digit, lambda d: parserPlus(parsecMap((_coconut_left_section(_coconut.operator.add, d)), letter), parserReturn(d)))  #160 (line in Coconut source)
    assert [parse(ds, "", s) for s in ("1a", "1")] == [Right("1a"), Right("1")]  #161 (line in Coconut source)
    traced = (_coconut_op_U3c_U7c_U3e)(parserTraced("digit", digit), parserTraced("letter", letter))  #162 (line in Coconut source)
    assert parse(traced, "", "a") == Right("a")  #163 (line in Coconut source)
    assert capsys.readouterr().err == 'digit: "a"\ndigit backtracked\nletter: "a"\n'  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prim_and_tracing)  #158 (line in Coconut source)


def test_errors() -> None:  #167 (line in Coconut source)
    pos = initialPos("f")  #168 (line in Coconut source)
    err = newErrorMessage(UnExpect("x"), pos)  #169 (line in Coconut source)
    both = addErrorMessage(Expect("y"), err)  #170 (line in Coconut source)
    assert str(both) == '"f" (line 1, column 1):\nunexpected x\nexpecting y'  #171 (line in Coconut source)
    assert errorMessages(setErrorMessage(Expect("z"), both)) == [UnExpect("x"), Expect("z")]  #172 (line in Coconut source)
    further = setErrorPos(incSourceLine(pos, 1), err)  #173 (line in Coconut source)
    assert mergeError(err, further) == further == mergeError(further, err)  #174 (line in Coconut source)
    assert mergeError(newErrorUnknown(incSourceLine(pos, 1)), err) == err  #175 (line in Coconut source)
    assert errorMessages(mergeError(err, newErrorMessage(Msg("m"), pos))) == [UnExpect("x"), Msg("m")]  #176 (line in Coconut source)
    assert (messageCompare(UnExpect("b"), Expect("a")), messageCompare(Msg("b"), Msg("a"))) == (lt, eq)  #177 (line in Coconut source)
    assert messageEq(Msg("b"), Msg("a"))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #167 (line in Coconut source)


def test_permutations() -> None:  #181 (line in Coconut source)
# the example in Text.Parsec.Perm's documentation
    test = permute((_coconut_op_U3c_U7c_U3f_U3e)((_coconut_op_U3c_U7c_U7c_U3e)((_coconut_op_U3c_U24_U3f_U3e)((lambda a, b, c: ("".join(a), b, c)), ("", many1(char("a")))), char("b")), ("_", char("c"))))  #183 (line in Coconut source)
    assert [parse((_coconut_op_U3c_U2a)(test, eof), "", s) for s in ("b", "ab", "cbaa", "aacb")] == [  #184 (line in Coconut source)
        Right(("", "b", "_")), Right(("a", "b", "_")), Right(("aa", "b", "c")), Right(("aa", "b", "c"))]  #185 (line in Coconut source)
    assert "expecting" in failure(parse(test, "", "aac")) and failure(parse((_coconut_op_U3c_U2a)(test, eof), "", "bb")).startswith(  #187 (line in Coconut source)
        "(line 1, column 2)")  #188 (line in Coconut source)
    required: PermParser = ((_coconut_op_U3c_U7c_U7c_U3e)((_coconut_op_U3c_U24_U24_U3e)(max, digit), digit))  #190 (line in Coconut source)
    assert parse(permute(required), "", "37") == Right("7")  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutations)  #181 (line in Coconut source)


def test_other_modules(tmp_path: T.Any) -> None:  #194 (line in Coconut source)
    path = tmp_path / "input"  #195 (line in Coconut source)
    path.write_bytes(b"1,\xe9")  #196 (line in Coconut source)
    assert unIO(PB.parseFromFile(sepBy(anyChar, char(",")), str(path))) == Right(["1", "\xe9"])  #197 (line in Coconut source)
    assert parse(string("ab"), "", b"abc") == Right("ab")  #198 (line in Coconut source)
    path.write_text("12")  #199 (line in Coconut source)
    assert unIO(P2.parseFromFile(P2.many1(P2.digit), str(path))) == Right(["1", "2"])  #200 (line in Coconut source)
    assert P2.pzero is P2.parserZero, _coconut_assert_msg('P2.pzero is P2.parserZero', 'P2.pzero', P2.pzero, 'P2.parserZero', P2.parserZero)  #201 (line in Coconut source)
    assert parse(haskell.parens(haskell.commaSep(haskell.integer)), "", "( 1, 2 {- two -} )") == Right([1, 2])  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_modules)  #194 (line in Coconut source)
