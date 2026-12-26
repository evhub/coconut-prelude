#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8929cae5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../../prelude-source/Graphics/Vty/Platform/Unix/Input/Classify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Platform.Unix.Input.Classify: events from the bytes that a
terminal sends.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-5])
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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


class _coconut_union_KClass(_coconut.union_base):  #35 (line in Coconut source)
    """
    data KClass = Valid Event ByteString -- and what's after it
        | Invalid
        | Prefix -- more has to be read, to know what it is
        | Chunk -- it's the start of a paste, which can be long
    """  #41 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Valid], _coconut.typing.Type[Invalid], _coconut.typing.Type[Prefix], _coconut.typing.Type[Chunk]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KClass]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('Valid', 'Invalid', 'Prefix', 'Chunk')  #35 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_KClass = _coconut.class_named(_coconut_py_str('KClass'))(_coconut_union_KClass)  #35 (line in Coconut source)
class Valid(_coconut_union_KClass, _coconut.NamedTuple("Valid", [("event", 'Event'), ("rest", 'bytes')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('event', 'rest')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        event: Event  #42 (line in Coconut source)
        rest: bytes  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (event, rest,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('event', 'rest'))  #42 (line in Coconut source)
class Invalid(_coconut_union_KClass, _coconut.collections.namedtuple("Invalid", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class Prefix(_coconut_union_KClass, _coconut.collections.namedtuple("Prefix", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Chunk(_coconut_union_KClass, _coconut.collections.namedtuple("Chunk", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)



if TYPE_CHECKING:  #35 (line in Coconut source)
    KClass = Valid | Invalid | Prefix | Chunk  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_KClass.__union_variants__ = (Valid, Invalid, Prefix, Chunk)  #35 (line in Coconut source)
    _coconut_union_KClass.__union__ = _coconut_union_KClass  #35 (line in Coconut source)
    KClass = _coconut_union_KClass  #35 (line in Coconut source)

class _coconut_union_ClassifierState(_coconut.union_base):  #48 (line in Coconut source)
    """data ClassifierState = ClassifierStart | ClassifierInChunk ByteString [ByteString] -- the last read is first"""  #49 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClassifierStart], _coconut.typing.Type[ClassifierInChunk]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClassifierState]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('ClassifierStart', 'ClassifierInChunk')  #48 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClassifierState = _coconut.class_named(_coconut_py_str('ClassifierState'))(_coconut_union_ClassifierState)  #48 (line in Coconut source)
class ClassifierStart(_coconut_union_ClassifierState, _coconut.collections.namedtuple("ClassifierStart", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class ClassifierInChunk(_coconut_union_ClassifierState, _coconut.NamedTuple("ClassifierInChunk", [("first", 'bytes'), ("more", 'T.Tuple[bytes, ...]')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('first', 'more')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        first: bytes  #51 (line in Coconut source)
        more: T.Tuple[bytes, ...]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, more,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'more'))  #51 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    ClassifierState = ClassifierStart | ClassifierInChunk  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_ClassifierState.__union_variants__ = (ClassifierStart, ClassifierInChunk)  #48 (line in Coconut source)
    _coconut_union_ClassifierState.__union__ = _coconut_union_ClassifierState  #48 (line in Coconut source)
    ClassifierState = _coconut_union_ClassifierState  #48 (line in Coconut source)

_paste_start = b"\x1b[200~"  #54 (line in Coconut source)
_paste_end = b"\x1b[201~"  #55 (line in Coconut source)

_buttons: T.Dict[int, Button] = {  #57 (line in Coconut source)
    0: BLeft(),  #58 (line in Coconut source)
    1: BMiddle(),  #59 (line in Coconut source)
    2: BRight(),  #60 (line in Coconut source)
    64: BScrollUp(),  #61 (line in Coconut source)
    65: BScrollDown(),  #62 (line in Coconut source)
    66: BScrollLeft(),  #63 (line in Coconut source)
    67: BScrollRight()}  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)

_button_mask = 67  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _button(status: int) -> Maybe[Button]:  #70 (line in Coconut source)
    _coconut_where_code_0 = status & _button_mask  #73 (line in Coconut source)


    if _coconut_where_code_0 in _buttons:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_buttons[_coconut_where_code_0])  #71 (line in Coconut source)
    return nothing  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_button)  #70 (line in Coconut source)


def _modifiers(status: int) -> T.Tuple[Modifier, ...]:  #76 (line in Coconut source)
    return tuple(  #76 (line in Coconut source)
        (modifier  #77 (line in Coconut source)
        for bit, modifier in ((4, MShift()), (8, MMeta()), (16, MCtrl()))  #78 (line in Coconut source)
        if status & bit))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modifiers)  #76 (line in Coconut source)


_sgr_mouse = _re.compile(br"\x1b\[<(\d+);(\d+);(\d+)([Mm])")  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _classify_mouse(s: bytes) -> KClass:  #86 (line in Coconut source)
    """A press or release of a button of the mouse, or its wheel, in either of two forms."""  #87 (line in Coconut source)
    if s.startswith(b"\x1b[<"):  #88 (line in Coconut source)
        match_ = _sgr_mouse.match(s)  #89 (line in Coconut source)
        if match_ is None:  #90 (line in Coconut source)
            return Prefix() if _re.fullmatch(br"\x1b\[<[\d;]*", s) else Invalid()  #91 (line in Coconut source)
        status, x, y = (int(match_.group(n)) for n in (1, 2, 3))  #92 (line in Coconut source)
        event = _pressed(status, x - 1, y - 1) if match_.group(4) == b"M" else _button(status).__fmap__(  #93 (line in Coconut source)
            lambda button: EvMouseUp(x - 1, y - 1, Just(button)))  #94 (line in Coconut source)
        return _coconut_tail_call_of(_valid)(event, s[match_.end():])  #96 (line in Coconut source)
    if len(s) < 6:  #97 (line in Coconut source)
        return Prefix()  #98 (line in Coconut source)
    old_status, old_x, old_y = s[3], s[4] - 33, s[5] - 33  #99 (line in Coconut source)
    old_event = Just(EvMouseUp(old_x, old_y, nothing)) if old_status & _button_mask == 3 else _pressed(  #100 (line in Coconut source)
        old_status, old_x, old_y)  #101 (line in Coconut source)
    return _coconut_tail_call_of(_valid)(old_event, s[6:])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_mouse)  #86 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _pressed(status: int, x: int, y: int) -> Maybe[Event]:  #106 (line in Coconut source)
    return _coconut_tail_call_of(_button(status).__fmap__)(  #106 (line in Coconut source)
        lambda button: EvMouseDown(x, y, button, _modifiers(status)))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pressed)  #106 (line in Coconut source)


def _valid(event: Maybe[T.Any], rest: bytes) -> KClass:  #111 (line in Coconut source)
    _coconut_case_match_to_0 = event  #112 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #113 (line in Coconut source)
        e = _coconut_sentinel  #113 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #113 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #113 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #113 (line in Coconut source)
            _coconut_case_match_check_0 = True  #113 (line in Coconut source)
    if _coconut_case_match_check_0:  #113 (line in Coconut source)
        e = _coconut_match_set_name_e  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
        return Valid(e, rest)  #113 (line in Coconut source)
    return Invalid()  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid)  #111 (line in Coconut source)


def _classify_paste(s: bytes) -> KClass:  #117 (line in Coconut source)
    _coconut_where_pasted_0, _coconut_where___0, _coconut_where_rest_0 = s[len(_paste_start):].partition(_paste_end)  #119 (line in Coconut source)


    return Valid(EvPaste(_coconut_where_pasted_0), _coconut_where_rest_0)  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_paste)  #117 (line in Coconut source)


def _classify_utf8(s: bytes) -> KClass:  #122 (line in Coconut source)
    length = 2 if s[0] < 0xE0 else 3 if s[0] < 0xF0 else 4  #123 (line in Coconut source)
    if len(s) < length:  #124 (line in Coconut source)
        return Prefix()  #125 (line in Coconut source)
    try:  #126 (line in Coconut source)
        return Valid(EvKey(KChar(s[:length].decode()), ()), s[length:])  #127 (line in Coconut source)
    except UnicodeDecodeError:  #128 (line in Coconut source)
        return Invalid()  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_utf8)  #122 (line in Coconut source)


class _Table(_coconut.NamedTuple("_Table", [("events", 'T.Any'), ("prefixes", 'frozenset[bytes]'), ("longest", 'int')])):  #132 (line in Coconut source)
    """Everything that a terminal sends, and the starts of all of it."""  #133 (line in Coconut source)


    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('events', 'prefixes', 'longest')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        events: T.Any  #132 (line in Coconut source)
        prefixes: frozenset[bytes]  #132 (line in Coconut source)
        longest: int  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (events, prefixes, longest,) = _coconut.data_field_getters(3)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('events', 'prefixes', 'longest'))  #132 (line in Coconut source)

def _classify_known(table: _Table, s: bytes) -> KClass:  #136 (line in Coconut source)
    if s in table.events:  #137 (line in Coconut source)
        return Valid(table.events[s], b"")  #138 (line in Coconut source)
    if s in table.prefixes:  #139 (line in Coconut source)
        return Prefix()  #140 (line in Coconut source)
    longest = next(  #141 (line in Coconut source)
        (n for n in range(min(table.longest, len(s)), 0, -1) if s[:n] in table.events), 0)  #142 (line in Coconut source)
    return Valid(table.events[s[:longest]], s[longest:]) if longest else Invalid()  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classify_known)  #136 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _classify(table: _Table, state: ClassifierState, s: bytes) -> KClass:  #147 (line in Coconut source)

        if _coconut.isinstance(state, ClassifierInChunk):  #149 (line in Coconut source)
            first = state.first  #149 (line in Coconut source)
            more = state.more  #149 (line in Coconut source)
            return _classify_paste(b"".join(  #149 (line in Coconut source)
                [first, *reversed(more), s]  #150 (line in Coconut source)
                )) if _paste_end in (more[0] if more else first)[-len(_paste_end):] + s else Chunk()  #151 (line in Coconut source)
        if s.startswith(_paste_start):  #152 (line in Coconut source)
            return (_classify_paste(s) if _paste_end in s else Chunk())  #153 (line in Coconut source)
        if s.startswith((b"\x1b[M", b"\x1b[<")):  #155 (line in Coconut source)
            return _classify_mouse(s)  #155 (line in Coconut source)
        if s.startswith(b"\x1b[I"):  #156 (line in Coconut source)
            return Valid(EvGainedFocus(), s[3:])  #156 (line in Coconut source)
        if s.startswith(b"\x1b[O"):  #157 (line in Coconut source)
            return Valid(EvLostFocus(), s[3:])  #157 (line in Coconut source)
        if _coconut.bool():  #158 (line in Coconut source)
            return Prefix()  #158 (line in Coconut source)
        if s[0] >= 0xC2:  #159 (line in Coconut source)
            return _classify_utf8(s)  #159 (line in Coconut source)
        return _classify_known(table, s)  #160 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('2 table, state, s', {"table": '_Table', "state": 'ClassifierState', "s": 'bytes', "return": 'KClass'})  #147 (line in Coconut source)
    def _classify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #149 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ClassifierInChunk):  #149 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is ClassifierInChunk and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, ClassifierInChunk, 'ClassifierInChunk', 2)  #149 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_2  #149 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_3[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_3[1]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                first = _coconut_match_set_name_first  #149 (line in Coconut source)
                more = _coconut_match_set_name_more  #149 (line in Coconut source)
                s = _coconut_match_set_name_s  #149 (line in Coconut source)

                if _paste_end in (more[0] if more else first)[-len(_paste_end):] + s:  #151 (line in Coconut source)
                    return _coconut_tail_call_of(_classify_paste)(b"".join(  #149 (line in Coconut source)
                        [first, *reversed(more), s]))  #150 (line in Coconut source)
                return Chunk()  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #152 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_4  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                s = _coconut_match_set_name_s  #152 (line in Coconut source)
                if s.startswith(_paste_start):  #152 (line in Coconut source)

                    if _paste_end in s:  #153 (line in Coconut source)
                        return _coconut_tail_call_of(_classify_paste)(s)  #153 (line in Coconut source)
                    return Chunk()  #153 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_0 = False  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #155 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_5  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                s = _coconut_match_set_name_s  #155 (line in Coconut source)
                if s.startswith((b"\x1b[M", b"\x1b[<")):  #155 (line in Coconut source)

                    return _coconut_tail_call_of(_classify_mouse)(s)  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_0 = False  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #156 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_6  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                s = _coconut_match_set_name_s  #156 (line in Coconut source)
                if s.startswith(b"\x1b[I"):  #156 (line in Coconut source)

                    return Valid(EvGainedFocus(), s[3:])  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_0 = False  #156 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #157 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_7  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                s = _coconut_match_set_name_s  #157 (line in Coconut source)
                if s.startswith(b"\x1b[O"):  #157 (line in Coconut source)

                    return Valid(EvLostFocus(), s[3:])  #157 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    _coconut_match_check_0 = False  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 3:  #158 (line in Coconut source)
                if _coconut_match_args[2] == b"":  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)

                return Prefix()  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #159 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                s = _coconut_match_set_name_s  #159 (line in Coconut source)
                if s[0] >= 0xC2:  #159 (line in Coconut source)

                    return _coconut_tail_call_of(_classify_utf8)(s)  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_0 = False  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("table" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #160 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_9  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                table = _coconut_match_set_name_table  #160 (line in Coconut source)
                s = _coconut_match_set_name_s  #160 (line in Coconut source)

                return _coconut_tail_call_of(_classify_known)(table, s)  #160 (line in Coconut source)



        if _coconut_match_check_0 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _classify', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




def classify(table: ClassifyMap) -> _coconut.typing.Callable[[ClassifierState, bytes], KClass]:  #163 (line in Coconut source)
    """classify :: ClassifyMap -> ClassifierState -> ByteString -> KClass"""  #164 (line in Coconut source)
    return _coconut_lambda_partial(_classify, _Table(  #165 (line in Coconut source)
        frozendict(table),  #166 (line in Coconut source)
        frozenset((sent[:n] for sent, _ in table for n in range(len(sent)))),  #167 (line in Coconut source)
        max(map(lambda sent_event: len(sent_event[0]), table), default=0)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #163 (line in Coconut source)


class Classifying(_coconut.NamedTuple("Classifying", [("state", 'ClassifierState'), ("unprocessed", 'bytes')])):  #172 (line in Coconut source)
    """What's been read, but isn't all of an event yet."""  #173 (line in Coconut source)


    #: Before anything has been read.
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('state', 'unprocessed')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        state: ClassifierState  #172 (line in Coconut source)
        unprocessed: bytes  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, unprocessed,) = _coconut.data_field_getters(2)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'unprocessed'))  #172 (line in Coconut source)

nothingRead = Classifying(ClassifierStart(), b"")  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def classifyBlock(  #180 (line in Coconut source)
    classifier: _coconut.typing.Callable[[ClassifierState, bytes], KClass],  #181 (line in Coconut source)
    before: Classifying,  #182 (line in Coconut source)
    block: bytes) -> (  #183 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Event], Classifying]):  #184 (line in Coconut source)
    """The events that another block finishes, and what's left over."""  #185 (line in Coconut source)
    return _coconut_tail_call_of(_all_events)(classifier, before.state, before.unprocessed + block, [])  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyBlock)  #180 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _all_events(  #189 (line in Coconut source)
    classifier: _coconut.typing.Callable[[ClassifierState, bytes], KClass],  #190 (line in Coconut source)
    state: ClassifierState,  #191 (line in Coconut source)
    s: bytes,  #192 (line in Coconut source)
    found: T.List[Event]) -> (  #193 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Event], Classifying]):  #194 (line in Coconut source)
    while True:  #189 (line in Coconut source)
        _coconut_case_match_to_1 = classifier(state, s) if s else Prefix()  #195 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #196 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #196 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #196 (line in Coconut source)
            event = _coconut_sentinel  #196 (line in Coconut source)
            rest = _coconut_sentinel  #196 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Valid):  #196 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Valid and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, Valid, 'Valid', 2)  #196 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #196 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_10[0]  #196 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_10[1]  #196 (line in Coconut source)
                _coconut_case_match_check_1 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_1:  #196 (line in Coconut source)
            event = _coconut_match_set_name_event  #196 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #196 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
            try:  #197 (line in Coconut source)
                _coconut_tre_check_0 = _all_events is _coconut_recursive_func_0  #197 (line in Coconut source)
            except _coconut.NameError:  #197 (line in Coconut source)
                _coconut_tre_check_0 = False  #197 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #197 (line in Coconut source)
                (classifier, state, s, found,) = (classifier, ClassifierStart(), rest, found + [event,],)  #197 (line in Coconut source)
                continue  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                return _coconut_tail_call_of(_all_events)(classifier, ClassifierStart(), rest, found + [event,])  #197 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Prefix):  #198 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Prefix and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Prefix, 'Prefix', 0)  #198 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #198 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
                return found, Classifying(state, s)  #199 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Chunk):  #200 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Chunk and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Chunk, 'Chunk', 0)  #200 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #200 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #200 (line in Coconut source)
                return found, Classifying(_longer(state, s), b"")  #201 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Invalid):  #202 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Invalid and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Invalid, 'Invalid', 0)  #202 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #202 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #202 (line in Coconut source)
                return found, nothingRead  #203 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Valid) or _coconut.isinstance(_coconut_case_match_to_1, Prefix) or _coconut.isinstance(_coconut_case_match_to_1, Chunk) or _coconut.isinstance(_coconut_case_match_to_1, Invalid):  #195 (line in Coconut source)
                    _coconut.match_already_handled()  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #195 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #195 (line in Coconut source)
        return None  #189 (line in Coconut source)
_coconut_recursive_func_0 = _all_events  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_events)  #189 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    def _longer(state: ClassifierState, s: bytes) -> ClassifierState:  #206 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #206 (line in Coconut source)
            if _coconut.isinstance(state, ClassifierStart) or _coconut.isinstance(state, ClassifierInChunk):  #206 (line in Coconut source)
                pass  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                _coconut.match_must_be_total(state)  #206 (line in Coconut source)
        if _coconut.isinstance(state, ClassifierStart):  #208 (line in Coconut source)
            return ClassifierInChunk(s, ())  #208 (line in Coconut source)
        if _coconut.isinstance(state, ClassifierInChunk):  #209 (line in Coconut source)
            first = state.first  #209 (line in Coconut source)
            more = state.more  #209 (line in Coconut source)
            return ClassifierInChunk(first, (s, *more))  #209 (line in Coconut source)


        raise _coconut.NotImplementedError  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_match_params('1 state, s', {"state": 'ClassifierState', "s": 'bytes', "return": 'ClassifierState'})  #206 (line in Coconut source)
    def _longer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ClassifierStart):  #208 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ClassifierStart and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, ClassifierStart, 'ClassifierStart', 0)  #208 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_15  #208 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                s = _coconut_match_set_name_s  #208 (line in Coconut source)

                return ClassifierInChunk(s, ())  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ClassifierInChunk):  #209 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is ClassifierInChunk and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, ClassifierInChunk, 'ClassifierInChunk', 2)  #209 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_18  #209 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_19[0]  #209 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_19[1]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                first = _coconut_match_set_name_first  #209 (line in Coconut source)
                more = _coconut_match_set_name_more  #209 (line in Coconut source)
                s = _coconut_match_set_name_s  #209 (line in Coconut source)

                return ClassifierInChunk(first, (s, *more))  #209 (line in Coconut source)



        if _coconut_match_check_1 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _longer', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




__all__ = [  #212 (line in Coconut source)
    "KClass",  #213 (line in Coconut source)
    "ClassifierState",  #214 (line in Coconut source)
    "classify",  #215 (line in Coconut source)
    "Classifying",  #216 (line in Coconut source)
    "nothingRead",  #217 (line in Coconut source)
    "classifyBlock",  #218 (line in Coconut source)
    "Valid",  #219 (line in Coconut source)
    "Invalid",  #220 (line in Coconut source)
    "Prefix",  #221 (line in Coconut source)
    "Chunk",  #222 (line in Coconut source)
    "ClassifierStart",  #223 (line in Coconut source)
    "ClassifierInChunk"]  #224 (line in Coconut source)
