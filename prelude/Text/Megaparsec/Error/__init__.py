#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd673147c

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Text/Megaparsec/Error/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Error: parse errors, and how they're shown. str(bundle)
gives the message that's meant for people (errorBundlePretty):

    settings.conf:3:9:
      |
    3 | port = 80a
      |         ^
    unexpected 'a'
    expecting digit or end of line
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.instances import overloaded  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import Ordering  #16 (line in Coconut source)
from prelude.base.types import LT  #16 (line in Coconut source)
from prelude.base.types import EQ  #16 (line in Coconut source)
from prelude.base.types import GT  #16 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import SourcePos  #18 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import Pos  #18 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import sourcePosPretty  #18 (line in Coconut source)
from prelude.Text.Megaparsec.State import PosState  #19 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import showTokens  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import tokensLength  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _source  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _pos_state  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _moves  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _line_at  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import stringLength  #21 (line in Coconut source)


class _coconut_union_ErrorItem(_coconut.union_base):  #24 (line in Coconut source)
    """
    data ErrorItem t = Tokens (NonEmpty t) | Label (NonEmpty Char) | EndOfInput
    -- something that was found or expected; the tokens are a str or bytes if
    --  that's what was being parsed, and otherwise a tuple
    """  #29 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Tokens], _coconut.typing.Type[Label], _coconut.typing.Type[EndOfInput]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ErrorItem]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Tokens', 'Label', 'EndOfInput')  #24 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ErrorItem'))(_coconut_union_ErrorItem)  #24 (line in Coconut source)
class Tokens(_coconut_union_ErrorItem, _coconut.typing.NamedTuple("Tokens", [("tokens", 'T.Any')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('tokens',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        tokens: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tokens,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tokens',))  #30 (line in Coconut source)
class Label(_coconut_union_ErrorItem, _coconut.typing.NamedTuple("Label", [("label", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('label',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        label: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #31 (line in Coconut source)
class EndOfInput(_coconut_union_ErrorItem, _coconut.collections.namedtuple("EndOfInput", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    ErrorItem = Tokens | Label | EndOfInput  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_ErrorItem.__union_variants__ = (Tokens, Label, EndOfInput)  #24 (line in Coconut source)
    _coconut_union_ErrorItem.__union__ = _coconut_union_ErrorItem  #24 (line in Coconut source)
    ErrorItem = _coconut_union_ErrorItem  #24 (line in Coconut source)

class _coconut_union_ErrorFancy(_coconut.union_base):  #35 (line in Coconut source)
    """
    data ErrorFancy e = ErrorFail String                     -- fail was used
                      | ErrorIndentation Ordering Pos Pos    -- how it should compare, to what, and what it was
                      | ErrorCustom e
    """  #40 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ErrorFail], _coconut.typing.Type[ErrorIndentation], _coconut.typing.Type[ErrorCustom]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ErrorFancy]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('ErrorFail', 'ErrorIndentation', 'ErrorCustom')  #35 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ErrorFancy'))(_coconut_union_ErrorFancy)  #35 (line in Coconut source)
class ErrorFail(_coconut_union_ErrorFancy, _coconut.typing.NamedTuple("ErrorFail", [("message", 'str')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('message',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        message: str  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #41 (line in Coconut source)
class ErrorIndentation(_coconut_union_ErrorFancy, _coconut.typing.NamedTuple("ErrorIndentation", [("ordering", 'Ordering'), ("reference", 'Pos'), ("actual", 'Pos')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('ordering', 'reference', 'actual')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        ordering: Ordering  #42 (line in Coconut source)
        reference: Pos  #42 (line in Coconut source)
        actual: Pos  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ordering, reference, actual,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ordering', 'reference', 'actual'))  #42 (line in Coconut source)
class ErrorCustom(_coconut_union_ErrorFancy, _coconut.typing.NamedTuple("ErrorCustom", [("error", 'T.Any')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('error',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        error: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #43 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    ErrorFancy = ErrorFail | ErrorIndentation | ErrorCustom  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_ErrorFancy.__union_variants__ = (ErrorFail, ErrorIndentation, ErrorCustom)  #35 (line in Coconut source)
    _coconut_union_ErrorFancy.__union__ = _coconut_union_ErrorFancy  #35 (line in Coconut source)
    ErrorFancy = _coconut_union_ErrorFancy  #35 (line in Coconut source)

class _coconut_union_ParseError(_coconut.union_base):  #46 (line in Coconut source)
    """
    data ParseError s e = TrivialError Int (Maybe (ErrorItem (Token s))) (Set (ErrorItem (Token s)))
                        | FancyError Int (Set (ErrorFancy e))
    -- an error at some offset in the input: what was unexpected and
    --  everything that was expected, or one that the parser itself reported
    """  #52 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TrivialError], _coconut.typing.Type[FancyError]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParseError]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('TrivialError', 'FancyError')  #46 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __mappend__(self: ParseError, other: ParseError) -> ParseError:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(self, other)  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __mempty__() -> ParseError:  #60 (line in Coconut source)
        return TrivialError(0, nothing, _coconut.frozenset())  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __str__(self: ParseError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return _coconut_tail_call_of(parseErrorPretty)(self)  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ParseError'))(_coconut_union_ParseError)  #46 (line in Coconut source)
class TrivialError(_coconut_union_ParseError, _coconut.typing.NamedTuple("TrivialError", [("offset", 'int'), ("unexpected", 'Maybe[ErrorItem]'), ("expected", 'T.FrozenSet[ErrorItem]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('offset', 'unexpected', 'expected')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        offset: int  #53 (line in Coconut source)
        unexpected: Maybe[ErrorItem]  #53 (line in Coconut source)
        expected: T.FrozenSet[ErrorItem]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, unexpected, expected,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'unexpected', 'expected'))  #53 (line in Coconut source)
class FancyError(_coconut_union_ParseError, _coconut.typing.NamedTuple("FancyError", [("offset", 'int'), ("errors", 'T.FrozenSet[ErrorFancy]')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('offset', 'errors')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        offset: int  #54 (line in Coconut source)
        errors: T.FrozenSet[ErrorFancy]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, errors,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'errors'))  #54 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    ParseError = TrivialError | FancyError  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_ParseError.__union_variants__ = (TrivialError, FancyError)  #46 (line in Coconut source)
    _coconut_union_ParseError.__union__ = _coconut_union_ParseError  #46 (line in Coconut source)
    ParseError = _coconut_union_ParseError  #46 (line in Coconut source)

class ParseErrorBundle(_coconut.typing.NamedTuple("ParseErrorBundle", [("bundleErrors", 'NonEmpty[ParseError]'), ("bundlePosState", 'PosState')])):  #65 (line in Coconut source)
    """
    data ParseErrorBundle s e = ParseErrorBundle {bundleErrors :: NonEmpty (ParseError s e),
                                                  bundlePosState :: PosState s}
    -- errors in the order of their offsets, with what it takes to show them
    """  #70 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('bundleErrors', 'bundlePosState')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        bundleErrors: NonEmpty[ParseError]  #65 (line in Coconut source)
        bundlePosState: PosState  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bundleErrors, bundlePosState,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

    @_coconut_tco  #71 (line in Coconut source)
    def __str__(self) -> str:  #71 (line in Coconut source)
        return _coconut_tail_call_of(errorBundlePretty)(self)  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bundleErrors', 'bundlePosState'))  #71 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    def mapParseError(func: _coconut.typing.Callable[[T.Any], T.Any], err: ParseError) -> ParseError:  #74 (line in Coconut source)
        """
    mapParseError :: Ord e' => (e -> e') -> ParseError s e -> ParseError s e'
    -- changes the custom errors
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_match_params('0 func, err', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "err": 'ParseError', "return": 'ParseError'})  #74 (line in Coconut source)
    def mapParseError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    mapParseError :: Ord e' => (e -> e') -> ParseError s e -> ParseError s e'
    -- changes the custom errors
    """  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #74 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_sentinel  #80 (line in Coconut source)
                func = _coconut_sentinel  #80 (line in Coconut source)
                offset = _coconut_sentinel  #80 (line in Coconut source)
                errors = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FancyError):  #80 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FancyError and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, FancyError, 'FancyError', 2)  #80 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_1[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_1[1]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                func = _coconut_match_set_name_func  #80 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #80 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #80 (line in Coconut source)

                return FancyError(  #80 (line in Coconut source)
                    offset, frozenset((ErrorCustom(func(e.error)) if (isinstance)(e, ErrorCustom) else e for e in errors)))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #83 (line in Coconut source)
                err = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #83 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                err = _coconut_match_set_name_err  #83 (line in Coconut source)

                return err  #83 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapParseError:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




errorOffset = ((lambda _coconut_obj: _coconut_obj.offset) if TYPE_CHECKING else _coconut.operator.attrgetter("offset"))  #86 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def setErrorOffset(offset: int, err: ParseError) -> ParseError:  #89 (line in Coconut source)
    """
    setErrorOffset :: Int -> ParseError s e -> ParseError s e
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(offset=offset)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorOffset)  #89 (line in Coconut source)


def _item_key(item: ErrorItem) -> T.Any:  #96 (line in Coconut source)
    _coconut_case_match_to_0 = item  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #98 (line in Coconut source)
        toks = _coconut_sentinel  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Tokens):  #98 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Tokens and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Tokens, 'Tokens', 1)  #98 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_3[0]  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return (0, toks if (isinstance)(toks, (str, bytes)) else str(toks))  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
            _coconut_match_set_name_label = _coconut_sentinel  #100 (line in Coconut source)
            label = _coconut_sentinel  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Label):  #100 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Label and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Label, 'Label', 1)  #100 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #100 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_4[0]  #100 (line in Coconut source)
                _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0:  #100 (line in Coconut source)
            label = _coconut_match_set_name_label  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            return (1, label)  #101 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, EndOfInput):  #102 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is EndOfInput and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, EndOfInput, 'EndOfInput', 0)  #102 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #102 (line in Coconut source)
                _coconut_case_match_check_0 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
            return (2, "")  #103 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Tokens) or _coconut.isinstance(_coconut_case_match_to_0, Label) or _coconut.isinstance(_coconut_case_match_to_0, EndOfInput):  #97 (line in Coconut source)
                _coconut.match_already_handled()  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #97 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #97 (line in Coconut source)
            try: assert not _coconut.isinstance(item, (Tokens, Label, EndOfInput))  #97 (line in Coconut source)
            finally: pass  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_key)  #96 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _latest(x: Maybe[ErrorItem], y: Maybe[ErrorItem]) -> Maybe[ErrorItem]:  #106 (line in Coconut source)
        """The greater of two unexpected items."""  #106 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #106 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(x: Maybe[ErrorItem], y: Maybe[ErrorItem]) -> None:  #106 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #106 (line in Coconut source)
            pass  #106 (line in Coconut source)
        elif _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #106 (line in Coconut source)
            _coconut.match_unhandled(x)  #106 (line in Coconut source)
            if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(y)  #106 (line in Coconut source)
        else:  #106 (line in Coconut source)
            _coconut.match_unhandled(x)  #106 (line in Coconut source)
            if _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(y)  #106 (line in Coconut source)

else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Maybe[ErrorItem]', "y": 'Maybe[ErrorItem]', "return": 'Maybe[ErrorItem]'})  #107 (line in Coconut source)
    def _latest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """The greater of two unexpected items."""  #106 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #106 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_1:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #109 (line in Coconut source)
                x = _coconut_sentinel  #109 (line in Coconut source)
                y = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #109 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Just)) and (_coconut.isinstance(_coconut_match_temp_7, Just)):  #109 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                y = _coconut_match_set_name_y  #109 (line in Coconut source)

                return _coconut_tail_call_of(Just)(max(y, x, key=_item_key))  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #110 (line in Coconut source)
                y = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing):  #110 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #110 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                y = _coconut_match_set_name_y  #110 (line in Coconut source)

                return y  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                x = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Nothing):  #111 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)

                return x  #111 (line in Coconut source)



        if _coconut_match_check_1 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _latest:', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #114 (line in Coconut source)
        """
    mergeError :: (Stream s, Ord e) => ParseError s e -> ParseError s e -> ParseError s e
    -- the error that got further, or both if they're at the same offset
    --  (where a fancy error hides a trivial one)
    """  #114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_match_params('0 e1, e2', {"e1": 'ParseError', "e2": 'ParseError', "return": 'ParseError'})  #114 (line in Coconut source)
    def mergeError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    mergeError :: (Stream s, Ord e) => ParseError s e -> ParseError s e -> ParseError s e
    -- the error that got further, or both if they're at the same offset
    --  (where a fancy error hides a trivial one)
    """  #114 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #114 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_sentinel  #121 (line in Coconut source)
                e1 = _coconut_sentinel  #121 (line in Coconut source)
                e2 = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e1")  #121 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #121 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_match_temp_15  #121 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_16  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #121 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #121 (line in Coconut source)
                if e1.offset < e2.offset:  #121 (line in Coconut source)

                    return e2  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_2 = False  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_sentinel  #122 (line in Coconut source)
                e1 = _coconut_sentinel  #122 (line in Coconut source)
                e2 = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e1")  #122 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #122 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_match_temp_17  #122 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_18  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #122 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #122 (line in Coconut source)
                if e1.offset > e2.offset:  #122 (line in Coconut source)

                    return e1  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_2 = False  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_u1 = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_x1 = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_u2 = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  #123 (line in Coconut source)
                offset = _coconut_sentinel  #123 (line in Coconut source)
                u1 = _coconut_sentinel  #123 (line in Coconut source)
                x1 = _coconut_sentinel  #123 (line in Coconut source)
                u2 = _coconut_sentinel  #123 (line in Coconut source)
                x2 = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2:  #123 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #123 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_20, TrivialError)):  #123 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is TrivialError and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, TrivialError, 'TrivialError', 3)  #123 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TrivialError and _coconut.len(_coconut_match_temp_20) == 3 else _coconut_match_data_fields(_coconut_match_temp_20, TrivialError, 'TrivialError', 3)  #123 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #123 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_21[0]  #123 (line in Coconut source)
                        _coconut_match_set_name_u1 = _coconut_match_temp_21[1]  #123 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_21[2]  #123 (line in Coconut source)
                        _coconut_match_set_name_u2 = _coconut_match_temp_22[1]  #123 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_22[2]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #123 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #123 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #123 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #123 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #123 (line in Coconut source)

                return TrivialError(offset, _latest(u1, u2), x1 | x2)  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_x1 = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  #124 (line in Coconut source)
                offset = _coconut_sentinel  #124 (line in Coconut source)
                x1 = _coconut_sentinel  #124 (line in Coconut source)
                x2 = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #124 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_23, FancyError)) and (_coconut.isinstance(_coconut_match_temp_24, FancyError)):  #124 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is FancyError and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, FancyError, 'FancyError', 2)  #124 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FancyError and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, FancyError, 'FancyError', 2)  #124 (line in Coconut source)
                    if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None):  #124 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_25[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_25[1]  #124 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_26[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #124 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #124 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #124 (line in Coconut source)

                return FancyError(offset, x1 | x2)  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_sentinel  #125 (line in Coconut source)
                e1 = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e1" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], FancyError):  #125 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_match_args[0]  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #125 (line in Coconut source)

                return e1  #125 (line in Coconut source)

        if not _coconut_match_check_2:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_sentinel  #126 (line in Coconut source)
                e2 = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #126 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_27  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_2 = True  #126 (line in Coconut source)
            if _coconut_match_check_2:  #126 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #126 (line in Coconut source)

                return e2  #126 (line in Coconut source)


# Showing errors:



        if _coconut_match_check_2 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mergeError:', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




@overloaded  #132 (line in Coconut source)
def showErrorComponent(err: T.Any) -> str:  #133 (line in Coconut source)
    """
    showErrorComponent :: ShowErrorComponent e => e -> String
    -- how a custom error is shown, which is with str unless its type
    --  defines __showErrorComponent__
    """  #138 (line in Coconut source)
    return str(err)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorComponent)  #132 (line in Coconut source)


@overloaded  #142 (line in Coconut source)
def errorComponentLen(_: T.Any) -> int:  #143 (line in Coconut source)
    """
    errorComponentLen :: ShowErrorComponent e => e -> Int
    -- how many columns of the line to underline for a custom error, which is
    --  1 unless its type defines __errorComponentLen__
    """  #148 (line in Coconut source)
    return 1  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorComponentLen)  #142 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def showErrorItem(item: ErrorItem) -> str:  #152 (line in Coconut source)
    """
    showErrorItem :: VisualStream s => ErrorItem (Token s) -> String
    """  #155 (line in Coconut source)
    _coconut_case_match_to_1 = item  #156 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #157 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #157 (line in Coconut source)
        toks = _coconut_sentinel  #157 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Tokens):  #157 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Tokens and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Tokens, 'Tokens', 1)  #157 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #157 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_28[0]  #157 (line in Coconut source)
            _coconut_case_match_check_1 = True  #157 (line in Coconut source)
    if _coconut_case_match_check_1:  #157 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #157 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
        return _coconut_tail_call_of(showTokens)(toks)  #158 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
            _coconut_match_set_name_label = _coconut_sentinel  #159 (line in Coconut source)
            label = _coconut_sentinel  #159 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Label):  #159 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Label and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Label, 'Label', 1)  #159 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #159 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_29[0]  #159 (line in Coconut source)
                _coconut_case_match_check_1 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_1:  #159 (line in Coconut source)
            label = _coconut_match_set_name_label  #159 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
            return label  #160 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #161 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, EndOfInput):  #161 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is EndOfInput and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, EndOfInput, 'EndOfInput', 0)  #161 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #161 (line in Coconut source)
                _coconut_case_match_check_1 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #161 (line in Coconut source)
            return "end of input"  #162 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Tokens) or _coconut.isinstance(_coconut_case_match_to_1, Label) or _coconut.isinstance(_coconut_case_match_to_1, EndOfInput):  #156 (line in Coconut source)
                _coconut.match_already_handled()  #156 (line in Coconut source)
            else:  #156 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #156 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #156 (line in Coconut source)
            try: assert not _coconut.isinstance(item, (Tokens, Label, EndOfInput))  #156 (line in Coconut source)
            finally: pass  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorItem)  #152 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _show_fancy(err: ErrorFancy) -> str:  #165 (line in Coconut source)
    _coconut_case_match_to_2 = err  #166 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #167 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #167 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #167 (line in Coconut source)
        message = _coconut_sentinel  #167 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, ErrorFail):  #167 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorFail and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorFail, 'ErrorFail', 1)  #167 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #167 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_31[0]  #167 (line in Coconut source)
            _coconut_case_match_check_2 = True  #167 (line in Coconut source)
    if _coconut_case_match_check_2:  #167 (line in Coconut source)
        message = _coconut_match_set_name_message  #167 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #167 (line in Coconut source)
        return message  #168 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #169 (line in Coconut source)
            _coconut_match_set_name_ordering = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_match_set_name_reference = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut_sentinel  #169 (line in Coconut source)
            ordering = _coconut_sentinel  #169 (line in Coconut source)
            reference = _coconut_sentinel  #169 (line in Coconut source)
            actual = _coconut_sentinel  #169 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ErrorIndentation):  #169 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorIndentation and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorIndentation, 'ErrorIndentation', 3)  #169 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #169 (line in Coconut source)
                _coconut_match_set_name_ordering = _coconut_match_temp_32[0]  #169 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_32[1]  #169 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_32[2]  #169 (line in Coconut source)
                _coconut_case_match_check_2 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_2:  #169 (line in Coconut source)
            ordering = _coconut_match_set_name_ordering  #169 (line in Coconut source)
            reference = _coconut_match_set_name_reference  #169 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #169 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #169 (line in Coconut source)
            return f"incorrect indentation (got {actual}, should be {_order_words[type(ordering)]} {reference})"  #170 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #171 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #171 (line in Coconut source)
            error = _coconut_sentinel  #171 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ErrorCustom):  #171 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorCustom and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorCustom, 'ErrorCustom', 1)  #171 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #171 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_33[0]  #171 (line in Coconut source)
                _coconut_case_match_check_2 = True  #171 (line in Coconut source)
        if _coconut_case_match_check_2:  #171 (line in Coconut source)
            error = _coconut_match_set_name_error  #171 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #171 (line in Coconut source)
            return _coconut_tail_call_of(showErrorComponent)(error)  #172 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, ErrorFail) or _coconut.isinstance(_coconut_case_match_to_2, ErrorIndentation) or _coconut.isinstance(_coconut_case_match_to_2, ErrorCustom):  #166 (line in Coconut source)
                _coconut.match_already_handled()  #166 (line in Coconut source)
            else:  #166 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #166 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #166 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (ErrorFail, ErrorIndentation, ErrorCustom))  #166 (line in Coconut source)
            finally: pass  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_fancy)  #165 (line in Coconut source)


_order_words: T.Dict[T.Any, str] = {LT: "less than", EQ: "equal to", GT: "greater than"}  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


def _fancy_key(err: ErrorFancy) -> T.Any:  #178 (line in Coconut source)
    _coconut_case_match_to_3 = err  #179 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #180 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #180 (line in Coconut source)
        message = _coconut_sentinel  #180 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, ErrorFail):  #180 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorFail and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorFail, 'ErrorFail', 1)  #180 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #180 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_34[0]  #180 (line in Coconut source)
            _coconut_case_match_check_3 = True  #180 (line in Coconut source)
    if _coconut_case_match_check_3:  #180 (line in Coconut source)
        message = _coconut_match_set_name_message  #180 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #180 (line in Coconut source)
        return (0, message)  #181 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #182 (line in Coconut source)
            _coconut_match_set_name_reference = _coconut_sentinel  #182 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut_sentinel  #182 (line in Coconut source)
            reference = _coconut_sentinel  #182 (line in Coconut source)
            actual = _coconut_sentinel  #182 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ErrorIndentation):  #182 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorIndentation and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorIndentation, 'ErrorIndentation', 3)  #182 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #182 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_35[1]  #182 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_35[2]  #182 (line in Coconut source)
                _coconut_case_match_check_3 = True  #182 (line in Coconut source)
        if _coconut_case_match_check_3:  #182 (line in Coconut source)
            reference = _coconut_match_set_name_reference  #182 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #182 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #182 (line in Coconut source)
            return (1, f"{reference:9} {actual:9}")  #183 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #184 (line in Coconut source)
        if TYPE_CHECKING:  #184 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #184 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #184 (line in Coconut source)
            error = _coconut_sentinel  #184 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ErrorCustom):  #184 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorCustom and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorCustom, 'ErrorCustom', 1)  #184 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #184 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_36[0]  #184 (line in Coconut source)
                _coconut_case_match_check_3 = True  #184 (line in Coconut source)
        if _coconut_case_match_check_3:  #184 (line in Coconut source)
            error = _coconut_match_set_name_error  #184 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #184 (line in Coconut source)
            return (2, showErrorComponent(error))  #185 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #179 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, ErrorFail) or _coconut.isinstance(_coconut_case_match_to_3, ErrorIndentation) or _coconut.isinstance(_coconut_case_match_to_3, ErrorCustom):  #179 (line in Coconut source)
                _coconut.match_already_handled()  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #179 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #179 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (ErrorFail, ErrorIndentation, ErrorCustom))  #179 (line in Coconut source)
            finally: pass  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fancy_key)  #178 (line in Coconut source)


def _or_list(xs: T.List[str]) -> str:  #188 (line in Coconut source)
    return (" or ".join(xs) if len(xs) <= 2  #189 (line in Coconut source)
        else ", ".join(xs[:-1]) + ", or " + xs[-1])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_list)  #188 (line in Coconut source)


def _show_items(prefix: str, items: _coconut.typing.Iterable[ErrorItem]) -> str:  #194 (line in Coconut source)
    _coconut_where_shown_0 = sorted({showErrorItem(item) for item in items})  #196 (line in Coconut source)


    return f"{prefix} {_or_list(_coconut_where_shown_0)}\n" if _coconut_where_shown_0 else ""  #195 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #194 (line in Coconut source)


def parseErrorTextPretty(err: ParseError) -> str:  #199 (line in Coconut source)
    """
    parseErrorTextPretty :: (VisualStream s, ShowErrorComponent e) => ParseError s e -> String
    -- the error's message, without its position
    """  #203 (line in Coconut source)
    _coconut_case_match_to_4 = err  #204 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #205 (line in Coconut source)
    if TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #205 (line in Coconut source)
        _coconut_match_set_name_unexpected = _coconut_sentinel  #205 (line in Coconut source)
        _coconut_match_set_name_expected = _coconut_sentinel  #205 (line in Coconut source)
        unexpected = _coconut_sentinel  #205 (line in Coconut source)
        expected = _coconut_sentinel  #205 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, TrivialError):  #205 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is TrivialError and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, TrivialError, 'TrivialError', 3)  #205 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #205 (line in Coconut source)
            _coconut_match_set_name_unexpected = _coconut_match_temp_37[1]  #205 (line in Coconut source)
            _coconut_match_set_name_expected = _coconut_match_temp_37[2]  #205 (line in Coconut source)
            _coconut_case_match_check_4 = True  #205 (line in Coconut source)
    if _coconut_case_match_check_4:  #205 (line in Coconut source)
        unexpected = _coconut_match_set_name_unexpected  #205 (line in Coconut source)
        expected = _coconut_match_set_name_expected  #205 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #205 (line in Coconut source)
        return (  #206 (line in Coconut source)
            _show_items("unexpected", (unexpected.x,) if (isinstance)(unexpected, Just) else ())  #207 (line in Coconut source)
            + _show_items("expecting", expected)  #208 (line in Coconut source)
            ) or "unknown parse error\n"  #209 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #210 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #210 (line in Coconut source)
            errors = _coconut_sentinel  #210 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, FancyError):  #210 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is FancyError and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, FancyError, 'FancyError', 2)  #210 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #210 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_38[1]  #210 (line in Coconut source)
                _coconut_case_match_check_4 = True  #210 (line in Coconut source)
        if _coconut_case_match_check_4:  #210 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #210 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #210 (line in Coconut source)
            return "".join(  #211 (line in Coconut source)
                (line + "\n" for line in map(_show_fancy, sorted(errors, key=_fancy_key)))  #212 (line in Coconut source)
                ) or "unknown fancy parse error\n"  #213 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #204 (line in Coconut source)
        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #204 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, TrivialError) or _coconut.isinstance(_coconut_case_match_to_4, FancyError):  #204 (line in Coconut source)
                _coconut.match_already_handled()  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #204 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #204 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (TrivialError, FancyError))  #204 (line in Coconut source)
            finally: pass  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseErrorTextPretty)  #199 (line in Coconut source)


def parseErrorPretty(err: ParseError) -> str:  #216 (line in Coconut source)
    """
    parseErrorPretty :: (VisualStream s, ShowErrorComponent e) => ParseError s e -> String
    -- the error with its offset (which is all that's known without the input)
    """  #220 (line in Coconut source)
    return f"offset={err.offset}:\n{parseErrorTextPretty(err)}"  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseErrorPretty)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _error_length(err: ParseError) -> int:  #224 (line in Coconut source)
    _coconut_case_match_to_5 = err  #225 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #226 (line in Coconut source)
    if TYPE_CHECKING:  #226 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #226 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #226 (line in Coconut source)
        toks = _coconut_sentinel  #226 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, TrivialError):  #226 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is TrivialError and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, TrivialError, 'TrivialError', 3)  #226 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #226 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_temp_39[1]  #226 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_40, Just):  #226 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Just, 'Just', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #226 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41[0]  #226 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Tokens):  #226 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is Tokens and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, Tokens, 'Tokens', 1)  #226 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #226 (line in Coconut source)
                            _coconut_match_set_name_toks = _coconut_match_temp_43[0]  #226 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #226 (line in Coconut source)
    if _coconut_case_match_check_5:  #226 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #226 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #226 (line in Coconut source)
        return _coconut_tail_call_of(tokensLength)(toks)  #227 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #228 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, TrivialError):  #228 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is TrivialError and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, TrivialError, 'TrivialError', 3)  #228 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #228 (line in Coconut source)
                _coconut_case_match_check_5 = True  #228 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #228 (line in Coconut source)
            return 1  #229 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #230 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #230 (line in Coconut source)
            errors = _coconut_sentinel  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FancyError):  #230 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is FancyError and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, FancyError, 'FancyError', 2)  #230 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #230 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_45[1]  #230 (line in Coconut source)
                _coconut_case_match_check_5 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_5:  #230 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #230 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #230 (line in Coconut source)
            return max([1,] + [errorComponentLen(e.error) for e in errors if (isinstance)(e, ErrorCustom)])  #231 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #225 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, TrivialError) or _coconut.isinstance(_coconut_case_match_to_5, FancyError):  #225 (line in Coconut source)
                _coconut.match_already_handled()  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #225 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #225 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (TrivialError, FancyError))  #225 (line in Coconut source)
            finally: pass  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error_length)  #224 (line in Coconut source)


def errorBundlePrettyWith(format: _coconut.typing.Callable[[Maybe[str], SourcePos, ParseError], str], bundle: ParseErrorBundle) -> str:  #234 (line in Coconut source)
    """
    errorBundlePrettyWith :: (Maybe String -> SourcePos -> ParseError s e -> String) -> ParseErrorBundle s e -> String
    -- shows each error with a function of the line it's on, its position,
    --  and the error itself
    """  #239 (line in Coconut source)
    _coconut_where_errors_0 = [bundle.bundleErrors.head,] + bundle.bundleErrors.tail  #241 (line in Coconut source)
    _coconut_where_sources_0 = _moves(map(errorOffset, _coconut_where_errors_0), _source(bundle.bundlePosState))  #242 (line in Coconut source)


    return "".join(map(lambda src, err: format(_line_at(src), src.pos, err), _coconut_where_sources_0, _coconut_where_errors_0))  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePrettyWith)  #234 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    def _show_line(line: Maybe[str], pos: SourcePos, length: int) -> str:  #245 (line in Coconut source)
        """The line an error is on, with the error underlined."""  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(line: Maybe[str], pos: SourcePos, length: int) -> None:  #245 (line in Coconut source)
        if _coconut.isinstance(line, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(line, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #245 (line in Coconut source)
            pass  #245 (line in Coconut source)
        else:  #245 (line in Coconut source)
            _coconut.match_must_be_total(line)  #245 (line in Coconut source)

else:  #245 (line in Coconut source)
    @_coconut_match_params('1 line, pos, length', {"line": 'Maybe[str]', "pos": 'SourcePos', "length": 'int', "return": 'str'})  #245 (line in Coconut source)
    def _show_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        """The line an error is on, with the error underlined."""  #245 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #245 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        if not _coconut_match_check_3:  #248 (line in Coconut source)
            if _coconut_match_args_len == 3:  #248 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Nothing):  #248 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_3 = True  #248 (line in Coconut source)
            if _coconut_match_check_3:  #248 (line in Coconut source)

                return ""  #248 (line in Coconut source)

        if not _coconut_match_check_3:  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_sentinel  #249 (line in Coconut source)
                line = _coconut_sentinel  #249 (line in Coconut source)
                pos = _coconut_sentinel  #249 (line in Coconut source)
                length = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("length" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #249 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("length")  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Just):  #249 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_48, Just, 'Just', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_49  #249 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_50  #249 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_51[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_3 = True  #249 (line in Coconut source)
            if _coconut_match_check_3:  #249 (line in Coconut source)
                line = _coconut_match_set_name_line  #249 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #249 (line in Coconut source)
                length = _coconut_match_set_name_length  #249 (line in Coconut source)

                _coconut_where_number_0 = str(pos.sourceLine)  #250 (line in Coconut source)
                _coconut_where_margin_0 = " " * (len(_coconut_where_number_0) + 1)  #251 (line in Coconut source)
                _coconut_where_before_0 = pos.sourceColumn - 1  #252 (line in Coconut source)
                _coconut_where_width_0 = max(1, min(length, stringLength(line) - _coconut_where_before_0 + 1))  #253 (line in Coconut source)


                return f"{_coconut_where_margin_0}|\n{_coconut_where_number_0} | {line}\n{_coconut_where_margin_0}| {' ' * _coconut_where_before_0}{'^' * _coconut_where_width_0}\n"  #249 (line in Coconut source)


        if _coconut_match_check_3 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_line:', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




def errorBundlePretty(bundle: ParseErrorBundle) -> str:  #256 (line in Coconut source)
    """
    errorBundlePretty :: (VisualStream s, TraversableStream s, ShowErrorComponent e) => ParseErrorBundle s e -> String
    -- every error, with its position and the line it's on
    """  #260 (line in Coconut source)
    return errorBundlePrettyWith(  #261 (line in Coconut source)
        lambda line, pos, err: (  #262 (line in Coconut source)
            f"\n{sourcePosPretty(pos)}:\n{_show_line(line, pos, _error_length(err))}{parseErrorTextPretty(err)}"),  #263 (line in Coconut source)
        bundle  #265 (line in Coconut source)
        )[1:]  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePretty)  #256 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def errorBundlePrettyForGhcPreProcessors(bundle: ParseErrorBundle) -> str:  #269 (line in Coconut source)
    """
    errorBundlePrettyForGhcPreProcessors :: ... => ParseErrorBundle s e -> String
    -- each error as name:line:column:message, as compilers show them
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(errorBundlePrettyWith)(  #274 (line in Coconut source)
        lambda _, pos, err:  #275 (line in Coconut source)
            ((lambda lines: lines[0] if len(lines) == 1 else  #277 (line in Coconut source)
            (lambda message: f"{sourcePosPretty(pos)}:{message}")(  #278 (line in Coconut source)
            "\n".join((" " + line for line in lines))))(  #277 (line in Coconut source)
            parseErrorTextPretty(err).splitlines())),  #276 (line in Coconut source)
        bundle)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePrettyForGhcPreProcessors)  #269 (line in Coconut source)


def attachSourcePos(offset: _coconut.typing.Callable[[T.Any], int], xs: _coconut.typing.Iterable[T.Any], pst: PosState) -> (_coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[T.Any, SourcePos])], PosState]):  #284 (line in Coconut source)
    """
    attachSourcePos :: (Traversable t, TraversableStream s) => (a -> Int) -> t a -> PosState s -> (t (a, SourcePos), PosState s)
    -- pairs each item with the position of its offset (the items must be in
    --  the order of their offsets)
    """  #289 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #291 (line in Coconut source)
    _coconut_where_start_0 = _source(pst)  #292 (line in Coconut source)
    _coconut_where_sources_1 = _moves(map(offset, _coconut_where_items_0), _coconut_where_start_0)  #293 (line in Coconut source)


    return (list(zip(_coconut_where_items_0, map(((lambda _coconut_obj: _coconut_obj.pos) if TYPE_CHECKING else _coconut.operator.attrgetter("pos")), _coconut_where_sources_1))), _pos_state(([_coconut_where_start_0,] + _coconut_where_sources_1)[-1]))  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(attachSourcePos)  #284 (line in Coconut source)


__all__ = [  #296 (line in Coconut source)
    "Tokens",  #297 (line in Coconut source)
    "Label",  #298 (line in Coconut source)
    "EndOfInput",  #299 (line in Coconut source)
    "ErrorFail",  #300 (line in Coconut source)
    "ErrorIndentation",  #301 (line in Coconut source)
    "ErrorCustom",  #302 (line in Coconut source)
    "TrivialError",  #303 (line in Coconut source)
    "FancyError",  #304 (line in Coconut source)
    "ErrorItem",  #305 (line in Coconut source)
    "ErrorFancy",  #306 (line in Coconut source)
    "ParseError",  #307 (line in Coconut source)
    "ParseErrorBundle",  #308 (line in Coconut source)
    "mapParseError",  #309 (line in Coconut source)
    "errorOffset",  #310 (line in Coconut source)
    "setErrorOffset",  #311 (line in Coconut source)
    "mergeError",  #312 (line in Coconut source)
    "showErrorComponent",  #313 (line in Coconut source)
    "errorComponentLen",  #314 (line in Coconut source)
    "showErrorItem",  #315 (line in Coconut source)
    "parseErrorTextPretty",  #316 (line in Coconut source)
    "parseErrorPretty",  #317 (line in Coconut source)
    "errorBundlePrettyWith",  #318 (line in Coconut source)
    "errorBundlePretty",  #319 (line in Coconut source)
    "errorBundlePrettyForGhcPreProcessors",  #320 (line in Coconut source)
    "attachSourcePos"]  #321 (line in Coconut source)
