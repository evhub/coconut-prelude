#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20370a71

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Development/Shake/Internal/Rules/Files.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Rules.Files: rules that make several files at once.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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



import struct as _struct  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.Maybe import isJust  #12 (line in Coconut source)
from prelude.Development.Shake.FilePath import normaliseEx  #13 (line in Coconut source)
from prelude.Development.Shake.FilePath import toStandard  #13 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getShakeOptions  #14 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import producesUnchecked  #14 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putWhen  #14 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BinaryOp  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedNothing  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeDiff  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeSame  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedStore  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunDependenciesSame  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunMode  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunResult  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import UserRules  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ruleLocation  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addBuiltinRuleEx  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addTarget  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addUserRule  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply1  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getShakeOptionsRules  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getUserRules  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import priority  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorNoHash  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import FilePattern  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import compatible  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import extract  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import simple  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import substitute  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3f_U3d_U3d  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.History import withHistory  #45 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtime  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigestInput  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNow  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeRebuildApply  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import EqualCheap  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import EqualCost  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import EqualExpensive  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import FileA  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import FileQ  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import NotEqual  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import contentsOf  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import fileEqualValue  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import fileForward  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import fileQ  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import storedValue  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import getFileA  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import makeDirectories  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import putFileA  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import trackAllow  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import _coconut_op_U25_U3e  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Rerun import alwaysRerun  #74 (line in Coconut source)



class FilesA(_coconut.typing.NamedTuple("FilesA", [("files", 'T.Tuple[FileA, ...]')])):  #80 (line in Coconut source)
    """What several files are, or nothing if lint shouldn't check them."""  #81 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('files',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        files: T.Tuple[FileA, ...]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (files,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('files',))  #80 (line in Coconut source)

class FilesQ(_coconut.typing.NamedTuple("FilesQ", [("keys", 'T.Tuple[FileQ, ...]')]), RuleResult[FilesA]):  #84 (line in Coconut source)
    """The key of several files that are made together."""  #85 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('keys',)  #84 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        keys: T.Tuple[FileQ, ...]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

    def __show__(self) -> str:  #86 (line in Coconut source)
        return " ".join((key.path for key in self.keys))  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #86 (line in Coconut source)

class FilesRule(_coconut.typing.NamedTuple("FilesRule", [("name", 'str'), ("act", '_coconut.typing.Callable[[T.Tuple[str, ...]], Maybe[Action[FilesA]]]')])):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('name', 'act')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        name: str  #89 (line in Coconut source)
        act: _coconut.typing.Callable[[T.Tuple[str, ...]], Maybe[Action[FilesA]]]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, act,) = _coconut.data_field_getters(2)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'act'))  #89 (line in Coconut source)


def _paths(key: FilesQ) -> T.Tuple[str, ...]:  #92 (line in Coconut source)
    return tuple(map(((lambda _coconut_obj: _coconut_obj.path) if TYPE_CHECKING else _coconut.operator.attrgetter("path")), key.keys))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths)  #92 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _all_stored(opts: ShakeOptions, key: FilesQ) -> IO[Maybe[FilesA]]:  #95 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_all_files, IO(lambda: [storedValue(opts, one) for one in key.keys]))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_stored)  #95 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _all_files(found: T.List[Maybe[FileA]]) -> Maybe[FilesA]:  #99 (line in Coconut source)
    if all(map(isJust, found)):  #100 (line in Coconut source)
        return _coconut_tail_call_of(Just)(FilesA(tuple(map(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), T.cast(T.List[Just[FileA]], found)))))  #100 (line in Coconut source)
    return nothing  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_files)  #99 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _files_equal(opts: ShakeOptions, a: FilesA, b: FilesA) -> EqualCost:  #103 (line in Coconut source)
    _coconut_where_costs_0 = list(map(_coconut_partial(fileEqualValue, opts), a.files, b.files))  #109 (line in Coconut source)


    if len(a.files) != len(b.files) or NotEqual() in _coconut_where_costs_0:  #105 (line in Coconut source)
        return _coconut_tail_call_of(NotEqual)()  #105 (line in Coconut source)
    if EqualExpensive() in _coconut_where_costs_0:  #106 (line in Coconut source)
        return _coconut_tail_call_of(EqualExpensive)()  #106 (line in Coconut source)
    return _coconut_tail_call_of(EqualCheap)()  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_files_equal)  #103 (line in Coconut source)


def _put_files(version: int, value: FilesA) -> bytes:  #112 (line in Coconut source)
    return _struct.pack("<i", version) + b"".join(  #112 (line in Coconut source)
        map(putFileA, value.files))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_files)  #112 (line in Coconut source)


def _get_files(data: bytes) -> (_coconut.typing.Tuple[int, FilesA]):  #117 (line in Coconut source)
    return (_struct.unpack_from("<i", data)[0], FilesA(tuple(unfold((lambda rest: getFileA(rest) if rest else None), data[4:]))))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_files)  #117 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _lint(opts: ShakeOptions, key: FilesQ, value: FilesA) -> IO[Maybe[str]]:  #121 (line in Coconut source)
    if value.files:  #125 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(maybe, Just("<missing>"), lambda now: (  #123 (line in Coconut source)
                nothing if _files_equal(opts, value, now) == EqualCheap() else Just(str(now)))),  #124 (line in Coconut source)
            _all_stored(opts, key))  #123 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #121 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _identity(opts: ShakeOptions, key: FilesQ, value: FilesA) -> Maybe[bytes]:  #130 (line in Coconut source)
    if opts.shakeChange == ChangeModtime():  #131 (line in Coconut source)
        raise errorNoHash  #132 (line in Coconut source)
    return _coconut_tail_call_of(Just)(b"".join(map(contentsOf, value.files)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #130 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _run_files(opts: ShakeOptions, key: FilesQ, old: Maybe[bytes], mode: RunMode) -> Action[RunResult[FilesA]]:  #136 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(FilesRule, key, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), lambda rule: rule.act(_paths(key))),  #137 (line in Coconut source)
        (lambda rules: _check(opts, key, rules, old, mode, {shakeRebuildApply(opts, path) for path in _paths(key)})))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_files)  #136 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _check(opts: ShakeOptions, key: FilesQ, rules: UserRules[Action[FilesA]], old: Maybe[bytes], mode: RunMode, how: T.Any) -> Action[RunResult[FilesA]]:  #142 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_how_0 = how  #146 (line in Coconut source)
        if RebuildNow() in _coconut_case_how_0:  #146 (line in Coconut source)
            return _rebuild(opts, key, rules, old)  #146 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #147 (line in Coconut source)
            _coconut_case_old_0 = _coconut.fields_of(Just)(old)[0]  #147 (line in Coconut source)
            _coconut_case_how_1 = how  #147 (line in Coconut source)
            if RebuildLater() in _coconut_case_how_1:  #147 (line in Coconut source)
                return pure(RunResult(ChangedNothing(), _coconut_case_old_0, FilesA(())))  #147 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_0):  #148 (line in Coconut source)
            _coconut_case_old_1 = _coconut_case_how_2 = _coconut_sentinel  #148 (line in Coconut source)
            if RebuildLater() in _coconut_case_how_2:  #148 (line in Coconut source)
                return (bind)(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe, _rebuild(opts, key, rules, _coconut_case_old_1), lambda now:  #149 (line in Coconut source)
                    ((seqM)(alwaysRerun, pure(RunResult(ChangedStore(), _put_files(0, now), now))))))  #150 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RunDependenciesSame, _coconut.typing.cast(RunDependenciesSame, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.is_instance(mode, _coconut_case_instance_1):  #152 (line in Coconut source)
            _coconut_case_old_2 = _coconut.fields_of(Just)(old)[0]  #152 (line in Coconut source)
            if rules.isVersion(_get_files(_coconut_case_old_2)[0]):  #152 (line in Coconut source)
                return (bind)(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe,  #153 (line in Coconut source)
                    _rebuild(opts, key, rules, Just(_coconut_case_old_2)),  #154 (line in Coconut source)
                    lambda now: _compare(opts, key, rules, _coconut_case_old_2, now, _files_equal(opts, _get_files(_coconut_case_old_2)[1], now))))  #155 (line in Coconut source)
        return _rebuild(opts, key, rules, old)  #157 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('5 opts, key, rules, old, mode, how', {"opts": 'ShakeOptions', "key": 'FilesQ', "rules": 'UserRules[Action[FilesA]]', "old": 'Maybe[bytes]', "mode": 'RunMode', "how": 'T.Any', "return": 'Action[RunResult[FilesA]]'})  #143 (line in Coconut source)
    def _check(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #142 (line in Coconut source)
        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("how" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #146 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #146 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #146 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("how")  #146 (line in Coconut source)
                _coconut_match_set_name_how = _coconut_match_temp_0  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #146 (line in Coconut source)
                key = _coconut_match_set_name_key  #146 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #146 (line in Coconut source)
                old = _coconut_match_set_name_old  #146 (line in Coconut source)
                how = _coconut_match_set_name_how  #146 (line in Coconut source)
                if RebuildNow() in how:  #146 (line in Coconut source)

                    return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_0 = False  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 5) != ("how" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3]  #147 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("how")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just):  #147 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    _coconut_match_set_name_how = _coconut_match_temp_2  #147 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_3[0]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                old = _coconut_match_set_name_old  #147 (line in Coconut source)
                how = _coconut_match_set_name_how  #147 (line in Coconut source)
                if RebuildLater() in how:  #147 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(RunResult(ChangedNothing(), old, FilesA(())))  #147 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_0 = False  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("how" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #148 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #148 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #148 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #148 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("how")  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing):  #148 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    _coconut_match_set_name_how = _coconut_match_temp_5  #148 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #148 (line in Coconut source)
                key = _coconut_match_set_name_key  #148 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #148 (line in Coconut source)
                old = _coconut_match_set_name_old  #148 (line in Coconut source)
                how = _coconut_match_set_name_how  #148 (line in Coconut source)
                if RebuildLater() in how:  #148 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe, _rebuild(opts, key, rules, old), lambda now:  #149 (line in Coconut source)
                        ((seqM)(alwaysRerun, pure(RunResult(ChangedStore(), _put_files(0, now), now))))))  #150 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_0 = False  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #152 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #152 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #152 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[4]  #152 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, Just)) and (_coconut.isinstance(_coconut_match_temp_8, RunDependenciesSame)):  #152 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #152 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_9[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #152 (line in Coconut source)
                key = _coconut_match_set_name_key  #152 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #152 (line in Coconut source)
                old = _coconut_match_set_name_old  #152 (line in Coconut source)
                if rules.isVersion(_get_files(old)[0]):  #152 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe,  #153 (line in Coconut source)
                        _rebuild(opts, key, rules, Just(old)),  #154 (line in Coconut source)
                        lambda now: _compare(opts, key, rules, old, now, _files_equal(opts, _get_files(old)[1], now))))  #155 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_0 = False  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #157 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #157 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #157 (line in Coconut source)
                key = _coconut_match_set_name_key  #157 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #157 (line in Coconut source)
                old = _coconut_match_set_name_old  #157 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #157 (line in Coconut source)



        if _coconut_match_check_0 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check:', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _compare(opts: ShakeOptions, key: FilesQ, rules: UserRules[Action[FilesA]], old: bytes, now: FilesA, cost: EqualCost) -> Action[RunResult[FilesA]]:  #160 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, NotEqual, 'NotEqual', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, EqualCheap, 'EqualCheap', 0)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(NotEqual, _coconut.typing.cast(NotEqual, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(cost, _coconut_case_instance_2):  #164 (line in Coconut source)
            return _rebuild(opts, key, rules, Just(old))  #164 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(EqualCheap, _coconut.typing.cast(EqualCheap, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #165 (line in Coconut source)
        if _coconut.is_instance(cost, _coconut_case_instance_3):  #165 (line in Coconut source)
            return pure(RunResult(ChangedNothing(), old, _get_files(old)[1]))  #165 (line in Coconut source)
        return pure(RunResult(ChangedStore(), _put_files(_get_files(old)[0], now), now))  #166 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, now, cost', {"opts": 'ShakeOptions', "key": 'FilesQ', "rules": 'UserRules[Action[FilesA]]', "old": 'bytes', "now": 'FilesA', "cost": 'EqualCost', "return": 'Action[RunResult[FilesA]]'})  #161 (line in Coconut source)
    def _compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #164 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #164 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #164 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[5]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NotEqual):  #164 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, NotEqual, 'NotEqual', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #164 (line in Coconut source)
                key = _coconut_match_set_name_key  #164 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #164 (line in Coconut source)
                old = _coconut_match_set_name_old  #164 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, Just(old))  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("old" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #165 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[5]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EqualCheap):  #165 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, EqualCheap, 'EqualCheap', 0)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                old = _coconut_match_set_name_old  #165 (line in Coconut source)

                return _coconut_tail_call_of(pure)(RunResult(ChangedNothing(), old, _get_files(old)[1]))  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #166 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #166 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                old = _coconut_match_set_name_old  #166 (line in Coconut source)
                now = _coconut_match_set_name_now  #166 (line in Coconut source)

                return _coconut_tail_call_of(pure)(RunResult(ChangedStore(), _put_files(_get_files(old)[0], now), now))  #166 (line in Coconut source)



        if _coconut_match_check_1 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compare:', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




@_coconut_tco  #169 (line in Coconut source)
def _rebuild(  #169 (line in Coconut source)
    opts: ShakeOptions, key: FilesQ, rules: UserRules[Action[FilesA]], old: Maybe[bytes]  #170 (line in Coconut source)
    ) -> Action[RunResult[FilesA]]:  #171 (line in Coconut source)
    return _coconut_tail_call_of((bind))(putWhen(Verbose(), f"# {key.__show__()}"), (lambda _: _rebuild_with(opts, key, old, rules.problem, rules.matches)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #169 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _rebuild_with(opts: ShakeOptions, key: FilesQ, old: Maybe[bytes], problem: BaseException, matches: T.List[(_coconut.typing.Tuple[int, Action[FilesA]])],) -> Action[RunResult[FilesA]]:  #175 (line in Coconut source)

        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #183 (line in Coconut source)
            _coconut_case_item_0 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #183 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #183 (line in Coconut source)
            version = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            act = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            return (fmap)(lambda new: RunResult(  #183 (line in Coconut source)
                ChangedRecomputeSame() if (isinstance)(old, Just) and _files_equal(opts, _get_files(old.x)[1], new) != NotEqual()  #184 (line in Coconut source)
                else ChangedRecomputeDiff(),  #185 (line in Coconut source)
                _put_files(version, new),  #186 (line in Coconut source)
                new),  #187 (line in Coconut source)
                withHistory(version, act, _made("&%>", _paths(key))))  #183 (line in Coconut source)
        return throwAction(problem)  #189 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('5 opts, key, old, problem, matches', {"opts": 'ShakeOptions', "key": 'FilesQ', "old": 'Maybe[bytes]', "problem": 'BaseException', "matches": 'T.List[(_coconut.typing.Tuple[int, Action[FilesA]])]', "return": 'Action[RunResult[FilesA]]'})  #176 (line in Coconut source)
    def _rebuild_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_2:  #183 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #183 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #183 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[2]  #183 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[4]  #183 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 1):  #183 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #183 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #183 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_16[0]  #183 (line in Coconut source)
                        _coconut_match_set_name_act = _coconut_match_temp_16[1]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #183 (line in Coconut source)
                key = _coconut_match_set_name_key  #183 (line in Coconut source)
                old = _coconut_match_set_name_old  #183 (line in Coconut source)
                version = _coconut_match_set_name_version  #183 (line in Coconut source)
                act = _coconut_match_set_name_act  #183 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #183 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda new: RunResult(  #183 (line in Coconut source)
                    ChangedRecomputeSame() if (isinstance)(old, Just) and _files_equal(opts, _get_files(old.x)[1], new) != NotEqual()  #184 (line in Coconut source)
                    else ChangedRecomputeDiff(),  #185 (line in Coconut source)
                    _put_files(version, new),  #186 (line in Coconut source)
                    new),  #187 (line in Coconut source)
                    withHistory(version, act, _made("&%>", _paths(key))))  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("problem" not in _coconut_match_kwargs):  #189 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_args[3]  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #189 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(problem)  #189 (line in Coconut source)



        if _coconut_match_check_2 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rebuild_with:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




@_coconut_tco  #192 (line in Coconut source)
def _put_paths(key: FilesQ) -> bytes:  #192 (line in Coconut source)
    return _coconut_tail_call_of("\0".join(_paths(key)).encode)("utf-8", "surrogateescape")  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_paths)  #192 (line in Coconut source)


def _get_paths(data: bytes) -> FilesQ:  #195 (line in Coconut source)
    return FilesQ(tuple(map(FileQ, data.decode("utf-8", "surrogateescape").split("\0"))))  #196 (line in Coconut source)


#: defaultRuleFiles :: Rules ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_paths)  #195 (line in Coconut source)


defaultRuleFiles: Rules[Unit] = (bind)(getShakeOptionsRules, (lambda opts: addBuiltinRuleEx(  #200 (line in Coconut source)
    FilesQ, BinaryOp(_put_paths, _get_paths), _coconut_partial(_lint, opts), _coconut_partial(_identity, opts), _coconut_partial(_run_files, opts))))  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _made(name: str, paths: T.Tuple[str, ...]) -> Action[FilesA]:  #205 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts:  #206 (line in Coconut source)
        (fmap)(_coconut_partial(_check_made, name, opts.shakeCreationCheck, paths),  #212 (line in Coconut source)
        liftAction(IO(lambda: [  #206 (line in Coconut source)
        storedValue(  #207 (line in Coconut source)
            opts._replace(shakeChange=ChangeModtime()) if opts.shakeChange == ChangeModtimeAndDigestInput() else opts,  #208 (line in Coconut source)
            FileQ(path))  #209 (line in Coconut source)
        for path in  #211 (line in Coconut source)
        paths])))))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #205 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _check_made(name: str, check: bool, paths: T.Tuple[str, ...], found: T.List[Maybe[FileA]]) -> FilesA:  #215 (line in Coconut source)
    _coconut_where_missing_0 = sum((file == nothing for file in found))  #223 (line in Coconut source)


    if not _coconut_where_missing_0 or not check:  #217 (line in Coconut source)
        return _coconut_tail_call_of((maybe))(FilesA(()), ident, _all_files(found))  #217 (line in Coconut source)
    return _coconut_tail_call_of(error)("\n".join([  #218 (line in Coconut source)
            f"Error, {name} rule failed to produce {_coconut_where_missing_0} file{('' if _coconut_where_missing_0 == 1 else 's')} (out of {len(paths)})",  #219 (line in Coconut source)
            *(f"  {path}{(' - MISSING' if file == nothing else '')}" for path, file in zip(paths, found))]))  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_made)  #215 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _one_of(paths: T.Tuple[str, ...], i: int) -> Action[Maybe[FileA]]:  #226 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda result: Just(result.files[i]) if result.files else nothing, apply1(FilesQ(tuple(map(fileQ, paths)))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #226 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _checked(patterns: T.Tuple[str, ...]) -> T.Tuple[str, ...]:  #230 (line in Coconut source)
    if compatible(patterns):  #232 (line in Coconut source)
        return patterns  #232 (line in Coconut source)
    return _coconut_tail_call_of(error)("\n".join([  #232 (line in Coconut source)
            "All patterns to &%> must have the same number and position of ** and * wildcards",  #233 (line in Coconut source)
            *(f"* {p}{'' if compatible([p, patterns[0]]) else ' (incompatible)'}" for p in patterns)]))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #230 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _files_rule(patterns: T.Tuple[str, ...], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]], name: str) -> Rules[Unit]:  #239 (line in Coconut source)

        if _coconut.isinstance(patterns, _coconut.abc.Sequence) and _coconut.len(patterns) == 1:  #241 (line in Coconut source)
            _coconut_case_pattern_0 = patterns[0]  # pyright: ignore[reportGeneralTypeIssues]  #241 (line in Coconut source)
            return (_coconut_op_U25_U3e)(_coconut_case_pattern_0, (lambda path: act([path,])))  #241 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #242 (line in Coconut source)
        else:  #242 (line in Coconut source)
            @_coconut_tco  #242 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #242 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
                _coconut_match_check_3 = False  #242 (line in Coconut source)
                if TYPE_CHECKING:  #242 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #242 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_sentinel  #242 (line in Coconut source)
                    i = _coconut_sentinel  #242 (line in Coconut source)
                    pattern = _coconut_sentinel  #242 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
                if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #242 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #242 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_17[0]  #242 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_17[1]  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_3 = True  #242 (line in Coconut source)
                if _coconut_match_check_3:  #242 (line in Coconut source)
                    i = _coconut_match_set_name_i  #242 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #242 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #242 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
                if _coconut_match_check_3 is False:  #242 (line in Coconut source)
                    raise _coconut_FunctionMatchError('mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)
                return _coconut_tail_call_of(_simple_first)([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))  #242 (line in Coconut source)

        return (  #243 (line in Coconut source)
            (seqM)(  #245 (line in Coconut source)
            mapM_((((lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), enumerate(patterns)),  #244 (line in Coconut source)
            _simple_first(patterns, (seqM)(mapM_(addTarget, patterns), addUserRule(  #245 (line in Coconut source)
                FilesRule(name, lambda paths: Just(_make(paths, act)) if len(paths) == len(patterns) and all(((_coconut_op_U3f_U3d_U3d)(  #246 (line in Coconut source)
                    pattern, path) for pattern, path in zip(patterns, paths))  #247 (line in Coconut source)
                ) else nothing))))))  #248 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('0 patterns, act, name', {"patterns": 'T.Tuple[str, ...]', "act": '_coconut.typing.Callable[[T.List[str]], Action[T.Any]]', "name": 'str', "return": 'Rules[Unit]'})  #240 (line in Coconut source)
    def _files_rule(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        if not _coconut_match_check_4:  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("act" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_args[1]  #241 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 1):  #241 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_match_temp_18[0]  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_4 = True  #241 (line in Coconut source)
            if _coconut_match_check_4:  #241 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #241 (line in Coconut source)
                act = _coconut_match_set_name_act  #241 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #241 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _files_rule:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #241 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U25_U3e))(pattern, (lambda path: act([path,])))  #241 (line in Coconut source)

        if not _coconut_match_check_4:  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("patterns" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("patterns")  #242 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #242 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #242 (line in Coconut source)
                _coconut_match_set_name_patterns = _coconut_match_temp_19  #242 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_temp_20  #242 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_21  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_4 = True  #242 (line in Coconut source)
            if _coconut_match_check_4:  #242 (line in Coconut source)
                patterns = _coconut_match_set_name_patterns  #242 (line in Coconut source)
                act = _coconut_match_set_name_act  #242 (line in Coconut source)
                name = _coconut_match_set_name_name  #242 (line in Coconut source)

                if TYPE_CHECKING:  #243 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #244 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    @_coconut_tco  #243 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #243 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
                        _coconut_match_check_3 = False  #243 (line in Coconut source)
                        if TYPE_CHECKING:  #243 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_sentinel  #243 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_sentinel  #243 (line in Coconut source)
                            i = _coconut_sentinel  #243 (line in Coconut source)
                            pattern = _coconut_sentinel  #243 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_args[0]  #243 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #243 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_17[0]  #243 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_17[1]  #243 (line in Coconut source)
                                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                                    _coconut_match_check_3 = True  #243 (line in Coconut source)
                        if _coconut_match_check_3:  #243 (line in Coconut source)
                            i = _coconut_match_set_name_i  #243 (line in Coconut source)
                            pattern = _coconut_match_set_name_pattern  #243 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #243 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #243 (line in Coconut source)
                            raise _coconut_FunctionMatchError('mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)
                        return _coconut_tail_call_of(_simple_first)([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))  #244 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #245 (line in Coconut source)
                    mapM_((((lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), enumerate(patterns)),  #244 (line in Coconut source)
                    _simple_first(patterns, (seqM)(mapM_(addTarget, patterns), addUserRule(  #245 (line in Coconut source)
                        FilesRule(name, lambda paths: Just(_make(paths, act)) if len(paths) == len(patterns) and all(((_coconut_op_U3f_U3d_U3d)(  #246 (line in Coconut source)
                            pattern, path) for pattern, path in zip(patterns, paths))  #247 (line in Coconut source)
                        ) else nothing)))))  #248 (line in Coconut source)



        if _coconut_match_check_4 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _files_rule:', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




@_coconut_tco  #253 (line in Coconut source)
def _forward(patterns: T.Tuple[str, ...], i: int, path: str) -> Maybe[Action[Maybe[FileA]]]:  #253 (line in Coconut source)
    if (_coconut_op_U3f_U3d_U3d)(patterns[i], path):  #255 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_one_of(tuple((substitute(extract(patterns[i], path), pattern) for pattern in patterns)), i))  #255 (line in Coconut source)
    return nothing  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forward)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _simple_first(patterns: _coconut.typing.Sequence[str], rules: Rules[Unit]) -> Rules[Unit]:  #260 (line in Coconut source)
    if all(map(simple, patterns)):  #261 (line in Coconut source)
        return rules  #261 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, rules)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple_first)  #260 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _make(paths: T.Tuple[str, ...], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]]) -> Action[FilesA]:  #264 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #265 (line in Coconut source)
        (bind)(  #269 (line in Coconut source)
        (bind)(  #268 (line in Coconut source)
        (seqM)(  #267 (line in Coconut source)
        liftAction(makeDirectories(paths)),  #266 (line in Coconut source)
        trackAllow(paths)),  #267 (line in Coconut source)
        (lambda _: act(list(paths)))),  #268 (line in Coconut source)
        (lambda _: _made("&%>", paths))),  #269 (line in Coconut source)
        (lambda made: (fmap)(lambda _: made, producesUnchecked(paths))))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make)  #264 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _coconut_op_U26_U25_U3e(patterns: _coconut.typing.Sequence[FilePattern], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]]) -> Rules[Unit]:  #274 (line in Coconut source)
    """
    (&%>) :: [FilePattern] -> ([FilePath] -> Action ()) -> Rules ()
    -- how to make several files at once, whose patterns have the same
    --  wildcards:
    --  ["*.o", "*.hi"] &%> (def ([o, hi]) => cmd_("ghc -c", [o -<.> "hs"]))
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_files_rule)(_checked(tuple(patterns)), act, f"{list(patterns)} &%> at {ruleLocation()}")  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U25_U3e)  #274 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _coconut_op_U26_U3f_U3e(test: _coconut.typing.Callable[[str], Maybe[_coconut.typing.Sequence[str]]], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]]) -> Rules[Unit]:  #284 (line in Coconut source)
    """
    (&?>) :: (FilePath -> Maybe [FilePath]) -> ([FilePath] -> Action ()) -> Rules ()
    -- (&%>), given a function that says which files are made along with one
    --  (which has to give the same for each of them)
    """  #289 (line in Coconut source)
    _coconut_where_name_0 = f"&?> at {ruleLocation()}"  #293 (line in Coconut source)
    _coconut_where_checked_0 = _coconut_lambda_partial(_checked_test, lambda path: (fmap)(lambda paths: tuple(map(_coconut_base_compose(normaliseEx, (toStandard, 0, False)), paths)), test(path)))  #294 (line in Coconut source)


    return _coconut_tail_call_of(priority)(0.5, (seqM)(fileForward(_coconut_where_name_0, lambda path: (fmap)(lambda paths: _one_of(paths, paths.index(path)), _coconut_where_checked_0(path))), addUserRule(  #290 (line in Coconut source)
        FilesRule(_coconut_where_name_0, lambda paths: (fmap)(_coconut_partial(_same_files, paths, act), _coconut_where_checked_0(paths[0]))))))  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U3f_U3e)  #284 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _same_files(  #297 (line in Coconut source)
    paths: T.Tuple[str, ...], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]], found: T.Tuple[str, ...]  #298 (line in Coconut source)
    ) -> Action[FilesA]:  #299 (line in Coconut source)
    if found == paths:  #301 (line in Coconut source)
        return _coconut_tail_call_of(_make)(paths, act)  #301 (line in Coconut source)
    return _coconut_tail_call_of(throwAction)(ValueError(f"Error, &?> is incompatible with {list(paths)} vs {list(found)}"))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_files)  #297 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _checked_test(test: _coconut.typing.Callable[[str], Maybe[T.Tuple[str, ...]]], path: str) -> Maybe[T.Tuple[str, ...]]:  #306 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_check_test, test, path), test(path))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_test)  #306 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _check_test(test: _coconut.typing.Callable[[str], Maybe[T.Tuple[str, ...]]], path: str, paths: T.Tuple[str, ...]) -> T.Tuple[str, ...]:  #310 (line in Coconut source)
    if path not in paths:  #311 (line in Coconut source)
        return _coconut_tail_call_of(error)("\n".join([  #312 (line in Coconut source)
            "Invariant broken in &?>, did not return the input (after normalisation).",  #313 (line in Coconut source)
            *_input_output("", path, paths)]))  #314 (line in Coconut source)
    different = [other for other in paths if test(other) != Just(paths)]  #316 (line in Coconut source)
    if not different:  #317 (line in Coconut source)
        return paths  #317 (line in Coconut source)
    return _coconut_tail_call_of(error)("\n".join([  #317 (line in Coconut source)
        "Invariant broken in &?>, not equalValue for all arguments (after normalisation).",  #318 (line in Coconut source)
        *_input_output("1", path, paths),  #319 (line in Coconut source)
        *_input_output("2", different[0], maybe(["Nothing",], list, test(different[0])))]))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_test)  #310 (line in Coconut source)


def _input_output(suffix: str, path: str, paths: _coconut.typing.Iterable[str]) -> T.List[str]:  #324 (line in Coconut source)
    return [f"Input{suffix}:", f"  {path}", f"Output{suffix}:", *(f"  {out}" for out in paths)]  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input_output)  #324 (line in Coconut source)


__all__ = [  #328 (line in Coconut source)
    "FilesA",  #329 (line in Coconut source)
    "FilesQ",  #330 (line in Coconut source)
    "FilesRule",  #331 (line in Coconut source)
    "defaultRuleFiles", "_coconut_op_U26_U25_U3e", "_coconut_op_U26_U3f_U3e"]  #332 (line in Coconut source)
