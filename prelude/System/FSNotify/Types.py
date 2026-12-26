#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3aeb26e3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/FSNotify/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FSNotify.Types (from the fsnotify package): events, and how to watch
for them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import putStrLn  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #10 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #11 (line in Coconut source)


class _coconut_union_EventIsDirectory(_coconut.union_base):  #14 (line in Coconut source)
    """data EventIsDirectory = IsFile | IsDirectory"""  #15 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[IsFile], _coconut.typing.Type[IsDirectory]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EventIsDirectory]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('IsFile', 'IsDirectory')  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EventIsDirectory = _coconut.class_named(_coconut_py_str('EventIsDirectory'))(_coconut_union_EventIsDirectory)  #14 (line in Coconut source)
class IsFile(_coconut_union_EventIsDirectory, _coconut.collections.namedtuple("IsFile", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

class IsDirectory(_coconut_union_EventIsDirectory, _coconut.collections.namedtuple("IsDirectory", ()), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ()  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)



if TYPE_CHECKING:  #14 (line in Coconut source)
    EventIsDirectory = IsFile | IsDirectory  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_EventIsDirectory.__union_variants__ = (IsFile, IsDirectory)  #14 (line in Coconut source)
    _coconut_union_EventIsDirectory.__union__ = _coconut_union_EventIsDirectory  #14 (line in Coconut source)
    EventIsDirectory = _coconut_union_EventIsDirectory  #14 (line in Coconut source)

class _coconut_union_Event(_coconut.union_base):  #20 (line in Coconut source)
    """
    data Event = Added {eventPath :: FilePath, eventTime :: UTCTime, eventIsDirectory :: EventIsDirectory} | Modified {..} | ModifiedAttributes {..} | Removed {..} | WatchedDirectoryRemoved {..} | CloseWrite {..} | Unknown {.., eventString :: String}
    -- something that happened to a file, or to what's in a directory.
    --  A file that's renamed is Removed and then Added
    """  #25 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Added], _coconut.typing.Type[Modified], _coconut.typing.Type[ModifiedAttributes], _coconut.typing.Type[Removed], _coconut.typing.Type[WatchedDirectoryRemoved], _coconut.typing.Type[CloseWrite], _coconut.typing.Type[Unknown]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Event]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Added', 'Modified', 'ModifiedAttributes', 'Removed', 'WatchedDirectoryRemoved', 'CloseWrite', 'Unknown')  #20 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Event = _coconut.class_named(_coconut_py_str('Event'))(_coconut_union_Event)  #20 (line in Coconut source)
class Added(_coconut_union_Event, _coconut.NamedTuple("Added", [("eventPath", 'str'), ("eventTime", 'UTCTime'), ("eventIsDirectory", 'EventIsDirectory')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('eventPath', 'eventTime', 'eventIsDirectory')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        eventPath: str  #26 (line in Coconut source)
        eventTime: UTCTime  #26 (line in Coconut source)
        eventIsDirectory: EventIsDirectory  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventPath, eventTime, eventIsDirectory,) = _coconut.data_field_getters(3)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventPath', 'eventTime', 'eventIsDirectory'))  #26 (line in Coconut source)
class Modified(_coconut_union_Event, _coconut.NamedTuple("Modified", [("eventPath", 'str'), ("eventTime", 'UTCTime'), ("eventIsDirectory", 'EventIsDirectory')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('eventPath', 'eventTime', 'eventIsDirectory')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        eventPath: str  #27 (line in Coconut source)
        eventTime: UTCTime  #27 (line in Coconut source)
        eventIsDirectory: EventIsDirectory  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventPath, eventTime, eventIsDirectory,) = _coconut.data_field_getters(3)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventPath', 'eventTime', 'eventIsDirectory'))  #27 (line in Coconut source)

class ModifiedAttributes(_coconut_union_Event, _coconut.NamedTuple("ModifiedAttributes", [("eventPath", 'str'), ("eventTime", 'UTCTime'), ("eventIsDirectory", 'EventIsDirectory')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('eventPath', 'eventTime', 'eventIsDirectory')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        eventPath: str  #29 (line in Coconut source)
        eventTime: UTCTime  #29 (line in Coconut source)
        eventIsDirectory: EventIsDirectory  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventPath, eventTime, eventIsDirectory,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventPath', 'eventTime', 'eventIsDirectory'))  #29 (line in Coconut source)

class Removed(_coconut_union_Event, _coconut.NamedTuple("Removed", [("eventPath", 'str'), ("eventTime", 'UTCTime'), ("eventIsDirectory", 'EventIsDirectory')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('eventPath', 'eventTime', 'eventIsDirectory')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        eventPath: str  #35 (line in Coconut source)
        eventTime: UTCTime  #35 (line in Coconut source)
        eventIsDirectory: EventIsDirectory  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventPath, eventTime, eventIsDirectory,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventPath', 'eventTime', 'eventIsDirectory'))  #35 (line in Coconut source)

class WatchedDirectoryRemoved(_coconut_union_Event, _coconut.NamedTuple("WatchedDirectoryRemoved", [("eventPath", 'str'), ("eventTime", 'UTCTime'), ("eventIsDirectory", 'EventIsDirectory')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('eventPath', 'eventTime', 'eventIsDirectory')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        eventPath: str  #37 (line in Coconut source)
        eventTime: UTCTime  #37 (line in Coconut source)
        eventIsDirectory: EventIsDirectory  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventPath, eventTime, eventIsDirectory,) = _coconut.data_field_getters(3)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventPath', 'eventTime', 'eventIsDirectory'))  #37 (line in Coconut source)

class CloseWrite(_coconut_union_Event, _coconut.NamedTuple("CloseWrite", [("eventPath", 'str'), ("eventTime", 'UTCTime'), ("eventIsDirectory", 'EventIsDirectory')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('eventPath', 'eventTime', 'eventIsDirectory')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        eventPath: str  #43 (line in Coconut source)
        eventTime: UTCTime  #43 (line in Coconut source)
        eventIsDirectory: EventIsDirectory  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventPath, eventTime, eventIsDirectory,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventPath', 'eventTime', 'eventIsDirectory'))  #43 (line in Coconut source)

class Unknown(_coconut_union_Event, _coconut.NamedTuple("Unknown", [("eventPath", 'str'), ("eventTime", 'UTCTime'), ("eventIsDirectory", 'EventIsDirectory'), ("eventString", 'str')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('eventPath', 'eventTime', 'eventIsDirectory', 'eventString')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        eventPath: str  #49 (line in Coconut source)
        eventTime: UTCTime  #49 (line in Coconut source)
        eventIsDirectory: EventIsDirectory  #49 (line in Coconut source)
        eventString: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventPath, eventTime, eventIsDirectory, eventString,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventPath', 'eventTime', 'eventIsDirectory', 'eventString'))  #49 (line in Coconut source)


#: type EventChannel = Chan Event
if TYPE_CHECKING:  #20 (line in Coconut source)
    Event = Added | Modified | ModifiedAttributes | Removed | WatchedDirectoryRemoved | CloseWrite | Unknown  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_Event.__union_variants__ = (Added, Modified, ModifiedAttributes, Removed, WatchedDirectoryRemoved, CloseWrite, Unknown)  #20 (line in Coconut source)
    _coconut_union_Event.__union__ = _coconut_union_Event  #20 (line in Coconut source)
    Event = _coconut_union_Event  #20 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    EventChannel = _coconut.TypeAliasType("EventChannel", 'Chan[Event]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    EventChannel = _coconut_type_alias('EventChannel', 'Chan[Event]', _coconut.globals())  #58 (line in Coconut source)


#: type ActionPredicate = Event -> Bool
#: -- which events to pay attention to
if TYPE_CHECKING:  #62 (line in Coconut source)
    ActionPredicate = _coconut.TypeAliasType("ActionPredicate", '_coconut.typing.Callable[[Event], bool]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    ActionPredicate = _coconut_type_alias('ActionPredicate', '_coconut.typing.Callable[[Event], bool]', _coconut.globals())  #62 (line in Coconut source)


#: type Action = Event -> IO ()
if TYPE_CHECKING:  #65 (line in Coconut source)
    Action = _coconut.TypeAliasType("Action", '_coconut.typing.Callable[[Event], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    Action = _coconut_type_alias('Action', '_coconut.typing.Callable[[Event], IO[T.Any]]', _coconut.globals())  #65 (line in Coconut source)


#: type StopListening = IO ()
#: -- what stops one watch
if TYPE_CHECKING:  #69 (line in Coconut source)
    StopListening = _coconut.TypeAliasType("StopListening", 'IO[Unit]')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    StopListening = _coconut_type_alias('StopListening', 'IO[Unit]', _coconut.globals())  #69 (line in Coconut source)


#: how something watches a directory: whether to watch those inside of it too,
#: which one, and what to do with each event, which should be quick
if TYPE_CHECKING:  #73 (line in Coconut source)
    _Listen = _coconut.TypeAliasType("_Listen", '_coconut.typing.Callable[[bool, str, Action], IO[StopListening]]')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _Listen = _coconut_type_alias('_Listen', '_coconut.typing.Callable[[bool, str, Action], IO[StopListening]]', _coconut.globals())  #73 (line in Coconut source)



class _coconut_union_WatchMode(_coconut.union_base):  #76 (line in Coconut source)
    """
    data WatchMode = WatchModePoll {watchModePollInterval :: Int} | WatchModeOS
    -- by looking at the whole directory every so many microseconds, or by
    --  being told by the operating system, which this can only do on Linux
    """  #81 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[WatchModePoll], _coconut.typing.Type[WatchModeOS]], ...]]'  #76 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_WatchMode]]'  #76 (line in Coconut source)
    else:  #76 (line in Coconut source)
        _coconut_union_variants = ('WatchModePoll', 'WatchModeOS')  #76 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_WatchMode = _coconut.class_named(_coconut_py_str('WatchMode'))(_coconut_union_WatchMode)  #76 (line in Coconut source)
class WatchModePoll(_coconut_union_WatchMode, _coconut.NamedTuple("WatchModePoll", [("watchModePollInterval", 'int')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('watchModePollInterval',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        watchModePollInterval: int  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (watchModePollInterval,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('watchModePollInterval',))  #82 (line in Coconut source)
class WatchModeOS(_coconut_union_WatchMode, _coconut.collections.namedtuple("WatchModeOS", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)



if TYPE_CHECKING:  #76 (line in Coconut source)
    WatchMode = WatchModePoll | WatchModeOS  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _coconut_union_WatchMode.__union_variants__ = (WatchModePoll, WatchModeOS)  #76 (line in Coconut source)
    _coconut_union_WatchMode.__union__ = _coconut_union_WatchMode  #76 (line in Coconut source)
    WatchMode = _coconut_union_WatchMode  #76 (line in Coconut source)

class _coconut_union_ThreadingMode(_coconut.union_base):  #86 (line in Coconut source)
    """
    data ThreadingMode = SingleThread | ThreadPerWatch | ThreadPerEvent
    -- which thread actions run in: one for the whole manager, so only one
    --  runs at a time; one for each watch; or a new one for each event
    """  #91 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SingleThread], _coconut.typing.Type[ThreadPerWatch], _coconut.typing.Type[ThreadPerEvent]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ThreadingMode]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('SingleThread', 'ThreadPerWatch', 'ThreadPerEvent')  #86 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ThreadingMode = _coconut.class_named(_coconut_py_str('ThreadingMode'))(_coconut_union_ThreadingMode)  #86 (line in Coconut source)
class SingleThread(_coconut_union_ThreadingMode, _coconut.collections.namedtuple("SingleThread", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class ThreadPerWatch(_coconut_union_ThreadingMode, _coconut.collections.namedtuple("ThreadPerWatch", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

class ThreadPerEvent(_coconut_union_ThreadingMode, _coconut.collections.namedtuple("ThreadPerEvent", ()), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ()  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)



if TYPE_CHECKING:  #86 (line in Coconut source)
    ThreadingMode = SingleThread | ThreadPerWatch | ThreadPerEvent  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_ThreadingMode.__union_variants__ = (SingleThread, ThreadPerWatch, ThreadPerEvent)  #86 (line in Coconut source)
    _coconut_union_ThreadingMode.__union__ = _coconut_union_ThreadingMode  #86 (line in Coconut source)
    ThreadingMode = _coconut_union_ThreadingMode  #86 (line in Coconut source)

class WatchConfig(_coconut.NamedTuple("WatchConfig", [("confWatchMode", 'WatchMode'), ("confThreadingMode", 'ThreadingMode'), ("confOnHandlerException", '_coconut.typing.Callable[[Exception], IO[T.Any]]')])):  #97 (line in Coconut source)
    """
    data WatchConfig = WatchConfig {confWatchMode :: WatchMode, confThreadingMode :: ThreadingMode, confOnHandlerException :: SomeException -> IO ()}
    """  #106 (line in Coconut source)


    #: act :: ActionPredicate
    #: -- every event
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('confWatchMode', 'confThreadingMode', 'confOnHandlerException')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        confWatchMode: WatchMode  #97 (line in Coconut source)
        confThreadingMode: ThreadingMode  #97 (line in Coconut source)
        confOnHandlerException: _coconut.typing.Callable[[Exception], IO[T.Any]]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confWatchMode, confThreadingMode, confOnHandlerException,) = _coconut.data_field_getters(3)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    def __new__(cls,  #97 (line in Coconut source)
        confWatchMode: WatchMode=WatchModeOS(),  #98 (line in Coconut source)
        confThreadingMode: ThreadingMode=SingleThread(),  #99 (line in Coconut source)
        confOnHandlerException: _coconut.typing.Callable[[Exception], IO[T.Any]]=lambda e: putStrLn(  #100 (line in Coconut source)
            f"fsnotify: handler threw exception: {e!r}")):  #101 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (confWatchMode, confThreadingMode, confOnHandlerException))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #97 (line in Coconut source)
        _field_defaults = {"confWatchMode": __new__.__defaults__[0], "confThreadingMode": __new__.__defaults__[1], "confOnHandlerException": __new__.__defaults__[2]}  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confWatchMode', 'confThreadingMode', 'confOnHandlerException'))  #97 (line in Coconut source)

act: ActionPredicate = const(True)  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


__all__ = [  #114 (line in Coconut source)
    "EventIsDirectory",  #115 (line in Coconut source)
    "Event",  #116 (line in Coconut source)
    "WatchMode",  #117 (line in Coconut source)
    "ThreadingMode",  #118 (line in Coconut source)
    "WatchConfig",  #119 (line in Coconut source)
    "act",  #120 (line in Coconut source)
    "EventChannel",  #121 (line in Coconut source)
    "ActionPredicate",  #122 (line in Coconut source)
    "Action",  #123 (line in Coconut source)
    "StopListening",  #124 (line in Coconut source)
    "IsFile",  #125 (line in Coconut source)
    "IsDirectory",  #126 (line in Coconut source)
    "Added",  #127 (line in Coconut source)
    "Modified",  #128 (line in Coconut source)
    "ModifiedAttributes",  #129 (line in Coconut source)
    "Removed",  #130 (line in Coconut source)
    "WatchedDirectoryRemoved",  #131 (line in Coconut source)
    "CloseWrite",  #132 (line in Coconut source)
    "Unknown",  #133 (line in Coconut source)
    "WatchModePoll",  #134 (line in Coconut source)
    "WatchModeOS",  #135 (line in Coconut source)
    "SingleThread",  #136 (line in Coconut source)
    "ThreadPerWatch",  #137 (line in Coconut source)
    "ThreadPerEvent"]  #138 (line in Coconut source)
