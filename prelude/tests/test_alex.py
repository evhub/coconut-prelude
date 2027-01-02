#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e06b119

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_alex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.Alex, most of which are the tests of Haskell's alex.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Text.Alex import Alex  #11 (line in Coconut source)
from prelude.Text.Alex import AlexEOF  #11 (line in Coconut source)
from prelude.Text.Alex import AlexError  #11 (line in Coconut source)
from prelude.Text.Alex import AlexPosn  #11 (line in Coconut source)
from prelude.Text.Alex import AlexSkip  #11 (line in Coconut source)
from prelude.Text.Alex import AlexToken  #11 (line in Coconut source)
from prelude.Text.Alex import alexError  #11 (line in Coconut source)
from prelude.Text.Alex import alexGScan  #11 (line in Coconut source)
from prelude.Text.Alex import alexGetInput  #11 (line in Coconut source)
from prelude.Text.Alex import alexGetStartCode  #11 (line in Coconut source)
from prelude.Text.Alex import alexGetUserState  #11 (line in Coconut source)
from prelude.Text.Alex import alexMonadScan  #11 (line in Coconut source)
from prelude.Text.Alex import alexMove  #11 (line in Coconut source)
from prelude.Text.Alex import alexScan  #11 (line in Coconut source)
from prelude.Text.Alex import alexScanPosnTokens  #11 (line in Coconut source)
from prelude.Text.Alex import alexScanTokens  #11 (line in Coconut source)
from prelude.Text.Alex import alexScanUser  #11 (line in Coconut source)
from prelude.Text.Alex import alexSetUserState  #11 (line in Coconut source)
from prelude.Text.Alex import alexStart  #11 (line in Coconut source)
from prelude.Text.Alex import alexStartPos  #11 (line in Coconut source)
from prelude.Text.Alex import andBegin  #11 (line in Coconut source)
from prelude.Text.Alex import begin  #11 (line in Coconut source)
from prelude.Text.Alex import lexer  #11 (line in Coconut source)
from prelude.Text.Alex import runAlex  #11 (line in Coconut source)
from prelude.Text.Alex import skip  #11 (line in Coconut source)
from prelude.Text.Alex import state  #11 (line in Coconut source)
from prelude.Text.Alex import token  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import CharSet  #40 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSet  #40 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetComplement  #40 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetMinus  #40 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetRange  #40 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetSingleton  #40 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetUnion  #40 (line in Coconut source)
from prelude.Text.Alex.CharSet import emptyCharSet  #40 (line in Coconut source)
from prelude.Text.Alex.Syntax import nullable  #50 (line in Coconut source)
from prelude.Text.Alex.Syntax import predefined  #50 (line in Coconut source)
from prelude.Text.Alex.Syntax import readMacros  #50 (line in Coconut source)
from prelude.Text.Alex.Syntax import readPattern  #50 (line in Coconut source)
from prelude.Text.Alex.Syntax import shown  #50 (line in Coconut source)
from prelude.tests.helpers import raised  #51 (line in Coconut source)


class Let(_coconut.collections.namedtuple("Let", ('pos',))):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('pos',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class In(_coconut.collections.namedtuple("In", ('pos',))):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('pos',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class Sym(_coconut.collections.namedtuple("Sym", ('pos', 'c'))):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('pos', 'c')  #56 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (pos, c,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class Var(_coconut.collections.namedtuple("Var", ('pos', 'name'))):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('pos', 'name')  #57 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (pos, name,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class Int(_coconut.collections.namedtuple("Int", ('pos', 'n'))):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('pos', 'n')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, n,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)



_MACROS = r"""
    $digit = 0-9            -- digits
    $alpha = [a-zA-Z]       -- alphabetic characters
"""  #64 (line in Coconut source)


def _rules(tok):  #67 (line in Coconut source)
    return [(r"$white+", None),  #68 (line in Coconut source)
        (r'"--".*', None),  #69 (line in Coconut source)
        (r"let", tok(lambda p, _: Let(p))),  #70 (line in Coconut source)
        (r"in", tok(lambda p, _: In(p))),  #71 (line in Coconut source)
        (r"$digit+", tok(lambda p, s: Int(p, int(s)))),  #72 (line in Coconut source)
        (r"[\=\+\-\*\/\(\)]", tok(Sym)),  #73 (line in Coconut source)
        (r"$alpha [$alpha $digit \_ \']*", tok(Var))]  #74 (line in Coconut source)



_TEXT = "  let in 012334\n=+*foo bar__'"  #78 (line in Coconut source)

_TOKENS = [  #80 (line in Coconut source)
    Let(AlexPosn(2, 1, 3)),  #81 (line in Coconut source)
    In(AlexPosn(6, 1, 7)),  #82 (line in Coconut source)
    Int(AlexPosn(9, 1, 10), 12334),  #83 (line in Coconut source)
    Sym(AlexPosn(16, 2, 1), "="),  #84 (line in Coconut source)
    Sym(AlexPosn(17, 2, 2), "+"),  #85 (line in Coconut source)
    Sym(AlexPosn(18, 2, 3), "*"),  #86 (line in Coconut source)
    Var(AlexPosn(19, 2, 4), "foo"),  #87 (line in Coconut source)
    Var(AlexPosn(23, 2, 8), "bar__'")]  #88 (line in Coconut source)


@do  #92 (line in Coconut source)
@_coconut_lazy_annotated  #93 (line in Coconut source)
async def _all_tokens(done=()) -> Alex:  #93 (line in Coconut source)
    """The tokens until the end, which is None."""  #94 (line in Coconut source)
    t = await alexMonadScan  #95 (line in Coconut source)
    return Alex.__pure__(list(done)) if t is None else _all_tokens((*done, t))  #96 (line in Coconut source)



def test_posn_wrapper():  #99 (line in Coconut source)
    lex = lexer(_MACROS, _rules(ident))  #100 (line in Coconut source)
    assert alexScanPosnTokens(lex, _TEXT) == _TOKENS  #101 (line in Coconut source)
    assert (  #102 (line in Coconut source)
        str(raised(lambda: alexScanPosnTokens(lex, "x\n  ?")))  #103 (line in Coconut source)
        == "lexical error at line 2, column 3")  #104 (line in Coconut source)



def test_basic_wrapper():  #108 (line in Coconut source)
    lex = lexer(_MACROS, [  #109 (line in Coconut source)
        *_rules(const(len))[:2],  #110 (line in Coconut source)
        (r"let | in", str.upper),  #111 (line in Coconut source)
        (r"$digit+", int),  #112 (line in Coconut source)
        (r"$alpha+", ident)])  #113 (line in Coconut source)
    assert alexScanTokens(lex, "let letter in 12 -- in\n 3") == [  #115 (line in Coconut source)
        "LET",  #116 (line in Coconut source)
        "letter",  #117 (line in Coconut source)
        "IN",  #118 (line in Coconut source)
        12,  #119 (line in Coconut source)
        3]  #120 (line in Coconut source)
    assert alexScanTokens(lex, "") == []  #122 (line in Coconut source)
    assert str(raised(lambda: alexScanTokens(lex, "a +"))) == "lexical error"  #123 (line in Coconut source)



def test_bytes():  #126 (line in Coconut source)
    lex = lexer("", [(r"[α-ω]+", ident), (r"$white", None), (r"[\xdc80-\xdcff]", ident)])  #127 (line in Coconut source)
    assert alexScanTokens(lex, "αβγ δ".encode("utf-8")) == [  #128 (line in Coconut source)
        "αβγ".encode("utf-8"),  #129 (line in Coconut source)
        "δ".encode("utf-8")]  #130 (line in Coconut source)
    assert alexScanTokens(lex, b"\xff\xce\xb1") == [b"\xff", b"\xce\xb1"]  #132 (line in Coconut source)



def test_gscan_wrapper():  #135 (line in Coconut source)
    def tok(f):  #136 (line in Coconut source)
        return lambda p, _, text, n, go_on, at: [  #136 (line in Coconut source)
            f(p, text[:n]),  #137 (line in Coconut source)
            *go_on((at[0], at[1] + 1))]  #138 (line in Coconut source)


    lex = lexer(_MACROS, _rules(tok))  #141 (line in Coconut source)
    assert alexGScan(lex, lambda _, c, rest, at: [(c, rest, at),], 0, _TEXT) == [  #142 (line in Coconut source)
        *_TOKENS, ("'", "", ("0", 8))]  #143 (line in Coconut source)
    assert alexGScan(lex, lambda p, _, rest, at: [(p, rest),], 0, "x ?!") == [  #145 (line in Coconut source)
        Var(AlexPosn(0, 1, 1), "x"), (AlexPosn(2, 1, 3), "?!")]  #146 (line in Coconut source)



@_coconut_tco  #150 (line in Coconut source)
def _given_pos(action):  #150 (line in Coconut source)
    return _coconut_tail_call_of(token)(lambda before, n: action(before.pos, before.take(n)))  #150 (line in Coconut source)



def test_monad_wrapper():  #153 (line in Coconut source)
    lex = lexer(_MACROS, [  #154 (line in Coconut source)
        (text, None if action is None else _given_pos(action))  #155 (line in Coconut source)
        for text, action in _rules(ident)])  #156 (line in Coconut source)
    assert runAlex(lex, _TEXT, _all_tokens()) == Right(_TOKENS)  #158 (line in Coconut source)
    assert runAlex(lex, "in\n\t ?", _all_tokens()) == Left(  #159 (line in Coconut source)
        "lexical error at line 2, column 10")  #160 (line in Coconut source)



@_coconut_tco  #164 (line in Coconut source)
def _text(before, n):  #164 (line in Coconut source)
    return _coconut_tail_call_of(Alex.__pure__)(before.take(n))  #164 (line in Coconut source)



@_coconut_tco  #167 (line in Coconut source)
def _marked(mark):  #167 (line in Coconut source)
    return _coconut_tail_call_of(token)(lambda before, n: mark + before.take(n))  #167 (line in Coconut source)



_simple = lexer(r"@word = [A-Za-z]+", [  #170 (line in Coconut source)
    (r"$white+", None),  #171 (line in Coconut source)
    *state("0", [  #172 (line in Coconut source)
        (r'"magic"', token(lambda _, _n: "PING!")),  #173 (line in Coconut source)
        (r"^ @word $", _marked("BOTH:")),  #174 (line in Coconut source)
        (r"@word $", _marked("EOL:")),  #175 (line in Coconut source)
        (r"^ @word", _marked("BOL:")),  #176 (line in Coconut source)
        (r"@word", _text),  #177 (line in Coconut source)
        (r"\(", begin("parens"))]),  #178 (line in Coconut source)
    *state("parens", [  #180 (line in Coconut source)
        (r"[A-Za-z]+", token(lambda before, n: before.take(n).upper())),  #181 (line in Coconut source)
        (r"\)", begin("0"))])])  #182 (line in Coconut source)


def test_contexts_and_start_codes():  #187 (line in Coconut source)
    text = "a b c (d e f) magic (magic) eol\nbol \nboth\n"  #188 (line in Coconut source)
    assert runAlex(_simple, text, _all_tokens()) == Right([  #189 (line in Coconut source)
        "BOL:a",  #190 (line in Coconut source)
        "b",  #191 (line in Coconut source)
        "c",  #192 (line in Coconut source)
        "D",  #193 (line in Coconut source)
        "E",  #194 (line in Coconut source)
        "F",  #195 (line in Coconut source)
        "PING!",  #196 (line in Coconut source)
        "MAGIC",  #197 (line in Coconut source)
        "EOL:eol",  #198 (line in Coconut source)
        "BOL:bol",  #199 (line in Coconut source)
        "BOTH:both"])  #200 (line in Coconut source)
    assert runAlex(_simple, ".", _all_tokens()) == Left(  #202 (line in Coconut source)
        "lexical error at line 1, column 1")  #203 (line in Coconut source)



def test_start_codes_by_hand():  #207 (line in Coconut source)
    @do  #208 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Alex": lambda: not TYPE_CHECKING and Alex})  #209 (line in Coconut source)
    async def codes() -> Alex:  #209 (line in Coconut source)
        first = await alexGetStartCode  #210 (line in Coconut source)
        await alexMonadScan  #211 (line in Coconut source)
        second = await alexGetStartCode  #212 (line in Coconut source)
        where_ = await alexGetInput  #213 (line in Coconut source)
        return Alex.__pure__((first, second, where_.pos.column))  #214 (line in Coconut source)


    assert runAlex(_simple, "(a)", codes()) == Right(("0", "parens", 3))  #216 (line in Coconut source)
    lex = lexer("", [  #217 (line in Coconut source)
        (r"a", (andBegin)(_text, "b")),  #218 (line in Coconut source)
        (r"<b> b", (andBegin)(_text, "0")),  #219 (line in Coconut source)
        (r"<b> a", _marked("again "))])  #220 (line in Coconut source)
    assert runAlex(lex, "aba", _all_tokens()) == Right(["a", "b", "a"])  #222 (line in Coconut source)
    assert runAlex(lex, "aab", _all_tokens()) == Right(["a", "a", "b"])  #223 (line in Coconut source)
    assert "state called c" in str(raised(lambda: alexScan(lex, alexStart("a"), "c")))  #224 (line in Coconut source)



def test_null_characters():  #227 (line in Coconut source)
    lex = lexer(r'''
        @null = \0
        $escchars = [abfnrtv\\\"\'&]
        @escape = \\ ($escchars | \0)
        @gap = \\ $white+ \\
        @string = $printable # [\"] | " " | @escape | @gap
        @inComment = ([^\*] | $white)+ | ([\*]+ ([\x00-\xff] # [\/]))
    ''', [  #235 (line in Coconut source)
        (r"$white+", None),  #236 (line in Coconut source)
        (r"<0> @null", token(lambda _, _n: "\0")),  #237 (line in Coconut source)
        (r"<0> [A-Za-z]+", _text),  #238 (line in Coconut source)
        (r'<0> \" @string \"', token(lambda before, n: before.take(n)[1:-1])),  #239 (line in Coconut source)
        (r'<0> "--" @inComment \n', _text)])  #240 (line in Coconut source)
    assert runAlex(lex, 'a\0bb\0ccc\0\0"\\\0"', _all_tokens()) == Right([  #242 (line in Coconut source)
        "a", "\0", "bb", "\0", "ccc", "\0", "\0", "\\\0"])  #243 (line in Coconut source)



@pytest.mark.parametrize("text, found", [  #247 (line in Coconut source)
    ("A.", Right(["PING!", "."])),  #248 (line in Coconut source)
    ("\n", Left("lexical error at line 1, column 1")),  #249 (line in Coconut source)
    ("αω --", Right(["string!", " ", "-", "-"])),  #250 (line in Coconut source)
    ("βΓ", Right(["β", "PING!"]))])  #251 (line in Coconut source)
def test_unicode(text, found):  #253 (line in Coconut source)
    lex = lexer("", state("0", [  #254 (line in Coconut source)
        (r'"αω"', token(lambda _, _n: "string!")),  #255 (line in Coconut source)
        (r"[AΓ]", token(lambda _, _n: "PING!")),  #256 (line in Coconut source)
        (r".", _text)]))  #257 (line in Coconut source)
    assert runAlex(lex, text, _all_tokens()) == found  #259 (line in Coconut source)



def test_every_context():  #262 (line in Coconut source)
    def _coconut_lambda_0(*_):  #263 (line in Coconut source)
        return True  #263 (line in Coconut source)

    tests: T.Any = {"yes": (_coconut_lambda_0)}  #263 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def id_(n):  #264 (line in Coconut source)
        return _coconut_tail_call_of(token)(lambda before, k: (n, before.take(k)))  #264 (line in Coconut source)

    lex = lexer("", [  #265 (line in Coconut source)
        (r"[a-b]+$", id_(0)),  #266 (line in Coconut source)
        (r'[c-d]+/"."', id_(1)),  #267 (line in Coconut source)
        (r"[e-f]+/{yes}", id_(2)),  #268 (line in Coconut source)
        (r"^[g-h]+$", id_(3)),  #269 (line in Coconut source)
        (r'^[i-j]+/"."', id_(4)),  #270 (line in Coconut source)
        (r"^[k-l]+/{yes}", id_(5)),  #271 (line in Coconut source)
        (r"[m-n]+$", id_(6)),  #272 (line in Coconut source)
        (r'[o-p]+/"."', id_(7)),  #273 (line in Coconut source)
        (r"[q-r]+/{yes}", id_(8)),  #274 (line in Coconut source)
        (r"[0-1]^[s-t]+$", id_(9)),  #275 (line in Coconut source)
        (r'[2-3]^[u-v]+/"."', id_(10)),  #276 (line in Coconut source)
        (r"[4-5]^[w-x]+/{yes}", id_(11)),  #277 (line in Coconut source)
        (r"[y-z]+", id_(12)),  #278 (line in Coconut source)
        (r"\.", skip),  #279 (line in Coconut source)
        (r"[ \n\t\r]+", None),  #280 (line in Coconut source)
        (r"[0-9]", None)],  #281 (line in Coconut source)
        **T.cast(T.Any, tests))  #282 (line in Coconut source)
    text = "abab\ndddc.fff\ngh\nijji.\nllmnm\noop.rq0tsst\n3uuvu.5xxw"  #283 (line in Coconut source)
    assert runAlex(lex, text, _all_tokens()) == Right([  #284 (line in Coconut source)
        (0, "abab"),  #285 (line in Coconut source)
        (1, "dddc"),  #286 (line in Coconut source)
        (2, "fff"),  #287 (line in Coconut source)
        (3, "gh"),  #288 (line in Coconut source)
        (4, "ijji"),  #289 (line in Coconut source)
        (5, "ll"),  #290 (line in Coconut source)
        (6, "mnm"),  #291 (line in Coconut source)
        (7, "oop"), (8, "rq"), (9, "tsst"), (10, "uuvu"), (11, "xxw")])  #292 (line in Coconut source)



def test_scanning_by_hand():  #296 (line in Coconut source)
    lex = lexer("$digit = 0-9", [  #297 (line in Coconut source)
        (r"5 / {magic}", "five"),  #298 (line in Coconut source)
        (r"$digit", "digit"),  #299 (line in Coconut source)
        (r"[a-z]+", "word"),  #300 (line in Coconut source)
        (r"\ ", None)],  #301 (line in Coconut source)
        magic=lambda user, before, n, after: user == "magic" and before.take(n) == "5" and after.previous == "5")  #302 (line in Coconut source)

    @_coconut_tco  #304 (line in Coconut source)
    def run(user, before):  #304 (line in Coconut source)
        while True:  #304 (line in Coconut source)
            _coconut_case_match_to_0 = alexScanUser(lex, user, before)  #305 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #306 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AlexEOF if TYPE_CHECKING or _coconut_type(AlexEOF) is _coconut_type else _coconut_checkable(AlexEOF)):  #306 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, AlexEOF, 'AlexEOF', 0)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #306 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #306 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #306 (line in Coconut source)
                return []  #306 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #307 (line in Coconut source)
                if TYPE_CHECKING:  #307 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, AlexError if TYPE_CHECKING or _coconut_type(AlexError) is _coconut_type else _coconut_checkable(AlexError)):  #307 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, AlexError, 'AlexError', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #307 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #307 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #307 (line in Coconut source)
                    return ["error",]  #307 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #308 (line in Coconut source)
                if TYPE_CHECKING:  #308 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #308 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #308 (line in Coconut source)
                    after = _coconut.unmatched  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, AlexSkip if TYPE_CHECKING or _coconut_type(AlexSkip) is _coconut_type else _coconut_checkable(AlexSkip)):  #308 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, AlexSkip, 'AlexSkip', 2)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[1] == 1):  #308 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_2[0]  #308 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #308 (line in Coconut source)
                if _coconut_case_match_check_0:  #308 (line in Coconut source)
                    after = _coconut_match_set_name_after  #308 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #308 (line in Coconut source)
                    try:  #308 (line in Coconut source)
                        _coconut_tre_check_0 = run is _coconut_recursive_func_0  #308 (line in Coconut source)
                    except _coconut.NameError:  #308 (line in Coconut source)
                        _coconut_tre_check_0 = False  #308 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #308 (line in Coconut source)
                        (user, before,) = (user, after,)  #308 (line in Coconut source)
                        continue  #308 (line in Coconut source)
                    else:  #308 (line in Coconut source)
                        return _coconut_tail_call_of(run)(user, after)  #308 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #309 (line in Coconut source)
                if TYPE_CHECKING:  #309 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #309 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #309 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #309 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut.unmatched  #309 (line in Coconut source)
                    after = _coconut.unmatched  #309 (line in Coconut source)
                    n = _coconut.unmatched  #309 (line in Coconut source)
                    kind = _coconut.unmatched  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, AlexToken if TYPE_CHECKING or _coconut_type(AlexToken) is _coconut_type else _coconut_checkable(AlexToken)):  #309 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, AlexToken, 'AlexToken', 3)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_3[0]  #309 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[1]  #309 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_3[2]  #309 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #309 (line in Coconut source)
                if _coconut_case_match_check_0:  #309 (line in Coconut source)
                    after = _coconut_match_set_name_after  #309 (line in Coconut source)
                    n = _coconut_match_set_name_n  #309 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #309 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #309 (line in Coconut source)
                    return [(kind, before.take(n)), *run(user, after)]  #309 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                other = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #310 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(AlexEOF, 0)[0] or AlexEOF, _coconut.unhandled_data_type(AlexError, 1)[0] or AlexError, _coconut.unhandled_data_type(AlexToken, 3)[0] or AlexToken))  #310 (line in Coconut source)
            other = _coconut_case_match_to_0  #310 (line in Coconut source)
            return [other,]  #310 (line in Coconut source)
            return None  #304 (line in Coconut source)

    _coconut_recursive_func_0 = run  #304 (line in Coconut source)


    assert run("magic", alexStart("5 xy!")) == [("five", "5"), ("word", "xy"), "error"]  #312 (line in Coconut source)
    assert run("", alexStart("5 xy")) == [("digit", "5"), ("word", "xy")]  #313 (line in Coconut source)



@do  #316 (line in Coconut source)
@_coconut_lazy_annotated  #317 (line in Coconut source)
async def _nested(change, _before, _n) -> Alex:  #317 (line in Coconut source)
    depth = await alexGetUserState  #318 (line in Coconut source)
    await alexSetUserState(depth + change)  #319 (line in Coconut source)
    return Alex.__pure__(depth) if depth + change >= 0 else alexError("too many )")  #320 (line in Coconut source)



def test_user_state():  #323 (line in Coconut source)
    lex = lexer("", [(r"\(", _coconut_partial(_nested, 1)), (r"\)", _coconut_partial(_nested, -1))])  #324 (line in Coconut source)
    assert runAlex(lex, "(())", _all_tokens(), user=0) == Right([0, 1, 2, 1])  #325 (line in Coconut source)
    assert runAlex(lex, "())", _all_tokens(), user=0) == Left("too many )")  #326 (line in Coconut source)
    assert runAlex(lex, "", alexMonadScan, eof=alexError("the end")) == Left("the end")  #327 (line in Coconut source)



def test_the_longest_match():  #330 (line in Coconut source)
    lex: T.Any = lexer(  #331 (line in Coconut source)
        "", [  #332 (line in Coconut source)
            (r"a", const(1)),  #334 (line in Coconut source)
            (r"a b c d", const(2)),  #335 (line in Coconut source)
            (r"a b", const(3)),  #336 (line in Coconut source)
            (r"[bcd]", ident)])  #337 (line in Coconut source)
    assert alexScanTokens(lex, "abcabcdab") == [3, "c", 2, 3]  #340 (line in Coconut source)



@pytest.mark.parametrize("pattern, yes, no", [  #343 (line in Coconut source)
    (r"a{14,14}", ["a" * 14,], ["a" * 13, "a" * 15]),  #344 (line in Coconut source)
    (r"a{2}", ["aa",], ["a", "aaa"]),  #345 (line in Coconut source)
    (r"a{2,}", ["aa", "aaaaa"], ["a",]),  #346 (line in Coconut source)
    (r"a{1,3} b", ["ab", "aab", "aaab"], ["b", "aaaab"]),  #347 (line in Coconut source)
    (r"(a|b c)* d?", ["", "a", "abcad", "d"], ["abd", "b", "dd"]),  #348 (line in Coconut source)
    (r'"a b"+', ["a b", "a ba b"], ["ab",]),  #349 (line in Coconut source)
    (r"~a", ["b", "é"], ["a", "\n"]),  #350 (line in Coconut source)
    (r"[^a-z\n]", ["A",], ["b", "\n"]),  #351 (line in Coconut source)
    (r"$printable # [a-z]", ["A", "\u4e00"], ["b",]),  #352 (line in Coconut source)
    (r"[a-z] # [aeiou] # x", ["b",], ["a", "x"]),  #353 (line in Coconut source)
    (r"\x41 \66 \o103 \n \.", ["ABC\n.",], ["ABC",]),  #354 (line in Coconut source)
    (r"() | x", ["", "x"], ["y",]),  #355 (line in Coconut source)
    (r". -- anything", ["x",], ["\n",])])  #356 (line in Coconut source)
def test_patterns(pattern, yes, no):  #358 (line in Coconut source)
    lex = lexer("", [(pattern, ident),])  #359 (line in Coconut source)

    def whole(s):  #361 (line in Coconut source)
        _coconut_case_match_to_1 = alexScan(lex, alexStart(s))  #362 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #363 (line in Coconut source)
        if TYPE_CHECKING:  #363 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #363 (line in Coconut source)
            n = _coconut.unmatched  #363 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AlexToken if TYPE_CHECKING or _coconut_type(AlexToken) is _coconut_type else _coconut_checkable(AlexToken)):  #363 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, AlexToken, 'AlexToken', 3)  # type: _coconut_matched_fields  #363 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #363 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_4[1]  #363 (line in Coconut source)
                _coconut_case_match_check_1 = True  #363 (line in Coconut source)
        if _coconut_case_match_check_1:  #363 (line in Coconut source)
            n = _coconut_match_set_name_n  #363 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #363 (line in Coconut source)
            return n == len(s)  #363 (line in Coconut source)
        return False  #364 (line in Coconut source)


    assert [whole(s) for s in yes] == [True,] * len(yes)  #366 (line in Coconut source)
    assert [whole(s) for s in no] == [False,] * len(no)  #367 (line in Coconut source)



def test_the_fewest_states():  #370 (line in Coconut source)
    assert len(lexer("", [(r"(a|b)* a b b", ident),]).dfa.states) == 4  #371 (line in Coconut source)
    assert len(lexer("", [(r"a c | b c", ident),]).dfa.states) == 3  #372 (line in Coconut source)



def test_mistakes():  #375 (line in Coconut source)
    assert "unknown set macro: nope" in str(raised(lambda: lexer("", [("$nope", ident),])))  #376 (line in Coconut source)
    assert "unknown regex macro: nope" in str(  #377 (line in Coconut source)
        raised(lambda: lexer("", [("@nope", ident),])))  #378 (line in Coconut source)
    assert "1:3" in str(raised(lambda: lexer("", [("a )", ident),])))  #380 (line in Coconut source)
    assert "a function for no" in str(raised(lambda: lexer("", [("a / {no}", ident),])))  #381 (line in Coconut source)
    lex = lexer("", [(r"a*", ident), (r"()", ident)])  #382 (line in Coconut source)
    assert lex.warnings == ["Regular expression [..]* matches the empty string.",]  #383 (line in Coconut source)
    assert "matches nothing at all at line 1, column 2" in str(  #384 (line in Coconut source)
        raised(lambda: alexScanTokens(lex, "ab")))  #385 (line in Coconut source)
    assert repr(lex).startswith("<Lexer with 2 rules")  #387 (line in Coconut source)



def test_positions():  #390 (line in Coconut source)
    assert alexStartPos == AlexPosn(0, 1, 1)  #391 (line in Coconut source)
    assert alexMove(alexStartPos, "ab\tc") == AlexPosn(4, 1, 10)  #392 (line in Coconut source)
    assert alexMove(alexStartPos, "ab\tc", tab=4) == AlexPosn(4, 1, 6)  #393 (line in Coconut source)
    assert alexMove(AlexPosn(5, 2, 3), "ab\n\n c") == AlexPosn(11, 4, 3)  #394 (line in Coconut source)
    assert alexStartPos < alexMove(alexStartPos, "a")  #395 (line in Coconut source)



def test_sets():  #398 (line in Coconut source)
    letters = charSetRange("a", "z")  #399 (line in Coconut source)
    assert charSet("cab") == charSetRange("a", "c") == CharSet(((97, 99),))  #400 (line in Coconut source)
    assert charSetMinus(letters, charSet("bz")) == charSetUnion(  #401 (line in Coconut source)
        charSetSingleton("a"), charSetRange("c", "y"))  #402 (line in Coconut source)
    assert charSetComplement(charSetComplement(letters)) == letters  #404 (line in Coconut source)
    assert charSetComplement(emptyCharSet) - letters == charSetComplement(letters)  #405 (line in Coconut source)
    assert charSetRange("b", "a") == emptyCharSet  #406 (line in Coconut source)
    assert "q" in letters and "Q" not in letters  #407 (line in Coconut source)
    assert "Q" in letters | charSetSingleton("Q")  #408 (line in Coconut source)



def test_syntax():  #411 (line in Coconut source)
    macros = readMacros(r"$a = [x y] @b = $a+ | z $c = $a # x")  #412 (line in Coconut source)
    assert macros.sets["c"] == charSetSingleton("y")  #413 (line in Coconut source)
    p = readPattern(macros, r"<one, two> @b (q r)?")  #414 (line in Coconut source)
    assert p.startCodes == ["one", "two"]  #415 (line in Coconut source)
    assert shown(p.pattern) == "[..]+|[..][..][..]?"  #416 (line in Coconut source)
    assert not nullable(p.pattern)  #417 (line in Coconut source)
    assert nullable(readPattern(predefined, "a* b?").pattern)  #418 (line in Coconut source)
