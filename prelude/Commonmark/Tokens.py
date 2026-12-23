#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x27a06f41

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Commonmark/Tokens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Tokens: a document as a list of tokens, each of which knows where
it is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)
import unicodedata as _unicodedata  #8 (line in Coconut source)

from prelude.base.types import Ord  #10 (line in Coconut source)
from prelude.base.types import Ordering  #10 (line in Coconut source)
from prelude.base.types import compare  #10 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #11 (line in Coconut source)
from prelude.Text.Parsec import newPos  #11 (line in Coconut source)
from prelude.util import deriving  #12 (line in Coconut source)


class _coconut_union_TokType(_coconut.union_base):  #15 (line in Coconut source)
    """
    data TokType = Spaces | UnicodeSpace | LineEnd | WordChars | Symbol Char
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Spaces], _coconut.typing.Type[UnicodeSpace], _coconut.typing.Type[LineEnd], _coconut.typing.Type[WordChars], _coconut.typing.Type[Symbol]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TokType]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Spaces', 'UnicodeSpace', 'LineEnd', 'WordChars', 'Symbol')  #15 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TokType'))(_coconut_union_TokType)  #15 (line in Coconut source)
class Spaces(_coconut_union_TokType, _coconut.collections.namedtuple("Spaces", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class UnicodeSpace(_coconut_union_TokType, _coconut.collections.namedtuple("UnicodeSpace", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class LineEnd(_coconut_union_TokType, _coconut.collections.namedtuple("LineEnd", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class WordChars(_coconut_union_TokType, _coconut.collections.namedtuple("WordChars", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class Symbol(_coconut_union_TokType, _coconut.typing.NamedTuple("Symbol", [("char", 'str')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('char',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        char: str  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char',))  #23 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    TokType = Spaces | UnicodeSpace | LineEnd | WordChars | Symbol  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_TokType.__union_variants__ = (Spaces, UnicodeSpace, LineEnd, WordChars, Symbol)  #15 (line in Coconut source)
    _coconut_union_TokType.__union__ = _coconut_union_TokType  #15 (line in Coconut source)
    TokType = _coconut_union_TokType  #15 (line in Coconut source)

deriving(Ord)(TokType)  #26 (line in Coconut source)


class Tok(_coconut.typing.NamedTuple("Tok", [("tokType", 'TokType'), ("tokPos", 'SourcePos'), ("tokContents", 'str')])):  #29 (line in Coconut source)
    """
    data Tok = Tok { tokType :: TokType, tokPos :: SourcePos, tokContents :: Text }
    """  #32 (line in Coconut source)


    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('tokType', 'tokPos', 'tokContents')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        tokType: TokType  #29 (line in Coconut source)
        tokPos: SourcePos  #29 (line in Coconut source)
        tokContents: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tokType, tokPos, tokContents,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tokType', 'tokPos', 'tokContents'))  #29 (line in Coconut source)

@_coconut_tco  #35 (line in Coconut source)
def _token_regex(text: str) -> _re.Pattern[str]:  #35 (line in Coconut source)
# (words have letters, digits, and marks, which Python's \w leaves out)
    marks = "".join(sorted((c for c in set(text) if c > "\x7f" and _unicodedata.category(c).startswith("M"))))  #37 (line in Coconut source)
    word = f"(?:[^\\W_]|[{marks}])+" if marks else r"[^\W_]+"  #38 (line in Coconut source)
    return _coconut_tail_call_of(_re.compile)(fr"(?P<word>{word})|(?P<spaces> +|\t)|(?P<end>\r\n?|\n)|(?P<other>.)", _re.DOTALL)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_regex)  #35 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    def _tok(kind: str, pos: SourcePos, text: str) -> Tok:  #42 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_match_params('1 kind, pos, text', {"kind": 'str', "pos": 'SourcePos', "text": 'str', "return": 'Tok'})  #42 (line in Coconut source)
    def _tok(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        if TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #42 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #44 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #44 (line in Coconut source)
                pos = _coconut_sentinel  #44 (line in Coconut source)
                text = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                if _coconut_match_args[0] == "word":  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #44 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_0  #44 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_1  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #44 (line in Coconut source)
                text = _coconut_match_set_name_text  #44 (line in Coconut source)

                return Tok(WordChars(), pos, text)  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #45 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #45 (line in Coconut source)
                pos = _coconut_sentinel  #45 (line in Coconut source)
                text = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                if _coconut_match_args[0] == "spaces":  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #45 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_2  #45 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_3  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #45 (line in Coconut source)
                text = _coconut_match_set_name_text  #45 (line in Coconut source)

                return Tok(Spaces(), pos, text)  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #46 (line in Coconut source)
                pos = _coconut_sentinel  #46 (line in Coconut source)
                text = _coconut_sentinel  #46 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                if _coconut_match_args[0] == "end":  #46 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #46 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_4  #46 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_5  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #46 (line in Coconut source)
                text = _coconut_match_set_name_text  #46 (line in Coconut source)

                return Tok(LineEnd(), pos, text)  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #47 (line in Coconut source)
                pos = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pos" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                if _coconut_match_args[2] == "\0":  #47 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[1]  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #47 (line in Coconut source)

                return Tok(Symbol("\ufffd"), pos, "\ufffd")  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #48 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #48 (line in Coconut source)
                pos = _coconut_sentinel  #48 (line in Coconut source)
                c = _coconut_sentinel  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #48 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #48 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_6  #48 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_7  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #48 (line in Coconut source)
                c = _coconut_match_set_name_c  #48 (line in Coconut source)
                if c.isspace():  #48 (line in Coconut source)

                    return Tok(UnicodeSpace(), pos, c)  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut_match_check_0 = False  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #49 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #49 (line in Coconut source)
                pos = _coconut_sentinel  #49 (line in Coconut source)
                c = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #49 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #49 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_8  #49 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_9  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #49 (line in Coconut source)
                c = _coconut_match_set_name_c  #49 (line in Coconut source)

                return Tok(Symbol(c), pos, c)  #49 (line in Coconut source)



        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tok:', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




@_coconut_tco  #52 (line in Coconut source)
def _after(pos: SourcePos, kind: str, text: str) -> SourcePos:  #52 (line in Coconut source)
    if kind == "end":  #53 (line in Coconut source)
        return _coconut_tail_call_of(newPos)(pos.sourceName, pos.sourceLine + 1, 1)  #53 (line in Coconut source)
    if text == "\t":  #55 (line in Coconut source)
        return _coconut_tail_call_of(newPos)(pos.sourceName, pos.sourceLine, pos.sourceColumn + 4 - (pos.sourceColumn - 1) % 4)  #55 (line in Coconut source)
    return _coconut_tail_call_of(newPos)(pos.sourceName, pos.sourceLine, pos.sourceColumn + len(text))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #52 (line in Coconut source)


def tokenize(name: str, text: str) -> T.List[Tok]:  #60 (line in Coconut source)
    """
    tokenize :: String -> Text -> [Tok]
    -- the tokens of text, whose positions say that it's in name. The last one
    --  is always the end of a line. (The text is put into Unicode's NFC form)
    """  #65 (line in Coconut source)
    normal = text if text.isascii() else _unicodedata.normalize("NFC", text)  #66 (line in Coconut source)
    pieces = [(("" if (__coconut_none_coalesce_0__ := m.lastgroup) is None else __coconut_none_coalesce_0__), m[0]) for m in _token_regex(normal).finditer(normal)]  #67 (line in Coconut source)
    positions = list(scan(lambda pos, piece: _after(pos, *piece), pieces, newPos(name, 1, 1)))  #68 (line in Coconut source)
    end = positions[-1]  #69 (line in Coconut source)
    toks = [_tok(kind, pos, piece) for (kind, piece), pos in zip(pieces, positions)]  #70 (line in Coconut source)
    return toks if end.sourceColumn == 1 else [*toks, Tok(LineEnd(), end, "")]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenize)  #60 (line in Coconut source)


def untokenize(toks: _coconut.typing.Iterable[Tok]) -> str:  #74 (line in Coconut source)
    """
    untokenize :: [Tok] -> Text
    """  #77 (line in Coconut source)
    return "".join(map(((lambda _coconut_obj: _coconut_obj.tokContents) if TYPE_CHECKING else _coconut.operator.attrgetter("tokContents")), toks))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untokenize)  #74 (line in Coconut source)


def _key(pos: SourcePos) -> (_coconut.typing.Tuple[int, int, str]):  #81 (line in Coconut source)
    return (pos.sourceLine, pos.sourceColumn, pos.sourceName)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #81 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def comparePos(a: SourcePos, b: SourcePos) -> Ordering:  #84 (line in Coconut source)
    """
    comparePos :: SourcePos -> SourcePos -> Ordering
    -- by line and column first
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_key(a), _key(b))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparePos)  #84 (line in Coconut source)


def posLT(a: SourcePos, b: SourcePos) -> bool:  #92 (line in Coconut source)
    """
    posLT :: SourcePos -> SourcePos -> Bool
    """  #95 (line in Coconut source)
    return _key(a) < _key(b)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posLT)  #92 (line in Coconut source)


def posLE(a: SourcePos, b: SourcePos) -> bool:  #99 (line in Coconut source)
    """
    posLE :: SourcePos -> SourcePos -> Bool
    """  #102 (line in Coconut source)
    return _key(a) <= _key(b)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posLE)  #99 (line in Coconut source)


def posEq(a: SourcePos, b: SourcePos) -> bool:  #106 (line in Coconut source)
    """
    posEq :: SourcePos -> SourcePos -> Bool
    """  #109 (line in Coconut source)
    return _key(a) == _key(b)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posEq)  #106 (line in Coconut source)


__all__ = [  #113 (line in Coconut source)
    "TokType",  #114 (line in Coconut source)
    "Tok",  #115 (line in Coconut source)
    "tokenize",  #116 (line in Coconut source)
    "untokenize",  #117 (line in Coconut source)
    "comparePos",  #118 (line in Coconut source)
    "posLT",  #119 (line in Coconut source)
    "posLE",  #120 (line in Coconut source)
    "posEq",  #121 (line in Coconut source)
    "Spaces",  #122 (line in Coconut source)
    "UnicodeSpace",  #123 (line in Coconut source)
    "LineEnd",  #124 (line in Coconut source)
    "WordChars",  #125 (line in Coconut source)
    "Symbol"]  #126 (line in Coconut source)
