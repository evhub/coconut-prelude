#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc960008

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Options.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Options: ShakeOptions, which say how to build, and
the types of what's in them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import putStrLn  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.util import deriving  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3f_U3d_U3d  #13 (line in Coconut source)


class _coconut_union_Verbosity(_coconut.union_base):  #16 (line in Coconut source)
    """
    data Verbosity = Silent | Error | Warn | Info | Verbose | Diagnostic
    -- which messages to show, each with everything before it
    """  #20 (line in Coconut source)
# nothing
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Silent], _coconut.typing.Type[Error], _coconut.typing.Type[Warn], _coconut.typing.Type[Info], _coconut.typing.Type[Verbose], _coconut.typing.Type[Diagnostic]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Verbosity]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('Silent', 'Error', 'Warn', 'Info', 'Verbose', 'Diagnostic')  #16 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Verbosity'))(_coconut_union_Verbosity)  #16 (line in Coconut source)
class Silent(_coconut_union_Verbosity, _coconut.collections.namedtuple("Silent", ()), _coconut.union_variant):  #22 (line in Coconut source)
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

# only errors
class Error(_coconut_union_Verbosity, _coconut.collections.namedtuple("Error", ()), _coconut.union_variant):  #24 (line in Coconut source)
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

class Warn(_coconut_union_Verbosity, _coconut.collections.namedtuple("Warn", ()), _coconut.union_variant):  #25 (line in Coconut source)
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

# what traced actions (such as commands) are run, and for what
class Info(_coconut_union_Verbosity, _coconut.collections.namedtuple("Info", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

# whole command lines
class Verbose(_coconut_union_Verbosity, _coconut.collections.namedtuple("Verbose", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

# everything, for debugging
class Diagnostic(_coconut_union_Verbosity, _coconut.collections.namedtuple("Diagnostic", ()), _coconut.union_variant):  #31 (line in Coconut source)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    Verbosity = Silent | Error | Warn | Info | Verbose | Diagnostic  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_Verbosity.__union_variants__ = (Silent, Error, Warn, Info, Verbose, Diagnostic)  #16 (line in Coconut source)
    _coconut_union_Verbosity.__union__ = _coconut_union_Verbosity  #16 (line in Coconut source)
    Verbosity = _coconut_union_Verbosity  #16 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(Verbosity)  #34 (line in Coconut source)


class _coconut_union_Rebuild(_coconut.union_base):  #37 (line in Coconut source)
    """
    data Rebuild = RebuildNow | RebuildNormal | RebuildLater
    -- for a file: always, if it's out of date, or not even then
    """  #41 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RebuildNow], _coconut.typing.Type[RebuildNormal], _coconut.typing.Type[RebuildLater]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Rebuild]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('RebuildNow', 'RebuildNormal', 'RebuildLater')  #37 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Rebuild'))(_coconut_union_Rebuild)  #37 (line in Coconut source)
class RebuildNow(_coconut_union_Rebuild, _coconut.collections.namedtuple("RebuildNow", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class RebuildNormal(_coconut_union_Rebuild, _coconut.collections.namedtuple("RebuildNormal", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class RebuildLater(_coconut_union_Rebuild, _coconut.collections.namedtuple("RebuildLater", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)



if TYPE_CHECKING:  #37 (line in Coconut source)
    Rebuild = RebuildNow | RebuildNormal | RebuildLater  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_Rebuild.__union_variants__ = (RebuildNow, RebuildNormal, RebuildLater)  #37 (line in Coconut source)
    _coconut_union_Rebuild.__union__ = _coconut_union_Rebuild  #37 (line in Coconut source)
    Rebuild = _coconut_union_Rebuild  #37 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(Rebuild)  #47 (line in Coconut source)


class _coconut_union_Lint(_coconut.union_base):  #50 (line in Coconut source)
    """
    data Lint = LintBasic
    -- checks that rules don't do what they shouldn't: change the current
    --  directory, or anything that was already depended on, or use files that
    --  they don't need (see trackRead)
    """  #56 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[LintBasic], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lint]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('LintBasic',)  #50 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Lint'))(_coconut_union_Lint)  #50 (line in Coconut source)
class LintBasic(_coconut_union_Lint, _coconut.collections.namedtuple("LintBasic", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    Lint = LintBasic  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_Lint.__union_variants__ = (LintBasic,)  #50 (line in Coconut source)
    _coconut_union_Lint.__union__ = _coconut_union_Lint  #50 (line in Coconut source)
    Lint = _coconut_union_Lint  #50 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(Lint)  #60 (line in Coconut source)


class _coconut_union_Change(_coconut.union_base):  #63 (line in Coconut source)
    """
    data Change
    -- how to tell whether a file has changed
    """  #67 (line in Coconut source)
# by when it was modified
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChangeModtime], _coconut.typing.Type[ChangeDigest], _coconut.typing.Type[ChangeModtimeAndDigest], _coconut.typing.Type[ChangeModtimeAndDigestInput], _coconut.typing.Type[ChangeModtimeOrDigest]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Change]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('ChangeModtime', 'ChangeDigest', 'ChangeModtimeAndDigest', 'ChangeModtimeAndDigestInput', 'ChangeModtimeOrDigest')  #63 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Change'))(_coconut_union_Change)  #63 (line in Coconut source)
class ChangeModtime(_coconut_union_Change, _coconut.collections.namedtuple("ChangeModtime", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

# by what's in it
class ChangeDigest(_coconut_union_Change, _coconut.collections.namedtuple("ChangeDigest", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

# by both, with the digest only computed if it was modified; or only for source files
class ChangeModtimeAndDigest(_coconut_union_Change, _coconut.collections.namedtuple("ChangeModtimeAndDigest", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class ChangeModtimeAndDigestInput(_coconut_union_Change, _coconut.collections.namedtuple("ChangeModtimeAndDigestInput", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

# if either has changed
class ChangeModtimeOrDigest(_coconut_union_Change, _coconut.collections.namedtuple("ChangeModtimeOrDigest", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)



if TYPE_CHECKING:  #63 (line in Coconut source)
    Change = ChangeModtime | ChangeDigest | ChangeModtimeAndDigest | ChangeModtimeAndDigestInput | ChangeModtimeOrDigest  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_Change.__union_variants__ = (ChangeModtime, ChangeDigest, ChangeModtimeAndDigest, ChangeModtimeAndDigestInput, ChangeModtimeOrDigest)  #63 (line in Coconut source)
    _coconut_union_Change.__union__ = _coconut_union_Change  #63 (line in Coconut source)
    Change = _coconut_union_Change  #63 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(Change)  #79 (line in Coconut source)


class Progress(_coconut.typing.NamedTuple("Progress", [("isFailure", 'Maybe[str]'), ("countSkipped", 'int'), ("countBuilt", 'int'), ("countUnknown", 'int'), ("countTodo", 'int'), ("timeSkipped", 'float'), ("timeBuilt", 'float'), ("timeUnknown", 'float'), ("timeTodo", '(_coconut.typing.Tuple[float, int])')])):  #82 (line in Coconut source)
    """
    data Progress
    -- how far along a build is: how many rules were up to date, have run,
    --  were run before but aren't known to be needed, and are known to be
    --  but haven't finished, and how long each took (the last time); for the
    --  last, also how many have never run
    """  #99 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('isFailure', 'countSkipped', 'countBuilt', 'countUnknown', 'countTodo', 'timeSkipped', 'timeBuilt', 'timeUnknown', 'timeTodo')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        isFailure: Maybe[str]  #82 (line in Coconut source)
        countSkipped: int  #82 (line in Coconut source)
        countBuilt: int  #82 (line in Coconut source)
        countUnknown: int  #82 (line in Coconut source)
        countTodo: int  #82 (line in Coconut source)
        timeSkipped: float  #82 (line in Coconut source)
        timeBuilt: float  #82 (line in Coconut source)
        timeUnknown: float  #82 (line in Coconut source)
        timeTodo: (_coconut.typing.Tuple[float, int])  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isFailure, countSkipped, countBuilt, countUnknown, countTodo, timeSkipped, timeBuilt, timeUnknown, timeTodo,) = _coconut.data_field_getters(9)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    def __new__(cls,  #82 (line in Coconut source)
        isFailure: Maybe[str]=nothing,  #83 (line in Coconut source)
        countSkipped: int=0,  #84 (line in Coconut source)
        countBuilt: int=0,  #85 (line in Coconut source)
        countUnknown: int=0,  #86 (line in Coconut source)
        countTodo: int=0,  #87 (line in Coconut source)
        timeSkipped: float=0.0,  #88 (line in Coconut source)
        timeBuilt: float=0.0,  #89 (line in Coconut source)
        timeUnknown: float=0.0,  #90 (line in Coconut source)
        timeTodo: (_coconut.typing.Tuple[float, int])=(0.0, 0)):  #91 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (isFailure, countSkipped, countBuilt, countUnknown, countTodo, timeSkipped, timeBuilt, timeUnknown, timeTodo))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #82 (line in Coconut source)
        _field_defaults = {"isFailure": __new__.__defaults__[0], "countSkipped": __new__.__defaults__[1], "countBuilt": __new__.__defaults__[2], "countUnknown": __new__.__defaults__[3], "countTodo": __new__.__defaults__[4], "timeSkipped": __new__.__defaults__[5], "timeBuilt": __new__.__defaults__[6], "timeUnknown": __new__.__defaults__[7], "timeTodo": __new__.__defaults__[8]}  #82 (line in Coconut source)

    @staticmethod  #100 (line in Coconut source)
    def __mempty__() -> Progress:  #101 (line in Coconut source)
        return Progress()  #101 (line in Coconut source)


    def __mappend__(self, other: Progress) -> Progress:  #103 (line in Coconut source)
        return Progress(  #103 (line in Coconut source)
            (alt)(self.isFailure, other.isFailure),  #104 (line in Coconut source)
            self.countSkipped + other.countSkipped,  #105 (line in Coconut source)
            self.countBuilt + other.countBuilt,  #106 (line in Coconut source)
            self.countUnknown + other.countUnknown,  #107 (line in Coconut source)
            self.countTodo + other.countTodo,  #108 (line in Coconut source)
            self.timeSkipped + other.timeSkipped,  #109 (line in Coconut source)
            self.timeBuilt + other.timeBuilt,  #110 (line in Coconut source)
            self.timeUnknown + other.timeUnknown,  #111 (line in Coconut source)
            (self.timeTodo[0] + other.timeTodo[0], self.timeTodo[1] + other.timeTodo[1]))  #112 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isFailure', 'countSkipped', 'countBuilt', 'countUnknown', 'countTodo', 'timeSkipped', 'timeBuilt', 'timeUnknown', 'timeTodo'))  #103 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def _print(_: Verbosity, msg: str) -> IO[Unit]:  #116 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(msg)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_print)  #116 (line in Coconut source)


class ShakeOptions(_coconut.typing.NamedTuple("ShakeOptions", [("shakeFiles", 'str'), ("shakeThreads", 'int'), ("shakeVersion", 'str'), ("shakeVerbosity", 'Verbosity'), ("shakeStaunch", 'bool'), ("shakeReport", '_coconut.typing.Sequence[str]'), ("shakeLint", 'Maybe[Lint]'), ("shakeLintIgnore", '_coconut.typing.Sequence[str]'), ("shakeLintWatch", '_coconut.typing.Sequence[str]'), ("shakeCommandOptions", '_coconut.typing.Sequence[T.Any]'), ("shakeRebuild", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Rebuild, str])]'), ("shakeAbbreviations", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("shakeTimings", 'bool'), ("shakeRunCommands", 'bool'), ("shakeChange", 'Change'), ("shakeCreationCheck", 'bool'), ("shakeLiveFiles", '_coconut.typing.Sequence[str]'), ("shakeVersionIgnore", 'bool'), ("shakeColor", 'bool'), ("shakeShare", 'Maybe[str]'), ("shakeSymlink", 'bool'), ("shakeNeedDirectory", 'bool'), ("shakeAllowRedefineRules", 'bool'), ("shakeProgress", '_coconut.typing.Callable[[IO[Progress]], IO[Unit]]'), ("shakeOutput", '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]'), ("shakeTrace", '_coconut.typing.Callable[[str, str, bool], IO[Unit]]'), ("shakeExtra", '_coconut.typing.Sequence[T.Any]')])):  #119 (line in Coconut source)
    """
    data ShakeOptions
    -- change some of shakeOptions' with shakeOptions._replace(...):
    --  shakeFiles         the directory to keep what was built in
    --  shakeThreads       how many rules to run at once (0 for one per processor)
    --  shakeVersion       the version of the rules; everything is built again
    --                      if it changes
    --  shakeVerbosity     which messages to show
    --  shakeStaunch       whether to go on after an error with what doesn't
    --                      depend on what failed
    --  shakeReport        files to write a profile of the build to (as .json,
    --                      or as .trace, for a browser's chrome://tracing)
    --  shakeLint          what to check while building
    --  shakeLintIgnore    patterns of files that trackRead and trackWrite ignore
    --  shakeLintWatch     patterns of files that no rule may change
    --  shakeCommandOptions options for every command
    --  shakeRebuild       which files to always or never rebuild
    --  shakeAbbreviations what to replace in messages
    --  shakeTimings       whether to say how long each phase took
    --  shakeRunCommands   whether commands whose results aren't used do anything
    --  shakeChange        how to tell whether a file has changed
    --  shakeCreationCheck whether a rule has to make its file
    --  shakeLiveFiles     files to write a list of every file that's needed to
    --  shakeVersionIgnore whether to ignore shakeVersion
    --  shakeColor         whether shakeArgs prints in color
    --  shakeShare         a directory of what other builds have built, to use
    --                      instead of building it again
    --  shakeSymlink       whether to link to shared files rather than copy them
    --  shakeNeedDirectory whether need works on directories
    --  shakeAllowRedefineRules whether a kind of rule can be defined twice
    --  shakeProgress      what to do with the progress while building
    --  shakeOutput        how to show messages
    --  shakeTrace         what to run before (True) and after each traced action,
    --                      with what it's for and its name
    --  shakeExtra         values that rules can use, one of each type (see
    --                      addShakeExtra)
    """  #184 (line in Coconut source)


#: shakeOptions :: ShakeOptions
#: -- the defaults
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('shakeFiles', 'shakeThreads', 'shakeVersion', 'shakeVerbosity', 'shakeStaunch', 'shakeReport', 'shakeLint', 'shakeLintIgnore', 'shakeLintWatch', 'shakeCommandOptions', 'shakeRebuild', 'shakeAbbreviations', 'shakeTimings', 'shakeRunCommands', 'shakeChange', 'shakeCreationCheck', 'shakeLiveFiles', 'shakeVersionIgnore', 'shakeColor', 'shakeShare', 'shakeSymlink', 'shakeNeedDirectory', 'shakeAllowRedefineRules', 'shakeProgress', 'shakeOutput', 'shakeTrace', 'shakeExtra')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        shakeFiles: str  #119 (line in Coconut source)
        shakeThreads: int  #119 (line in Coconut source)
        shakeVersion: str  #119 (line in Coconut source)
        shakeVerbosity: Verbosity  #119 (line in Coconut source)
        shakeStaunch: bool  #119 (line in Coconut source)
        shakeReport: _coconut.typing.Sequence[str]  #119 (line in Coconut source)
        shakeLint: Maybe[Lint]  #119 (line in Coconut source)
        shakeLintIgnore: _coconut.typing.Sequence[str]  #119 (line in Coconut source)
        shakeLintWatch: _coconut.typing.Sequence[str]  #119 (line in Coconut source)
        shakeCommandOptions: _coconut.typing.Sequence[T.Any]  #119 (line in Coconut source)
        shakeRebuild: _coconut.typing.Sequence[(_coconut.typing.Tuple[Rebuild, str])]  #119 (line in Coconut source)
        shakeAbbreviations: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #119 (line in Coconut source)
        shakeTimings: bool  #119 (line in Coconut source)
        shakeRunCommands: bool  #119 (line in Coconut source)
        shakeChange: Change  #119 (line in Coconut source)
        shakeCreationCheck: bool  #119 (line in Coconut source)
        shakeLiveFiles: _coconut.typing.Sequence[str]  #119 (line in Coconut source)
        shakeVersionIgnore: bool  #119 (line in Coconut source)
        shakeColor: bool  #119 (line in Coconut source)
        shakeShare: Maybe[str]  #119 (line in Coconut source)
        shakeSymlink: bool  #119 (line in Coconut source)
        shakeNeedDirectory: bool  #119 (line in Coconut source)
        shakeAllowRedefineRules: bool  #119 (line in Coconut source)
        shakeProgress: _coconut.typing.Callable[[IO[Progress]], IO[Unit]]  #119 (line in Coconut source)
        shakeOutput: _coconut.typing.Callable[[Verbosity, str], IO[Unit]]  #119 (line in Coconut source)
        shakeTrace: _coconut.typing.Callable[[str, str, bool], IO[Unit]]  #119 (line in Coconut source)
        shakeExtra: _coconut.typing.Sequence[T.Any]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shakeFiles, shakeThreads, shakeVersion, shakeVerbosity, shakeStaunch, shakeReport, shakeLint, shakeLintIgnore, shakeLintWatch, shakeCommandOptions, shakeRebuild, shakeAbbreviations, shakeTimings, shakeRunCommands, shakeChange, shakeCreationCheck, shakeLiveFiles, shakeVersionIgnore, shakeColor, shakeShare, shakeSymlink, shakeNeedDirectory, shakeAllowRedefineRules, shakeProgress, shakeOutput, shakeTrace, shakeExtra,) = _coconut.data_field_getters(27)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    def __new__(cls,  #119 (line in Coconut source)
        shakeFiles: str=".shake",  #120 (line in Coconut source)
        shakeThreads: int=1,  #121 (line in Coconut source)
        shakeVersion: str="1",  #122 (line in Coconut source)
        shakeVerbosity: Verbosity=Info(),  #123 (line in Coconut source)
        shakeStaunch: bool=False,  #124 (line in Coconut source)
        shakeReport: _coconut.typing.Sequence[str]=(),  #125 (line in Coconut source)
        shakeLint: Maybe[Lint]=nothing,  #126 (line in Coconut source)
        shakeLintIgnore: _coconut.typing.Sequence[str]=(),  #127 (line in Coconut source)
        shakeLintWatch: _coconut.typing.Sequence[str]=(),  #128 (line in Coconut source)
        shakeCommandOptions: _coconut.typing.Sequence[T.Any]=(),  #129 (line in Coconut source)
        shakeRebuild: _coconut.typing.Sequence[(_coconut.typing.Tuple[Rebuild, str])]=(),  #130 (line in Coconut source)
        shakeAbbreviations: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=(),  #131 (line in Coconut source)
        shakeTimings: bool=False,  #132 (line in Coconut source)
        shakeRunCommands: bool=True,  #133 (line in Coconut source)
        shakeChange: Change=ChangeModtime(),  #134 (line in Coconut source)
        shakeCreationCheck: bool=True,  #135 (line in Coconut source)
        shakeLiveFiles: _coconut.typing.Sequence[str]=(),  #136 (line in Coconut source)
        shakeVersionIgnore: bool=False,  #137 (line in Coconut source)
        shakeColor: bool=False,  #138 (line in Coconut source)
        shakeShare: Maybe[str]=nothing,  #139 (line in Coconut source)
        shakeSymlink: bool=False,  #140 (line in Coconut source)
        shakeNeedDirectory: bool=False,  #141 (line in Coconut source)
        shakeAllowRedefineRules: bool=False,  #142 (line in Coconut source)
        shakeProgress: _coconut.typing.Callable[[IO[Progress]], IO[Unit]]=(lambda _: pure(())),  #143 (line in Coconut source)
        shakeOutput: _coconut.typing.Callable[[Verbosity, str], IO[Unit]]=_print,  #144 (line in Coconut source)
        shakeTrace: _coconut.typing.Callable[[str, str, bool], IO[Unit]]=(lambda _, _key, _start: pure(())),  #145 (line in Coconut source)
        shakeExtra: _coconut.typing.Sequence[T.Any]=()):  #146 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (shakeFiles, shakeThreads, shakeVersion, shakeVerbosity, shakeStaunch, shakeReport, shakeLint, shakeLintIgnore, shakeLintWatch, shakeCommandOptions, shakeRebuild, shakeAbbreviations, shakeTimings, shakeRunCommands, shakeChange, shakeCreationCheck, shakeLiveFiles, shakeVersionIgnore, shakeColor, shakeShare, shakeSymlink, shakeNeedDirectory, shakeAllowRedefineRules, shakeProgress, shakeOutput, shakeTrace, shakeExtra))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23], 24: __new__.__defaults__[24], 25: __new__.__defaults__[25], 26: __new__.__defaults__[26]}  #119 (line in Coconut source)
        _field_defaults = {"shakeFiles": __new__.__defaults__[0], "shakeThreads": __new__.__defaults__[1], "shakeVersion": __new__.__defaults__[2], "shakeVerbosity": __new__.__defaults__[3], "shakeStaunch": __new__.__defaults__[4], "shakeReport": __new__.__defaults__[5], "shakeLint": __new__.__defaults__[6], "shakeLintIgnore": __new__.__defaults__[7], "shakeLintWatch": __new__.__defaults__[8], "shakeCommandOptions": __new__.__defaults__[9], "shakeRebuild": __new__.__defaults__[10], "shakeAbbreviations": __new__.__defaults__[11], "shakeTimings": __new__.__defaults__[12], "shakeRunCommands": __new__.__defaults__[13], "shakeChange": __new__.__defaults__[14], "shakeCreationCheck": __new__.__defaults__[15], "shakeLiveFiles": __new__.__defaults__[16], "shakeVersionIgnore": __new__.__defaults__[17], "shakeColor": __new__.__defaults__[18], "shakeShare": __new__.__defaults__[19], "shakeSymlink": __new__.__defaults__[20], "shakeNeedDirectory": __new__.__defaults__[21], "shakeAllowRedefineRules": __new__.__defaults__[22], "shakeProgress": __new__.__defaults__[23], "shakeOutput": __new__.__defaults__[24], "shakeTrace": __new__.__defaults__[25], "shakeExtra": __new__.__defaults__[26]}  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shakeFiles', 'shakeThreads', 'shakeVersion', 'shakeVerbosity', 'shakeStaunch', 'shakeReport', 'shakeLint', 'shakeLintIgnore', 'shakeLintWatch', 'shakeCommandOptions', 'shakeRebuild', 'shakeAbbreviations', 'shakeTimings', 'shakeRunCommands', 'shakeChange', 'shakeCreationCheck', 'shakeLiveFiles', 'shakeVersionIgnore', 'shakeColor', 'shakeShare', 'shakeSymlink', 'shakeNeedDirectory', 'shakeAllowRedefineRules', 'shakeProgress', 'shakeOutput', 'shakeTrace', 'shakeExtra'))  #119 (line in Coconut source)

shakeOptions = ShakeOptions()  #189 (line in Coconut source)


def shakeRebuildApply(opts: ShakeOptions, path: str) -> Rebuild:  #192 (line in Coconut source)
    """
    shakeRebuildApply :: ShakeOptions -> (FilePath -> Rebuild)
    -- the last pattern that matches decides
    """  #196 (line in Coconut source)
    return next((rebuild for rebuild, pattern in reversed(opts.shakeRebuild) if (_coconut_op_U3f_U3d_U3d)(pattern, path)), RebuildNormal())  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeRebuildApply)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def shakeAbbreviationsApply(opts: ShakeOptions, msg: str) -> str:  #200 (line in Coconut source)
    """
    shakeAbbreviationsApply :: ShakeOptions -> String -> String
    """  #203 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(-len(long)) for [long, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #204 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
            _coconut_match_check_0 = False  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_sentinel  #204 (line in Coconut source)
                long = _coconut_sentinel  #204 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #204 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #204 (line in Coconut source)
                    _coconut_match_set_name_long = _coconut_match_temp_0[0]  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                long = _coconut_match_set_name_long  #204 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #204 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_abbreviate(sorted(opts.shakeAbbreviations, key=(def ((long, _)) => -len(long))), msg)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)
            if _coconut_match_check_0 is False:  #204 (line in Coconut source)
                raise _coconut_FunctionMatchError('_abbreviate(sorted(opts.shakeAbbreviations, key=(def ((long, _)) => -len(long))), msg)', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
            return -len(long)  #204 (line in Coconut source)

    return _coconut_tail_call_of(_abbreviate)(sorted(opts.shakeAbbreviations, key=(((lambda _coconut_lambda_arg_0: ([(-len(long)) for [long, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))), msg)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeAbbreviationsApply)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _abbreviate(abbreviations: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], msg: str) -> str:  #207 (line in Coconut source)
    _coconut_where_short_0 = dict(abbreviations)  #209 (line in Coconut source)


    if _coconut_where_short_0:  #208 (line in Coconut source)
        return _coconut_tail_call_of(_re.sub)("|".join((_re.escape(long) for long, _ in abbreviations)), (lambda found: _coconut_where_short_0[found[0]]), msg)  #208 (line in Coconut source)
    return msg  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abbreviate)  #207 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "Verbosity",  #213 (line in Coconut source)
    "Rebuild",  #214 (line in Coconut source)
    "Lint",  #215 (line in Coconut source)
    "Change",  #216 (line in Coconut source)
    "Progress",  #217 (line in Coconut source)
    "ShakeOptions",  #218 (line in Coconut source)
    "shakeOptions",  #219 (line in Coconut source)
    "shakeRebuildApply",  #220 (line in Coconut source)
    "shakeAbbreviationsApply",  #221 (line in Coconut source)
    "Silent",  #222 (line in Coconut source)
    "Error",  #223 (line in Coconut source)
    "Warn",  #224 (line in Coconut source)
    "Info",  #225 (line in Coconut source)
    "Verbose",  #226 (line in Coconut source)
    "Diagnostic",  #227 (line in Coconut source)
    "RebuildNow",  #228 (line in Coconut source)
    "RebuildNormal",  #229 (line in Coconut source)
    "RebuildLater",  #230 (line in Coconut source)
    "LintBasic",  #231 (line in Coconut source)
    "ChangeModtime",  #232 (line in Coconut source)
    "ChangeDigest",  #233 (line in Coconut source)
    "ChangeModtimeAndDigest",  #234 (line in Coconut source)
    "ChangeModtimeAndDigestInput",  #235 (line in Coconut source)
    "ChangeModtimeOrDigest"]  #236 (line in Coconut source)
