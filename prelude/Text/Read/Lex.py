#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x444865b8

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Text/Read/Lex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Read.Lex: the lexer that Read instances use, as ReadP parsers of
Haskell tokens.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



from fractions import Fraction as _Fraction  #6 (line in Coconut source)

import prelude.base.read as _R  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #10 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readS_to_P  #10 (line in Coconut source)
import prelude.Numeric as _N  #11 (line in Coconut source)


class _coconut_union_Lexeme(_coconut.union_base):  #14 (line in Coconut source)
    """
    data Lexeme = Char Char | String String | Punc String | Ident String
                | Symbol String | Number Number | EOF
    -- a Haskell token: a Char or String literal (holding its value),
    --  punctuation or a reserved operator, an identifier, an operator
    --  symbol, a number (holding an int or a float), or the end of input
    """  #21 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Char], _coconut.typing.Type[String], _coconut.typing.Type[Punc], _coconut.typing.Type[Ident], _coconut.typing.Type[Symbol], _coconut.typing.Type[Number], _coconut.typing.Type[EOF]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lexeme]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('Char', 'String', 'Punc', 'Ident', 'Symbol', 'Number', 'EOF')  #14 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Lexeme'))(_coconut_union_Lexeme)  #14 (line in Coconut source)
class Char(_coconut_union_Lexeme, _coconut.typing.NamedTuple("Char", [("c", 'str')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('c',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        c: str  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c',))  #22 (line in Coconut source)
class String(_coconut_union_Lexeme, _coconut.typing.NamedTuple("String", [("s", 'str')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('s',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        s: str  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (s,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('s',))  #23 (line in Coconut source)
class Punc(_coconut_union_Lexeme, _coconut.typing.NamedTuple("Punc", [("p", 'str')]), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('p',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        p: str  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p',))  #24 (line in Coconut source)
class Ident(_coconut_union_Lexeme, _coconut.typing.NamedTuple("Ident", [("name", 'str')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('name',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        name: str  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #25 (line in Coconut source)
class Symbol(_coconut_union_Lexeme, _coconut.typing.NamedTuple("Symbol", [("sym", 'str')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('sym',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        sym: str  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sym,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sym',))  #26 (line in Coconut source)
class Number(_coconut_union_Lexeme, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float]')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('n',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #27 (line in Coconut source)
class EOF(_coconut_union_Lexeme, _coconut.collections.namedtuple("EOF", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)



if TYPE_CHECKING:  #14 (line in Coconut source)
    Lexeme = Char | String | Punc | Ident | Symbol | Number | EOF  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_Lexeme.__union_variants__ = (Char, String, Punc, Ident, Symbol, Number, EOF)  #14 (line in Coconut source)
    _coconut_union_Lexeme.__union__ = _coconut_union_Lexeme  #14 (line in Coconut source)
    Lexeme = _coconut_union_Lexeme  #14 (line in Coconut source)

_punctuation = frozenset(",;()[]{}`")  #31 (line in Coconut source)
_reserved_ops = frozenset(["..", "::", "=", "\\", "|", "<-", "->", "@", "~", "=>"])  #32 (line in Coconut source)


def isSymbolChar(c: str) -> bool:  #35 (line in Coconut source)
    """
    isSymbolChar :: Char -> Bool
    """  #38 (line in Coconut source)
    return c in _R._symbol_chars  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymbolChar)  #35 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    def _lexeme(token: str) -> Lexeme:  #42 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'Lexeme'})  #42 (line in Coconut source)
    def _lexeme(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #42 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
        if TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #42 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                if _coconut_match_args[0] == "":  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)

            if _coconut_match_check_0:  #44 (line in Coconut source)

                    return EOF()  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                token = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #45 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, _coconut.str)) and (_coconut.len(_coconut_match_temp_0) >= 1) and (_coconut_match_temp_0.startswith("'")):  #45 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_0  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0[1:]  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #45 (line in Coconut source)
                    token = _coconut_match_set_name_token  #45 (line in Coconut source)

            if _coconut_match_check_0:  #45 (line in Coconut source)

                    return Char(_R.read(token))  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                token = _coconut_sentinel  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #46 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_2, _coconut.str)) and (_coconut.len(_coconut_match_temp_2) >= 1) and (_coconut_match_temp_2.startswith('"')):  #46 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_2  #46 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[1:]  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #46 (line in Coconut source)
                    token = _coconut_match_set_name_token  #46 (line in Coconut source)

            if _coconut_match_check_0:  #46 (line in Coconut source)

                    return String(_R.read(token))  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                token = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #47 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_4  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #47 (line in Coconut source)
                    token = _coconut_match_set_name_token  #47 (line in Coconut source)
            if _coconut_match_check_0 and not (token[0].isdigit()):  #47 (line in Coconut source)
                _coconut_match_check_0 = False  #47 (line in Coconut source)

            if _coconut_match_check_0:  #47 (line in Coconut source)

                    if TYPE_CHECKING:  #47 (line in Coconut source)
                        assert token[0].isdigit()  #47 (line in Coconut source)
                    return Number(_R.read(token))  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                token = _coconut_sentinel  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #48 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_5  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #48 (line in Coconut source)
                    token = _coconut_match_set_name_token  #48 (line in Coconut source)
            if _coconut_match_check_0 and not (token in _punctuation or token in _reserved_ops):  #48 (line in Coconut source)
                _coconut_match_check_0 = False  #48 (line in Coconut source)

            if _coconut_match_check_0:  #48 (line in Coconut source)

                    if TYPE_CHECKING:  #48 (line in Coconut source)
                        assert token in _punctuation or token in _reserved_ops  #48 (line in Coconut source)
                    return Punc(token)  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                token = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #49 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_6  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #49 (line in Coconut source)
                    token = _coconut_match_set_name_token  #49 (line in Coconut source)
            if _coconut_match_check_0 and not (isSymbolChar(token[0])):  #49 (line in Coconut source)
                _coconut_match_check_0 = False  #49 (line in Coconut source)

            if _coconut_match_check_0:  #49 (line in Coconut source)

                    if TYPE_CHECKING:  #49 (line in Coconut source)
                        assert isSymbolChar(token[0])  #49 (line in Coconut source)
                    return Symbol(token)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                token = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #50 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_7  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #50 (line in Coconut source)
                    token = _coconut_match_set_name_token  #50 (line in Coconut source)

            if _coconut_match_check_0:  #50 (line in Coconut source)

                    return Ident(token)  #50 (line in Coconut source)


#: lex :: ReadP Lexeme
#: -- skips whitespace, then reads one token

        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lexeme:', _coconut_match_args)  #42 (line in Coconut source)




lex: ReadP = readS_to_P(lambda s: [(_lexeme(token), rest) for token, rest in _R.lex(s)])  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

#: hsLex :: ReadP String
#: -- skips whitespace, then reads one token as a String
hsLex: ReadP[str] = readS_to_P(_R.lex)  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def expect(lexeme: Lexeme) -> ReadP[Unit]:  #62 (line in Coconut source)
    """
    expect :: Lexeme -> ReadP ()
    -- succeeds (consuming it) if the next token is lexeme
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [((), j) for token, j in lex.run(s, i) if token == lexeme])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expect)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def numberToInteger(n: Number) -> Maybe[int]:  #70 (line in Coconut source)
    """
    numberToInteger :: Number -> Maybe Integer
    -- Just the value of a Number written without a fraction or exponent
    """  #74 (line in Coconut source)
    if (isinstance)(n.n, int):  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n.n)  #75 (line in Coconut source)
    return nothing  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberToInteger)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def numberToRational(n: Number) -> _Fraction:  #78 (line in Coconut source)
    """
    numberToRational :: Number -> Rational
    -- the exact value of the decimal (1.1 is 11 % 10, not the float's
    --  binary value)
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(repr(n.n))  #84 (line in Coconut source)


#: readIntP, readOctP, readDecP, readHexP :: ReadP Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberToRational)  #78 (line in Coconut source)


readOctP: ReadP = readS_to_P(_N.readOct)  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
readDecP: ReadP = readS_to_P(_N.readDec)  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
readHexP: ReadP = readS_to_P(_N.readHex)  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
readBinP: ReadP = readS_to_P(_N.readBin)  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def readIntP(base: int, is_digit: _coconut.typing.Callable[[str], bool], digit_value: _coconut.typing.Callable[[str], int]) -> ReadP:  #94 (line in Coconut source)
    """
    readIntP :: Num a => a -> (Char -> Bool) -> (Char -> Int) -> ReadP a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(readS_to_P)(_coconut_partial(_N.readInt, base, is_digit, digit_value))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readIntP)  #94 (line in Coconut source)


def numberToFixed(base: int, n: Number) -> Maybe[(_coconut.typing.Tuple[int, int])]:  #101 (line in Coconut source)
    """
    numberToFixed :: Integer -> Number -> Maybe (Integer, Integer)
    -- the integer part of n, and its first base decimal places as an
    --  integer (Nothing if it was written with an exponent, as 1.5e30 is)
    """  #106 (line in Coconut source)
    _coconut_where_whole_0, _coconut_where___0, _coconut_where_frac_0 = repr(n.n).partition(".")  #108 (line in Coconut source)


    return nothing if "e" in repr(n.n) else Just((int(_coconut_where_whole_0), int(_coconut_where_frac_0[:base].ljust(base, "0") or "0")))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberToFixed)  #101 (line in Coconut source)


def numberToRangedRational(exponents: (_coconut.typing.Tuple[int, int]), n: Number) -> Maybe[_Fraction]:  #111 (line in Coconut source)
    """
    numberToRangedRational :: (Int, Int) -> Number -> Maybe Rational
    -- numberToRational, or Nothing if n's power of 10 isn't in the range
    """  #115 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = exponents  #117 (line in Coconut source)
    _coconut_where_value_0 = numberToRational(n)  #118 (line in Coconut source)
    _coconut_where_exponent_0 = len(str(abs(int(_coconut_where_value_0)))) if abs(_coconut_where_value_0) >= 1 else -len(str(int(1 / abs(_coconut_where_value_0)))) + 1 if _coconut_where_value_0 else 0  #119 (line in Coconut source)


#: lexChar :: ReadP Lexeme
#: -- one character, perhaps escaped, as it's written in a string
    return Just(_coconut_where_value_0) if _coconut_where_value_0 == 0 or _coconut_where_low_0 <= _coconut_where_exponent_0 <= _coconut_where_high_0 else nothing  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberToRangedRational)  #111 (line in Coconut source)


lexChar: ReadP[Lexeme] = readS_to_P(lambda s: [(Char(c), rest) for c, rest in _R.readLitChar(s)])  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


__all__ = ["Lexeme", "Char", "String", "Punc", "Ident", "Symbol", "Number", "EOF", "isSymbolChar", "lex", "hsLex", "expect", "numberToInteger", "numberToRational", "readIntP", "readOctP", "readDecP", "readHexP", "readBinP", "numberToFixed", "numberToRangedRational", "lexChar"]  #127 (line in Coconut source)
