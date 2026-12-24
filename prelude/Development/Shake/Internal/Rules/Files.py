#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2547565

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.Development.Shake.Internal.Core import BinaryOp  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedNothing  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeDiff  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeSame  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedStore  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunDependenciesSame  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunMode  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunResult  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import UserRules  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ruleLocation  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addBuiltinRuleEx  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addTarget  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addUserRule  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply1  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getShakeOptionsRules  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getUserRules  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import priority  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorNoHash  #40 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import FilePattern  #41 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import compatible  #41 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import extract  #41 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import simple  #41 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import substitute  #41 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3f_U3d_U3d  #41 (line in Coconut source)
from prelude.Development.Shake.Internal.History import withHistory  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #50 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #50 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #50 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtime  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigestInput  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNow  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeRebuildApply  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import EqualCheap  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import EqualCost  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import EqualExpensive  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import FileA  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import FileQ  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import NotEqual  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import contentsOf  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import fileEqualValue  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import fileForward  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import fileQ  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import storedValue  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import getFileA  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import makeDirectories  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import putFileA  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import trackAllow  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import _coconut_op_U25_U3e  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Rerun import alwaysRerun  #78 (line in Coconut source)



class FilesA(_coconut.typing.NamedTuple("FilesA", [("files", 'T.Tuple[FileA, ...]')])):  #84 (line in Coconut source)
    """What several files are, or nothing if lint shouldn't check them."""  #85 (line in Coconut source)


    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('files',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        files: T.Tuple[FileA, ...]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (files,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('files',))  #84 (line in Coconut source)

class FilesQ(_coconut.typing.NamedTuple("FilesQ", [("keys", 'T.Tuple[FileQ, ...]')]), RuleResult[FilesA]):  #88 (line in Coconut source)
    """The key of several files that are made together."""  #89 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('keys',)  #88 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        keys: T.Tuple[FileQ, ...]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

    def __show__(self) -> str:  #90 (line in Coconut source)
        return " ".join((key.path for key in self.keys))  #90 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #90 (line in Coconut source)

class FilesRule(_coconut.typing.NamedTuple("FilesRule", [("name", 'str'), ("act", '_coconut.typing.Callable[[T.Tuple[str, ...]], Maybe[Action[FilesA]]]')])):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('name', 'act')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        name: str  #93 (line in Coconut source)
        act: _coconut.typing.Callable[[T.Tuple[str, ...]], Maybe[Action[FilesA]]]  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, act,) = _coconut.data_field_getters(2)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'act'))  #93 (line in Coconut source)


def _paths(key: FilesQ) -> T.Tuple[str, ...]:  #96 (line in Coconut source)
    return tuple(map(((lambda _coconut_obj: _coconut_obj.path) if TYPE_CHECKING else _coconut.operator.attrgetter("path")), key.keys))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _all_stored(opts: ShakeOptions, key: FilesQ) -> IO[Maybe[FilesA]]:  #99 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_all_files, IO(lambda: [storedValue(opts, one) for one in key.keys]))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_stored)  #99 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _all_files(found: T.List[Maybe[FileA]]) -> Maybe[FilesA]:  #103 (line in Coconut source)
    if all(map(isJust, found)):  #106 (line in Coconut source)
        return _coconut_tail_call_of(Just)(FilesA(tuple(map(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), T.cast(T.List[Just[FileA]], found)))))  #105 (line in Coconut source)
    return nothing  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_files)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _files_equal(opts: ShakeOptions, a: FilesA, b: FilesA) -> EqualCost:  #111 (line in Coconut source)
    _coconut_where_costs_0 = list(map(_coconut_partial(fileEqualValue, opts), a.files, b.files))  #117 (line in Coconut source)


    if len(a.files) != len(b.files) or NotEqual() in _coconut_where_costs_0:  #113 (line in Coconut source)
        return _coconut_tail_call_of(NotEqual)()  #113 (line in Coconut source)
    if EqualExpensive() in _coconut_where_costs_0:  #114 (line in Coconut source)
        return _coconut_tail_call_of(EqualExpensive)()  #114 (line in Coconut source)
    return _coconut_tail_call_of(EqualCheap)()  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_files_equal)  #111 (line in Coconut source)


def _put_files(version: int, value: FilesA) -> bytes:  #120 (line in Coconut source)
    return _struct.pack("<i", version) + b"".join(  #120 (line in Coconut source)
        map(putFileA, value.files))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_files)  #120 (line in Coconut source)


def _get_files(data: bytes) -> (_coconut.typing.Tuple[int, FilesA]):  #125 (line in Coconut source)
    return (  #126 (line in Coconut source)
        _struct.unpack_from("<i", data)[0],  #127 (line in Coconut source)
        FilesA(tuple(unfold((lambda rest: getFileA(rest) if rest else None), data[4:]))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_files)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _lint(opts: ShakeOptions, key: FilesQ, value: FilesA) -> IO[Maybe[str]]:  #132 (line in Coconut source)
    if value.files:  #136 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(maybe, Just("<missing>"), lambda now: (  #134 (line in Coconut source)
                nothing if _files_equal(opts, value, now) == EqualCheap() else Just(str(now)))),  #135 (line in Coconut source)
            _all_stored(opts, key))  #134 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #132 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _identity(opts: ShakeOptions, key: FilesQ, value: FilesA) -> Maybe[bytes]:  #141 (line in Coconut source)
    if opts.shakeChange == ChangeModtime():  #142 (line in Coconut source)
        raise errorNoHash  #143 (line in Coconut source)
    return _coconut_tail_call_of(Just)(b"".join(map(contentsOf, value.files)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #141 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _run_files(  #147 (line in Coconut source)
    opts: ShakeOptions,  #148 (line in Coconut source)
    key: FilesQ,  #149 (line in Coconut source)
    old: Maybe[bytes],  #150 (line in Coconut source)
    mode: RunMode  #151 (line in Coconut source)
    ) -> Action[RunResult[FilesA]]:  #152 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(FilesRule, key, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), lambda rule: rule.act(_paths(key))),  #153 (line in Coconut source)
        (lambda rules: _check(  #154 (line in Coconut source)
            opts,  #155 (line in Coconut source)
            key,  #156 (line in Coconut source)
            rules,  #157 (line in Coconut source)
            old,  #158 (line in Coconut source)
            mode,  #159 (line in Coconut source)
            {shakeRebuildApply(opts, path) for path in _paths(key)})))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_files)  #147 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _check(opts: ShakeOptions, key: FilesQ, rules: UserRules[Action[FilesA]], old: Maybe[bytes], mode: RunMode, how: T.Any) -> Action[RunResult[FilesA]]:  #165 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        _coconut_case_how_0 = how  #174 (line in Coconut source)
        if RebuildNow() in _coconut_case_how_0:  #180 (line in Coconut source)
            return _rebuild(opts, key, rules, old)  #181 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #182 (line in Coconut source)
            _coconut_case_old_0 = _coconut.fields_of(Just)(old)[0]  #182 (line in Coconut source)
            _coconut_case_how_1 = how  #182 (line in Coconut source)
            if RebuildLater() in _coconut_case_how_1:  #182 (line in Coconut source)
                return pure(  #182 (line in Coconut source)
                    RunResult(ChangedNothing(), _coconut_case_old_0, FilesA(())))  #183 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #185 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_0):  #185 (line in Coconut source)
            _coconut_case_old_1 = _coconut_case_how_2 = _coconut_sentinel  #185 (line in Coconut source)
            if RebuildLater() in _coconut_case_how_2:  #185 (line in Coconut source)
                return (bind)(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe, _rebuild(opts, key, rules, _coconut_case_old_1), lambda now:  #186 (line in Coconut source)
                    ((seqM)(alwaysRerun, pure(RunResult(ChangedStore(), _put_files(0, now), now))))))  #187 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RunDependenciesSame, _coconut.typing.cast(RunDependenciesSame, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #189 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.is_instance(mode, _coconut_case_instance_1):  #193 (line in Coconut source)
            _coconut_case_old_2 = _coconut.fields_of(Just)(old)[0]  #193 (line in Coconut source)
            if rules.isVersion(_get_files(_coconut_case_old_2)[0]):  #195 (line in Coconut source)
                return (bind)(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe,  #197 (line in Coconut source)
                    _rebuild(opts, key, rules, Just(_coconut_case_old_2)),  #198 (line in Coconut source)
                    lambda now: _compare(  #199 (line in Coconut source)
                        opts, key, rules, _coconut_case_old_2, now, _files_equal(opts, _get_files(_coconut_case_old_2)[1], now))))  #200 (line in Coconut source)
        return _rebuild(opts, key, rules, old)  #203 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('5 opts, key, rules, old, mode, how', {"opts": 'ShakeOptions', "key": 'FilesQ', "rules": 'UserRules[Action[FilesA]]', "old": 'Maybe[bytes]', "mode": 'RunMode', "how": 'T.Any', "return": 'Action[RunResult[FilesA]]'})  #166 (line in Coconut source)
    def _check(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #165 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("how" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #174 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #174 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("how")  #174 (line in Coconut source)
                _coconut_match_set_name_how = _coconut_match_temp_0  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #174 (line in Coconut source)
                key = _coconut_match_set_name_key  #174 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #174 (line in Coconut source)
                old = _coconut_match_set_name_old  #174 (line in Coconut source)
                how = _coconut_match_set_name_how  #174 (line in Coconut source)
                if RebuildNow() in how:  #180 (line in Coconut source)

                    return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #181 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_0 = False  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 5) != ("how" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3]  #182 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("how")  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just):  #182 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                    _coconut_match_set_name_how = _coconut_match_temp_2  #182 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #182 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_3[0]  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                old = _coconut_match_set_name_old  #182 (line in Coconut source)
                how = _coconut_match_set_name_how  #182 (line in Coconut source)
                if RebuildLater() in how:  #182 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(  #182 (line in Coconut source)
                        RunResult(ChangedNothing(), old, FilesA(())))  #183 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_0 = False  #182 (line in Coconut source)

        if not _coconut_match_check_0:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("how" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #185 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #185 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #185 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #185 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("how")  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing):  #185 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    _coconut_match_set_name_how = _coconut_match_temp_5  #185 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_match_check_0:  #185 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #185 (line in Coconut source)
                key = _coconut_match_set_name_key  #185 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #185 (line in Coconut source)
                old = _coconut_match_set_name_old  #185 (line in Coconut source)
                how = _coconut_match_set_name_how  #185 (line in Coconut source)
                if RebuildLater() in how:  #185 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe, _rebuild(opts, key, rules, old), lambda now:  #186 (line in Coconut source)
                        ((seqM)(alwaysRerun, pure(RunResult(ChangedStore(), _put_files(0, now), now))))))  #187 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_0 = False  #185 (line in Coconut source)

        if not _coconut_match_check_0:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs):  #189 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #189 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #189 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #189 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #189 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[4]  #189 (line in Coconut source)
                if (  #189 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_7,  #192 (line in Coconut source)
                    Just)) and (_coconut.isinstance(_coconut_match_temp_8, RunDependenciesSame)):  #193 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #189 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_9[0]  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_match_check_0:  #189 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #189 (line in Coconut source)
                key = _coconut_match_set_name_key  #189 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #189 (line in Coconut source)
                old = _coconut_match_set_name_old  #189 (line in Coconut source)
                if rules.isVersion(_get_files(old)[0]):  #195 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftAction(_all_stored(opts, key)), _coconut_lambda_partial(maybe,  #197 (line in Coconut source)
                        _rebuild(opts, key, rules, Just(old)),  #198 (line in Coconut source)
                        lambda now: _compare(  #199 (line in Coconut source)
                            opts, key, rules, old, now, _files_equal(opts, _get_files(old)[1], now))))  #200 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    _coconut_match_check_0 = False  #189 (line in Coconut source)

        if not _coconut_match_check_0:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #203 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #203 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #203 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #203 (line in Coconut source)
                key = _coconut_match_set_name_key  #203 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #203 (line in Coconut source)
                old = _coconut_match_set_name_old  #203 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #203 (line in Coconut source)



        if _coconut_match_check_0 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _compare(opts: ShakeOptions, key: FilesQ, rules: UserRules[Action[FilesA]], old: bytes, now: FilesA, cost: EqualCost) -> Action[RunResult[FilesA]]:  #206 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, NotEqual, 'NotEqual', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, EqualCheap, 'EqualCheap', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(NotEqual, _coconut.typing.cast(NotEqual, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #215 (line in Coconut source)
        if _coconut.is_instance(cost, _coconut_case_instance_2):  #215 (line in Coconut source)
            return _rebuild(opts, key, rules, Just(old))  #215 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(EqualCheap, _coconut.typing.cast(EqualCheap, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #216 (line in Coconut source)
        if _coconut.is_instance(cost, _coconut_case_instance_3):  #216 (line in Coconut source)
            return pure(  #216 (line in Coconut source)
                RunResult(ChangedNothing(), old, _get_files(old)[1]))  #217 (line in Coconut source)
        return pure(  #219 (line in Coconut source)
            RunResult(ChangedStore(), _put_files(_get_files(old)[0], now), now))  #220 (line in Coconut source)


else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, now, cost', {"opts": 'ShakeOptions', "key": 'FilesQ', "rules": 'UserRules[Action[FilesA]]', "old": 'bytes', "now": 'FilesA', "cost": 'EqualCost', "return": 'Action[RunResult[FilesA]]'})  #207 (line in Coconut source)
    def _compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_1:  #215 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #215 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #215 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #215 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #215 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[5]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NotEqual):  #215 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, NotEqual, 'NotEqual', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_1 = True  #215 (line in Coconut source)
            if _coconut_match_check_1:  #215 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #215 (line in Coconut source)
                key = _coconut_match_set_name_key  #215 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #215 (line in Coconut source)
                old = _coconut_match_set_name_old  #215 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, Just(old))  #215 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("old" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #216 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[5]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EqualCheap):  #216 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, EqualCheap, 'EqualCheap', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                old = _coconut_match_set_name_old  #216 (line in Coconut source)

                return _coconut_tail_call_of(pure)(  #216 (line in Coconut source)
                    RunResult(ChangedNothing(), old, _get_files(old)[1]))  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #219 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #219 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                old = _coconut_match_set_name_old  #219 (line in Coconut source)
                now = _coconut_match_set_name_now  #219 (line in Coconut source)

                return _coconut_tail_call_of(pure)(  #219 (line in Coconut source)
                    RunResult(ChangedStore(), _put_files(_get_files(old)[0], now), now))  #220 (line in Coconut source)



        if _coconut_match_check_1 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compare:', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




@_coconut_tco  #224 (line in Coconut source)
def _rebuild(  #224 (line in Coconut source)
    opts: ShakeOptions,  #225 (line in Coconut source)
    key: FilesQ,  #226 (line in Coconut source)
    rules: UserRules[Action[FilesA]],  #227 (line in Coconut source)
    old: Maybe[bytes]  #228 (line in Coconut source)
    ) -> Action[RunResult[FilesA]]:  #229 (line in Coconut source)
    return _coconut_tail_call_of((bind))(putWhen(Verbose(), f"# {key.__show__()}"),  #230 (line in Coconut source)
        (lambda _: _rebuild_with(opts, key, old, rules.problem, rules.matches)))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #224 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def _rebuild_with(opts: ShakeOptions, key: FilesQ, old: Maybe[bytes], problem: BaseException, matches: T.List[(_coconut.typing.Tuple[int, Action[FilesA]])]) -> Action[RunResult[FilesA]]:  #235 (line in Coconut source)

        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #243 (line in Coconut source)
            _coconut_case_item_0 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #243 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #243 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #243 (line in Coconut source)
            version = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #243 (line in Coconut source)
            act = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #243 (line in Coconut source)
            return (fmap)(lambda new: RunResult(  #243 (line in Coconut source)
                ChangedRecomputeSame()  #244 (line in Coconut source)
                if (isinstance)(old, Just)  #245 (line in Coconut source)
                and _files_equal(opts, _get_files(old.x)[1], new) != NotEqual()  #246 (line in Coconut source)
                else ChangedRecomputeDiff(),  #247 (line in Coconut source)
                _put_files(version, new),  #248 (line in Coconut source)
                new),  #249 (line in Coconut source)
                withHistory(version, act, _made("&%>", _paths(key))))  #243 (line in Coconut source)
        return throwAction(problem)  #251 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('5 opts, key, old, problem, matches', {"opts": 'ShakeOptions', "key": 'FilesQ', "old": 'Maybe[bytes]', "problem": 'BaseException', "matches": 'T.List[(_coconut.typing.Tuple[int, Action[FilesA]])]', "return": 'Action[RunResult[FilesA]]'})  #236 (line in Coconut source)
    def _rebuild_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        if not _coconut_match_check_2:  #243 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #243 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #243 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[2]  #243 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[4]  #243 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 1):  #243 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #243 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #243 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_16[0]  #243 (line in Coconut source)
                        _coconut_match_set_name_act = _coconut_match_temp_16[1]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_2 = True  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #243 (line in Coconut source)
                key = _coconut_match_set_name_key  #243 (line in Coconut source)
                old = _coconut_match_set_name_old  #243 (line in Coconut source)
                version = _coconut_match_set_name_version  #243 (line in Coconut source)
                act = _coconut_match_set_name_act  #243 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #243 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda new: RunResult(  #243 (line in Coconut source)
                    ChangedRecomputeSame()  #244 (line in Coconut source)
                    if (isinstance)(old, Just)  #245 (line in Coconut source)
                    and _files_equal(opts, _get_files(old.x)[1], new) != NotEqual()  #246 (line in Coconut source)
                    else ChangedRecomputeDiff(),  #247 (line in Coconut source)
                    _put_files(version, new),  #248 (line in Coconut source)
                    new),  #249 (line in Coconut source)
                    withHistory(version, act, _made("&%>", _paths(key))))  #243 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("problem" not in _coconut_match_kwargs):  #251 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_args[3]  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #251 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(problem)  #251 (line in Coconut source)



        if _coconut_match_check_2 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rebuild_with:', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)




@_coconut_tco  #254 (line in Coconut source)
def _put_paths(key: FilesQ) -> bytes:  #254 (line in Coconut source)
    return _coconut_tail_call_of("\0".join(_paths(key)).encode)(  #254 (line in Coconut source)
        "utf-8", "surrogateescape")  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_paths)  #254 (line in Coconut source)


def _get_paths(data: bytes) -> FilesQ:  #259 (line in Coconut source)
    return FilesQ(tuple(map(FileQ, data.decode("utf-8", "surrogateescape").split("\0"))))  #260 (line in Coconut source)


#: defaultRuleFiles :: Rules ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_paths)  #259 (line in Coconut source)


defaultRuleFiles: Rules[Unit] = (bind)(getShakeOptionsRules, (lambda opts: addBuiltinRuleEx(  #264 (line in Coconut source)
    FilesQ,  #265 (line in Coconut source)
    BinaryOp(_put_paths, _get_paths),  #266 (line in Coconut source)
    _coconut_partial(_lint, opts),  #267 (line in Coconut source)
    _coconut_partial(_identity, opts),  #268 (line in Coconut source)
    _coconut_partial(_run_files, opts))))  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _made(name: str, paths: T.Tuple[str, ...]) -> Action[FilesA]:  #273 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts:  #274 (line in Coconut source)
        (fmap)(_coconut_partial(_check_made, name, opts.shakeCreationCheck, paths),  #282 (line in Coconut source)
        liftAction(IO(lambda: [  #274 (line in Coconut source)
        storedValue(  #275 (line in Coconut source)
            opts._replace(  #276 (line in Coconut source)
                shakeChange=ChangeModtime()  #277 (line in Coconut source)
            ) if opts.shakeChange == ChangeModtimeAndDigestInput() else opts,  #278 (line in Coconut source)
            FileQ(path))  #279 (line in Coconut source)
        for path in  #281 (line in Coconut source)
        paths])))))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #273 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _check_made(  #285 (line in Coconut source)
    name: str,  #286 (line in Coconut source)
    check: bool,  #287 (line in Coconut source)
    paths: T.Tuple[str, ...],  #288 (line in Coconut source)
    found: T.List[Maybe[FileA]]  #289 (line in Coconut source)
    ) -> FilesA:  #290 (line in Coconut source)
    _coconut_where_missing_0 = sum((file == nothing for file in found))  #298 (line in Coconut source)


    if not _coconut_where_missing_0 or not check:  #292 (line in Coconut source)
        return _coconut_tail_call_of((maybe))(FilesA(()), ident, _all_files(found))  #292 (line in Coconut source)
    return _coconut_tail_call_of(error)("\n".join([  #293 (line in Coconut source)
            f"Error, {name} rule failed to produce {_coconut_where_missing_0} file{('' if _coconut_where_missing_0 == 1 else 's')} (out of {len(paths)})",  #294 (line in Coconut source)
            *(f"  {path}{(' - MISSING' if file == nothing else '')}" for path, file in zip(paths, found))]))  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_made)  #285 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _one_of(paths: T.Tuple[str, ...], i: int) -> Action[Maybe[FileA]]:  #301 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #302 (line in Coconut source)
        lambda result: Just(result.files[i]) if result.files else nothing,  #303 (line in Coconut source)
        apply1(FilesQ(tuple(map(fileQ, paths)))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #301 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def _checked(patterns: T.Tuple[str, ...]) -> T.Tuple[str, ...]:  #307 (line in Coconut source)
    if compatible(patterns):  #309 (line in Coconut source)
        return patterns  #309 (line in Coconut source)
    return _coconut_tail_call_of(error)("\n".join([  #309 (line in Coconut source)
            "All patterns to &%> must have the same number and position of ** and * wildcards", *(  #310 (line in Coconut source)
                f"* {p}{'' if compatible([p, patterns[0]]) else ' (incompatible)'}"  #312 (line in Coconut source)
                for p in patterns)]))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #307 (line in Coconut source)


if TYPE_CHECKING:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    def _files_rule(patterns: T.Tuple[str, ...], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]], name: str) -> Rules[Unit]:  #319 (line in Coconut source)

        if _coconut.isinstance(patterns, _coconut.abc.Sequence) and _coconut.len(patterns) == 1:  #325 (line in Coconut source)
            _coconut_case_pattern_0 = patterns[0]  # pyright: ignore[reportGeneralTypeIssues]  #325 (line in Coconut source)
            return (_coconut_op_U25_U3e)(_coconut_case_pattern_0, (lambda path: act([path,])))  #325 (line in Coconut source)
        if TYPE_CHECKING:  #326 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #326 (line in Coconut source)
        else:  #326 (line in Coconut source)
            @_coconut_tco  #326 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #326 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
                _coconut_match_check_3 = False  #326 (line in Coconut source)
                if TYPE_CHECKING:  #326 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #326 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_sentinel  #326 (line in Coconut source)
                    i = _coconut_sentinel  #326 (line in Coconut source)
                    pattern = _coconut_sentinel  #326 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
                if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #326 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #326 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_17[0]  #326 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_17[1]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_3 = True  #326 (line in Coconut source)
                if _coconut_match_check_3:  #326 (line in Coconut source)
                    i = _coconut_match_set_name_i  #326 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #326 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #326 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)
                if _coconut_match_check_3 is False:  #326 (line in Coconut source)
                    raise _coconut_FunctionMatchError('mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)
                return _coconut_tail_call_of(_simple_first)([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))  #326 (line in Coconut source)

        return (  #327 (line in Coconut source)
            (seqM)(  #329 (line in Coconut source)
            mapM_((((lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), enumerate(patterns)),  #328 (line in Coconut source)
            _simple_first(patterns, (seqM)(mapM_(addTarget, patterns), addUserRule(  #329 (line in Coconut source)
                FilesRule(name, lambda paths: Just(_make(paths, act)) if len(paths) == len(patterns) and all(((_coconut_op_U3f_U3d_U3d)(  #330 (line in Coconut source)
                    pattern, path) for pattern, path in zip(patterns, paths))  #331 (line in Coconut source)
                ) else nothing))))))  #332 (line in Coconut source)


else:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    @_coconut_match_params('0 patterns, act, name', {"patterns": 'T.Tuple[str, ...]', "act": '_coconut.typing.Callable[[T.List[str]], Action[T.Any]]', "name": 'str', "return": 'Rules[Unit]'})  #320 (line in Coconut source)
    def _files_rule(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #319 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #319 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
        if not _coconut_match_check_4:  #325 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("act" not in _coconut_match_kwargs):  #325 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #325 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_args[1]  #325 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 1):  #325 (line in Coconut source)
                    _coconut_match_set_name_pattern = _coconut_match_temp_18[0]  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_4 = True  #325 (line in Coconut source)
            if _coconut_match_check_4:  #325 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #325 (line in Coconut source)
                act = _coconut_match_set_name_act  #325 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #325 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _files_rule:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #325 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U25_U3e))(pattern, (lambda path: act([path,])))  #325 (line in Coconut source)

        if not _coconut_match_check_4:  #326 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("patterns" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("patterns")  #326 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #326 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #326 (line in Coconut source)
                _coconut_match_set_name_patterns = _coconut_match_temp_19  #326 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_temp_20  #326 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_21  #326 (line in Coconut source)
                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                    _coconut_match_check_4 = True  #326 (line in Coconut source)
            if _coconut_match_check_4:  #326 (line in Coconut source)
                patterns = _coconut_match_set_name_patterns  #326 (line in Coconut source)
                act = _coconut_match_set_name_act  #326 (line in Coconut source)
                name = _coconut_match_set_name_name  #326 (line in Coconut source)

                if TYPE_CHECKING:  #327 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #328 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    @_coconut_tco  #327 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #327 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
                        _coconut_match_check_3 = False  #327 (line in Coconut source)
                        if TYPE_CHECKING:  #327 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_sentinel  #327 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_sentinel  #327 (line in Coconut source)
                            i = _coconut_sentinel  #327 (line in Coconut source)
                            pattern = _coconut_sentinel  #327 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_args[0]  #327 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #327 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_17[0]  #327 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_17[1]  #327 (line in Coconut source)
                                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                    _coconut_match_check_3 = True  #327 (line in Coconut source)
                        if _coconut_match_check_3:  #327 (line in Coconut source)
                            i = _coconut_match_set_name_i  #327 (line in Coconut source)
                            pattern = _coconut_match_set_name_pattern  #327 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #327 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #327 (line in Coconut source)
                            raise _coconut_FunctionMatchError('mapM_((def ((i, pattern)) => _simple_first([pattern], fileForward(name, _forward$(patterns, i)))), enumerate(patterns))', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
                        return _coconut_tail_call_of(_simple_first)([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))  #328 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #329 (line in Coconut source)
                    mapM_((((lambda _coconut_lambda_arg_0: ([(_simple_first([pattern,], fileForward(name, _coconut_partial(_forward, patterns, i)))) for [i, pattern] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), enumerate(patterns)),  #328 (line in Coconut source)
                    _simple_first(patterns, (seqM)(mapM_(addTarget, patterns), addUserRule(  #329 (line in Coconut source)
                        FilesRule(name, lambda paths: Just(_make(paths, act)) if len(paths) == len(patterns) and all(((_coconut_op_U3f_U3d_U3d)(  #330 (line in Coconut source)
                            pattern, path) for pattern, path in zip(patterns, paths))  #331 (line in Coconut source)
                        ) else nothing)))))  #332 (line in Coconut source)



        if _coconut_match_check_4 is False:  #319 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _files_rule:', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)




@_coconut_tco  #337 (line in Coconut source)
def _forward(  #337 (line in Coconut source)
    patterns: T.Tuple[str, ...],  #338 (line in Coconut source)
    i: int,  #339 (line in Coconut source)
    path: str  #340 (line in Coconut source)
    ) -> Maybe[Action[Maybe[FileA]]]:  #341 (line in Coconut source)
    if (_coconut_op_U3f_U3d_U3d)(patterns[i], path):  #346 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #343 (line in Coconut source)
                _one_of(  #344 (line in Coconut source)
                    tuple(  #345 (line in Coconut source)
                        (substitute(extract(patterns[i], path), pattern)  #346 (line in Coconut source)
                        for pattern in patterns)),  #347 (line in Coconut source)
                    i))  #349 (line in Coconut source)
    return nothing  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forward)  #337 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def _simple_first(patterns: _coconut.typing.Sequence[str], rules: Rules[Unit]) -> Rules[Unit]:  #356 (line in Coconut source)
    if all(map(simple, patterns)):  #357 (line in Coconut source)
        return rules  #357 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, rules)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple_first)  #356 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _make(  #360 (line in Coconut source)
    paths: T.Tuple[str, ...],  #361 (line in Coconut source)
    act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]]  #362 (line in Coconut source)
    ) -> Action[FilesA]:  #363 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #364 (line in Coconut source)
        (bind)(  #368 (line in Coconut source)
        (bind)(  #367 (line in Coconut source)
        (seqM)(  #366 (line in Coconut source)
        liftAction(makeDirectories(paths)),  #365 (line in Coconut source)
        trackAllow(paths)),  #366 (line in Coconut source)
        (lambda _: act(list(paths)))),  #367 (line in Coconut source)
        (lambda _: _made("&%>", paths))),  #368 (line in Coconut source)
        (lambda made: (fmap)(lambda _: made, producesUnchecked(paths))))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make)  #360 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _coconut_op_U26_U25_U3e(patterns: _coconut.typing.Sequence[FilePattern], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]]) -> Rules[Unit]:  #373 (line in Coconut source)
    """
    (&%>) :: [FilePattern] -> ([FilePath] -> Action ()) -> Rules ()
    -- how to make several files at once, whose patterns have the same
    --  wildcards:
    --  ["*.o", "*.hi"] &%> (def ([o, hi]) => cmd_("ghc -c", [o -<.> "hs"]))
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(_files_rule)(  #380 (line in Coconut source)
        _checked(tuple(patterns)), act, f"{list(patterns)} &%> at {ruleLocation()}")  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U25_U3e)  #373 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def _coconut_op_U26_U3f_U3e(test: _coconut.typing.Callable[[str], Maybe[_coconut.typing.Sequence[str]]], act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]]) -> Rules[Unit]:  #385 (line in Coconut source)
    """
    (&?>) :: (FilePath -> Maybe [FilePath]) -> ([FilePath] -> Action ()) -> Rules ()
    -- (&%>), given a function that says which files are made along with one
    --  (which has to give the same for each of them)
    """  #390 (line in Coconut source)
    _coconut_where_name_0 = f"&?> at {ruleLocation()}"  #394 (line in Coconut source)
    _coconut_where_checked_0 = _coconut_lambda_partial(_checked_test,  #395 (line in Coconut source)
        lambda path: (fmap)(  #396 (line in Coconut source)
            lambda paths: tuple(map(_coconut_base_compose(normaliseEx, (toStandard, 0, False)), paths)),  #397 (line in Coconut source)
        test(path)))  #396 (line in Coconut source)


    return _coconut_tail_call_of(priority)(0.5, (seqM)(fileForward(_coconut_where_name_0, lambda path: (fmap)(lambda paths: _one_of(paths, paths.index(path)), _coconut_where_checked_0(path))), addUserRule(  #391 (line in Coconut source)
        FilesRule(_coconut_where_name_0, lambda paths: (fmap)(_coconut_partial(_same_files, paths, act), _coconut_where_checked_0(paths[0]))))))  #392 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U3f_U3e)  #385 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def _same_files(  #402 (line in Coconut source)
    paths: T.Tuple[str, ...],  #403 (line in Coconut source)
    act: _coconut.typing.Callable[[T.List[str]], Action[T.Any]],  #404 (line in Coconut source)
    found: T.Tuple[str, ...]  #405 (line in Coconut source)
    ) -> Action[FilesA]:  #406 (line in Coconut source)
    if found == paths:  #408 (line in Coconut source)
        return _coconut_tail_call_of(_make)(paths, act)  #408 (line in Coconut source)
    return _coconut_tail_call_of(throwAction)(  #409 (line in Coconut source)
            ValueError(f"Error, &?> is incompatible with {list(paths)} vs {list(found)}"))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_files)  #402 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _checked_test(  #415 (line in Coconut source)
    test: _coconut.typing.Callable[[str], Maybe[T.Tuple[str, ...]]],  #416 (line in Coconut source)
    path: str  #417 (line in Coconut source)
    ) -> Maybe[T.Tuple[str, ...]]:  #418 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_check_test, test, path), test(path))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_test)  #415 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _check_test(  #422 (line in Coconut source)
    test: _coconut.typing.Callable[[str], Maybe[T.Tuple[str, ...]]],  #423 (line in Coconut source)
    path: str,  #424 (line in Coconut source)
    paths: T.Tuple[str, ...]  #425 (line in Coconut source)
    ) -> T.Tuple[str, ...]:  #426 (line in Coconut source)
    if path not in paths:  #427 (line in Coconut source)
        return _coconut_tail_call_of(error)("\n".join([  #428 (line in Coconut source)
            "Invariant broken in &?>, did not return the input (after normalisation).",  #429 (line in Coconut source)
            *_input_output("", path, paths)]))  #430 (line in Coconut source)
    different = [other for other in paths if test(other) != Just(paths)]  #432 (line in Coconut source)
    if not different:  #433 (line in Coconut source)
        return paths  #433 (line in Coconut source)
    return _coconut_tail_call_of(error)("\n".join([  #433 (line in Coconut source)
        "Invariant broken in &?>, not equalValue for all arguments (after normalisation).",  #434 (line in Coconut source)
        *_input_output("1", path, paths),  #435 (line in Coconut source)
        *_input_output("2", different[0], maybe(["Nothing",], list, test(different[0])))]))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_test)  #422 (line in Coconut source)


def _input_output(suffix: str, path: str, paths: _coconut.typing.Iterable[str]) -> T.List[str]:  #440 (line in Coconut source)
    return [f"Input{suffix}:", f"  {path}", f"Output{suffix}:", *(f"  {out}" for out in paths)]  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input_output)  #440 (line in Coconut source)


__all__ = [  #444 (line in Coconut source)
    "FilesA",  #445 (line in Coconut source)
    "FilesQ",  #446 (line in Coconut source)
    "FilesRule",  #447 (line in Coconut source)
    "defaultRuleFiles", "_coconut_op_U26_U25_U3e", "_coconut_op_U26_U3f_U3e"]  #448 (line in Coconut source)
