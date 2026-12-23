#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48de9fac

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../../../prelude-source/Graphics/Vty/Platform/Unix/Input/Classify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Platform.Unix.Input.Classify: events from the bytes that a
terminal sends.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))))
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BLeft  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BMiddle  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BRight  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollDown  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollLeft  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollRight  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollUp  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Button  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import ClassifyMap  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvGainedFocus  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvLostFocus  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseDown  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseUp  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvPaste  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MCtrl  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MMeta  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MShift  #10 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #10 (line in Coconut source)


class _coconut_union_KClass(_coconut.union_base):  #16 (line in Coconut source)
    """
    data KClass = Valid Event ByteString -- and what's after it
        | Invalid
        | Prefix -- more has to be read, to know what it is
        | Chunk -- it's the start of a paste, which can be long
    """  #22 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Valid], _coconut.typing.Type[Invalid], _coconut.typing.Type[Prefix], _coconut.typing.Type[Chunk]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KClass]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('Valid', 'Invalid', 'Prefix', 'Chunk')  #16 (line in Coconut source)
_coconut.class_named(_coconut_py_str('KClass'))(_coconut_union_KClass)  #16 (line in Coconut source)
class Valid(_coconut_union_KClass, _coconut.typing.NamedTuple("Valid", [("event", 'Event'), ("rest", 'bytes')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('event', 'rest')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        event: Event  #23 (line in Coconut source)
        rest: bytes  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (event, rest,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('event', 'rest'))  #23 (line in Coconut source)
class Invalid(_coconut_union_KClass, _coconut.collections.namedtuple("Invalid", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Prefix(_coconut_union_KClass, _coconut.collections.namedtuple("Prefix", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class Chunk(_coconut_union_KClass, _coconut.collections.namedtuple("Chunk", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)



if TYPE_CHECKING:  #16 (line in Coconut source)
    KClass = Valid | Invalid | Prefix | Chunk  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_KClass.__union_variants__ = (Valid, Invalid, Prefix, Chunk)  #16 (line in Coconut source)
    _coconut_union_KClass.__union__ = _coconut_union_KClass  #16 (line in Coconut source)
    KClass = _coconut_union_KClass  #16 (line in Coconut source)

class _coconut_union_ClassifierState(_coconut.union_base):  #29 (line in Coconut source)
    """data ClassifierState = ClassifierStart | ClassifierInChunk ByteString [ByteString] -- the last read is first"""  #30 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClassifierStart], _coconut.typing.Type[ClassifierInChunk]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClassifierState]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('ClassifierStart', 'ClassifierInChunk')  #29 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ClassifierState'))(_coconut_union_ClassifierState)  #29 (line in Coconut source)
class ClassifierStart(_coconut_union_ClassifierState, _coconut.collections.namedtuple("ClassifierStart", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class ClassifierInChunk(_coconut_union_ClassifierState, _coconut.typing.NamedTuple("ClassifierInChunk", [("first", 'bytes'), ("more", 'T.Tuple[bytes, ...]')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('first', 'more')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        first: bytes  #32 (line in Coconut source)
        more: T.Tuple[bytes, ...]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, more,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'more'))  #32 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    ClassifierState = ClassifierStart | ClassifierInChunk  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_ClassifierState.__union_variants__ = (ClassifierStart, ClassifierInChunk)  #29 (line in Coconut source)
    _coconut_union_ClassifierState.__union__ = _coconut_union_ClassifierState  #29 (line in Coconut source)
    ClassifierState = _coconut_union_ClassifierState  #29 (line in Coconut source)

_paste_start = b"\x1b[200~"  #35 (line in Coconut source)
_paste_end = b"\x1b[201~"  #36 (line in Coconut source)

_buttons: T.Dict[int, Button] = {  #38 (line in Coconut source)
    0: BLeft(),  #39 (line in Coconut source)
    1: BMiddle(),  #40 (line in Coconut source)
    2: BRight(),  #41 (line in Coconut source)
    64: BScrollUp(),  #42 (line in Coconut source)
    65: BScrollDown(),  #43 (line in Coconut source)
    66: BScrollLeft(),  #44 (line in Coconut source)
    67: BScrollRight()}  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

_button_mask = 67  #48 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _button(status: int) -> Maybe[Button]:  #51 (line in Coconut source)
    _coconut_where_code_0 = status & _button_mask  #52 (line in Coconut source)


    if _coconut_where_code_0 in _buttons:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_buttons[_coconut_where_code_0])  #51 (line in Coconut source)
    return nothing  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_button)  #51 (line in Coconut source)


def _modifiers(status: int) -> T.Tuple[Modifier, ...]:  #55 (line in Coconut source)
    return tuple(  #55 (line in Coconut source)
        (modifier for bit, modifier in ((4, MShift()), (8, MMeta()), (16, MCtrl())) if status & bit))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modifiers)  #55 (line in Coconut source)


_sgr_mouse = _re.compile(br"\x1b\[<(\d+);(\d+);(\d+)([Mm])")  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _classify_mouse(s: bytes) -> KClass:  #63 (line in Coconut source)
    """A press or release of a button of the mouse, or its wheel, in either of two forms."""  #64 (line in Coconut source)
    if s.startswith(b"\x1b[<"):  #65 (line in Coconut source)
        match_ = _sgr_mouse.match(s)  #66 (line in Coconut source)
        if match_ is None:  #67 (line in Coconut source)
            return Prefix() if _re.fullmatch(br"\x1b\[<[\d;]*", s) else Invalid()  #68 (line in Coconut source)
        status, x, y = (int(match_.group(n)) for n in (1, 2, 3))  #69 (line in Coconut source)
        event = _pressed(status, x - 1, y - 1) if match_.group(4) == b"M" else _button(status).__fmap__(  #70 (line in Coconut source)
            lambda button: EvMouseUp(x - 1, y - 1, Just(button)))  #71 (line in Coconut source)
        return _coconut_tail_call_of(_valid)(event, s[match_.end():])  #73 (line in Coconut source)
    if len(s) < 6:  #74 (line in Coconut source)
        return Prefix()  #75 (line in Coconut source)
    old_status, old_x, old_y = s[3], s[4] - 33, s[5] - 33  #76 (line in Coconut source)
    old_event = Just(EvMouseUp(old_x, old_y, nothing)) if old_status & _button_mask == 3 else _pressed(  #77 (line in Coconut source)
        old_status, old_x, old_y)  #78 (line in Coconut source)
    return _coconut_tail_call_of(_valid)(old_event, s[6:])  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_mouse)  #63 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _pressed(status: int, x: int, y: int) -> Maybe[Event]:  #83 (line in Coconut source)
    return _coconut_tail_call_of(_button(status).__fmap__)(  #83 (line in Coconut source)
        lambda button: EvMouseDown(x, y, button, _modifiers(status)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pressed)  #83 (line in Coconut source)


def _valid(event: Maybe[T.Any], rest: bytes) -> KClass:  #88 (line in Coconut source)
    _coconut_case_match_to_0 = event  #89 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #90 (line in Coconut source)
        e = _coconut_sentinel  #90 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #90 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #90 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #90 (line in Coconut source)
            _coconut_case_match_check_0 = True  #90 (line in Coconut source)
    if _coconut_case_match_check_0:  #90 (line in Coconut source)
        e = _coconut_match_set_name_e  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
        return Valid(e, rest)  #90 (line in Coconut source)
    return Invalid()  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid)  #88 (line in Coconut source)


def _classify_paste(s: bytes) -> KClass:  #94 (line in Coconut source)
    _coconut_where_pasted_0, _coconut_where___0, _coconut_where_rest_0 = s[len(_paste_start):].partition(_paste_end)  #96 (line in Coconut source)


    return Valid(EvPaste(_coconut_where_pasted_0), _coconut_where_rest_0)  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_paste)  #94 (line in Coconut source)


def _classify_utf8(s: bytes) -> KClass:  #99 (line in Coconut source)
    length = 2 if s[0] < 0xE0 else 3 if s[0] < 0xF0 else 4  #100 (line in Coconut source)
    if len(s) < length:  #101 (line in Coconut source)
        return Prefix()  #102 (line in Coconut source)
    try:  #103 (line in Coconut source)
        return Valid(EvKey(KChar(s[:length].decode()), ()), s[length:])  #104 (line in Coconut source)
    except UnicodeDecodeError:  #105 (line in Coconut source)
        return Invalid()  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_utf8)  #99 (line in Coconut source)


class _Table(_coconut.typing.NamedTuple("_Table", [("events", 'T.Any'), ("prefixes", 'frozenset[bytes]'), ("longest", 'int')])):  #109 (line in Coconut source)
    """Everything that a terminal sends, and the starts of all of it."""  #110 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('events', 'prefixes', 'longest')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        events: T.Any  #109 (line in Coconut source)
        prefixes: frozenset[bytes]  #109 (line in Coconut source)
        longest: int  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (events, prefixes, longest,) = _coconut.data_field_getters(3)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('events', 'prefixes', 'longest'))  #109 (line in Coconut source)

def _classify_known(table: _Table, s: bytes) -> KClass:  #113 (line in Coconut source)
    if s in table.events:  #114 (line in Coconut source)
        return Valid(table.events[s], b"")  #115 (line in Coconut source)
    if s in table.prefixes:  #116 (line in Coconut source)
        return Prefix()  #117 (line in Coconut source)
    longest = next((n for n in range(min(table.longest, len(s)), 0, -1) if s[:n] in table.events), 0)  #118 (line in Coconut source)
    return Valid(table.events[s[:longest]], s[longest:]) if longest else Invalid()  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_known)  #113 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def _classify(table: _Table, state: ClassifierState, s: bytes) -> KClass:  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('2 table, state, s', {"table": '_Table', "state": 'ClassifierState', "s": 'bytes', "return": 'KClass'})  #123 (line in Coconut source)
    def _classify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #122 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #124 (line in Coconut source)
                first = _coconut_sentinel  #124 (line in Coconut source)
                more = _coconut_sentinel  #124 (line in Coconut source)
                s = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #124 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ClassifierInChunk):  #124 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is ClassifierInChunk and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, ClassifierInChunk, 'ClassifierInChunk', 2)  #124 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_2  #124 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_3[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_3[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                first = _coconut_match_set_name_first  #124 (line in Coconut source)
                more = _coconut_match_set_name_more  #124 (line in Coconut source)
                s = _coconut_match_set_name_s  #124 (line in Coconut source)

                if _paste_end in (more[0] if more else first)[-len(_paste_end):] + s:  #126 (line in Coconut source)
                    return _coconut_tail_call_of(_classify_paste)(b"".join(  #124 (line in Coconut source)
                        [first, *reversed(more), s]))  #125 (line in Coconut source)
                return Chunk()  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #127 (line in Coconut source)
                s = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #127 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_4  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                s = _coconut_match_set_name_s  #127 (line in Coconut source)
                if s.startswith(_paste_start):  #127 (line in Coconut source)

                    if _paste_end in s:  #127 (line in Coconut source)
                        return _coconut_tail_call_of(_classify_paste)(s)  #127 (line in Coconut source)
                    return Chunk()  #127 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_0 = False  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #128 (line in Coconut source)
                s = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #128 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_5  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                s = _coconut_match_set_name_s  #128 (line in Coconut source)
                if s.startswith((b"\x1b[M", b"\x1b[<")):  #128 (line in Coconut source)

                    return _coconut_tail_call_of(_classify_mouse)(s)  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #129 (line in Coconut source)
                s = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #129 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_6  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                s = _coconut_match_set_name_s  #129 (line in Coconut source)
                if s.startswith(b"\x1b[I"):  #129 (line in Coconut source)

                    return Valid(EvGainedFocus(), s[3:])  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #130 (line in Coconut source)
                s = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #130 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_7  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                s = _coconut_match_set_name_s  #130 (line in Coconut source)
                if s.startswith(b"\x1b[O"):  #130 (line in Coconut source)

                    return Valid(EvLostFocus(), s[3:])  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
            if _coconut_match_args_len == 3:  #131 (line in Coconut source)
                if _coconut_match_args[2] == b"":  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)

                return Prefix()  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #132 (line in Coconut source)
                s = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #132 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                s = _coconut_match_set_name_s  #132 (line in Coconut source)
                if s[0] >= 0xC2:  #132 (line in Coconut source)

                    return _coconut_tail_call_of(_classify_utf8)(s)  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #133 (line in Coconut source)
                table = _coconut_sentinel  #133 (line in Coconut source)
                s = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("table" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #133 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_9  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                table = _coconut_match_set_name_table  #133 (line in Coconut source)
                s = _coconut_match_set_name_s  #133 (line in Coconut source)

                return _coconut_tail_call_of(_classify_known)(table, s)  #133 (line in Coconut source)



        if _coconut_match_check_0 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _classify:', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




def classify(table: ClassifyMap) -> _coconut.typing.Callable[[ClassifierState, bytes], KClass]:  #136 (line in Coconut source)
    """classify :: ClassifyMap -> ClassifierState -> ByteString -> KClass"""  #137 (line in Coconut source)
    return _coconut_lambda_partial(_classify, _Table(  #138 (line in Coconut source)
        frozendict(table),  #139 (line in Coconut source)
        frozenset((sent[:n] for sent, _ in table for n in range(len(sent)))),  #140 (line in Coconut source)
        max(map(lambda sent_event: len(sent_event[0]), table), default=0)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #136 (line in Coconut source)


class Classifying(_coconut.typing.NamedTuple("Classifying", [("state", 'ClassifierState'), ("unprocessed", 'bytes')])):  #145 (line in Coconut source)
    """What's been read, but isn't all of an event yet."""  #146 (line in Coconut source)


#: Before anything has been read.
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('state', 'unprocessed')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        state: ClassifierState  #145 (line in Coconut source)
        unprocessed: bytes  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, unprocessed,) = _coconut.data_field_getters(2)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'unprocessed'))  #145 (line in Coconut source)

nothingRead = Classifying(ClassifierStart(), b"")  #150 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def classifyBlock(  #153 (line in Coconut source)
    classifier: _coconut.typing.Callable[[ClassifierState, bytes], KClass], before: Classifying, block: bytes  #154 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.List[Event], Classifying]):  #155 (line in Coconut source)
    """The events that another block finishes, and what's left over."""  #156 (line in Coconut source)
    return _coconut_tail_call_of(_all_events)(classifier, before.state, before.unprocessed + block, [])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyBlock)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _all_events(  #160 (line in Coconut source)
    classifier: _coconut.typing.Callable[[ClassifierState, bytes], KClass], state: ClassifierState, s: bytes, found: T.List[Event]  #161 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.List[Event], Classifying]):  #162 (line in Coconut source)
    while True:  #160 (line in Coconut source)
        _coconut_case_match_to_1 = classifier(state, s) if s else Prefix()  #163 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #164 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #164 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #164 (line in Coconut source)
            event = _coconut_sentinel  #164 (line in Coconut source)
            rest = _coconut_sentinel  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Valid):  #164 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Valid and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, Valid, 'Valid', 2)  #164 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #164 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_10[0]  #164 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_10[1]  #164 (line in Coconut source)
                _coconut_case_match_check_1 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_1:  #164 (line in Coconut source)
            event = _coconut_match_set_name_event  #164 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #164 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #164 (line in Coconut source)
            try:  #165 (line in Coconut source)
                _coconut_tre_check_0 = _all_events is _coconut_recursive_func_0  #165 (line in Coconut source)
            except _coconut.NameError:  #165 (line in Coconut source)
                _coconut_tre_check_0 = False  #165 (line in Coconut source)
            if _coconut_tre_check_0:  #165 (line in Coconut source)
                (classifier, state, s, found,) = (classifier, ClassifierStart(), rest, found + [event,],)  #165 (line in Coconut source)
                continue  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                return _coconut_tail_call_of(_all_events)(classifier, ClassifierStart(), rest, found + [event,])  #165 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Prefix):  #166 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Prefix and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Prefix, 'Prefix', 0)  #166 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #166 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #166 (line in Coconut source)
                return found, Classifying(state, s)  #167 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #168 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Chunk):  #168 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Chunk and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Chunk, 'Chunk', 0)  #168 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #168 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #168 (line in Coconut source)
                return found, Classifying(_longer(state, s), b"")  #169 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Invalid):  #170 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Invalid and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Invalid, 'Invalid', 0)  #170 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #170 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #170 (line in Coconut source)
                return found, nothingRead  #171 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Valid) or _coconut.isinstance(_coconut_case_match_to_1, Prefix) or _coconut.isinstance(_coconut_case_match_to_1, Chunk) or _coconut.isinstance(_coconut_case_match_to_1, Invalid):  #163 (line in Coconut source)
                    _coconut.match_already_handled()  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #163 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #163 (line in Coconut source)
        return None  #160 (line in Coconut source)
_coconut_recursive_func_0 = _all_events  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_events)  #160 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    def _longer(state: ClassifierState, s: bytes) -> ClassifierState:  #174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(state: ClassifierState, s: bytes) -> None:  #174 (line in Coconut source)
        if _coconut.isinstance(state, ClassifierStart) or _coconut.isinstance(state, ClassifierInChunk):  #174 (line in Coconut source)
            pass  #174 (line in Coconut source)
        else:  #174 (line in Coconut source)
            _coconut.match_must_be_total(state)  #174 (line in Coconut source)

else:  #174 (line in Coconut source)
    @_coconut_match_params('1 state, s', {"state": 'ClassifierState', "s": 'bytes', "return": 'ClassifierState'})  #174 (line in Coconut source)
    def _longer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #174 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_1:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #176 (line in Coconut source)
                s = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ClassifierStart):  #176 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ClassifierStart and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, ClassifierStart, 'ClassifierStart', 0)  #176 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_15  #176 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                s = _coconut_match_set_name_s  #176 (line in Coconut source)

                return ClassifierInChunk(s, ())  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #177 (line in Coconut source)
                first = _coconut_sentinel  #177 (line in Coconut source)
                more = _coconut_sentinel  #177 (line in Coconut source)
                s = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ClassifierInChunk):  #177 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is ClassifierInChunk and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, ClassifierInChunk, 'ClassifierInChunk', 2)  #177 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_18  #177 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_19[0]  #177 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_19[1]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                first = _coconut_match_set_name_first  #177 (line in Coconut source)
                more = _coconut_match_set_name_more  #177 (line in Coconut source)
                s = _coconut_match_set_name_s  #177 (line in Coconut source)

                return ClassifierInChunk(first, (s, *more))  #177 (line in Coconut source)



        if _coconut_match_check_1 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _longer:', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




__all__ = [  #180 (line in Coconut source)
    "KClass",  #181 (line in Coconut source)
    "ClassifierState",  #182 (line in Coconut source)
    "classify",  #183 (line in Coconut source)
    "Classifying",  #184 (line in Coconut source)
    "nothingRead",  #185 (line in Coconut source)
    "classifyBlock",  #186 (line in Coconut source)
    "Valid",  #187 (line in Coconut source)
    "Invalid",  #188 (line in Coconut source)
    "Prefix",  #189 (line in Coconut source)
    "Chunk",  #190 (line in Coconut source)
    "ClassifierStart",  #191 (line in Coconut source)
    "ClassifierInChunk"]  #192 (line in Coconut source)
