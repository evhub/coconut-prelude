#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba642353

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../../prelude-source/Development/Shake/Internal/Rules/File.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Rules.File: rules that make files.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



import functools as _functools  #5 (line in Coconut source)
import hashlib as _hashlib  #6 (line in Coconut source)
import os as _os  #7 (line in Coconut source)
import stat as _stat  #8 (line in Coconut source)
import struct as _struct  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.List import partition  #16 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #17 (line in Coconut source)
from prelude.Development.Shake.FilePath import normaliseEx  #18 (line in Coconut source)
from prelude.Development.Shake.FilePath import toStandard  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getShakeOptions  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackAllow  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackRead  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackWrite  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import producesChecked  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import producesUnchecked  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putWhen  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BinaryOp  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedNothing  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeDiff  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeSame  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedStore  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunChanged  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunDependenciesSame  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunMode  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunResult  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import UserRules  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ruleLocation  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import action  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addBuiltinRuleEx  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addTarget  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addUserRule  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getDatabaseValue  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getEnv  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getShakeOptionsRules  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getUserRules  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import priority  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import topKey  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorDirectoryNotFile  #54 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorNoHash  #54 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorStructured  #54 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import FilePattern  #55 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import matchesAny  #55 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import simple  #55 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3f_U3d_U3d  #55 (line in Coconut source)
from prelude.Development.Shake.Internal.History import withHistory  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #57 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #57 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #57 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Change  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeDigest  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtime  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigestInput  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeOrDigest  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNow  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeRebuildApply  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Rerun import alwaysRerun  #70 (line in Coconut source)



# What's known about a file:


class FileA(_coconut.typing.NamedTuple("FileA", [("modified", 'int'), ("size", 'int'), ("digest", '_coconut.typing.Optional[(_coconut.typing.Callable[[], bytes])]')])):  #81 (line in Coconut source)
    """
    When a file was modified and its size, and, if that's used to tell whether
    it has changed, a hash of its contents (computed when it's first needed).
    """  #85 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('modified', 'size', 'digest')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        modified: int  #81 (line in Coconut source)
        size: int  #81 (line in Coconut source)
        digest: _coconut.typing.Optional[(_coconut.typing.Callable[[], bytes])]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modified, size, digest,) = _coconut.data_field_getters(3)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

    def __show__(self) -> str:  #87 (line in Coconut source)
        _coconut_where_shown_0 = "NEQ" if self.digest is None else self.digest().hex()[:8]  #88 (line in Coconut source)


        return f"File {{mod={self.modified},size={self.size},digest={_coconut_where_shown_0}}}"  #87 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modified', 'size', 'digest'))  #85 (line in Coconut source)

class FileR(_coconut.typing.NamedTuple("FileR", [("answer", 'Maybe[FileA]'), ("useLint", 'bool')])):  #91 (line in Coconut source)
    """The result of a file's rule: the file, or Nothing for something phony."""  #92 (line in Coconut source)


    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('answer', 'useLint')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        answer: Maybe[FileA]  #91 (line in Coconut source)
        useLint: bool  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (answer, useLint,) = _coconut.data_field_getters(2)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('answer', 'useLint'))  #91 (line in Coconut source)

class FileQ(_coconut.typing.NamedTuple("FileQ", [("path", 'str')]), RuleResult[FileR]):  #95 (line in Coconut source)
    """The key of a file."""  #96 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('path',)  #95 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        path: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

    def __show__(self) -> str:  #97 (line in Coconut source)
        return self.path  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #97 (line in Coconut source)

@_functools.lru_cache(maxsize=65536)  #100 (line in Coconut source)
def fileQ(path: str) -> FileQ:  #101 (line in Coconut source)
    """The key of path, however it was written."""  #102 (line in Coconut source)
    return FileQ(toStandard(normaliseEx(path)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileQ)  #100 (line in Coconut source)


def _hash_of(path: str) -> bytes:  #106 (line in Coconut source)
    with open(path, "rb") as file:  #107 (line in Coconut source)
        hashed = _hashlib.blake2b(digest_size=16)  #108 (line in Coconut source)
        consume(map(hashed.update, iter((lambda: file.read(1 << 20)), b"")))  #109 (line in Coconut source)
        return hashed.digest()  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_of)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _hash_later(path: str) -> (_coconut.typing.Callable[[], bytes]):  #113 (line in Coconut source)
    return _coconut_tail_call_of(_functools.lru_cache(maxsize=None))(lambda: _hash_of(path))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_later)  #113 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def storedValue(opts: ShakeOptions, key: FileQ) -> Maybe[FileA]:  #116 (line in Coconut source)
    try:  #117 (line in Coconut source)
        info = _os.stat(key.path)  #118 (line in Coconut source)
    except (FileNotFoundError, NotADirectoryError):  #119 (line in Coconut source)
        return nothing  #120 (line in Coconut source)
    if _stat.S_ISDIR(info.st_mode) and not opts.shakeNeedDirectory:  #121 (line in Coconut source)
        raise errorDirectoryNotFile(key.path)  #122 (line in Coconut source)
    return _coconut_tail_call_of(Just)(FileA(  #123 (line in Coconut source)
        info.st_mtime_ns, info.st_size, None if opts.shakeChange == ChangeModtime() else _hash_later(key.path)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(storedValue)  #116 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def fileStoredValue(opts: ShakeOptions, key: FileQ) -> IO[Maybe[FileA]]:  #128 (line in Coconut source)
    """
    fileStoredValue :: ShakeOptions -> FileQ -> IO (Maybe FileA)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: storedValue(opts, key))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileStoredValue)  #128 (line in Coconut source)


class _coconut_union_EqualCost(_coconut.union_base):  #135 (line in Coconut source)
    """
    data EqualCost = EqualCheap | EqualExpensive | NotEqual
    -- whether two values are the same, and whether that took reading the file
    """  #139 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EqualCheap], _coconut.typing.Type[EqualExpensive], _coconut.typing.Type[NotEqual]], ...]]'  #135 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EqualCost]]'  #135 (line in Coconut source)
    else:  #135 (line in Coconut source)
        _coconut_union_variants = ('EqualCheap', 'EqualExpensive', 'NotEqual')  #135 (line in Coconut source)
_coconut.class_named(_coconut_py_str('EqualCost'))(_coconut_union_EqualCost)  #135 (line in Coconut source)
class EqualCheap(_coconut_union_EqualCost, _coconut.collections.namedtuple("EqualCheap", ()), _coconut.union_variant):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ()  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)

class EqualExpensive(_coconut_union_EqualCost, _coconut.collections.namedtuple("EqualExpensive", ()), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ()  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)

class NotEqual(_coconut_union_EqualCost, _coconut.collections.namedtuple("NotEqual", ()), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ()  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)



if TYPE_CHECKING:  #135 (line in Coconut source)
    EqualCost = EqualCheap | EqualExpensive | NotEqual  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    _coconut_union_EqualCost.__union_variants__ = (EqualCheap, EqualExpensive, NotEqual)  #135 (line in Coconut source)
    _coconut_union_EqualCost.__union__ = _coconut_union_EqualCost  #135 (line in Coconut source)
    EqualCost = _coconut_union_EqualCost  #135 (line in Coconut source)

def _same_contents(a: FileA, b: FileA) -> bool:  #145 (line in Coconut source)
    return a.size == b.size and a.digest is not None and b.digest is not None and a.digest() == b.digest()  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_contents)  #145 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def fileEqualValue(opts: ShakeOptions, a: FileA, b: FileA) -> EqualCost:  #149 (line in Coconut source)
    """
    fileEqualValue :: ShakeOptions -> FileA -> FileA -> EqualCost
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_equal)(opts.shakeChange, a, b)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEqualValue)  #149 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    def _equal(change: Change, a: FileA, b: FileA) -> EqualCost:  #156 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_match_params('1 change, a, b', {"change": 'Change', "a": 'FileA', "b": 'FileA', "return": 'EqualCost'})  #156 (line in Coconut source)
    def _equal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #156 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_0:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #158 (line in Coconut source)
                a = _coconut_sentinel  #158 (line in Coconut source)
                b = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #158 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ChangeModtime):  #158 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1  #158 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_2  #158 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                a = _coconut_match_set_name_a  #158 (line in Coconut source)
                b = _coconut_match_set_name_b  #158 (line in Coconut source)

                return EqualCheap() if a.modified == b.modified else NotEqual()  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #159 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #159 (line in Coconut source)
                a = _coconut_sentinel  #159 (line in Coconut source)
                b = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #159 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ChangeDigest):  #159 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, ChangeDigest, 'ChangeDigest', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5  #159 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_6  #159 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                a = _coconut_match_set_name_a  #159 (line in Coconut source)
                b = _coconut_match_set_name_b  #159 (line in Coconut source)

                return EqualCheap() if _same_contents(a, b) else NotEqual()  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #160 (line in Coconut source)
                a = _coconut_sentinel  #160 (line in Coconut source)
                b = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #160 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ChangeModtimeOrDigest):  #160 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, ChangeModtimeOrDigest, 'ChangeModtimeOrDigest', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_9  #160 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_10  #160 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                a = _coconut_match_set_name_a  #160 (line in Coconut source)
                b = _coconut_match_set_name_b  #160 (line in Coconut source)

                return EqualCheap() if a.modified == b.modified and _same_contents(a, b) else NotEqual()  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #162 (line in Coconut source)
                a = _coconut_sentinel  #162 (line in Coconut source)
                b = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #162 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #162 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12  #162 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_13  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                a = _coconut_match_set_name_a  #162 (line in Coconut source)
                b = _coconut_match_set_name_b  #162 (line in Coconut source)
                if a.modified == b.modified:  #162 (line in Coconut source)

                    return EqualCheap()  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_0 = False  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #163 (line in Coconut source)
                a = _coconut_sentinel  #163 (line in Coconut source)
                b = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #163 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #163 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_14  #163 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_15  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                a = _coconut_match_set_name_a  #163 (line in Coconut source)
                b = _coconut_match_set_name_b  #163 (line in Coconut source)

                return EqualExpensive() if _same_contents(a, b) else NotEqual()  #163 (line in Coconut source)


# How results are kept:



        if _coconut_match_check_0 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _equal:', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




class _coconut_union_Answer(_coconut.union_base):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    if TYPE_CHECKING:  #169 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AnswerPhony], _coconut.typing.Type[AnswerDirect], _coconut.typing.Type[AnswerForward]], ...]]'  #169 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Answer]]'  #169 (line in Coconut source)
    else:  #169 (line in Coconut source)
        _coconut_union_variants = ('AnswerPhony', 'AnswerDirect', 'AnswerForward')  #169 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Answer'))(_coconut_union_Answer)  #169 (line in Coconut source)
class AnswerPhony(_coconut_union_Answer, _coconut.collections.namedtuple("AnswerPhony", ()), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ()  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

class AnswerDirect(_coconut_union_Answer, _coconut.typing.NamedTuple("AnswerDirect", [("version", 'int'), ("file", 'FileA')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('version', 'file')  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        version: int  #171 (line in Coconut source)
        file: FileA  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, file,) = _coconut.data_field_getters(2)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'file'))  #171 (line in Coconut source)
class AnswerForward(_coconut_union_Answer, _coconut.typing.NamedTuple("AnswerForward", [("version", 'int'), ("file", 'FileA')]), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('version', 'file')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        version: int  #172 (line in Coconut source)
        file: FileA  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, file,) = _coconut.data_field_getters(2)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'file'))  #172 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    Answer = AnswerPhony | AnswerDirect | AnswerForward  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    _coconut_union_Answer.__union_variants__ = (AnswerPhony, AnswerDirect, AnswerForward)  #169 (line in Coconut source)
    _coconut_union_Answer.__union__ = _coconut_union_Answer  #169 (line in Coconut source)
    Answer = _coconut_union_Answer  #169 (line in Coconut source)

_kept_file = _struct.Struct("<qqB")  #175 (line in Coconut source)
_kept_answer = _struct.Struct("<Bi")  #176 (line in Coconut source)


def putFileA(file: FileA) -> bytes:  #179 (line in Coconut source)
    _coconut_where_digest_0 = b"" if file.digest is None else file.digest()  #180 (line in Coconut source)


    return _kept_file.pack(file.modified, file.size, len(_coconut_where_digest_0)) + _coconut_where_digest_0  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFileA)  #179 (line in Coconut source)


def getFileA(data: bytes) -> (_coconut.typing.Tuple[FileA, bytes]):  #183 (line in Coconut source)
    """A file's value, and what's after it."""  #184 (line in Coconut source)
    _coconut_where_modified_0, _coconut_where_size_0, _coconut_where_length_0 = _kept_file.unpack_from(data)  #186 (line in Coconut source)
    _coconut_where_end_0 = _kept_file.size + _coconut_where_length_0  #187 (line in Coconut source)
    _coconut_where_digest_1 = data[_kept_file.size:_coconut_where_end_0]  #188 (line in Coconut source)


    return (FileA(_coconut_where_modified_0, _coconut_where_size_0, (lambda: _coconut_where_digest_1) if _coconut_where_length_0 else None), data[_coconut_where_end_0:])  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileA)  #183 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    def _put_answer(answer: Answer) -> bytes:  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(answer: Answer) -> None:  #191 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerPhony) or _coconut.isinstance(answer, AnswerDirect) or _coconut.isinstance(answer, AnswerForward):  #191 (line in Coconut source)
            pass  #191 (line in Coconut source)
        else:  #191 (line in Coconut source)
            _coconut.match_must_be_total(answer)  #191 (line in Coconut source)

else:  #191 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'Answer', "return": 'bytes'})  #191 (line in Coconut source)
    def _put_answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #191 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        if not _coconut_match_check_1:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, AnswerPhony):  #193 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is AnswerPhony and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, AnswerPhony, 'AnswerPhony', 0)  #193 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)

                return b""  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #194 (line in Coconut source)
                version = _coconut_sentinel  #194 (line in Coconut source)
                file = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, AnswerDirect):  #194 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is AnswerDirect and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, AnswerDirect, 'AnswerDirect', 2)  #194 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_19[0]  #194 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_19[1]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                version = _coconut_match_set_name_version  #194 (line in Coconut source)
                file = _coconut_match_set_name_file  #194 (line in Coconut source)

                return _kept_answer.pack(0, version) + putFileA(file)  #194 (line in Coconut source)

        if not _coconut_match_check_1:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #195 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #195 (line in Coconut source)
                version = _coconut_sentinel  #195 (line in Coconut source)
                file = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, AnswerForward):  #195 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is AnswerForward and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, AnswerForward, 'AnswerForward', 2)  #195 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_21[0]  #195 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_21[1]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_1 = True  #195 (line in Coconut source)
            if _coconut_match_check_1:  #195 (line in Coconut source)
                version = _coconut_match_set_name_version  #195 (line in Coconut source)
                file = _coconut_match_set_name_file  #195 (line in Coconut source)

                return _kept_answer.pack(1, version) + putFileA(file)  #195 (line in Coconut source)



        if _coconut_match_check_1 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_answer:', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _get_answer(data: bytes) -> Answer:  #198 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('0 data', {"data": 'bytes', "return": 'Answer'})  #199 (line in Coconut source)
    def _get_answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #198 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_2:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                if _coconut_match_args[0] == b"":  #200 (line in Coconut source)
                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                        _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)

                return AnswerPhony()  #200 (line in Coconut source)

        if not _coconut_match_check_2:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                _coconut_match_set_name_data = _coconut_sentinel  #201 (line in Coconut source)
                data = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("data" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("data")  #201 (line in Coconut source)
                _coconut_match_set_name_data = _coconut_match_temp_22  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                data = _coconut_match_set_name_data  #201 (line in Coconut source)

                _coconut_where_kind_0, _coconut_where_version_0 = _kept_answer.unpack_from(data)  #202 (line in Coconut source)


# The kind of rule:


                return _coconut_tail_call_of([AnswerDirect, AnswerForward][_coconut_where_kind_0])(_coconut_where_version_0, getFileA(data[_kept_answer.size:])[0])  #201 (line in Coconut source)


        if _coconut_match_check_2 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_answer:', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




class _coconut_union_Mode(_coconut.union_base):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ModePhony], _coconut.typing.Type[ModeDirect], _coconut.typing.Type[ModeForward]], ...]]'  #208 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #208 (line in Coconut source)
    else:  #208 (line in Coconut source)
        _coconut_union_variants = ('ModePhony', 'ModeDirect', 'ModeForward')  #208 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Mode'))(_coconut_union_Mode)  #208 (line in Coconut source)
class ModePhony(_coconut_union_Mode, _coconut.typing.NamedTuple("ModePhony", [("act", 'Action[T.Any]')]), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('act',)  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        act: Action[T.Any]  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #211 (line in Coconut source)
class ModeDirect(_coconut_union_Mode, _coconut.typing.NamedTuple("ModeDirect", [("act", 'Action[T.Any]')]), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('act',)  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        act: Action[T.Any]  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #212 (line in Coconut source)
class ModeForward(_coconut_union_Mode, _coconut.typing.NamedTuple("ModeForward", [("act", 'Action[Maybe[FileA]]')]), _coconut.union_variant):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('act',)  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        act: Action[Maybe[FileA]]  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #213 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    Mode = ModePhony | ModeDirect | ModeForward  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (ModePhony, ModeDirect, ModeForward)  #208 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #208 (line in Coconut source)
    Mode = _coconut_union_Mode  #208 (line in Coconut source)

class FileRule(_coconut.typing.NamedTuple("FileRule", [("name", 'str'), ("mode", '_coconut.typing.Callable[[str], Maybe[Mode]]')])):  #216 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('name', 'mode')  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        name: str  #216 (line in Coconut source)
        mode: _coconut.typing.Callable[[str], Maybe[Mode]]  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, mode,) = _coconut.data_field_getters(2)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'mode'))  #216 (line in Coconut source)


def contentsOf(file: FileA) -> bytes:  #219 (line in Coconut source)
    """What says whether two files are the same, when they're compared with a digest."""  #220 (line in Coconut source)
    if file.digest is None:  #221 (line in Coconut source)
        raise errorNoHash  #222 (line in Coconut source)
    return _struct.pack("<q", file.size) + file.digest()  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contentsOf)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _lint(opts: ShakeOptions, key: FileQ, value: FileR) -> IO[Maybe[str]]:  #226 (line in Coconut source)
    if value.useLint:  #229 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(maybe, Just("<missing>"), _coconut_partial(_lint_changed, opts, value.answer)), fileStoredValue(opts, key))  #228 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #226 (line in Coconut source)


if TYPE_CHECKING:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def _lint_changed(opts: ShakeOptions, old: Maybe[FileA], now: FileA) -> Maybe[str]:  #234 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    @_coconut_match_params('2 opts, old, now', {"opts": 'ShakeOptions', "old": 'Maybe[FileA]', "now": 'FileA', "return": 'Maybe[str]'})  #235 (line in Coconut source)
    def _lint_changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        if TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #234 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
        if not _coconut_match_check_3:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #236 (line in Coconut source)
                opts = _coconut_sentinel  #236 (line in Coconut source)
                old = _coconut_sentinel  #236 (line in Coconut source)
                now = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #236 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #236 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_24  #236 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_25[0]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_3 = True  #236 (line in Coconut source)
            if _coconut_match_check_3:  #236 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #236 (line in Coconut source)
                old = _coconut_match_set_name_old  #236 (line in Coconut source)
                now = _coconut_match_set_name_now  #236 (line in Coconut source)
                if fileEqualValue(opts, old, now) == EqualCheap():  #236 (line in Coconut source)

                    return nothing  #236 (line in Coconut source)
                else:  #236 (line in Coconut source)
                    _coconut_match_check_3 = False  #236 (line in Coconut source)

        if not _coconut_match_check_3:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #237 (line in Coconut source)
                now = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #237 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_26  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_3 = True  #237 (line in Coconut source)
            if _coconut_match_check_3:  #237 (line in Coconut source)
                now = _coconut_match_set_name_now  #237 (line in Coconut source)

                return _coconut_tail_call_of(Just)(now.__show__())  #237 (line in Coconut source)



        if _coconut_match_check_3 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lint_changed:', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




@_coconut_tco  #240 (line in Coconut source)
def _identity(opts: ShakeOptions, key: FileQ, value: FileR) -> Maybe[bytes]:  #240 (line in Coconut source)
    if opts.shakeChange == ChangeModtime():  #241 (line in Coconut source)
        raise errorNoHash  #242 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(contentsOf, value.answer)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #240 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _run_file(opts: ShakeOptions, key: FileQ, old: Maybe[bytes], mode: RunMode) -> Action[RunResult[FileR]]:  #246 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(FileRule, key, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), lambda rule: rule.mode(key.path)),  #247 (line in Coconut source)
        (lambda rules: _check_file(opts, key, rules, (fmap)(_get_answer, old), mode, shakeRebuildApply(opts, key.path))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_file)  #246 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def _check_file(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: Maybe[Answer], mode: RunMode, rebuild: T.Any) -> Action[RunResult[FileR]]:  #252 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, mode, rebuild', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'Maybe[Answer]', "mode": 'RunMode', "rebuild": 'T.Any', "return": 'Action[RunResult[FileR]]'})  #253 (line in Coconut source)
    def _check_file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        if TYPE_CHECKING:  #252 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #252 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        if not _coconut_match_check_4:  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #256 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #256 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #256 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #256 (line in Coconut source)
                opts = _coconut_sentinel  #256 (line in Coconut source)
                key = _coconut_sentinel  #256 (line in Coconut source)
                rules = _coconut_sentinel  #256 (line in Coconut source)
                old = _coconut_sentinel  #256 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #256 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #256 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #256 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #256 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #256 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[5]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, RebuildNow):  #256 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, RebuildNow, 'RebuildNow', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_4 = True  #256 (line in Coconut source)
            if _coconut_match_check_4:  #256 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #256 (line in Coconut source)
                key = _coconut_match_set_name_key  #256 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #256 (line in Coconut source)
                old = _coconut_match_set_name_old  #256 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #256 (line in Coconut source)

        if not _coconut_match_check_4:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #257 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #257 (line in Coconut source)
                old = _coconut_sentinel  #257 (line in Coconut source)
            if _coconut_match_args_len == 6:  #257 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #257 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[5]  #257 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_29, Just)) and (_coconut.isinstance(_coconut_match_temp_30, RebuildLater)):  #257 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #257 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_31[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_4 = True  #257 (line in Coconut source)
            if _coconut_match_check_4:  #257 (line in Coconut source)
                old = _coconut_match_set_name_old  #257 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #257 (line in Coconut source)
                    lambda result: result._replace(runValue=result.runValue._replace(useLint=False)),  #258 (line in Coconut source)
                    _answer(ChangedNothing(), old))  #257 (line in Coconut source)

        if not _coconut_match_check_4:  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #260 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #260 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #260 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #260 (line in Coconut source)
                opts = _coconut_sentinel  #260 (line in Coconut source)
                key = _coconut_sentinel  #260 (line in Coconut source)
                rules = _coconut_sentinel  #260 (line in Coconut source)
                old = _coconut_sentinel  #260 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #260 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #260 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #260 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #260 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3]  #260 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[5]  #260 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_33, Nothing)) and (_coconut.isinstance(_coconut_match_temp_34, RebuildLater)):  #260 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_4 = True  #260 (line in Coconut source)
            if _coconut_match_check_4:  #260 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #260 (line in Coconut source)
                key = _coconut_match_set_name_key  #260 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #260 (line in Coconut source)
                old = _coconut_match_set_name_old  #260 (line in Coconut source)

                return _coconut_tail_call_of((bind))(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #260 (line in Coconut source)
                    _rebuild(opts, key, rules, old), lambda now: (seqM)(alwaysRerun, _answer(ChangedStore(), AnswerDirect(0, now)))))  #261 (line in Coconut source)

        if not _coconut_match_check_4:  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #263 (line in Coconut source)
                opts = _coconut_sentinel  #263 (line in Coconut source)
                key = _coconut_sentinel  #263 (line in Coconut source)
                rules = _coconut_sentinel  #263 (line in Coconut source)
                old = _coconut_sentinel  #263 (line in Coconut source)
                version = _coconut_sentinel  #263 (line in Coconut source)
                file = _coconut_sentinel  #263 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #263 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #263 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3]  #263 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[4]  #263 (line in Coconut source)
                if (  #263 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_37,  #266 (line in Coconut source)
                    Just)) and (_coconut.isinstance(_coconut_match_temp_38, RunDependenciesSame)):  #267 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #263 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_39[0]  #263 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[0]  #263 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_41, AnswerDirect):  #263 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is AnswerDirect and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, AnswerDirect, 'AnswerDirect', 2)  #263 (line in Coconut source)
                            if _coconut_match_temp_42 is not None:  #263 (line in Coconut source)
                                _coconut_match_set_name_version = _coconut_match_temp_42[0]  #263 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_42[1]  #263 (line in Coconut source)
                                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                    _coconut_match_check_4 = True  #263 (line in Coconut source)
            if _coconut_match_check_4:  #263 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #263 (line in Coconut source)
                key = _coconut_match_set_name_key  #263 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #263 (line in Coconut source)
                old = _coconut_match_set_name_old  #263 (line in Coconut source)
                version = _coconut_match_set_name_version  #263 (line in Coconut source)
                file = _coconut_match_set_name_file  #263 (line in Coconut source)
                if rules.isVersion(version):  #269 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #271 (line in Coconut source)
                        _rebuild(opts, key, rules, Just(old)),  #272 (line in Coconut source)
                        lambda now: _compare(opts, key, rules, old, now, fileEqualValue(opts, file, now))))  #273 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_4 = False  #263 (line in Coconut source)

        if not _coconut_match_check_4:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_sentinel  #275 (line in Coconut source)
                rules = _coconut_sentinel  #275 (line in Coconut source)
                old = _coconut_sentinel  #275 (line in Coconut source)
                version = _coconut_sentinel  #275 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("rules" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #275 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[3]  #275 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[4]  #275 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_43, Just)) and (_coconut.isinstance(_coconut_match_temp_44, RunDependenciesSame)):  #275 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Just, 'Just', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #275 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_45[0]  #275 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_45[0]  #275 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_47, AnswerForward):  #275 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is AnswerForward and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, AnswerForward, 'AnswerForward', 2)  #275 (line in Coconut source)
                            if _coconut_match_temp_48 is not None:  #275 (line in Coconut source)
                                _coconut_match_set_name_version = _coconut_match_temp_48[0]  #275 (line in Coconut source)
                                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                                    _coconut_match_check_4 = True  #275 (line in Coconut source)
            if _coconut_match_check_4:  #275 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #275 (line in Coconut source)
                old = _coconut_match_set_name_old  #275 (line in Coconut source)
                version = _coconut_match_set_name_version  #275 (line in Coconut source)
                if rules.isVersion(version):  #275 (line in Coconut source)

                    return _coconut_tail_call_of(_answer)(ChangedNothing(), old)  #276 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_4 = False  #275 (line in Coconut source)

        if not _coconut_match_check_4:  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #277 (line in Coconut source)
                opts = _coconut_sentinel  #277 (line in Coconut source)
                key = _coconut_sentinel  #277 (line in Coconut source)
                rules = _coconut_sentinel  #277 (line in Coconut source)
                old = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #277 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #277 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #277 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_4 = True  #277 (line in Coconut source)
            if _coconut_match_check_4:  #277 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #277 (line in Coconut source)
                key = _coconut_match_set_name_key  #277 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #277 (line in Coconut source)
                old = _coconut_match_set_name_old  #277 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #277 (line in Coconut source)



        if _coconut_match_check_4 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_file:', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




if TYPE_CHECKING:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    def _compare(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: T.Any, now: FileA, equal: EqualCost) -> Action[RunResult[FileR]]:  #280 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #280 (line in Coconut source)
else:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, now, equal', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'T.Any', "now": 'FileA', "equal": 'EqualCost', "return": 'Action[RunResult[FileR]]'})  #281 (line in Coconut source)
    def _compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #280 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        if not _coconut_match_check_5:  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #284 (line in Coconut source)
                opts = _coconut_sentinel  #284 (line in Coconut source)
                key = _coconut_sentinel  #284 (line in Coconut source)
                rules = _coconut_sentinel  #284 (line in Coconut source)
                old = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #284 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #284 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #284 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #284 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[5]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, NotEqual):  #284 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is NotEqual and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, NotEqual, 'NotEqual', 0)  #284 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_5 = True  #284 (line in Coconut source)
            if _coconut_match_check_5:  #284 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #284 (line in Coconut source)
                key = _coconut_match_set_name_key  #284 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #284 (line in Coconut source)
                old = _coconut_match_set_name_old  #284 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, Just(old))  #284 (line in Coconut source)

        if not _coconut_match_check_5:  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #285 (line in Coconut source)
                opts = _coconut_sentinel  #285 (line in Coconut source)
                old = _coconut_sentinel  #285 (line in Coconut source)
                now = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #285 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #285 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[5]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, EqualCheap):  #285 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is EqualCheap and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, EqualCheap, 'EqualCheap', 0)  #285 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_5 = True  #285 (line in Coconut source)
            if _coconut_match_check_5:  #285 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #285 (line in Coconut source)
                old = _coconut_match_set_name_old  #285 (line in Coconut source)
                now = _coconut_match_set_name_now  #285 (line in Coconut source)
                if (old.file.digest is not None or now.digest is None or opts.shakeChange == ChangeModtimeAndDigestInput()):  #286 (line in Coconut source)

                    return _coconut_tail_call_of(_answer)(ChangedNothing(), old)  #287 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _coconut_match_check_5 = False  #285 (line in Coconut source)

        if not _coconut_match_check_5:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #288 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #288 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #288 (line in Coconut source)
                old = _coconut_sentinel  #288 (line in Coconut source)
                now = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #288 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #288 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_5 = True  #288 (line in Coconut source)
            if _coconut_match_check_5:  #288 (line in Coconut source)
                old = _coconut_match_set_name_old  #288 (line in Coconut source)
                now = _coconut_match_set_name_now  #288 (line in Coconut source)

                return _coconut_tail_call_of(_answer)(ChangedStore(), AnswerDirect(old.version, now))  #288 (line in Coconut source)



        if _coconut_match_check_5 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compare:', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




@_coconut_tco  #291 (line in Coconut source)
def _answer(changed: RunChanged, answer: Answer) -> Action[RunResult[FileR]]:  #291 (line in Coconut source)
    return _coconut_tail_call_of(pure)(RunResult(changed, _put_answer(answer), _file_result(answer)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #291 (line in Coconut source)


if TYPE_CHECKING:  #295 (line in Coconut source)
    def _file_result(answer: Answer) -> FileR:  #295 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #295 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(answer: Answer) -> None:  #295 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerPhony) or _coconut.isinstance(answer, AnswerDirect) or _coconut.isinstance(answer, AnswerForward):  #295 (line in Coconut source)
            pass  #295 (line in Coconut source)
        else:  #295 (line in Coconut source)
            _coconut.match_must_be_total(answer)  #295 (line in Coconut source)

else:  #295 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'Answer', "return": 'FileR'})  #295 (line in Coconut source)
    def _file_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #295 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #295 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #295 (line in Coconut source)

        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #295 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
        if not _coconut_match_check_6:  #297 (line in Coconut source)
            if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, AnswerPhony):  #297 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is AnswerPhony and _coconut.len(_coconut_match_temp_53) == 0 else _coconut_match_data_fields(_coconut_match_temp_53, AnswerPhony, 'AnswerPhony', 0)  #297 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_6 = True  #297 (line in Coconut source)
            if _coconut_match_check_6:  #297 (line in Coconut source)

                return FileR(nothing, False)  #297 (line in Coconut source)

        if not _coconut_match_check_6:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #298 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #298 (line in Coconut source)
                file = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, AnswerDirect):  #298 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is AnswerDirect and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, AnswerDirect, 'AnswerDirect', 2)  #298 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #298 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_56[1]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_6 = True  #298 (line in Coconut source)
            if _coconut_match_check_6:  #298 (line in Coconut source)
                file = _coconut_match_set_name_file  #298 (line in Coconut source)

                return FileR(Just(file), True)  #298 (line in Coconut source)

        if not _coconut_match_check_6:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_sentinel  #299 (line in Coconut source)
                file = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, AnswerForward):  #299 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is AnswerForward and _coconut.len(_coconut_match_temp_57) == 2 else _coconut_match_data_fields(_coconut_match_temp_57, AnswerForward, 'AnswerForward', 2)  #299 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #299 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_58[1]  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_6 = True  #299 (line in Coconut source)
            if _coconut_match_check_6:  #299 (line in Coconut source)
                file = _coconut_match_set_name_file  #299 (line in Coconut source)

                return FileR(Just(file), False)  #299 (line in Coconut source)



        if _coconut_match_check_6 is False:  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result:', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)




@_coconut_tco  #302 (line in Coconut source)
def _rebuild(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: Maybe[Answer]) -> Action[RunResult[FileR]]:  #302 (line in Coconut source)
    return _coconut_tail_call_of((bind))(putWhen(Verbose(), f"# {key.path}"), (lambda _: _rebuild_with(opts, key, rules, old, rules.matches)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #302 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _new_answer(opts: ShakeOptions, old: Maybe[Answer], answer: Answer) -> Action[RunResult[FileR]]:  #306 (line in Coconut source)
    _coconut_where_before_0 = (bind)(old, (lambda kept: _file_result(kept).answer))  #313 (line in Coconut source)


    return _coconut_tail_call_of(_answer)(  #307 (line in Coconut source)
        ChangedRecomputeSame() if (isinstance)(_coconut_where_before_0, Just) and fileEqualValue(  #308 (line in Coconut source)
            opts, _coconut_where_before_0.x, T.cast(T.Any, answer).file  #309 (line in Coconut source)
        ) != NotEqual() else ChangedRecomputeDiff(),  #310 (line in Coconut source)
        answer)  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_answer)  #306 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _rebuild_with(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: Maybe[Answer], matches: T.List[(_coconut.typing.Tuple[int, Mode])]) -> Action[RunResult[FileR]]:  #316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #316 (line in Coconut source)
else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('5 opts, key, rules, old, matches', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'Maybe[Answer]', "matches": 'T.List[(_coconut.typing.Tuple[int, Mode])]', "return": 'Action[RunResult[FileR]]'})  #317 (line in Coconut source)
    def _rebuild_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #316 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not _coconut_match_check_7:  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #320 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #320 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #320 (line in Coconut source)
                opts = _coconut_sentinel  #320 (line in Coconut source)
                key = _coconut_sentinel  #320 (line in Coconut source)
                old = _coconut_sentinel  #320 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #320 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #320 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[4]  #320 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 0):  #320 (line in Coconut source)
                    if not _coconut_match_kwargs:  #320 (line in Coconut source)
                        _coconut_match_check_7 = True  #320 (line in Coconut source)
            if _coconut_match_check_7:  #320 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #320 (line in Coconut source)
                key = _coconut_match_set_name_key  #320 (line in Coconut source)
                old = _coconut_match_set_name_old  #320 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #320 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #320 (line in Coconut source)

                return _coconut_tail_call_of((bind))(liftAction(_made(opts, True, "Error, file does not exist and no rule available:", key)),  #321 (line in Coconut source)
                    (lambda made: _new_answer(opts, old, AnswerDirect(0, fromJust(made)))))  #322 (line in Coconut source)

        if not _coconut_match_check_7:  #324 (line in Coconut source)
            if not TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[4]) if (_coconut.isinstance(_coconut_match_args[4], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[4], _coconut.list) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 5 else -1  #324 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #324 (line in Coconut source)
                if TYPE_CHECKING:  #324 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #324 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_sentinel  #324 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_sentinel  #324 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #324 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_sentinel  #324 (line in Coconut source)
                    opts = _coconut_sentinel  #324 (line in Coconut source)
                    old = _coconut_sentinel  #324 (line in Coconut source)
                    version = _coconut_sentinel  #324 (line in Coconut source)
                    act = _coconut_sentinel  #324 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #324 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #324 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[3]  #324 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[4]  #324 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_60) == 1):  #324 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60[0]  #324 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #324 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_61[0]  #324 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #324 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, ModeForward):  #324 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is ModeForward and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, ModeForward, 'ModeForward', 1)  #324 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #324 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_63[0]  #324 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #324 (line in Coconut source)
                                        _coconut_match_check_7 = True  #324 (line in Coconut source)
                if _coconut_match_check_7:  #324 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #324 (line in Coconut source)
                    old = _coconut_match_set_name_old  #324 (line in Coconut source)
                    version = _coconut_match_set_name_version  #324 (line in Coconut source)
                    act = _coconut_match_set_name_act  #324 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #324 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(act, _coconut_lambda_partial(maybe,  #324 (line in Coconut source)
                        _answer(ChangedRecomputeDiff(), AnswerPhony()),  #325 (line in Coconut source)
                        lambda file: _new_answer(opts, old, AnswerForward(version, file))))  #326 (line in Coconut source)

        if not _coconut_match_check_7:  #328 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #328 (line in Coconut source)
                if TYPE_CHECKING:  #328 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #328 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_sentinel  #328 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #328 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_sentinel  #328 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #328 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_sentinel  #328 (line in Coconut source)
                    opts = _coconut_sentinel  #328 (line in Coconut source)
                    key = _coconut_sentinel  #328 (line in Coconut source)
                    old = _coconut_sentinel  #328 (line in Coconut source)
                    version = _coconut_sentinel  #328 (line in Coconut source)
                    act = _coconut_sentinel  #328 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #328 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[1]  #328 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[3]  #328 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[4]  #328 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 1):  #328 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64[0]  #328 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2):  #328 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_65[0]  #328 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65[1]  #328 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_66, ModeDirect):  #328 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is ModeDirect and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, ModeDirect, 'ModeDirect', 1)  #328 (line in Coconut source)
                                if _coconut_match_temp_67 is not None:  #328 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_67[0]  #328 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                        _coconut_match_check_7 = True  #328 (line in Coconut source)
                if _coconut_match_check_7:  #328 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #328 (line in Coconut source)
                    key = _coconut_match_set_name_key  #328 (line in Coconut source)
                    old = _coconut_match_set_name_old  #328 (line in Coconut source)
                    version = _coconut_match_set_name_version  #328 (line in Coconut source)
                    act = _coconut_match_set_name_act  #328 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #328 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                    return _coconut_tail_call_of((bind))((seqM)(withHistory(version, (seqM)(act, producesUnchecked([key.path,])), pure(())), liftAction(_made(  #329 (line in Coconut source)
                        opts, False, "Error, rule finished running but did not produce file:", key))),  #330 (line in Coconut source)
                        _coconut_lambda_partial(maybe,  #331 (line in Coconut source)
                        _answer(ChangedRecomputeDiff(), AnswerPhony()),  #332 (line in Coconut source)
                        lambda file: _new_answer(opts, old, AnswerDirect(version, file))))  #333 (line in Coconut source)

        if not _coconut_match_check_7:  #335 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #335 (line in Coconut source)
                if TYPE_CHECKING:  #335 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #335 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_sentinel  #335 (line in Coconut source)
                    act = _coconut_sentinel  #335 (line in Coconut source)
                if _coconut_match_args_len == 5:  #335 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[4]  #335 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 1):  #335 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68[0]  #335 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 2):  #335 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut_match_temp_69[1]  #335 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_70, ModePhony):  #335 (line in Coconut source)
                                _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is ModePhony and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, ModePhony, 'ModePhony', 1)  #335 (line in Coconut source)
                                if _coconut_match_temp_71 is not None:  #335 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_71[0]  #335 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #335 (line in Coconut source)
                                        _coconut_match_check_7 = True  #335 (line in Coconut source)
                if _coconut_match_check_7:  #335 (line in Coconut source)
                    act = _coconut_match_set_name_act  #335 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #335 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #335 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))((seqM)(alwaysRerun, act), _answer(ChangedRecomputeDiff(), AnswerPhony()))  #336 (line in Coconut source)

        if not _coconut_match_check_7:  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #337 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #337 (line in Coconut source)
                rules = _coconut_sentinel  #337 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("rules" not in _coconut_match_kwargs):  #337 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #337 (line in Coconut source)
                if not _coconut_match_kwargs:  #337 (line in Coconut source)
                    _coconut_match_check_7 = True  #337 (line in Coconut source)
            if _coconut_match_check_7:  #337 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #337 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(rules.problem)  #337 (line in Coconut source)



        if _coconut_match_check_7 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rebuild_with:', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)




@_coconut_tco  #340 (line in Coconut source)
def _made(opts: ShakeOptions, is_input: bool, msg: str, key: FileQ) -> IO[Maybe[FileA]]:  #340 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda made: (  #341 (line in Coconut source)
        error(f"{msg}\n  {key.path}") if made == nothing and (is_input or opts.shakeCreationCheck) else made),  #346 (line in Coconut source)
        fileStoredValue(  #341 (line in Coconut source)
        opts if is_input or opts.shakeChange != ChangeModtimeAndDigestInput()  #342 (line in Coconut source)
        else opts._replace(shakeChange=ChangeModtime()),  #343 (line in Coconut source)
        key))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #340 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _put_path(key: FileQ) -> bytes:  #350 (line in Coconut source)
    return _coconut_tail_call_of(key.path.encode)("utf-8", "surrogateescape")  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_path)  #350 (line in Coconut source)


def _get_path(data: bytes) -> FileQ:  #353 (line in Coconut source)
    return FileQ(data.decode("utf-8", "surrogateescape"))  #353 (line in Coconut source)


#: defaultRuleFile :: Rules ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_path)  #353 (line in Coconut source)


defaultRuleFile: Rules[Unit] = (bind)(getShakeOptionsRules, (lambda opts: addBuiltinRuleEx(  #357 (line in Coconut source)
    FileQ, BinaryOp(_put_path, _get_path), _coconut_partial(_lint, opts), _coconut_partial(_identity, opts), _coconut_partial(_run_file, opts))))  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #357 (line in Coconut source)


# Needing files:


@_coconut_tco  #365 (line in Coconut source)
def need(paths: _coconut.typing.Iterable[str]) -> Action[Unit]:  #365 (line in Coconut source)
    """
    need :: [FilePath] -> Action ()
    -- builds files that the rule uses, if they're out of date, and builds
    --  what the rule makes again if they change
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), apply(map(fileQ, paths)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(need)  #365 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def needHasChanged(paths: _coconut.typing.Sequence[str]) -> Action[T.List[str]]:  #374 (line in Coconut source)
    """
    needHasChanged :: [FilePath] -> Action [FilePath]
    -- need, and which of them have changed since the rule was last run
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)((bind)(need(paths), (lambda _: getEnv)), (lambda env: maybe(pure(nothing), getDatabaseValue, topKey(env)))), _coconut_lambda_partial(maybe,  #379 (line in Coconut source)
        pure(list(paths)),  #380 (line in Coconut source)
        lambda own: (fmap)(lambda results: [  #381 (line in Coconut source)
            path for path, result in zip(paths, results)  #382 (line in Coconut source)
            if maybe(False, lambda r: r.changed > own.built, result)],  #383 (line in Coconut source)
        T.cast(T.Any, _mapA(lambda path: getDatabaseValue(fileQ(path)), paths)))))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needHasChanged)  #374 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def _mapA(func: _coconut.typing.Callable[[str], Action[T.Any]], paths: _coconut.typing.Sequence[str]) -> Action[T.List[T.Any]]:  #388 (line in Coconut source)
    from prelude.base.foldable import mapM  #389 (line in Coconut source)
    if paths:  #390 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(func, list(paths))  #390 (line in Coconut source)
    return _coconut_tail_call_of(pure)([])  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapA)  #388 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def needed(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #393 (line in Coconut source)
    """
    needed :: [FilePath] -> Action ()
    -- need, for files that were already used: with lint, it's an error if
    --  they were out of date
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #399 (line in Coconut source)
        (lambda opts: need(paths) if (isinstance)(opts.shakeLint, Nothing) else _needed_check(  #400 (line in Coconut source)
            opts, [fileQ(path) for path in paths])))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needed)  #393 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _needed_check(opts: ShakeOptions, keys: T.List[FileQ]) -> Action[Unit]:  #406 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftAction(IO(lambda: [storedValue(opts, key) for key in keys])), (lambda before: (bind)(apply(keys),  #407 (line in Coconut source)
        (lambda after: maybe(pure(()), throwAction, _first_change(opts, zip(keys, before, after)))))))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needed_check)  #406 (line in Coconut source)


def _first_change(opts: ShakeOptions, files: _coconut.typing.Iterable[(_coconut.typing.Tuple[FileQ, Maybe[FileA], FileR])]) -> Maybe[BaseException]:  #412 (line in Coconut source)
    return next((  #413 (line in Coconut source)
        Just(errorStructured(  #414 (line in Coconut source)
            "Lint checking error - 'needed' file required rebuilding",  #415 (line in Coconut source)
            [("File", Just(key.path)), ("Error", Just("File change" if (isinstance)(old, Just) else "File created"))],  #416 (line in Coconut source)
            ""))  #417 (line in Coconut source)
        for key, old, new in files  #419 (line in Coconut source)
        if (isinstance)(new.answer, Just) and  #420 (line in Coconut source)
        ((isinstance)(old, Nothing) or fileEqualValue(opts, old.x, new.answer.x) == NotEqual()))  #421 (line in Coconut source)
        , nothing)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_change)  #412 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def want(paths: _coconut.typing.Sequence[str]) -> Rules[Unit]:  #425 (line in Coconut source)
    """
    want :: [FilePath] -> Rules ()
    -- what to build
    """  #429 (line in Coconut source)
    if paths:  #430 (line in Coconut source)
        return _coconut_tail_call_of(action)(need(paths))  #430 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(want)  #425 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def resultHasChanged(path: str) -> Action[bool]:  #433 (line in Coconut source)
    """
    resultHasChanged :: FilePath -> Action Bool
    -- whether something else has changed a file since it was last built
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: (bind)(getDatabaseValue(fileQ(path)),  #438 (line in Coconut source)
        (lambda result: (fmap)(_coconut_partial(_differs, opts, (bind)(result, _last_file)), liftAction(fileStoredValue(opts, fileQ(path))))))))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultHasChanged)  #433 (line in Coconut source)


def _last_file(result: T.Any) -> Maybe[FileA]:  #443 (line in Coconut source)
    return _file_result(_get_answer(result.store)).answer  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_file)  #443 (line in Coconut source)


if TYPE_CHECKING:  #446 (line in Coconut source)
    def _differs(opts: ShakeOptions, old: Maybe[FileA], new: Maybe[FileA]) -> bool:  #446 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #446 (line in Coconut source)
else:  #446 (line in Coconut source)
    @_coconut_match_params('3 opts, old, new', {"opts": 'ShakeOptions', "old": 'Maybe[FileA]', "new": 'Maybe[FileA]', "return": 'bool'})  #446 (line in Coconut source)
    def _differs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #446 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #446 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #446 (line in Coconut source)

        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #446 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #446 (line in Coconut source)
        if not _coconut_match_check_8:  #448 (line in Coconut source)
            if TYPE_CHECKING:  #448 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #448 (line in Coconut source)
                opts = _coconut_sentinel  #448 (line in Coconut source)
                old = _coconut_sentinel  #448 (line in Coconut source)
                new = _coconut_sentinel  #448 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs):  #448 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #448 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #448 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2]  #448 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_72, Just)) and (_coconut.isinstance(_coconut_match_temp_73, Just)):  #448 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_72, Just, 'Just', 1)  # type: _coconut_matched_fields  #448 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #448 (line in Coconut source)
                    if (_coconut_match_temp_74 is not None) and (_coconut_match_temp_75 is not None):  #448 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_74[0]  #448 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_75[0]  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_8 = True  #448 (line in Coconut source)
            if _coconut_match_check_8:  #448 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #448 (line in Coconut source)
                old = _coconut_match_set_name_old  #448 (line in Coconut source)
                new = _coconut_match_set_name_new  #448 (line in Coconut source)

                return fileEqualValue(opts, old, new) == NotEqual()  #448 (line in Coconut source)

        if not _coconut_match_check_8:  #449 (line in Coconut source)
            if TYPE_CHECKING:  #449 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #449 (line in Coconut source)
            if _coconut_match_args_len == 3:  #449 (line in Coconut source)
                if not _coconut_match_kwargs:  #449 (line in Coconut source)
                    _coconut_match_check_8 = True  #449 (line in Coconut source)
            if _coconut_match_check_8:  #449 (line in Coconut source)

                return True  #449 (line in Coconut source)


# For lint:



        if _coconut_match_check_8 is False:  #446 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _differs:', _coconut_match_args, _coconut_match_kwargs)  #446 (line in Coconut source)




@_coconut_tco  #455 (line in Coconut source)
def _track(tracker: _coconut.typing.Callable[[T.List[FileQ]], Action[Unit]], paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #455 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #456 (line in Coconut source)
        (lambda opts: tracker([fileQ(path) for path in paths if not matchesAny(opts.shakeLintIgnore, path)])))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_track)  #455 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def trackRead(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #461 (line in Coconut source)
    """
    trackRead :: [FilePath] -> Action ()
    -- says that the rule has read files, so that lint can check that it
    --  needs them
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(_track)(lintTrackRead, paths)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackRead)  #461 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def trackWrite(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #470 (line in Coconut source)
    """
    trackWrite :: [FilePath] -> Action ()
    -- says that the rule has written files, which lint doesn't let any
    --  other rule use
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(_track)(lintTrackWrite, paths)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackWrite)  #470 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def trackAllow(patterns: _coconut.typing.Sequence[FilePattern]) -> Action[Unit]:  #479 (line in Coconut source)
    """
    trackAllow :: [FilePattern] -> Action ()
    -- lets the rule read and write files that match any of patterns
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(lintTrackAllow)(lambda key: (isinstance)(key, FileQ) and matchesAny(patterns, key.path))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackAllow)  #479 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def produces(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #487 (line in Coconut source)
    """
    produces :: [FilePath] -> Action ()
    -- says that the rule makes files besides the one that it's for
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(producesChecked(paths), trackWrite(paths))  #492 (line in Coconut source)


# Defining rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(produces)  #487 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def makeDirectories(paths: _coconut.typing.Iterable[str]) -> IO[Unit]:  #498 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #499 (line in Coconut source)
        lambda: (lambda _: ())(  #501 (line in Coconut source)
        consume(  #499 (line in Coconut source)
        (_os.makedirs(directory, exist_ok=True) for directory in {_os.path.dirname(path) for path in paths} if directory))))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeDirectories)  #498 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def _file_rule(name: str, matches: _coconut.typing.Callable[[str], bool], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #504 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, lambda path: (  #505 (line in Coconut source)
        Just(ModeDirect((bind)(liftAction(makeDirectories([path,])), (lambda _: act(path))))) if matches(path) else nothing)))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_rule)  #504 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def fileForward(name: str, act: _coconut.typing.Callable[[str], Maybe[Action[Maybe[FileA]]]]) -> Rules[Unit]:  #510 (line in Coconut source)
    """
    fileForward :: String -> (FilePath -> Maybe (Action (Maybe FileA))) -> Rules ()
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, _coconut_base_compose(act, (_coconut_partial(fmap, ModeForward), 0, False))))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileForward)  #510 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _phony_rule(name: str, act: _coconut.typing.Callable[[str], Maybe[Action[T.Any]]]) -> Rules[Unit]:  #517 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, _coconut_base_compose(act, (_coconut_partial(fmap, ModePhony), 0, False))))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phony_rule)  #517 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _phony_named(name: str, shown: str, act: Action[T.Any]) -> Rules[Unit]:  #521 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(addTarget(name), _phony_rule(shown, lambda path: Just(act) if path == toStandard(name) else nothing))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phony_named)  #521 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def phony(name: str, act: Action[T.Any]) -> Rules[Unit]:  #525 (line in Coconut source)
    """
    phony :: String -> Action () -> Rules ()
    -- something to do that has a name, but doesn't make a file: it's done
    --  once in every build that needs it
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(_phony_named)(name, f"phony {name} at {ruleLocation()}", act)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phony)  #525 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def _coconut_op_U7e_U3e(name: str, act: Action[T.Any]) -> Rules[Unit]:  #534 (line in Coconut source)
    """
    (~>) :: String -> Action () -> Rules ()
    -- phony
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_phony_named)(name, f"{name} ~> at {ruleLocation()}", act)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3e)  #534 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def phonys(act: _coconut.typing.Callable[[str], Maybe[Action[T.Any]]]) -> Rules[Unit]:  #542 (line in Coconut source)
    """
    phonys :: (String -> Maybe (Action ())) -> Rules ()
    -- phony, for any name for which act gives something to do
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(_phony_rule)(f"phonys at {ruleLocation()}", act)  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phonys)  #542 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def _coconut_op_U25_U3e(pattern: FilePattern, act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #550 (line in Coconut source)
    """
    (%>) :: FilePattern -> (FilePath -> Action ()) -> Rules ()
    -- how to make files that match pattern:
    --  "*.o" %> (out => need([out -<.> "c"]) `seqM` cmd_("gcc -c -o", [out], [out -<.> "c"]))
    """  #555 (line in Coconut source)
    _coconut_where_rule_0 = (seqM)(addTarget(pattern), _file_rule(  #557 (line in Coconut source)
        f"{pattern} %> at {ruleLocation()}", (lambda path: (_coconut_op_U3f_U3d_U3d)(pattern, path)), act))  #558 (line in Coconut source)


    if simple(pattern):  #556 (line in Coconut source)
        return _coconut_where_rule_0  #556 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, _coconut_where_rule_0)  #556 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U3e)  #550 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def _coconut_op_U7c_U25_U3e(patterns: _coconut.typing.Sequence[FilePattern], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #562 (line in Coconut source)
    """
    (|%>) :: [FilePattern] -> (FilePath -> Action ()) -> Rules ()
    -- how to make files that match any of patterns
    """  #566 (line in Coconut source)
    _coconut_where_simples_0, _coconut_where_others_0 = partition(simple, patterns)  #572 (line in Coconut source)
    _coconut_where_names_0 = frozenset(map(toStandard, _coconut_where_simples_0))  #573 (line in Coconut source)
    _coconut_where_name_0 = f"{list(patterns)} |%> at {ruleLocation()}"  #574 (line in Coconut source)


    return _coconut_tail_call_of((seqM))((seqM)(mapM_(addTarget, patterns), (  #567 (line in Coconut source)
        _file_rule(_coconut_where_name_0, (_coconut_complex_partial(_coconut_in, {1: _coconut_where_names_0}, 2, ())), act) if _coconut_where_names_0 else pure(()))), (  #568 (line in Coconut source)
        priority(0.5, _file_rule(_coconut_where_name_0, (lambda path: matchesAny(_coconut_where_others_0, path)), act)) if _coconut_where_others_0 else pure(())))  #570 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U25_U3e)  #562 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _coconut_op_U3f_U3e(test: _coconut.typing.Callable[[str], bool], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #577 (line in Coconut source)
    """
    (?>) :: (FilePath -> Bool) -> (FilePath -> Action ()) -> Rules ()
    -- how to make files for which test is true
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, _file_rule(f"?> at {ruleLocation()}", test, act))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U3e)  #577 (line in Coconut source)


__all__ = [  #585 (line in Coconut source)
    "FileA",  #586 (line in Coconut source)
    "FileR",  #587 (line in Coconut source)
    "FileQ",  #588 (line in Coconut source)
    "fileQ",  #589 (line in Coconut source)
    "fileStoredValue",  #590 (line in Coconut source)
    "EqualCost",  #591 (line in Coconut source)
    "fileEqualValue",  #592 (line in Coconut source)
    "Answer",  #593 (line in Coconut source)
    "putFileA",  #594 (line in Coconut source)
    "getFileA",  #595 (line in Coconut source)
    "Mode",  #596 (line in Coconut source)
    "FileRule",  #597 (line in Coconut source)
    "defaultRuleFile",  #598 (line in Coconut source)
    "need",  #599 (line in Coconut source)
    "needHasChanged",  #600 (line in Coconut source)
    "needed",  #601 (line in Coconut source)
    "want",  #602 (line in Coconut source)
    "resultHasChanged",  #603 (line in Coconut source)
    "trackRead",  #604 (line in Coconut source)
    "trackWrite",  #605 (line in Coconut source)
    "trackAllow",  #606 (line in Coconut source)
    "produces",  #607 (line in Coconut source)
    "makeDirectories",  #608 (line in Coconut source)
    "fileForward",  #609 (line in Coconut source)
    "phony",  #610 (line in Coconut source)
    "phonys", "_coconut_op_U7e_U3e", "_coconut_op_U25_U3e", "_coconut_op_U7c_U25_U3e", "_coconut_op_U3f_U3e",  #611 (line in Coconut source)
    "EqualCheap",  #616 (line in Coconut source)
    "EqualExpensive",  #617 (line in Coconut source)
    "NotEqual",  #618 (line in Coconut source)
    "AnswerPhony",  #619 (line in Coconut source)
    "AnswerDirect",  #620 (line in Coconut source)
    "AnswerForward",  #621 (line in Coconut source)
    "ModePhony",  #622 (line in Coconut source)
    "ModeDirect",  #623 (line in Coconut source)
    "ModeForward"]  #624 (line in Coconut source)
