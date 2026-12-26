#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1bd23da1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Haxl/Core/Flags.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Flags: what a computation keeps track of, and prints.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import void  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.Control.Monad import when  #9 (line in Coconut source)
from prelude.base.enum import Bounded  #10 (line in Coconut source)
from prelude.base.enum import Enum  #10 (line in Coconut source)
from prelude.base.enum import enumFrom  #10 (line in Coconut source)


@deriving(Bounded, Enum)  #13 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ReportFlag'))  #14 (line in Coconut source)
class _coconut_union_ReportFlag(_coconut.union_base):  #14 (line in Coconut source)
    """
    data ReportFlag
    -- what can be reported: which fetches are being waited for (for finding out
    --  what times out), statistics of fetches, how long each label takes, the
    --  labels that an exception was thrown under, and what fetched something
    """  #20 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReportOutgoneFetches], _coconut.typing.Type[ReportFetchStats], _coconut.typing.Type[ReportProfiling], _coconut.typing.Type[ReportExceptionLabelStack], _coconut.typing.Type[ReportFetchStack]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReportFlag]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('ReportOutgoneFetches', 'ReportFetchStats', 'ReportProfiling', 'ReportExceptionLabelStack', 'ReportFetchStack')  #14 (line in Coconut source)
class ReportOutgoneFetches(_coconut_union_ReportFlag, _coconut.collections.namedtuple("ReportOutgoneFetches", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class ReportFetchStats(_coconut_union_ReportFlag, _coconut.collections.namedtuple("ReportFetchStats", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class ReportProfiling(_coconut_union_ReportFlag, _coconut.collections.namedtuple("ReportProfiling", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class ReportExceptionLabelStack(_coconut_union_ReportFlag, _coconut.collections.namedtuple("ReportExceptionLabelStack", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class ReportFetchStack(_coconut_union_ReportFlag, _coconut.collections.namedtuple("ReportFetchStack", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)



if TYPE_CHECKING:  #14 (line in Coconut source)
    ReportFlag = ReportOutgoneFetches | ReportFetchStats | ReportProfiling | ReportExceptionLabelStack | ReportFetchStack  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_ReportFlag.__union_variants__ = (ReportOutgoneFetches, ReportFetchStats, ReportProfiling, ReportExceptionLabelStack, ReportFetchStack)  #14 (line in Coconut source)
    _coconut_union_ReportFlag.__union__ = _coconut_union_ReportFlag  #14 (line in Coconut source)
    ReportFlag = _coconut_union_ReportFlag  #14 (line in Coconut source)

_profilingDependents: _coconut.typing.Sequence[ReportFlag] = [ReportExceptionLabelStack(), ReportFetchStack()]  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)


class ReportFlags(_coconut.NamedTuple("ReportFlags", [("flags", 'frozenset[T.Any]')])):  #31 (line in Coconut source)
    """
    newtype ReportFlags
    -- a set of ReportFlags
    """  #35 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('flags',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        flags: frozenset[T.Any]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flags,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    def __show__(self) -> str:  #37 (line in Coconut source)
        return "".join(  #37 (line in Coconut source)
            ("1" if f in self.flags else "0" for f in reversed(_allFlags())))  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flags',))  #37 (line in Coconut source)

def _allFlags() -> _coconut.typing.Sequence[ReportFlag]:  #42 (line in Coconut source)
    return list(enumFrom(ReportOutgoneFetches()))  #42 (line in Coconut source)


#: nothing is reported by default
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allFlags)  #42 (line in Coconut source)


defaultReportFlags: ReportFlags = ReportFlags(frozenset())  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


def setReportFlag(flag: ReportFlag, flags: ReportFlags) -> ReportFlags:  #49 (line in Coconut source)
    """
    setReportFlag :: ReportFlag -> ReportFlags -> ReportFlags
    -- also sets the flags that it needs: ReportProfiling for the ones about labels
    """  #53 (line in Coconut source)
    return ReportFlags(  #54 (line in Coconut source)
        flags.flags  #55 (line in Coconut source)
        | {flag}  #56 (line in Coconut source)
        | ({ReportProfiling()} if flag in _profilingDependents else set()))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setReportFlag)  #49 (line in Coconut source)


def clearReportFlag(flag: ReportFlag, flags: ReportFlags) -> ReportFlags:  #61 (line in Coconut source)
    """
    clearReportFlag :: ReportFlag -> ReportFlags -> ReportFlags
    -- also clears the flags that need it
    """  #65 (line in Coconut source)
    return ReportFlags(  #66 (line in Coconut source)
        flags.flags  #67 (line in Coconut source)
        - {flag}  #68 (line in Coconut source)
        - (set(_profilingDependents) if flag == ReportProfiling() else set()))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearReportFlag)  #61 (line in Coconut source)


def testReportFlag(flag: ReportFlag, flags: ReportFlags) -> bool:  #73 (line in Coconut source)
    """
    testReportFlag :: ReportFlag -> ReportFlags -> Bool
    """  #76 (line in Coconut source)
    return flag in flags.flags  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testReportFlag)  #73 (line in Coconut source)


profilingReportFlags: ReportFlags = reduce(  #80 (line in Coconut source)
    flip(setReportFlag),  #81 (line in Coconut source)
    [ReportOutgoneFetches(), ReportFetchStats(), ReportProfiling()],  #82 (line in Coconut source)
    defaultReportFlags)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


class Flags(_coconut.NamedTuple("Flags", [("trace", 'int'), ("report", 'ReportFlags'), ("caching", 'int'), ("recording", 'int')])):  #87 (line in Coconut source)
    """
    data Flags = Flags {trace :: Int, report :: ReportFlags, caching :: Int, recording :: Int}
    -- trace is how much to print (up to 3), report what to keep track of,
    --  caching 0 for forgetting results as soon as they've been fetched, and
    --  recording not 0 for remembering even the results of uncachedRequests
    """  #98 (line in Coconut source)


    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('trace', 'report', 'caching', 'recording')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        trace: int  #87 (line in Coconut source)
        report: ReportFlags  #87 (line in Coconut source)
        caching: int  #87 (line in Coconut source)
        recording: int  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trace, report, caching, recording,) = _coconut.data_field_getters(4)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    def __new__(cls,  #87 (line in Coconut source)
        trace: int=0,  #88 (line in Coconut source)
        report: ReportFlags=defaultReportFlags,  #89 (line in Coconut source)
        caching: int=1,  #90 (line in Coconut source)
        recording: int=0):  #91 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (trace, report, caching, recording))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #87 (line in Coconut source)
        _field_defaults = {"trace": __new__.__defaults__[0], "report": __new__.__defaults__[1], "caching": __new__.__defaults__[2], "recording": __new__.__defaults__[3]}  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trace', 'report', 'caching', 'recording'))  #87 (line in Coconut source)

defaultFlags: Flags = Flags()  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def ifTrace(flags: Flags, level: int, action: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    ifTrace :: Monad m => Flags -> Int -> m a -> m ()
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(when)(flags.trace >= level, void(action))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifTrace)  #104 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def ifReport(flags: Flags, flag: ReportFlag, action: T.Any) -> T.Any:  #111 (line in Coconut source)
    """
    ifReport :: Monad m => Flags -> ReportFlag -> m a -> m ()
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(when)(testReportFlag(flag, flags.report), void(action))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifReport)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def ifProfiling(flags: Flags, action: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    ifProfiling :: Monad m => Flags -> m a -> m ()
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(ifReport)(flags, ReportProfiling(), action)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifProfiling)  #118 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "ReportFlag",  #126 (line in Coconut source)
    "ReportOutgoneFetches",  #127 (line in Coconut source)
    "ReportFetchStats",  #128 (line in Coconut source)
    "ReportProfiling",  #129 (line in Coconut source)
    "ReportExceptionLabelStack",  #130 (line in Coconut source)
    "ReportFetchStack",  #131 (line in Coconut source)
    "ReportFlags",  #132 (line in Coconut source)
    "defaultReportFlags",  #133 (line in Coconut source)
    "setReportFlag",  #134 (line in Coconut source)
    "clearReportFlag",  #135 (line in Coconut source)
    "testReportFlag",  #136 (line in Coconut source)
    "profilingReportFlags",  #137 (line in Coconut source)
    "Flags",  #138 (line in Coconut source)
    "defaultFlags",  #139 (line in Coconut source)
    "ifTrace",  #140 (line in Coconut source)
    "ifReport",  #141 (line in Coconut source)
    "ifProfiling"]  #142 (line in Coconut source)
