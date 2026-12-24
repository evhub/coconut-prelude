#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa02c1e64

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../../prelude-source/Development/Shake/Internal/Rules/File.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Rules.File: rules that make files.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.Development.Shake.Internal.FilePattern import FilePattern  #59 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import matchesAny  #59 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import simple  #59 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3f_U3d_U3d  #59 (line in Coconut source)
from prelude.Development.Shake.Internal.History import withHistory  #65 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #66 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #66 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #66 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Change  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeDigest  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtime  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigestInput  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeOrDigest  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNow  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeRebuildApply  #67 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Rerun import alwaysRerun  #79 (line in Coconut source)



# What's known about a file:


class FileA(_coconut.typing.NamedTuple("FileA", [("modified", 'int'), ("size", 'int'), ("digest", '_coconut.typing.Optional[(_coconut.typing.Callable[[], bytes])]')])):  #90 (line in Coconut source)
    """
    When a file was modified and its size, and, if that's used to tell whether
    it has changed, a hash of its contents (computed when it's first needed).
    """  #94 (line in Coconut source)

    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('modified', 'size', 'digest')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        modified: int  #90 (line in Coconut source)
        size: int  #90 (line in Coconut source)
        digest: _coconut.typing.Optional[(_coconut.typing.Callable[[], bytes])]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modified, size, digest,) = _coconut.data_field_getters(3)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)

    def __show__(self) -> str:  #96 (line in Coconut source)
        _coconut_where_shown_0 = "NEQ" if self.digest is None else self.digest().hex()[:8]  #97 (line in Coconut source)


        return f"File {{mod={self.modified},size={self.size},digest={_coconut_where_shown_0}}}"  #96 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modified', 'size', 'digest'))  #94 (line in Coconut source)

class FileR(_coconut.typing.NamedTuple("FileR", [("answer", 'Maybe[FileA]'), ("useLint", 'bool')])):  #100 (line in Coconut source)
    """The result of a file's rule: the file, or Nothing for something phony."""  #101 (line in Coconut source)


    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('answer', 'useLint')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        answer: Maybe[FileA]  #100 (line in Coconut source)
        useLint: bool  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (answer, useLint,) = _coconut.data_field_getters(2)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('answer', 'useLint'))  #100 (line in Coconut source)

class FileQ(_coconut.typing.NamedTuple("FileQ", [("path", 'str')]), RuleResult[FileR]):  #104 (line in Coconut source)
    """The key of a file."""  #105 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('path',)  #104 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #104 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #104 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        path: str  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

    def __show__(self) -> str:  #106 (line in Coconut source)
        return self.path  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #106 (line in Coconut source)

@_functools.lru_cache(maxsize=65536)  #109 (line in Coconut source)
def fileQ(path: str) -> FileQ:  #110 (line in Coconut source)
    """The key of path, however it was written."""  #111 (line in Coconut source)
    return FileQ(toStandard(normaliseEx(path)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileQ)  #109 (line in Coconut source)


def _hash_of(path: str) -> bytes:  #115 (line in Coconut source)
    with open(path, "rb") as file:  #116 (line in Coconut source)
        hashed = _hashlib.blake2b(digest_size=16)  #117 (line in Coconut source)
        consume(map(hashed.update, iter((lambda: file.read(1 << 20)), b"")))  #118 (line in Coconut source)
        return hashed.digest()  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_of)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _hash_later(path: str) -> (_coconut.typing.Callable[[], bytes]):  #122 (line in Coconut source)
    return _coconut_tail_call_of(_functools.lru_cache(maxsize=None))(  #122 (line in Coconut source)
        lambda: _hash_of(path))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_later)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def storedValue(opts: ShakeOptions, key: FileQ) -> Maybe[FileA]:  #127 (line in Coconut source)
    try:  #128 (line in Coconut source)
        info = _os.stat(key.path)  #129 (line in Coconut source)
    except (FileNotFoundError, NotADirectoryError):  #130 (line in Coconut source)
        return nothing  #131 (line in Coconut source)
    if _stat.S_ISDIR(info.st_mode) and not opts.shakeNeedDirectory:  #132 (line in Coconut source)
        raise errorDirectoryNotFile(key.path)  #133 (line in Coconut source)
    return _coconut_tail_call_of(Just)(FileA(  #134 (line in Coconut source)
        info.st_mtime_ns,  #135 (line in Coconut source)
        info.st_size,  #136 (line in Coconut source)
        None if opts.shakeChange == ChangeModtime() else _hash_later(key.path)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(storedValue)  #127 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def fileStoredValue(opts: ShakeOptions, key: FileQ) -> IO[Maybe[FileA]]:  #141 (line in Coconut source)
    """
    fileStoredValue :: ShakeOptions -> FileQ -> IO (Maybe FileA)
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: storedValue(opts, key))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileStoredValue)  #141 (line in Coconut source)


class _coconut_union_EqualCost(_coconut.union_base):  #148 (line in Coconut source)
    """
    data EqualCost = EqualCheap | EqualExpensive | NotEqual
    -- whether two values are the same, and whether that took reading the file
    """  #152 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    if TYPE_CHECKING:  #148 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EqualCheap], _coconut.typing.Type[EqualExpensive], _coconut.typing.Type[NotEqual]], ...]]'  #148 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EqualCost]]'  #148 (line in Coconut source)
    else:  #148 (line in Coconut source)
        _coconut_union_variants = ('EqualCheap', 'EqualExpensive', 'NotEqual')  #148 (line in Coconut source)
_coconut.class_named(_coconut_py_str('EqualCost'))(_coconut_union_EqualCost)  #148 (line in Coconut source)
class EqualCheap(_coconut_union_EqualCost, _coconut.collections.namedtuple("EqualCheap", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class EqualExpensive(_coconut_union_EqualCost, _coconut.collections.namedtuple("EqualExpensive", ()), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

class NotEqual(_coconut_union_EqualCost, _coconut.collections.namedtuple("NotEqual", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)



if TYPE_CHECKING:  #148 (line in Coconut source)
    EqualCost = EqualCheap | EqualExpensive | NotEqual  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    _coconut_union_EqualCost.__union_variants__ = (EqualCheap, EqualExpensive, NotEqual)  #148 (line in Coconut source)
    _coconut_union_EqualCost.__union__ = _coconut_union_EqualCost  #148 (line in Coconut source)
    EqualCost = _coconut_union_EqualCost  #148 (line in Coconut source)

def _same_contents(a: FileA, b: FileA) -> bool:  #158 (line in Coconut source)
    return (  #159 (line in Coconut source)
        a.size == b.size  #160 (line in Coconut source)
        and a.digest is not None  #161 (line in Coconut source)
        and b.digest is not None  #162 (line in Coconut source)
        and a.digest() == b.digest())  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_contents)  #158 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def fileEqualValue(opts: ShakeOptions, a: FileA, b: FileA) -> EqualCost:  #167 (line in Coconut source)
    """
    fileEqualValue :: ShakeOptions -> FileA -> FileA -> EqualCost
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_equal)(opts.shakeChange, a, b)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEqualValue)  #167 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    def _equal(change: Change, a: FileA, b: FileA) -> EqualCost:  #174 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ChangeDigest, 'ChangeDigest', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ChangeModtimeOrDigest, 'ChangeModtimeOrDigest', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ChangeModtime, _coconut.typing.cast(ChangeModtime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #176 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #177 (line in Coconut source)
            return (EqualCheap() if a.modified == b.modified else NotEqual())  #177 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ChangeDigest, _coconut.typing.cast(ChangeDigest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #179 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_1):  #179 (line in Coconut source)
            return EqualCheap() if _same_contents(a, b) else NotEqual()  #179 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ChangeModtimeOrDigest, _coconut.typing.cast(ChangeModtimeOrDigest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_2):  #180 (line in Coconut source)
            return EqualCheap() if a.modified == b.modified and _same_contents(a, b) else NotEqual()  #181 (line in Coconut source)
        if a.modified == b.modified:  #182 (line in Coconut source)
            return EqualCheap()  #182 (line in Coconut source)
        return EqualExpensive() if _same_contents(a, b) else NotEqual()  #183 (line in Coconut source)


# How results are kept:


else:  #174 (line in Coconut source)
    @_coconut_match_params('1 change, a, b', {"change": 'Change', "a": 'FileA', "b": 'FileA', "return": 'EqualCost'})  #174 (line in Coconut source)
    def _equal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_0:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #176 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ChangeModtime):  #176 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1  #176 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_2  #176 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                a = _coconut_match_set_name_a  #176 (line in Coconut source)
                b = _coconut_match_set_name_b  #176 (line in Coconut source)

                return (EqualCheap() if a.modified == b.modified else NotEqual())  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #179 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ChangeDigest):  #179 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, ChangeDigest, 'ChangeDigest', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5  #179 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_6  #179 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                a = _coconut_match_set_name_a  #179 (line in Coconut source)
                b = _coconut_match_set_name_b  #179 (line in Coconut source)

                return EqualCheap() if _same_contents(a, b) else NotEqual()  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #180 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #180 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ChangeModtimeOrDigest):  #180 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, ChangeModtimeOrDigest, 'ChangeModtimeOrDigest', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_9  #180 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_10  #180 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)
                a = _coconut_match_set_name_a  #180 (line in Coconut source)
                b = _coconut_match_set_name_b  #180 (line in Coconut source)

                return EqualCheap() if a.modified == b.modified and _same_contents(a, b) else NotEqual()  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #182 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #182 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12  #182 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_13  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                a = _coconut_match_set_name_a  #182 (line in Coconut source)
                b = _coconut_match_set_name_b  #182 (line in Coconut source)
                if a.modified == b.modified:  #182 (line in Coconut source)

                    return EqualCheap()  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_0 = False  #182 (line in Coconut source)

        if not _coconut_match_check_0:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #183 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #183 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_14  #183 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_15  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                a = _coconut_match_set_name_a  #183 (line in Coconut source)
                b = _coconut_match_set_name_b  #183 (line in Coconut source)

                return EqualExpensive() if _same_contents(a, b) else NotEqual()  #183 (line in Coconut source)






        if _coconut_match_check_0 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _equal:', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




class _coconut_union_Answer(_coconut.union_base):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AnswerPhony], _coconut.typing.Type[AnswerDirect], _coconut.typing.Type[AnswerForward]], ...]]'  #189 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Answer]]'  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        _coconut_union_variants = ('AnswerPhony', 'AnswerDirect', 'AnswerForward')  #189 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Answer'))(_coconut_union_Answer)  #189 (line in Coconut source)
class AnswerPhony(_coconut_union_Answer, _coconut.collections.namedtuple("AnswerPhony", ()), _coconut.union_variant):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ()  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)

class AnswerDirect(_coconut_union_Answer, _coconut.typing.NamedTuple("AnswerDirect", [("version", 'int'), ("file", 'FileA')]), _coconut.union_variant):  #191 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('version', 'file')  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        version: int  #191 (line in Coconut source)
        file: FileA  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, file,) = _coconut.data_field_getters(2)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'file'))  #191 (line in Coconut source)
class AnswerForward(_coconut_union_Answer, _coconut.typing.NamedTuple("AnswerForward", [("version", 'int'), ("file", 'FileA')]), _coconut.union_variant):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('version', 'file')  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        version: int  #192 (line in Coconut source)
        file: FileA  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, file,) = _coconut.data_field_getters(2)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'file'))  #192 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    Answer = AnswerPhony | AnswerDirect | AnswerForward  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    _coconut_union_Answer.__union_variants__ = (AnswerPhony, AnswerDirect, AnswerForward)  #189 (line in Coconut source)
    _coconut_union_Answer.__union__ = _coconut_union_Answer  #189 (line in Coconut source)
    Answer = _coconut_union_Answer  #189 (line in Coconut source)

_kept_file = _struct.Struct("<qqB")  #195 (line in Coconut source)
_kept_answer = _struct.Struct("<Bi")  #196 (line in Coconut source)


def putFileA(file: FileA) -> bytes:  #199 (line in Coconut source)
    _coconut_where_digest_0 = b"" if file.digest is None else file.digest()  #200 (line in Coconut source)


    return _kept_file.pack(file.modified, file.size, len(_coconut_where_digest_0)) + _coconut_where_digest_0  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFileA)  #199 (line in Coconut source)


def getFileA(data: bytes) -> (_coconut.typing.Tuple[FileA, bytes]):  #203 (line in Coconut source)
    """A file's value, and what's after it."""  #204 (line in Coconut source)
    _coconut_where_modified_0, _coconut_where_size_0, _coconut_where_length_0 = _kept_file.unpack_from(data)  #206 (line in Coconut source)
    _coconut_where_end_0 = _kept_file.size + _coconut_where_length_0  #207 (line in Coconut source)
    _coconut_where_digest_1 = data[_kept_file.size:_coconut_where_end_0]  #208 (line in Coconut source)


    return (FileA(_coconut_where_modified_0, _coconut_where_size_0, (lambda: _coconut_where_digest_1) if _coconut_where_length_0 else None), data[_coconut_where_end_0:])  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileA)  #203 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    def _put_answer(answer: Answer) -> bytes:  #211 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #211 (line in Coconut source)
            if _coconut.isinstance(answer, AnswerPhony) or _coconut.isinstance(answer, AnswerDirect) or _coconut.isinstance(answer, AnswerForward):  #211 (line in Coconut source)
                pass  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #211 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerPhony):  #213 (line in Coconut source)
            return b""  #213 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerDirect):  #214 (line in Coconut source)
            _coconut_case_version_0 = answer.version  #214 (line in Coconut source)
            _coconut_case_file_0 = answer.file  #214 (line in Coconut source)
            return _kept_answer.pack(0, _coconut_case_version_0) + putFileA(_coconut_case_file_0)  #214 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerForward):  #215 (line in Coconut source)
            _coconut_case_version_1 = answer.version  #215 (line in Coconut source)
            _coconut_case_file_1 = answer.file  #215 (line in Coconut source)
            return _kept_answer.pack(1, _coconut_case_version_1) + putFileA(_coconut_case_file_1)  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'Answer', "return": 'bytes'})  #211 (line in Coconut source)
    def _put_answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_1:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, AnswerPhony):  #213 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is AnswerPhony and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, AnswerPhony, 'AnswerPhony', 0)  #213 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)

                return b""  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, AnswerDirect):  #214 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is AnswerDirect and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, AnswerDirect, 'AnswerDirect', 2)  #214 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_19[0]  #214 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_19[1]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                version = _coconut_match_set_name_version  #214 (line in Coconut source)
                file = _coconut_match_set_name_file  #214 (line in Coconut source)

                return _kept_answer.pack(0, version) + putFileA(file)  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, AnswerForward):  #215 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is AnswerForward and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, AnswerForward, 'AnswerForward', 2)  #215 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_21[0]  #215 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_21[1]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_1 = True  #215 (line in Coconut source)
            if _coconut_match_check_1:  #215 (line in Coconut source)
                version = _coconut_match_set_name_version  #215 (line in Coconut source)
                file = _coconut_match_set_name_file  #215 (line in Coconut source)

                return _kept_answer.pack(1, version) + putFileA(file)  #215 (line in Coconut source)



        if _coconut_match_check_1 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_answer:', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




if TYPE_CHECKING:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def _get_answer(data: bytes) -> Answer:  #218 (line in Coconut source)

        if _coconut.bool():  #220 (line in Coconut source)
            return AnswerPhony()  #220 (line in Coconut source)
        _coconut_where_kind_0, _coconut_where_version_0 = _kept_answer.unpack_from(data)  #222 (line in Coconut source)


# The kind of rule:


        return [AnswerDirect, AnswerForward][_coconut_where_kind_0](_coconut_where_version_0, getFileA(data[_kept_answer.size:])[0])  #221 (line in Coconut source)

else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_match_params('0 data', {"data": 'bytes', "return": 'Answer'})  #219 (line in Coconut source)
    def _get_answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        if not _coconut_match_check_2:  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                if _coconut_match_args[0] == b"":  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_2 = True  #220 (line in Coconut source)
            if _coconut_match_check_2:  #220 (line in Coconut source)

                return AnswerPhony()  #220 (line in Coconut source)

        if not _coconut_match_check_2:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("data" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("data")  #221 (line in Coconut source)
                _coconut_match_set_name_data = _coconut_match_temp_22  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_2 = True  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)
                data = _coconut_match_set_name_data  #221 (line in Coconut source)

                _coconut_where_kind_0, _coconut_where_version_0 = _kept_answer.unpack_from(data)  #222 (line in Coconut source)





                return _coconut_tail_call_of([AnswerDirect, AnswerForward][_coconut_where_kind_0])(_coconut_where_version_0, getFileA(data[_kept_answer.size:])[0])  #221 (line in Coconut source)


        if _coconut_match_check_2 is False:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_answer:', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)




class _coconut_union_Mode(_coconut.union_base):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ModePhony], _coconut.typing.Type[ModeDirect], _coconut.typing.Type[ModeForward]], ...]]'  #228 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #228 (line in Coconut source)
    else:  #228 (line in Coconut source)
        _coconut_union_variants = ('ModePhony', 'ModeDirect', 'ModeForward')  #228 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Mode'))(_coconut_union_Mode)  #228 (line in Coconut source)
class ModePhony(_coconut_union_Mode, _coconut.typing.NamedTuple("ModePhony", [("act", 'Action[T.Any]')]), _coconut.union_variant):  #231 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('act',)  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        act: Action[T.Any]  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #231 (line in Coconut source)
class ModeDirect(_coconut_union_Mode, _coconut.typing.NamedTuple("ModeDirect", [("act", 'Action[T.Any]')]), _coconut.union_variant):  #232 (line in Coconut source)
    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('act',)  #232 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        act: Action[T.Any]  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #232 (line in Coconut source)
class ModeForward(_coconut_union_Mode, _coconut.typing.NamedTuple("ModeForward", [("act", 'Action[Maybe[FileA]]')]), _coconut.union_variant):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('act',)  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        act: Action[Maybe[FileA]]  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #233 (line in Coconut source)


if TYPE_CHECKING:  #228 (line in Coconut source)
    Mode = ModePhony | ModeDirect | ModeForward  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (ModePhony, ModeDirect, ModeForward)  #228 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #228 (line in Coconut source)
    Mode = _coconut_union_Mode  #228 (line in Coconut source)

class FileRule(_coconut.typing.NamedTuple("FileRule", [("name", 'str'), ("mode", '_coconut.typing.Callable[[str], Maybe[Mode]]')])):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('name', 'mode')  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        name: str  #236 (line in Coconut source)
        mode: _coconut.typing.Callable[[str], Maybe[Mode]]  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, mode,) = _coconut.data_field_getters(2)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'mode'))  #236 (line in Coconut source)


def contentsOf(file: FileA) -> bytes:  #239 (line in Coconut source)
    """What says whether two files are the same, when they're compared with a digest."""  #240 (line in Coconut source)
    if file.digest is None:  #241 (line in Coconut source)
        raise errorNoHash  #242 (line in Coconut source)
    return _struct.pack("<q", file.size) + file.digest()  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contentsOf)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _lint(opts: ShakeOptions, key: FileQ, value: FileR) -> IO[Maybe[str]]:  #246 (line in Coconut source)
    if value.useLint:  #251 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #248 (line in Coconut source)
                _coconut_partial(maybe, Just("<missing>"), _coconut_partial(_lint_changed, opts, value.answer)),  #249 (line in Coconut source)
            fileStoredValue(opts, key))  #248 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #246 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def _lint_changed(opts: ShakeOptions, old: Maybe[FileA], now: FileA) -> Maybe[str]:  #256 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #260 (line in Coconut source)
            _coconut_case_old_0 = _coconut.fields_of(Just)(old)[0]  #260 (line in Coconut source)
            if fileEqualValue(opts, _coconut_case_old_0, now) == EqualCheap():  #261 (line in Coconut source)
                return nothing  #262 (line in Coconut source)
        return Just(now.__show__())  #263 (line in Coconut source)


else:  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    @_coconut_match_params('2 opts, old, now', {"opts": 'ShakeOptions', "old": 'Maybe[FileA]', "now": 'FileA', "return": 'Maybe[str]'})  #257 (line in Coconut source)
    def _lint_changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #256 (line in Coconut source)
        if not _coconut_match_check_3:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #258 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #258 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_24  #258 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_25[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_3 = True  #258 (line in Coconut source)
            if _coconut_match_check_3:  #258 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #258 (line in Coconut source)
                old = _coconut_match_set_name_old  #258 (line in Coconut source)
                now = _coconut_match_set_name_now  #258 (line in Coconut source)
                if fileEqualValue(opts, old, now) == EqualCheap():  #261 (line in Coconut source)

                    return nothing  #262 (line in Coconut source)
                else:  #261 (line in Coconut source)
                    _coconut_match_check_3 = False  #258 (line in Coconut source)

        if not _coconut_match_check_3:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #263 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_26  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_3 = True  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)
                now = _coconut_match_set_name_now  #263 (line in Coconut source)

                return _coconut_tail_call_of(Just)(now.__show__())  #263 (line in Coconut source)



        if _coconut_match_check_3 is False:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lint_changed:', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)




@_coconut_tco  #266 (line in Coconut source)
def _identity(opts: ShakeOptions, key: FileQ, value: FileR) -> Maybe[bytes]:  #266 (line in Coconut source)
    if opts.shakeChange == ChangeModtime():  #267 (line in Coconut source)
        raise errorNoHash  #268 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(contentsOf, value.answer)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #266 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _run_file(  #272 (line in Coconut source)
    opts: ShakeOptions,  #273 (line in Coconut source)
    key: FileQ,  #274 (line in Coconut source)
    old: Maybe[bytes],  #275 (line in Coconut source)
    mode: RunMode  #276 (line in Coconut source)
    ) -> Action[RunResult[FileR]]:  #277 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(FileRule, key, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), lambda rule: rule.mode(key.path)),  #278 (line in Coconut source)
        (lambda rules: _check_file(  #279 (line in Coconut source)
            opts,  #280 (line in Coconut source)
            key,  #281 (line in Coconut source)
            rules,  #282 (line in Coconut source)
            (fmap)(_get_answer, old),  #283 (line in Coconut source)
            mode,  #284 (line in Coconut source)
            shakeRebuildApply(opts, key.path))))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_file)  #272 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def _check_file(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: Maybe[Answer], mode: RunMode, rebuild: T.Any) -> Action[RunResult[FileR]]:  #290 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, RebuildNow, 'RebuildNow', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(RebuildNow, _coconut.typing.cast(RebuildNow, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
        if _coconut.is_instance(rebuild, _coconut_case_instance_3):  #299 (line in Coconut source)
            return _rebuild(opts, key, rules, old)  #299 (line in Coconut source)
        _coconut_case_item_0 = rebuild  #300 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(RebuildLater, _coconut.typing.cast(RebuildLater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #300 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.bool():  #300 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_4)  #300 (line in Coconut source)
            _coconut_case_old_1 = _coconut.fields_of(Just)(old)[0]  #300 (line in Coconut source)
            return (fmap)(  #300 (line in Coconut source)
                lambda result: result._replace(runValue=result.runValue._replace(useLint=False)),  #301 (line in Coconut source)
                _answer(ChangedNothing(), _coconut_case_old_1))  #300 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
        _coconut_case_item_1 = rebuild  #303 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(RebuildLater, _coconut.typing.cast(RebuildLater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_5) and _coconut.bool():  #303 (line in Coconut source)
            _coconut_case_old_2 = _coconut_sentinel  #303 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_6)  #303 (line in Coconut source)
            return (bind)(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #303 (line in Coconut source)
                _rebuild(opts, key, rules, _coconut_case_old_2),  #304 (line in Coconut source)
                lambda now: (seqM)(alwaysRerun, _answer(ChangedStore(), AnswerDirect(0, now)))))  #305 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(RunDependenciesSame, _coconut.typing.cast(RunDependenciesSame, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #307 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.is_instance(mode, _coconut_case_instance_7) and _coconut.bool():  #311 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Just)(old)[0]  #311 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, AnswerDirect)  #311 (line in Coconut source)
            _coconut_case_version_2 = _coconut_case_item_2.version  #311 (line in Coconut source)
            file = _coconut_case_item_2.file  #311 (line in Coconut source)
            _coconut_case_old_3 = _coconut_case_item_2  #313 (line in Coconut source)
            if rules.isVersion(_coconut_case_version_2):  #313 (line in Coconut source)
                return (bind)(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #315 (line in Coconut source)
                    _rebuild(opts, key, rules, Just(_coconut_case_old_3)),  #316 (line in Coconut source)
                    lambda now: _compare(opts, key, rules, _coconut_case_old_3, now, fileEqualValue(opts, file, now))))  #317 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(RunDependenciesSame, _coconut.typing.cast(RunDependenciesSame, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #319 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.is_instance(mode, _coconut_case_instance_8) and _coconut.bool():  #323 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Just)(old)[0]  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, AnswerForward)  #323 (line in Coconut source)
            _coconut_case_version_3 = _coconut_case_item_3.version  #325 (line in Coconut source)
            _coconut_case_old_4 = _coconut_case_item_3  #325 (line in Coconut source)
            if rules.isVersion(_coconut_case_version_3):  #325 (line in Coconut source)
                return _answer(ChangedNothing(), _coconut_case_old_4)  #327 (line in Coconut source)
        _coconut_case_old_5 = _coconut_sentinel  #328 (line in Coconut source)
        return _rebuild(opts, key, rules, _coconut_case_old_5)  #328 (line in Coconut source)


else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, mode, rebuild', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'Maybe[Answer]', "mode": 'RunMode', "rebuild": 'T.Any', "return": 'Action[RunResult[FileR]]'})  #291 (line in Coconut source)
    def _check_file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_4:  #299 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #299 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #299 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #299 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[5]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, RebuildNow):  #299 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, RebuildNow, 'RebuildNow', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_4 = True  #299 (line in Coconut source)
            if _coconut_match_check_4:  #299 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #299 (line in Coconut source)
                key = _coconut_match_set_name_key  #299 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #299 (line in Coconut source)
                old = _coconut_match_set_name_old  #299 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #299 (line in Coconut source)

        if not _coconut_match_check_4:  #300 (line in Coconut source)
            if _coconut_match_args_len == 6:  #300 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #300 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[5]  #300 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_29, Just)) and (_coconut.isinstance(_coconut_match_temp_30, RebuildLater)):  #300 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #300 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_31[0]  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_4 = True  #300 (line in Coconut source)
            if _coconut_match_check_4:  #300 (line in Coconut source)
                old = _coconut_match_set_name_old  #300 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #300 (line in Coconut source)
                    lambda result: result._replace(runValue=result.runValue._replace(useLint=False)),  #301 (line in Coconut source)
                    _answer(ChangedNothing(), old))  #300 (line in Coconut source)

        if not _coconut_match_check_4:  #303 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #303 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #303 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #303 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #303 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3]  #303 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[5]  #303 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_33, Nothing)) and (_coconut.isinstance(_coconut_match_temp_34, RebuildLater)):  #303 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                    if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_4 = True  #303 (line in Coconut source)
            if _coconut_match_check_4:  #303 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #303 (line in Coconut source)
                key = _coconut_match_set_name_key  #303 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #303 (line in Coconut source)
                old = _coconut_match_set_name_old  #303 (line in Coconut source)

                return _coconut_tail_call_of((bind))(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #303 (line in Coconut source)
                    _rebuild(opts, key, rules, old),  #304 (line in Coconut source)
                    lambda now: (seqM)(alwaysRerun, _answer(ChangedStore(), AnswerDirect(0, now)))))  #305 (line in Coconut source)

        if not _coconut_match_check_4:  #307 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #307 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #307 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #307 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3]  #307 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[4]  #307 (line in Coconut source)
                if (  #307 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_37,  #310 (line in Coconut source)
                    Just)) and (_coconut.isinstance(_coconut_match_temp_38, RunDependenciesSame)):  #311 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #307 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_39[0]  #307 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[0]  #307 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_41, AnswerDirect):  #307 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is AnswerDirect and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, AnswerDirect, 'AnswerDirect', 2)  #307 (line in Coconut source)
                            if _coconut_match_temp_42 is not None:  #307 (line in Coconut source)
                                _coconut_match_set_name_version = _coconut_match_temp_42[0]  #307 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_42[1]  #307 (line in Coconut source)
                                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                    _coconut_match_check_4 = True  #307 (line in Coconut source)
            if _coconut_match_check_4:  #307 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #307 (line in Coconut source)
                key = _coconut_match_set_name_key  #307 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #307 (line in Coconut source)
                old = _coconut_match_set_name_old  #307 (line in Coconut source)
                version = _coconut_match_set_name_version  #307 (line in Coconut source)
                file = _coconut_match_set_name_file  #307 (line in Coconut source)
                if rules.isVersion(version):  #313 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #315 (line in Coconut source)
                        _rebuild(opts, key, rules, Just(old)),  #316 (line in Coconut source)
                        lambda now: _compare(opts, key, rules, old, now, fileEqualValue(opts, file, now))))  #317 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_check_4 = False  #307 (line in Coconut source)

        if not _coconut_match_check_4:  #319 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("rules" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #319 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[3]  #319 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[4]  #319 (line in Coconut source)
                if (  #319 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_43,  #322 (line in Coconut source)
                    Just)) and (_coconut.isinstance(_coconut_match_temp_44, RunDependenciesSame)):  #323 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Just, 'Just', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #319 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_45[0]  #319 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_45[0]  #319 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_47, AnswerForward):  #319 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is AnswerForward and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, AnswerForward, 'AnswerForward', 2)  #319 (line in Coconut source)
                            if _coconut_match_temp_48 is not None:  #319 (line in Coconut source)
                                _coconut_match_set_name_version = _coconut_match_temp_48[0]  #319 (line in Coconut source)
                                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                    _coconut_match_check_4 = True  #319 (line in Coconut source)
            if _coconut_match_check_4:  #319 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #319 (line in Coconut source)
                old = _coconut_match_set_name_old  #319 (line in Coconut source)
                version = _coconut_match_set_name_version  #319 (line in Coconut source)
                if rules.isVersion(version):  #325 (line in Coconut source)

                    return _coconut_tail_call_of(_answer)(ChangedNothing(), old)  #327 (line in Coconut source)
                else:  #325 (line in Coconut source)
                    _coconut_match_check_4 = False  #319 (line in Coconut source)

        if not _coconut_match_check_4:  #328 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #328 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #328 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #328 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_4 = True  #328 (line in Coconut source)
            if _coconut_match_check_4:  #328 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #328 (line in Coconut source)
                key = _coconut_match_set_name_key  #328 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #328 (line in Coconut source)
                old = _coconut_match_set_name_old  #328 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #328 (line in Coconut source)



        if _coconut_match_check_4 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_file:', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




if TYPE_CHECKING:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    def _compare(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: T.Any, now: FileA, equal: EqualCost) -> Action[RunResult[FileR]]:  #331 (line in Coconut source)

        if _coconut.isinstance(equal, NotEqual):  #340 (line in Coconut source)
            return _rebuild(opts, key, rules, Just(old))  #340 (line in Coconut source)
        if _coconut.isinstance(equal, EqualCheap):  #341 (line in Coconut source)
            _coconut_case_old_6 = old  #342 (line in Coconut source)
            if (_coconut_case_old_6.file.digest is not None  #342 (line in Coconut source)
                or now.digest is None  #343 (line in Coconut source)
                or opts.shakeChange == ChangeModtimeAndDigestInput()):  #344 (line in Coconut source)
                return _answer(ChangedNothing(), _coconut_case_old_6)  #345 (line in Coconut source)
        return _answer(ChangedStore(), AnswerDirect(old.version, now))  #346 (line in Coconut source)


else:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, now, equal', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'T.Any', "now": 'FileA', "equal": 'EqualCost', "return": 'Action[RunResult[FileR]]'})  #332 (line in Coconut source)
    def _compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #331 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #331 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #331 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #331 (line in Coconut source)
        if not _coconut_match_check_5:  #340 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #340 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #340 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #340 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[5]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, NotEqual):  #340 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is NotEqual and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, NotEqual, 'NotEqual', 0)  #340 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_5 = True  #340 (line in Coconut source)
            if _coconut_match_check_5:  #340 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #340 (line in Coconut source)
                key = _coconut_match_set_name_key  #340 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #340 (line in Coconut source)
                old = _coconut_match_set_name_old  #340 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, Just(old))  #340 (line in Coconut source)

        if not _coconut_match_check_5:  #341 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #341 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #341 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[5]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, EqualCheap):  #341 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is EqualCheap and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, EqualCheap, 'EqualCheap', 0)  #341 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_5 = True  #341 (line in Coconut source)
            if _coconut_match_check_5:  #341 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #341 (line in Coconut source)
                old = _coconut_match_set_name_old  #341 (line in Coconut source)
                now = _coconut_match_set_name_now  #341 (line in Coconut source)
                if (old.file.digest is not None  #342 (line in Coconut source)
                    or now.digest is None  #343 (line in Coconut source)
                    or opts.shakeChange == ChangeModtimeAndDigestInput()):  #344 (line in Coconut source)

                    return _coconut_tail_call_of(_answer)(ChangedNothing(), old)  #345 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut_match_check_5 = False  #341 (line in Coconut source)

        if not _coconut_match_check_5:  #346 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #346 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #346 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_5 = True  #346 (line in Coconut source)
            if _coconut_match_check_5:  #346 (line in Coconut source)
                old = _coconut_match_set_name_old  #346 (line in Coconut source)
                now = _coconut_match_set_name_now  #346 (line in Coconut source)

                return _coconut_tail_call_of(_answer)(ChangedStore(), AnswerDirect(old.version, now))  #346 (line in Coconut source)



        if _coconut_match_check_5 is False:  #331 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compare:', _coconut_match_args, _coconut_match_kwargs)  #331 (line in Coconut source)




@_coconut_tco  #349 (line in Coconut source)
def _answer(changed: RunChanged, answer: Answer) -> Action[RunResult[FileR]]:  #349 (line in Coconut source)
    return _coconut_tail_call_of(pure)(RunResult(changed, _put_answer(answer), _file_result(answer)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #349 (line in Coconut source)


if TYPE_CHECKING:  #353 (line in Coconut source)
    def _file_result(answer: Answer) -> FileR:  #353 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #353 (line in Coconut source)
            if _coconut.isinstance(answer, AnswerPhony) or _coconut.isinstance(answer, AnswerDirect) or _coconut.isinstance(answer, AnswerForward):  #353 (line in Coconut source)
                pass  #353 (line in Coconut source)
            else:  #353 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #353 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerPhony):  #355 (line in Coconut source)
            return FileR(nothing, False)  #355 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerDirect):  #356 (line in Coconut source)
            _coconut_case_file_2 = answer.file  #356 (line in Coconut source)
            return FileR(Just(_coconut_case_file_2), True)  #356 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerForward):  #357 (line in Coconut source)
            _coconut_case_file_3 = answer.file  #357 (line in Coconut source)
            return FileR(Just(_coconut_case_file_3), False)  #357 (line in Coconut source)


        raise _coconut.NotImplementedError  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'Answer', "return": 'FileR'})  #353 (line in Coconut source)
    def _file_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #353 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
        if not _coconut_match_check_6:  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, AnswerPhony):  #355 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is AnswerPhony and _coconut.len(_coconut_match_temp_53) == 0 else _coconut_match_data_fields(_coconut_match_temp_53, AnswerPhony, 'AnswerPhony', 0)  #355 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_6 = True  #355 (line in Coconut source)
            if _coconut_match_check_6:  #355 (line in Coconut source)

                return FileR(nothing, False)  #355 (line in Coconut source)

        if not _coconut_match_check_6:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, AnswerDirect):  #356 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is AnswerDirect and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, AnswerDirect, 'AnswerDirect', 2)  #356 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #356 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_56[1]  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_6 = True  #356 (line in Coconut source)
            if _coconut_match_check_6:  #356 (line in Coconut source)
                file = _coconut_match_set_name_file  #356 (line in Coconut source)

                return FileR(Just(file), True)  #356 (line in Coconut source)

        if not _coconut_match_check_6:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, AnswerForward):  #357 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is AnswerForward and _coconut.len(_coconut_match_temp_57) == 2 else _coconut_match_data_fields(_coconut_match_temp_57, AnswerForward, 'AnswerForward', 2)  #357 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #357 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_58[1]  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_6 = True  #357 (line in Coconut source)
            if _coconut_match_check_6:  #357 (line in Coconut source)
                file = _coconut_match_set_name_file  #357 (line in Coconut source)

                return FileR(Just(file), False)  #357 (line in Coconut source)



        if _coconut_match_check_6 is False:  #353 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result:', _coconut_match_args, _coconut_match_kwargs)  #353 (line in Coconut source)




@_coconut_tco  #360 (line in Coconut source)
def _rebuild(  #360 (line in Coconut source)
    opts: ShakeOptions,  #361 (line in Coconut source)
    key: FileQ,  #362 (line in Coconut source)
    rules: UserRules[Mode],  #363 (line in Coconut source)
    old: Maybe[Answer]  #364 (line in Coconut source)
    ) -> Action[RunResult[FileR]]:  #365 (line in Coconut source)
    return _coconut_tail_call_of((bind))(putWhen(Verbose(), f"# {key.path}"),  #366 (line in Coconut source)
        (lambda _: _rebuild_with(opts, key, rules, old, rules.matches)))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #360 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _new_answer(  #371 (line in Coconut source)
    opts: ShakeOptions,  #372 (line in Coconut source)
    old: Maybe[Answer],  #373 (line in Coconut source)
    answer: Answer  #374 (line in Coconut source)
    ) -> Action[RunResult[FileR]]:  #375 (line in Coconut source)
    _coconut_where_before_0 = (bind)(old, (lambda kept: _file_result(kept).answer))  #382 (line in Coconut source)


    return _coconut_tail_call_of(_answer)(  #376 (line in Coconut source)
        ChangedRecomputeSame() if (isinstance)(_coconut_where_before_0, Just) and fileEqualValue(  #377 (line in Coconut source)
            opts, _coconut_where_before_0.x, T.cast(T.Any, answer).file  #378 (line in Coconut source)
        ) != NotEqual() else ChangedRecomputeDiff(),  #379 (line in Coconut source)
        answer)  #380 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_answer)  #371 (line in Coconut source)


if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def _rebuild_with(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: Maybe[Answer], matches: T.List[(_coconut.typing.Tuple[int, Mode])]) -> Action[RunResult[FileR]]:  #385 (line in Coconut source)

        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 0:  #389 (line in Coconut source)
            return (bind)(liftAction(_made(opts, True, "Error, file does not exist and no rule available:", key)),  #390 (line in Coconut source)
                (lambda made: _new_answer(opts, old, AnswerDirect(0, fromJust(made)))))  #391 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #393 (line in Coconut source)
            _coconut_case_item_4 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #393 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #393 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #393 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #393 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, ModeForward)  #393 (line in Coconut source)
            _coconut_case_version_4 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #393 (line in Coconut source)
            _coconut_case_act_0 = _coconut_case_item_5.act  #393 (line in Coconut source)
            return (bind)(_coconut_case_act_0, _coconut_lambda_partial(maybe,  #393 (line in Coconut source)
                _answer(ChangedRecomputeDiff(), AnswerPhony()),  #394 (line in Coconut source)
                lambda file: _new_answer(opts, old, AnswerForward(_coconut_case_version_4, file))))  #395 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #397 (line in Coconut source)
            _coconut_case_item_6 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #397 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #397 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #397 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #397 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, ModeDirect)  #397 (line in Coconut source)
            _coconut_case_version_5 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #397 (line in Coconut source)
            _coconut_case_act_1 = _coconut_case_item_7.act  #397 (line in Coconut source)
            return (bind)((seqM)(withHistory(_coconut_case_version_5, (seqM)(_coconut_case_act_1, producesUnchecked([key.path,])), pure(())), liftAction(_made(  #398 (line in Coconut source)
                opts, False, "Error, rule finished running but did not produce file:", key))),  #399 (line in Coconut source)
                _coconut_lambda_partial(maybe,  #400 (line in Coconut source)
                _answer(ChangedRecomputeDiff(), AnswerPhony()),  #401 (line in Coconut source)
                lambda file: _new_answer(opts, old, AnswerDirect(_coconut_case_version_5, file))))  #402 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #404 (line in Coconut source)
            _coconut_case_item_8 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #404 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #404 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #404 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #404 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, ModePhony)  #404 (line in Coconut source)
            _coconut_case_act_2 = _coconut_case_item_9.act  #404 (line in Coconut source)
            return (seqM)((seqM)(alwaysRerun, _coconut_case_act_2), _answer(ChangedRecomputeDiff(), AnswerPhony()))  #405 (line in Coconut source)
        return throwAction(rules.problem)  #406 (line in Coconut source)


else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('5 opts, key, rules, old, matches', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'Maybe[Answer]', "matches": 'T.List[(_coconut.typing.Tuple[int, Mode])]', "return": 'Action[RunResult[FileR]]'})  #386 (line in Coconut source)
    def _rebuild_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        if not _coconut_match_check_7:  #389 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #389 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #389 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[4]  #389 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 0):  #389 (line in Coconut source)
                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                        _coconut_match_check_7 = True  #389 (line in Coconut source)
            if _coconut_match_check_7:  #389 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #389 (line in Coconut source)
                key = _coconut_match_set_name_key  #389 (line in Coconut source)
                old = _coconut_match_set_name_old  #389 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #389 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)

                return _coconut_tail_call_of((bind))(liftAction(_made(opts, True, "Error, file does not exist and no rule available:", key)),  #390 (line in Coconut source)
                    (lambda made: _new_answer(opts, old, AnswerDirect(0, fromJust(made)))))  #391 (line in Coconut source)

        if not _coconut_match_check_7:  #393 (line in Coconut source)
            if not TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[4]) if (_coconut.isinstance(_coconut_match_args[4], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[4], _coconut.list) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 5 else -1  #393 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #393 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #393 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[3]  #393 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[4]  #393 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_60) == 1):  #393 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60[0]  #393 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #393 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_61[0]  #393 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #393 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, ModeForward):  #393 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is ModeForward and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, ModeForward, 'ModeForward', 1)  #393 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #393 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_63[0]  #393 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                                        _coconut_match_check_7 = True  #393 (line in Coconut source)
                if _coconut_match_check_7:  #393 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #393 (line in Coconut source)
                    old = _coconut_match_set_name_old  #393 (line in Coconut source)
                    version = _coconut_match_set_name_version  #393 (line in Coconut source)
                    act = _coconut_match_set_name_act  #393 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #393 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(act, _coconut_lambda_partial(maybe,  #393 (line in Coconut source)
                        _answer(ChangedRecomputeDiff(), AnswerPhony()),  #394 (line in Coconut source)
                        lambda file: _new_answer(opts, old, AnswerForward(version, file))))  #395 (line in Coconut source)

        if not _coconut_match_check_7:  #397 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #397 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #397 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[1]  #397 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[3]  #397 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[4]  #397 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 1):  #397 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64[0]  #397 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2):  #397 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_65[0]  #397 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65[1]  #397 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_66, ModeDirect):  #397 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is ModeDirect and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, ModeDirect, 'ModeDirect', 1)  #397 (line in Coconut source)
                                if _coconut_match_temp_67 is not None:  #397 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_67[0]  #397 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #397 (line in Coconut source)
                                        _coconut_match_check_7 = True  #397 (line in Coconut source)
                if _coconut_match_check_7:  #397 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #397 (line in Coconut source)
                    key = _coconut_match_set_name_key  #397 (line in Coconut source)
                    old = _coconut_match_set_name_old  #397 (line in Coconut source)
                    version = _coconut_match_set_name_version  #397 (line in Coconut source)
                    act = _coconut_match_set_name_act  #397 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #397 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #397 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(  #400 (line in Coconut source)
                        (seqM)(withHistory(version, (seqM)(act, producesUnchecked([key.path,])), pure(())), liftAction(_made(  #398 (line in Coconut source)
                        opts, False, "Error, rule finished running but did not produce file:", key))),  #399 (line in Coconut source)
                        _coconut_lambda_partial(maybe,  #400 (line in Coconut source)
                        _answer(ChangedRecomputeDiff(), AnswerPhony()),  #401 (line in Coconut source)
                        lambda file: _new_answer(opts, old, AnswerDirect(version, file))))  #402 (line in Coconut source)

        if not _coconut_match_check_7:  #404 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #404 (line in Coconut source)
                if _coconut_match_args_len == 5:  #404 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[4]  #404 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 1):  #404 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68[0]  #404 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 2):  #404 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut_match_temp_69[1]  #404 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_70, ModePhony):  #404 (line in Coconut source)
                                _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is ModePhony and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, ModePhony, 'ModePhony', 1)  #404 (line in Coconut source)
                                if _coconut_match_temp_71 is not None:  #404 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_71[0]  #404 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #404 (line in Coconut source)
                                        _coconut_match_check_7 = True  #404 (line in Coconut source)
                if _coconut_match_check_7:  #404 (line in Coconut source)
                    act = _coconut_match_set_name_act  #404 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #404 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _rebuild_with:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #404 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))((seqM)(alwaysRerun, act), _answer(ChangedRecomputeDiff(), AnswerPhony()))  #405 (line in Coconut source)

        if not _coconut_match_check_7:  #406 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("rules" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_7 = True  #406 (line in Coconut source)
            if _coconut_match_check_7:  #406 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #406 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(rules.problem)  #406 (line in Coconut source)



        if _coconut_match_check_7 is False:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rebuild_with:', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)




@_coconut_tco  #409 (line in Coconut source)
def _made(opts: ShakeOptions, is_input: bool, msg: str, key: FileQ) -> IO[Maybe[FileA]]:  #409 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda made: (  #410 (line in Coconut source)
        error(f"{msg}\n  {key.path}")  #415 (line in Coconut source)
        if made == nothing and (is_input or opts.shakeCreationCheck)  #416 (line in Coconut source)
        else made),  #417 (line in Coconut source)
        fileStoredValue(  #410 (line in Coconut source)
        opts if is_input or opts.shakeChange != ChangeModtimeAndDigestInput()  #411 (line in Coconut source)
        else opts._replace(shakeChange=ChangeModtime()),  #412 (line in Coconut source)
        key))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #409 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def _put_path(key: FileQ) -> bytes:  #421 (line in Coconut source)
    return _coconut_tail_call_of(key.path.encode)("utf-8", "surrogateescape")  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_path)  #421 (line in Coconut source)


def _get_path(data: bytes) -> FileQ:  #424 (line in Coconut source)
    return FileQ(data.decode("utf-8", "surrogateescape"))  #424 (line in Coconut source)


#: defaultRuleFile :: Rules ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_path)  #424 (line in Coconut source)


defaultRuleFile: Rules[Unit] = (bind)(getShakeOptionsRules, (lambda opts: addBuiltinRuleEx(  #428 (line in Coconut source)
    FileQ,  #429 (line in Coconut source)
    BinaryOp(_put_path, _get_path),  #430 (line in Coconut source)
    _coconut_partial(_lint, opts),  #431 (line in Coconut source)
    _coconut_partial(_identity, opts),  #432 (line in Coconut source)
    _coconut_partial(_run_file, opts))))  #433 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)


# Needing files:


@_coconut_tco  #440 (line in Coconut source)
def need(paths: _coconut.typing.Iterable[str]) -> Action[Unit]:  #440 (line in Coconut source)
    """
    need :: [FilePath] -> Action ()
    -- builds files that the rule uses, if they're out of date, and builds
    --  what the rule makes again if they change
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), apply(map(fileQ, paths)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(need)  #440 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def needHasChanged(paths: _coconut.typing.Sequence[str]) -> Action[T.List[str]]:  #449 (line in Coconut source)
    """
    needHasChanged :: [FilePath] -> Action [FilePath]
    -- need, and which of them have changed since the rule was last run
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)((bind)(need(paths), (lambda _: getEnv)), (lambda env: maybe(pure(nothing), getDatabaseValue, topKey(env)))), _coconut_lambda_partial(maybe,  #454 (line in Coconut source)
        pure(list(paths)),  #455 (line in Coconut source)
        lambda own: (fmap)(lambda results: [  #456 (line in Coconut source)
            path for path, result in zip(paths, results)  #457 (line in Coconut source)
            if maybe(False, lambda r: r.changed > own.built, result)],  #458 (line in Coconut source)
        T.cast(T.Any, _mapA(lambda path: getDatabaseValue(fileQ(path)), paths)))))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needHasChanged)  #449 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def _mapA(func: _coconut.typing.Callable[[str], Action[T.Any]], paths: _coconut.typing.Sequence[str]) -> Action[T.List[T.Any]]:  #463 (line in Coconut source)
    from prelude.base.foldable import mapM  #464 (line in Coconut source)
    if paths:  #465 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(func, list(paths))  #465 (line in Coconut source)
    return _coconut_tail_call_of(pure)([])  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapA)  #463 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def needed(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #468 (line in Coconut source)
    """
    needed :: [FilePath] -> Action ()
    -- need, for files that were already used: with lint, it's an error if
    --  they were out of date
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #474 (line in Coconut source)
        (lambda opts: need(paths) if (isinstance)(opts.shakeLint, Nothing) else _needed_check(  #475 (line in Coconut source)
            opts, [fileQ(path) for path in paths])))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needed)  #468 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def _needed_check(opts: ShakeOptions, keys: T.List[FileQ]) -> Action[Unit]:  #481 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftAction(IO(lambda: [storedValue(opts, key) for key in keys])), (lambda before: (bind)(apply(keys),  #482 (line in Coconut source)
        (lambda after: maybe(  #483 (line in Coconut source)
            pure(()), throwAction, _first_change(opts, zip(keys, before, after)))))))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needed_check)  #481 (line in Coconut source)


def _first_change(opts: ShakeOptions, files: _coconut.typing.Iterable[(_coconut.typing.Tuple[FileQ, Maybe[FileA], FileR])]) -> Maybe[BaseException]:  #489 (line in Coconut source)
    return next((  #490 (line in Coconut source)
        Just(errorStructured(  #491 (line in Coconut source)
            "Lint checking error - 'needed' file required rebuilding", [  #492 (line in Coconut source)
                ("File", Just(key.path)), (  #494 (line in Coconut source)
                    "Error",  #496 (line in Coconut source)
                    Just("File change" if (isinstance)(old, Just) else "File created"))],  #497 (line in Coconut source)
            ""))  #500 (line in Coconut source)
        for key, old, new in files  #502 (line in Coconut source)
        if (isinstance)(new.answer, Just) and  #503 (line in Coconut source)
            ((isinstance)(old, Nothing)  #505 (line in Coconut source)
            or fileEqualValue(opts, old.x, new.answer.x) == NotEqual()))  #506 (line in Coconut source)
        , nothing)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_change)  #489 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def want(paths: _coconut.typing.Sequence[str]) -> Rules[Unit]:  #511 (line in Coconut source)
    """
    want :: [FilePath] -> Rules ()
    -- what to build
    """  #515 (line in Coconut source)
    if paths:  #516 (line in Coconut source)
        return _coconut_tail_call_of(action)(need(paths))  #516 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(want)  #511 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def resultHasChanged(path: str) -> Action[bool]:  #519 (line in Coconut source)
    """
    resultHasChanged :: FilePath -> Action Bool
    -- whether something else has changed a file since it was last built
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: (bind)(getDatabaseValue(fileQ(path)),  #524 (line in Coconut source)
        (lambda result: (fmap)(  #525 (line in Coconut source)
            _coconut_partial(_differs, opts, (bind)(result, _last_file)),  #526 (line in Coconut source)
        liftAction(fileStoredValue(opts, fileQ(path))))))))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultHasChanged)  #519 (line in Coconut source)


def _last_file(result: T.Any) -> Maybe[FileA]:  #531 (line in Coconut source)
    return _file_result(  #531 (line in Coconut source)
        _get_answer(result.store)  #532 (line in Coconut source)
        ).answer  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_file)  #531 (line in Coconut source)


if TYPE_CHECKING:  #536 (line in Coconut source)
    def _differs(opts: ShakeOptions, old: Maybe[FileA], new: Maybe[FileA]) -> bool:  #536 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #538 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.isinstance(new, Just):  #538 (line in Coconut source)
            _coconut_case_old_7 = _coconut.fields_of(Just)(old)[0]  #538 (line in Coconut source)
            _coconut_case_new_0 = _coconut.fields_of(Just)(new)[0]  #538 (line in Coconut source)
            return fileEqualValue(opts, _coconut_case_old_7, _coconut_case_new_0) == NotEqual()  #538 (line in Coconut source)
        return True  #539 (line in Coconut source)


# For lint:


else:  #536 (line in Coconut source)
    @_coconut_match_params('3 opts, old, new', {"opts": 'ShakeOptions', "old": 'Maybe[FileA]', "new": 'Maybe[FileA]', "return": 'bool'})  #536 (line in Coconut source)
    def _differs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #536 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #536 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #536 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #536 (line in Coconut source)
        if not _coconut_match_check_8:  #538 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs):  #538 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #538 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #538 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2]  #538 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_72, Just)) and (_coconut.isinstance(_coconut_match_temp_73, Just)):  #538 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_72, Just, 'Just', 1)  # type: _coconut_matched_fields  #538 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #538 (line in Coconut source)
                    if (_coconut_match_temp_74 is not None) and (_coconut_match_temp_75 is not None):  #538 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_74[0]  #538 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_75[0]  #538 (line in Coconut source)
                        if not _coconut_match_kwargs:  #538 (line in Coconut source)
                            _coconut_match_check_8 = True  #538 (line in Coconut source)
            if _coconut_match_check_8:  #538 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #538 (line in Coconut source)
                old = _coconut_match_set_name_old  #538 (line in Coconut source)
                new = _coconut_match_set_name_new  #538 (line in Coconut source)

                return fileEqualValue(opts, old, new) == NotEqual()  #538 (line in Coconut source)

        if not _coconut_match_check_8:  #539 (line in Coconut source)
            if _coconut_match_args_len == 3:  #539 (line in Coconut source)
                if not _coconut_match_kwargs:  #539 (line in Coconut source)
                    _coconut_match_check_8 = True  #539 (line in Coconut source)
            if _coconut_match_check_8:  #539 (line in Coconut source)

                return True  #539 (line in Coconut source)






        if _coconut_match_check_8 is False:  #536 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _differs:', _coconut_match_args, _coconut_match_kwargs)  #536 (line in Coconut source)




@_coconut_tco  #545 (line in Coconut source)
def _track(tracker: _coconut.typing.Callable[[T.List[FileQ]], Action[Unit]], paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #545 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #546 (line in Coconut source)
        (lambda opts: tracker(  #547 (line in Coconut source)
            [fileQ(path) for path in paths if not matchesAny(opts.shakeLintIgnore, path)])))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_track)  #545 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def trackRead(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #553 (line in Coconut source)
    """
    trackRead :: [FilePath] -> Action ()
    -- says that the rule has read files, so that lint can check that it
    --  needs them
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(_track)(lintTrackRead, paths)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackRead)  #553 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def trackWrite(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #562 (line in Coconut source)
    """
    trackWrite :: [FilePath] -> Action ()
    -- says that the rule has written files, which lint doesn't let any
    --  other rule use
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(_track)(lintTrackWrite, paths)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackWrite)  #562 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def trackAllow(patterns: _coconut.typing.Sequence[FilePattern]) -> Action[Unit]:  #571 (line in Coconut source)
    """
    trackAllow :: [FilePattern] -> Action ()
    -- lets the rule read and write files that match any of patterns
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(lintTrackAllow)(lambda key: (isinstance)(key, FileQ) and matchesAny(patterns, key.path))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackAllow)  #571 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def produces(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #579 (line in Coconut source)
    """
    produces :: [FilePath] -> Action ()
    -- says that the rule makes files besides the one that it's for
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(producesChecked(paths), trackWrite(paths))  #584 (line in Coconut source)


# Defining rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(produces)  #579 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def makeDirectories(paths: _coconut.typing.Iterable[str]) -> IO[Unit]:  #590 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #591 (line in Coconut source)
        lambda: (lambda _: ())(  #595 (line in Coconut source)
        consume(  #591 (line in Coconut source)
        (_os.makedirs(directory, exist_ok=True)  #592 (line in Coconut source)
        for directory in {_os.path.dirname(path) for path in paths}  #593 (line in Coconut source)
        if directory))))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeDirectories)  #590 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def _file_rule(name: str, matches: _coconut.typing.Callable[[str], bool], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #598 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, lambda path: (  #599 (line in Coconut source)
        Just(ModeDirect((bind)(liftAction(makeDirectories([path,])), (lambda _: act(path)))))  #600 (line in Coconut source)
        if matches(path)  #601 (line in Coconut source)
        else nothing)))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_rule)  #598 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def fileForward(name: str, act: _coconut.typing.Callable[[str], Maybe[Action[Maybe[FileA]]]]) -> Rules[Unit]:  #606 (line in Coconut source)
    """
    fileForward :: String -> (FilePath -> Maybe (Action (Maybe FileA))) -> Rules ()
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, _coconut_base_compose(act, (_coconut_partial(fmap, ModeForward), 0, False))))  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileForward)  #606 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _phony_rule(name: str, act: _coconut.typing.Callable[[str], Maybe[Action[T.Any]]]) -> Rules[Unit]:  #613 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, _coconut_base_compose(act, (_coconut_partial(fmap, ModePhony), 0, False))))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phony_rule)  #613 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def _phony_named(name: str, shown: str, act: Action[T.Any]) -> Rules[Unit]:  #617 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(addTarget(name), _phony_rule(  #618 (line in Coconut source)
        shown, lambda path: Just(act) if path == toStandard(name) else nothing))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phony_named)  #617 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def phony(name: str, act: Action[T.Any]) -> Rules[Unit]:  #623 (line in Coconut source)
    """
    phony :: String -> Action () -> Rules ()
    -- something to do that has a name, but doesn't make a file: it's done
    --  once in every build that needs it
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(_phony_named)(name, f"phony {name} at {ruleLocation()}", act)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phony)  #623 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def _coconut_op_U7e_U3e(name: str, act: Action[T.Any]) -> Rules[Unit]:  #632 (line in Coconut source)
    """
    (~>) :: String -> Action () -> Rules ()
    -- phony
    """  #636 (line in Coconut source)
    return _coconut_tail_call_of(_phony_named)(name, f"{name} ~> at {ruleLocation()}", act)  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3e)  #632 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def phonys(act: _coconut.typing.Callable[[str], Maybe[Action[T.Any]]]) -> Rules[Unit]:  #640 (line in Coconut source)
    """
    phonys :: (String -> Maybe (Action ())) -> Rules ()
    -- phony, for any name for which act gives something to do
    """  #644 (line in Coconut source)
    return _coconut_tail_call_of(_phony_rule)(f"phonys at {ruleLocation()}", act)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phonys)  #640 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def _coconut_op_U25_U3e(pattern: FilePattern, act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #648 (line in Coconut source)
    """
    (%>) :: FilePattern -> (FilePath -> Action ()) -> Rules ()
    -- how to make files that match pattern:
    --  "*.o" %> (out => need([out -<.> "c"]) `seqM` cmd_("gcc -c -o", [out], [out -<.> "c"]))
    """  #653 (line in Coconut source)
    _coconut_where_rule_0 = (seqM)(addTarget(pattern), _file_rule(  #655 (line in Coconut source)
        f"{pattern} %> at {ruleLocation()}", (lambda path: (_coconut_op_U3f_U3d_U3d)(pattern, path)), act))  #656 (line in Coconut source)


    if simple(pattern):  #654 (line in Coconut source)
        return _coconut_where_rule_0  #654 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, _coconut_where_rule_0)  #654 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U3e)  #648 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def _coconut_op_U7c_U25_U3e(patterns: _coconut.typing.Sequence[FilePattern], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #660 (line in Coconut source)
    """
    (|%>) :: [FilePattern] -> (FilePath -> Action ()) -> Rules ()
    -- how to make files that match any of patterns
    """  #664 (line in Coconut source)
    _coconut_where_simples_0, _coconut_where_others_0 = partition(simple, patterns)  #670 (line in Coconut source)
    _coconut_where_names_0 = frozenset(map(toStandard, _coconut_where_simples_0))  #671 (line in Coconut source)
    _coconut_where_name_0 = f"{list(patterns)} |%> at {ruleLocation()}"  #672 (line in Coconut source)


    return _coconut_tail_call_of((seqM))((seqM)(mapM_(addTarget, patterns), (  #665 (line in Coconut source)
        _file_rule(_coconut_where_name_0, (_coconut_complex_partial(_coconut_in, {1: _coconut_where_names_0}, 2, ())), act) if _coconut_where_names_0 else pure(()))), (  #666 (line in Coconut source)
        priority(0.5, _file_rule(_coconut_where_name_0, (lambda path: matchesAny(_coconut_where_others_0, path)), act)) if _coconut_where_others_0 else pure(())))  #668 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U25_U3e)  #660 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def _coconut_op_U3f_U3e(test: _coconut.typing.Callable[[str], bool], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #675 (line in Coconut source)
    """
    (?>) :: (FilePath -> Bool) -> (FilePath -> Action ()) -> Rules ()
    -- how to make files for which test is true
    """  #679 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, _file_rule(f"?> at {ruleLocation()}", test, act))  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U3e)  #675 (line in Coconut source)


__all__ = [  #683 (line in Coconut source)
    "FileA",  #684 (line in Coconut source)
    "FileR",  #685 (line in Coconut source)
    "FileQ",  #686 (line in Coconut source)
    "fileQ",  #687 (line in Coconut source)
    "fileStoredValue",  #688 (line in Coconut source)
    "EqualCost",  #689 (line in Coconut source)
    "fileEqualValue",  #690 (line in Coconut source)
    "Answer",  #691 (line in Coconut source)
    "putFileA",  #692 (line in Coconut source)
    "getFileA",  #693 (line in Coconut source)
    "Mode",  #694 (line in Coconut source)
    "FileRule",  #695 (line in Coconut source)
    "defaultRuleFile",  #696 (line in Coconut source)
    "need",  #697 (line in Coconut source)
    "needHasChanged",  #698 (line in Coconut source)
    "needed",  #699 (line in Coconut source)
    "want",  #700 (line in Coconut source)
    "resultHasChanged",  #701 (line in Coconut source)
    "trackRead",  #702 (line in Coconut source)
    "trackWrite",  #703 (line in Coconut source)
    "trackAllow",  #704 (line in Coconut source)
    "produces",  #705 (line in Coconut source)
    "makeDirectories",  #706 (line in Coconut source)
    "fileForward",  #707 (line in Coconut source)
    "phony",  #708 (line in Coconut source)
    "phonys", "_coconut_op_U7e_U3e", "_coconut_op_U25_U3e", "_coconut_op_U7c_U25_U3e", "_coconut_op_U3f_U3e",  #709 (line in Coconut source)
    "EqualCheap",  #714 (line in Coconut source)
    "EqualExpensive",  #715 (line in Coconut source)
    "NotEqual",  #716 (line in Coconut source)
    "AnswerPhony",  #717 (line in Coconut source)
    "AnswerDirect",  #718 (line in Coconut source)
    "AnswerForward",  #719 (line in Coconut source)
    "ModePhony",  #720 (line in Coconut source)
    "ModeDirect",  #721 (line in Coconut source)
    "ModeForward"]  #722 (line in Coconut source)
