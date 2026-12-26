#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37a964b7

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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


class FileA(_coconut.NamedTuple("FileA", [("modified", 'int'), ("size", 'int'), ("digest", '_coconut.typing.Optional[(_coconut.typing.Callable[[], bytes])]')])):  #90 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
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
        _coconut_where_shown_0 = "NEQ" if self.digest is None else self.digest().hex()[:8]  #99 (line in Coconut source)


        return (f"File {{mod={self.modified},size={self.size},digest={_coconut_where_shown_0}}}")  #97 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modified', 'size', 'digest'))  #99 (line in Coconut source)

class FileR(_coconut.NamedTuple("FileR", [("answer", 'Maybe[FileA]'), ("useLint", 'bool')])):  #102 (line in Coconut source)
    """The result of a file's rule: the file, or Nothing for something phony."""  #103 (line in Coconut source)


    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('answer', 'useLint')  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        answer: Maybe[FileA]  #102 (line in Coconut source)
        useLint: bool  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (answer, useLint,) = _coconut.data_field_getters(2)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('answer', 'useLint'))  #102 (line in Coconut source)

class FileQ(_coconut.NamedTuple("FileQ", [("path", 'str')]), RuleResult[FileR]):  #106 (line in Coconut source)
    """The key of a file."""  #107 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('path',)  #106 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        path: str  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

    def __show__(self) -> str:  #108 (line in Coconut source)
        return self.path  #108 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #108 (line in Coconut source)

@_functools.lru_cache(maxsize=65536)  #111 (line in Coconut source)
def fileQ(path: str) -> FileQ:  #112 (line in Coconut source)
    """The key of path, however it was written."""  #113 (line in Coconut source)
    return FileQ(toStandard(normaliseEx(path)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileQ)  #111 (line in Coconut source)


def _hash_of(path: str) -> bytes:  #117 (line in Coconut source)
    with open(path, "rb") as file:  #118 (line in Coconut source)
        hashed = _hashlib.blake2b(digest_size=16)  #119 (line in Coconut source)
        consume(map(hashed.update, iter((lambda: file.read(1 << 20)), b"")))  #120 (line in Coconut source)
        return hashed.digest()  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_of)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _hash_later(path: str) -> (_coconut.typing.Callable[[], bytes]):  #124 (line in Coconut source)
    return _coconut_tail_call_of(_functools.lru_cache(maxsize=None))(  #124 (line in Coconut source)
        lambda: _hash_of(path))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_later)  #124 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def storedValue(opts: ShakeOptions, key: FileQ) -> Maybe[FileA]:  #129 (line in Coconut source)
    try:  #130 (line in Coconut source)
        info = _os.stat(key.path)  #131 (line in Coconut source)
    except (FileNotFoundError, NotADirectoryError):  #132 (line in Coconut source)
        return nothing  #133 (line in Coconut source)
    if _stat.S_ISDIR(info.st_mode) and not opts.shakeNeedDirectory:  #134 (line in Coconut source)
        raise errorDirectoryNotFile(key.path)  #135 (line in Coconut source)
    return _coconut_tail_call_of(Just)(FileA(  #136 (line in Coconut source)
        info.st_mtime_ns,  #137 (line in Coconut source)
        info.st_size,  #138 (line in Coconut source)
        None if opts.shakeChange == ChangeModtime() else _hash_later(key.path)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(storedValue)  #129 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def fileStoredValue(opts: ShakeOptions, key: FileQ) -> IO[Maybe[FileA]]:  #143 (line in Coconut source)
    """
    fileStoredValue :: ShakeOptions -> FileQ -> IO (Maybe FileA)
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: storedValue(opts, key))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileStoredValue)  #143 (line in Coconut source)


class _coconut_union_EqualCost(_coconut.union_base):  #150 (line in Coconut source)
    """
    data EqualCost = EqualCheap | EqualExpensive | NotEqual
    -- whether two values are the same, and whether that took reading the file
    """  #154 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EqualCheap], _coconut.typing.Type[EqualExpensive], _coconut.typing.Type[NotEqual]], ...]]'  #150 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EqualCost]]'  #150 (line in Coconut source)
    else:  #150 (line in Coconut source)
        _coconut_union_variants = ('EqualCheap', 'EqualExpensive', 'NotEqual')  #150 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EqualCost = _coconut.class_named(_coconut_py_str('EqualCost'))(_coconut_union_EqualCost)  #150 (line in Coconut source)
class EqualCheap(_coconut_union_EqualCost, _coconut.collections.namedtuple("EqualCheap", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)

class EqualExpensive(_coconut_union_EqualCost, _coconut.collections.namedtuple("EqualExpensive", ()), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ()  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)

class NotEqual(_coconut_union_EqualCost, _coconut.collections.namedtuple("NotEqual", ()), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ()  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)



if TYPE_CHECKING:  #150 (line in Coconut source)
    EqualCost = EqualCheap | EqualExpensive | NotEqual  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    _coconut_union_EqualCost.__union_variants__ = (EqualCheap, EqualExpensive, NotEqual)  #150 (line in Coconut source)
    _coconut_union_EqualCost.__union__ = _coconut_union_EqualCost  #150 (line in Coconut source)
    EqualCost = _coconut_union_EqualCost  #150 (line in Coconut source)

def _same_contents(a: FileA, b: FileA) -> bool:  #160 (line in Coconut source)
    return (  #161 (line in Coconut source)
        a.size == b.size  #162 (line in Coconut source)
        and a.digest is not None  #163 (line in Coconut source)
        and b.digest is not None  #164 (line in Coconut source)
        and a.digest() == b.digest())  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_contents)  #160 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def fileEqualValue(opts: ShakeOptions, a: FileA, b: FileA) -> EqualCost:  #169 (line in Coconut source)
    """
    fileEqualValue :: ShakeOptions -> FileA -> FileA -> EqualCost
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_equal)(opts.shakeChange, a, b)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEqualValue)  #169 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    def _equal(change: Change, a: FileA, b: FileA) -> EqualCost:  #176 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ChangeDigest, 'ChangeDigest', 0)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ChangeModtimeOrDigest, 'ChangeModtimeOrDigest', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ChangeModtime, _coconut.typing.cast(ChangeModtime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #179 (line in Coconut source)
            return (EqualCheap() if a.modified == b.modified else NotEqual())  #179 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ChangeDigest, _coconut.typing.cast(ChangeDigest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #181 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_1):  #181 (line in Coconut source)
            return EqualCheap() if _same_contents(a, b) else NotEqual()  #181 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ChangeModtimeOrDigest, _coconut.typing.cast(ChangeModtimeOrDigest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #182 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_2):  #182 (line in Coconut source)
            return EqualCheap() if a.modified == b.modified and _same_contents(a, b) else NotEqual()  #183 (line in Coconut source)
        if a.modified == b.modified:  #184 (line in Coconut source)
            return EqualCheap()  #184 (line in Coconut source)
        return EqualExpensive() if _same_contents(a, b) else NotEqual()  #185 (line in Coconut source)


# How results are kept:


else:  #176 (line in Coconut source)
    @_coconut_match_params('1 change, a, b', {"change": 'Change', "a": 'FileA', "b": 'FileA', "return": 'EqualCost'})  #176 (line in Coconut source)
    def _equal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #176 (line in Coconut source)
        if not _coconut_match_check_0:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #178 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ChangeModtime):  #178 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1  #178 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_2  #178 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                a = _coconut_match_set_name_a  #178 (line in Coconut source)
                b = _coconut_match_set_name_b  #178 (line in Coconut source)

                return (EqualCheap() if a.modified == b.modified else NotEqual())  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #181 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ChangeDigest):  #181 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, ChangeDigest, 'ChangeDigest', 0)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5  #181 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_6  #181 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                a = _coconut_match_set_name_a  #181 (line in Coconut source)
                b = _coconut_match_set_name_b  #181 (line in Coconut source)

                return EqualCheap() if _same_contents(a, b) else NotEqual()  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #182 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ChangeModtimeOrDigest):  #182 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, ChangeModtimeOrDigest, 'ChangeModtimeOrDigest', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_9  #182 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_10  #182 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                a = _coconut_match_set_name_a  #182 (line in Coconut source)
                b = _coconut_match_set_name_b  #182 (line in Coconut source)

                return EqualCheap() if a.modified == b.modified and _same_contents(a, b) else NotEqual()  #183 (line in Coconut source)

        if not _coconut_match_check_0:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #184 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #184 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12  #184 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_13  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)
                a = _coconut_match_set_name_a  #184 (line in Coconut source)
                b = _coconut_match_set_name_b  #184 (line in Coconut source)
                if a.modified == b.modified:  #184 (line in Coconut source)

                    return EqualCheap()  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_0 = False  #184 (line in Coconut source)

        if not _coconut_match_check_0:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #185 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #185 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_14  #185 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_15  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_match_check_0:  #185 (line in Coconut source)
                a = _coconut_match_set_name_a  #185 (line in Coconut source)
                b = _coconut_match_set_name_b  #185 (line in Coconut source)

                return EqualExpensive() if _same_contents(a, b) else NotEqual()  #185 (line in Coconut source)






        if _coconut_match_check_0 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _equal', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)




class _coconut_union_Answer(_coconut.union_base):  #191 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    if TYPE_CHECKING:  #191 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AnswerPhony], _coconut.typing.Type[AnswerDirect], _coconut.typing.Type[AnswerForward]], ...]]'  #191 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Answer]]'  #191 (line in Coconut source)
    else:  #191 (line in Coconut source)
        _coconut_union_variants = ('AnswerPhony', 'AnswerDirect', 'AnswerForward')  #191 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Answer = _coconut.class_named(_coconut_py_str('Answer'))(_coconut_union_Answer)  #191 (line in Coconut source)
class AnswerPhony(_coconut_union_Answer, _coconut.collections.namedtuple("AnswerPhony", ()), _coconut.union_variant):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ()  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)

class AnswerDirect(_coconut_union_Answer, _coconut.NamedTuple("AnswerDirect", [("version", 'int'), ("file", 'FileA')]), _coconut.union_variant):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('version', 'file')  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        version: int  #193 (line in Coconut source)
        file: FileA  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, file,) = _coconut.data_field_getters(2)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'file'))  #193 (line in Coconut source)
class AnswerForward(_coconut_union_Answer, _coconut.NamedTuple("AnswerForward", [("version", 'int'), ("file", 'FileA')]), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('version', 'file')  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        version: int  #194 (line in Coconut source)
        file: FileA  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, file,) = _coconut.data_field_getters(2)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'file'))  #194 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    Answer = AnswerPhony | AnswerDirect | AnswerForward  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    _coconut_union_Answer.__union_variants__ = (AnswerPhony, AnswerDirect, AnswerForward)  #191 (line in Coconut source)
    _coconut_union_Answer.__union__ = _coconut_union_Answer  #191 (line in Coconut source)
    Answer = _coconut_union_Answer  #191 (line in Coconut source)

_kept_file = _struct.Struct("<qqB")  #197 (line in Coconut source)
_kept_answer = _struct.Struct("<Bi")  #198 (line in Coconut source)


def putFileA(file: FileA) -> bytes:  #201 (line in Coconut source)
    _coconut_where_digest_0 = b"" if file.digest is None else file.digest()  #204 (line in Coconut source)


    return (_kept_file.pack(file.modified, file.size, len(_coconut_where_digest_0)) + _coconut_where_digest_0)  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFileA)  #201 (line in Coconut source)


def getFileA(data: bytes) -> (_coconut.typing.Tuple[FileA, bytes]):  #207 (line in Coconut source)
    """A file's value, and what's after it."""  #208 (line in Coconut source)
    _coconut_where_modified_0, _coconut_where_size_0, _coconut_where_length_0 = _kept_file.unpack_from(data)  #210 (line in Coconut source)
    _coconut_where_end_0 = _kept_file.size + _coconut_where_length_0  #211 (line in Coconut source)
    _coconut_where_digest_1 = data[_kept_file.size:_coconut_where_end_0]  #212 (line in Coconut source)


    return (FileA(_coconut_where_modified_0, _coconut_where_size_0, (lambda: _coconut_where_digest_1) if _coconut_where_length_0 else None), data[_coconut_where_end_0:])  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileA)  #207 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    def _put_answer(answer: Answer) -> bytes:  #215 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #215 (line in Coconut source)
            if _coconut.isinstance(answer, AnswerPhony) or _coconut.isinstance(answer, AnswerDirect) or _coconut.isinstance(answer, AnswerForward):  #215 (line in Coconut source)
                pass  #215 (line in Coconut source)
            else:  #215 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #215 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerPhony):  #217 (line in Coconut source)
            return b""  #217 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerDirect):  #218 (line in Coconut source)
            _coconut_case_version_0 = answer.version  #218 (line in Coconut source)
            _coconut_case_file_0 = answer.file  #218 (line in Coconut source)
            return _kept_answer.pack(0, _coconut_case_version_0) + putFileA(_coconut_case_file_0)  #218 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerForward):  #219 (line in Coconut source)
            _coconut_case_version_1 = answer.version  #219 (line in Coconut source)
            _coconut_case_file_1 = answer.file  #219 (line in Coconut source)
            return _kept_answer.pack(1, _coconut_case_version_1) + putFileA(_coconut_case_file_1)  #219 (line in Coconut source)


        raise _coconut.NotImplementedError  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'Answer', "return": 'bytes'})  #215 (line in Coconut source)
    def _put_answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        if not _coconut_match_check_1:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, AnswerPhony):  #217 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is AnswerPhony and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, AnswerPhony, 'AnswerPhony', 0)  #217 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_1 = True  #217 (line in Coconut source)
            if _coconut_match_check_1:  #217 (line in Coconut source)

                return b""  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, AnswerDirect):  #218 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is AnswerDirect and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, AnswerDirect, 'AnswerDirect', 2)  #218 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_19[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_19[1]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)
                version = _coconut_match_set_name_version  #218 (line in Coconut source)
                file = _coconut_match_set_name_file  #218 (line in Coconut source)

                return _kept_answer.pack(0, version) + putFileA(file)  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            if _coconut_match_args_len == 1:  #219 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, AnswerForward):  #219 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is AnswerForward and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, AnswerForward, 'AnswerForward', 2)  #219 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #219 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_21[0]  #219 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_21[1]  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                version = _coconut_match_set_name_version  #219 (line in Coconut source)
                file = _coconut_match_set_name_file  #219 (line in Coconut source)

                return _kept_answer.pack(1, version) + putFileA(file)  #219 (line in Coconut source)



        if _coconut_match_check_1 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_answer', _coconut_match_args, _coconut_match_kwargs)  #215 (line in Coconut source)




if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def _get_answer(data: bytes) -> Answer:  #222 (line in Coconut source)

        if _coconut.bool():  #224 (line in Coconut source)
            return AnswerPhony()  #224 (line in Coconut source)
        _coconut_where_kind_0, _coconut_where_version_0 = _kept_answer.unpack_from(data)  #228 (line in Coconut source)


        # The kind of rule:


        return [AnswerDirect, AnswerForward][_coconut_where_kind_0](  #225 (line in Coconut source)
            _coconut_where_version_0, getFileA(data[_kept_answer.size:])[0])  #226 (line in Coconut source)

else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('0 data', {"data": 'bytes', "return": 'Answer'})  #222 (line in Coconut source)
    def _get_answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                if _coconut_match_args[0] == b"":  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)

                return AnswerPhony()  #224 (line in Coconut source)

        if not _coconut_match_check_2:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("data" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("data")  #225 (line in Coconut source)
                _coconut_match_set_name_data = _coconut_match_temp_22  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_2 = True  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                data = _coconut_match_set_name_data  #225 (line in Coconut source)

                _coconut_where_kind_0, _coconut_where_version_0 = _kept_answer.unpack_from(data)  #228 (line in Coconut source)





                return _coconut_tail_call_of([AnswerDirect, AnswerForward][_coconut_where_kind_0])(  #225 (line in Coconut source)
                    _coconut_where_version_0, getFileA(data[_kept_answer.size:])[0])  #226 (line in Coconut source)


        if _coconut_match_check_2 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_answer', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




class _coconut_union_Mode(_coconut.union_base):  #234 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ModePhony], _coconut.typing.Type[ModeDirect], _coconut.typing.Type[ModeForward]], ...]]'  #234 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #234 (line in Coconut source)
    else:  #234 (line in Coconut source)
        _coconut_union_variants = ('ModePhony', 'ModeDirect', 'ModeForward')  #234 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Mode = _coconut.class_named(_coconut_py_str('Mode'))(_coconut_union_Mode)  #234 (line in Coconut source)
# something to do that isn't a file, something that makes the file, or
#  something that finds out about a file that another rule makes
class ModePhony(_coconut_union_Mode, _coconut.NamedTuple("ModePhony", [("act", 'Action[T.Any]')]), _coconut.union_variant):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('act',)  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        act: Action[T.Any]  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #237 (line in Coconut source)
class ModeDirect(_coconut_union_Mode, _coconut.NamedTuple("ModeDirect", [("act", 'Action[T.Any]')]), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('act',)  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        act: Action[T.Any]  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #238 (line in Coconut source)
class ModeForward(_coconut_union_Mode, _coconut.NamedTuple("ModeForward", [("act", 'Action[Maybe[FileA]]')]), _coconut.union_variant):  #239 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('act',)  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        act: Action[Maybe[FileA]]  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (act,) = _coconut.data_field_getters(1)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('act',))  #239 (line in Coconut source)


if TYPE_CHECKING:  #234 (line in Coconut source)
    Mode = ModePhony | ModeDirect | ModeForward  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (ModePhony, ModeDirect, ModeForward)  #234 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #234 (line in Coconut source)
    Mode = _coconut_union_Mode  #234 (line in Coconut source)

class FileRule(_coconut.NamedTuple("FileRule", [("name", 'str'), ("mode", '_coconut.typing.Callable[[str], Maybe[Mode]]')])):  #242 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('name', 'mode')  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        name: str  #242 (line in Coconut source)
        mode: _coconut.typing.Callable[[str], Maybe[Mode]]  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, mode,) = _coconut.data_field_getters(2)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'mode'))  #242 (line in Coconut source)


def contentsOf(file: FileA) -> bytes:  #245 (line in Coconut source)
    """What says whether two files are the same, when they're compared with a digest."""  #246 (line in Coconut source)
    if file.digest is None:  #247 (line in Coconut source)
        raise errorNoHash  #248 (line in Coconut source)
    return _struct.pack("<q", file.size) + file.digest()  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contentsOf)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _lint(opts: ShakeOptions, key: FileQ, value: FileR) -> IO[Maybe[str]]:  #252 (line in Coconut source)
    if value.useLint:  #257 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #254 (line in Coconut source)
                _coconut_partial(maybe, Just("<missing>"), _coconut_partial(_lint_changed, opts, value.answer)),  #255 (line in Coconut source)
            fileStoredValue(opts, key))  #254 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #252 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def _lint_changed(opts: ShakeOptions, old: Maybe[FileA], now: FileA) -> Maybe[str]:  #262 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #266 (line in Coconut source)
            _coconut_case_old_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #266 (line in Coconut source)
            if fileEqualValue(opts, _coconut_case_old_0, now) == EqualCheap():  #267 (line in Coconut source)
                return nothing  #268 (line in Coconut source)
        return Just(now.__show__())  #269 (line in Coconut source)


else:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params('2 opts, old, now', {"opts": 'ShakeOptions', "old": 'Maybe[FileA]', "now": 'FileA', "return": 'Maybe[str]'})  #262 (line in Coconut source)
    def _lint_changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #262 (line in Coconut source)
        if not _coconut_match_check_3:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #264 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #264 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_24  #264 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #264 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_25[0]  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_3 = True  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #264 (line in Coconut source)
                old = _coconut_match_set_name_old  #264 (line in Coconut source)
                now = _coconut_match_set_name_now  #264 (line in Coconut source)
                if fileEqualValue(opts, old, now) == EqualCheap():  #267 (line in Coconut source)

                    return nothing  #268 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    _coconut_match_check_3 = False  #264 (line in Coconut source)

        if not _coconut_match_check_3:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #269 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_26  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_3 = True  #269 (line in Coconut source)
            if _coconut_match_check_3:  #269 (line in Coconut source)
                now = _coconut_match_set_name_now  #269 (line in Coconut source)

                return _coconut_tail_call_of(Just)(now.__show__())  #269 (line in Coconut source)



        if _coconut_match_check_3 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lint_changed', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




@_coconut_tco  #272 (line in Coconut source)
def _identity(opts: ShakeOptions, key: FileQ, value: FileR) -> Maybe[bytes]:  #272 (line in Coconut source)
    if opts.shakeChange == ChangeModtime():  #273 (line in Coconut source)
        raise errorNoHash  #274 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(contentsOf, value.answer)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #272 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _run_file(  #278 (line in Coconut source)
    opts: ShakeOptions,  #279 (line in Coconut source)
    key: FileQ,  #280 (line in Coconut source)
    old: Maybe[bytes],  #281 (line in Coconut source)
    mode: RunMode  #282 (line in Coconut source)
    ) -> Action[RunResult[FileR]]:  #283 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(FileRule, key, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), lambda rule: rule.mode(key.path)),  #284 (line in Coconut source)
        (lambda rules: _check_file(  #285 (line in Coconut source)
            opts,  #286 (line in Coconut source)
            key,  #287 (line in Coconut source)
            rules,  #288 (line in Coconut source)
            (fmap)(_get_answer, old),  #289 (line in Coconut source)
            mode,  #290 (line in Coconut source)
            shakeRebuildApply(opts, key.path))))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_file)  #278 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _check_file(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: Maybe[Answer], mode: RunMode, rebuild: T.Any) -> Action[RunResult[FileR]]:  #296 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, RebuildNow, 'RebuildNow', 0)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #339 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(RebuildNow, _coconut.typing.cast(RebuildNow, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #305 (line in Coconut source)
        if _coconut.is_instance(rebuild, _coconut_case_instance_3):  #305 (line in Coconut source)
            return _rebuild(opts, key, rules, old)  #305 (line in Coconut source)
        _coconut_case_item_0 = rebuild  #306 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(RebuildLater, _coconut.typing.cast(RebuildLater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #306 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.bool():  #310 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_4)  #310 (line in Coconut source)
            _coconut_case_old_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #310 (line in Coconut source)
            return (fmap)(  #313 (line in Coconut source)
                lambda result: result._replace(runValue=result.runValue._replace(useLint=False)),  #314 (line in Coconut source)
                _answer(ChangedNothing(), _coconut_case_old_1))  #313 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        _coconut_case_item_1 = rebuild  #316 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(RebuildLater, _coconut.typing.cast(RebuildLater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_5) and _coconut.bool():  #323 (line in Coconut source)
            _coconut_case_old_2 = _coconut_sentinel  #316 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_6)  #323 (line in Coconut source)
            return (bind)(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #323 (line in Coconut source)
                _rebuild(opts, key, rules, _coconut_case_old_2),  #324 (line in Coconut source)
                lambda now: (seqM)(alwaysRerun, _answer(ChangedStore(), AnswerDirect(0, now)))))  #325 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(RunDependenciesSame, _coconut.typing.cast(RunDependenciesSame, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #327 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.is_instance(mode, _coconut_case_instance_7) and _coconut.bool():  #331 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, AnswerDirect)  #331 (line in Coconut source)
            _coconut_case_version_2 = _coconut_case_item_2.version  #331 (line in Coconut source)
            file = _coconut_case_item_2.file  #331 (line in Coconut source)
            _coconut_case_old_3 = _coconut_case_item_2  #333 (line in Coconut source)
            if rules.isVersion(_coconut_case_version_2):  #333 (line in Coconut source)
                return (bind)(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #335 (line in Coconut source)
                    _rebuild(opts, key, rules, Just(_coconut_case_old_3)),  #336 (line in Coconut source)
                    lambda now: _compare(opts, key, rules, _coconut_case_old_3, now, fileEqualValue(opts, file, now))))  #337 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(RunDependenciesSame, _coconut.typing.cast(RunDependenciesSame, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #339 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.is_instance(mode, _coconut_case_instance_8) and _coconut.bool():  #343 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #343 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, AnswerForward)  #343 (line in Coconut source)
            _coconut_case_version_3 = _coconut_case_item_3.version  #345 (line in Coconut source)
            _coconut_case_old_4 = _coconut_case_item_3  #345 (line in Coconut source)
            if rules.isVersion(_coconut_case_version_3):  #345 (line in Coconut source)
                return _answer(ChangedNothing(), _coconut_case_old_4)  #347 (line in Coconut source)
        _coconut_case_old_5 = _coconut_sentinel  #348 (line in Coconut source)
        return _rebuild(opts, key, rules, _coconut_case_old_5)  #348 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, mode, rebuild', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'Maybe[Answer]', "mode": 'RunMode', "rebuild": 'T.Any', "return": 'Action[RunResult[FileR]]'})  #296 (line in Coconut source)
    def _check_file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_4:  #305 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #305 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #305 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #305 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #305 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #305 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[5]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, RebuildNow):  #305 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, RebuildNow, 'RebuildNow', 0)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_4 = True  #305 (line in Coconut source)
            if _coconut_match_check_4:  #305 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #305 (line in Coconut source)
                key = _coconut_match_set_name_key  #305 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #305 (line in Coconut source)
                old = _coconut_match_set_name_old  #305 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #305 (line in Coconut source)

        if not _coconut_match_check_4:  #306 (line in Coconut source)
            if _coconut_match_args_len == 6:  #306 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #306 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[5]  #306 (line in Coconut source)
                if (  #306 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_29,  #309 (line in Coconut source)
                    Just)) and (  #310 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_30, RebuildLater)):  #311 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #306 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_31[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_4 = True  #306 (line in Coconut source)
            if _coconut_match_check_4:  #306 (line in Coconut source)
                old = _coconut_match_set_name_old  #306 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #313 (line in Coconut source)
                    lambda result: result._replace(runValue=result.runValue._replace(useLint=False)),  #314 (line in Coconut source)
                    _answer(ChangedNothing(), old))  #313 (line in Coconut source)

        if not _coconut_match_check_4:  #316 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #316 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #316 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #316 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #316 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3]  #316 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[5]  #316 (line in Coconut source)
                if (  #316 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_33,  #319 (line in Coconut source)
                    Nothing)) and (  #320 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_34, RebuildLater)):  #321 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, RebuildLater, 'RebuildLater', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_4 = True  #316 (line in Coconut source)
            if _coconut_match_check_4:  #316 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #316 (line in Coconut source)
                key = _coconut_match_set_name_key  #316 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #316 (line in Coconut source)
                old = _coconut_match_set_name_old  #316 (line in Coconut source)

                return _coconut_tail_call_of((bind))(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #323 (line in Coconut source)
                    _rebuild(opts, key, rules, old),  #324 (line in Coconut source)
                    lambda now: (seqM)(alwaysRerun, _answer(ChangedStore(), AnswerDirect(0, now)))))  #325 (line in Coconut source)

        if not _coconut_match_check_4:  #327 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs):  #327 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #327 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #327 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #327 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3]  #327 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[4]  #327 (line in Coconut source)
                if (  #327 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_37,  #330 (line in Coconut source)
                    Just)) and (_coconut.isinstance(_coconut_match_temp_38, RunDependenciesSame)):  #331 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #327 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_39[0]  #327 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[0]  #327 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_41, AnswerDirect):  #327 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is AnswerDirect and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, AnswerDirect, 'AnswerDirect', 2)  #327 (line in Coconut source)
                            if _coconut_match_temp_42 is not None:  #327 (line in Coconut source)
                                _coconut_match_set_name_version = _coconut_match_temp_42[0]  #327 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_42[1]  #327 (line in Coconut source)
                                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                    _coconut_match_check_4 = True  #327 (line in Coconut source)
            if _coconut_match_check_4:  #327 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #327 (line in Coconut source)
                key = _coconut_match_set_name_key  #327 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #327 (line in Coconut source)
                old = _coconut_match_set_name_old  #327 (line in Coconut source)
                version = _coconut_match_set_name_version  #327 (line in Coconut source)
                file = _coconut_match_set_name_file  #327 (line in Coconut source)
                if rules.isVersion(version):  #333 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftAction(fileStoredValue(opts, key)), _coconut_lambda_partial(maybe,  #335 (line in Coconut source)
                        _rebuild(opts, key, rules, Just(old)),  #336 (line in Coconut source)
                        lambda now: _compare(opts, key, rules, old, now, fileEqualValue(opts, file, now))))  #337 (line in Coconut source)
                else:  #333 (line in Coconut source)
                    _coconut_match_check_4 = False  #327 (line in Coconut source)

        if not _coconut_match_check_4:  #339 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("rules" not in _coconut_match_kwargs):  #339 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #339 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[3]  #339 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[4]  #339 (line in Coconut source)
                if (  #339 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_43,  #342 (line in Coconut source)
                    Just)) and (_coconut.isinstance(_coconut_match_temp_44, RunDependenciesSame)):  #343 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Just, 'Just', 1)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, RunDependenciesSame, 'RunDependenciesSame', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #339 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_45[0]  #339 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_45[0]  #339 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_47, AnswerForward):  #339 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is AnswerForward and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, AnswerForward, 'AnswerForward', 2)  #339 (line in Coconut source)
                            if _coconut_match_temp_48 is not None:  #339 (line in Coconut source)
                                _coconut_match_set_name_version = _coconut_match_temp_48[0]  #339 (line in Coconut source)
                                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                                    _coconut_match_check_4 = True  #339 (line in Coconut source)
            if _coconut_match_check_4:  #339 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #339 (line in Coconut source)
                old = _coconut_match_set_name_old  #339 (line in Coconut source)
                version = _coconut_match_set_name_version  #339 (line in Coconut source)
                if rules.isVersion(version):  #345 (line in Coconut source)

                    return _coconut_tail_call_of(_answer)(ChangedNothing(), old)  #347 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut_match_check_4 = False  #339 (line in Coconut source)

        if not _coconut_match_check_4:  #348 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #348 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #348 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #348 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #348 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #348 (line in Coconut source)
                if not _coconut_match_kwargs:  #348 (line in Coconut source)
                    _coconut_match_check_4 = True  #348 (line in Coconut source)
            if _coconut_match_check_4:  #348 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #348 (line in Coconut source)
                key = _coconut_match_set_name_key  #348 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #348 (line in Coconut source)
                old = _coconut_match_set_name_old  #348 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, old)  #348 (line in Coconut source)



        if _coconut_match_check_4 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_file', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




if TYPE_CHECKING:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    def _compare(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: T.Any, now: FileA, equal: EqualCost) -> Action[RunResult[FileR]]:  #351 (line in Coconut source)

        if _coconut.isinstance(equal, NotEqual):  #360 (line in Coconut source)
            return _rebuild(opts, key, rules, Just(old))  #360 (line in Coconut source)
        if _coconut.isinstance(equal, EqualCheap):  #361 (line in Coconut source)
            _coconut_case_old_6 = old  #362 (line in Coconut source)
            if (_coconut_case_old_6.file.digest is not None  #362 (line in Coconut source)
                or now.digest is None  #363 (line in Coconut source)
                or opts.shakeChange == ChangeModtimeAndDigestInput()):  #364 (line in Coconut source)
                return _answer(ChangedNothing(), _coconut_case_old_6)  #365 (line in Coconut source)
        return _answer(ChangedStore(), AnswerDirect(old.version, now))  #366 (line in Coconut source)


else:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    @_coconut_match_params('6 opts, key, rules, old, now, equal', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'T.Any', "now": 'FileA', "equal": 'EqualCost', "return": 'Action[RunResult[FileR]]'})  #351 (line in Coconut source)
    def _compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #351 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
        if not _coconut_match_check_5:  #360 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("rules" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #360 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #360 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #360 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #360 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #360 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[5]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, NotEqual):  #360 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is NotEqual and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, NotEqual, 'NotEqual', 0)  #360 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_5 = True  #360 (line in Coconut source)
            if _coconut_match_check_5:  #360 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #360 (line in Coconut source)
                key = _coconut_match_set_name_key  #360 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #360 (line in Coconut source)
                old = _coconut_match_set_name_old  #360 (line in Coconut source)

                return _coconut_tail_call_of(_rebuild)(opts, key, rules, Just(old))  #360 (line in Coconut source)

        if not _coconut_match_check_5:  #361 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("opts" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #361 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #361 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #361 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #361 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[5]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, EqualCheap):  #361 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is EqualCheap and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, EqualCheap, 'EqualCheap', 0)  #361 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_5 = True  #361 (line in Coconut source)
            if _coconut_match_check_5:  #361 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #361 (line in Coconut source)
                old = _coconut_match_set_name_old  #361 (line in Coconut source)
                now = _coconut_match_set_name_now  #361 (line in Coconut source)
                if (old.file.digest is not None  #362 (line in Coconut source)
                    or now.digest is None  #363 (line in Coconut source)
                    or opts.shakeChange == ChangeModtimeAndDigestInput()):  #364 (line in Coconut source)

                    return _coconut_tail_call_of(_answer)(ChangedNothing(), old)  #365 (line in Coconut source)
                else:  #362 (line in Coconut source)
                    _coconut_match_check_5 = False  #361 (line in Coconut source)

        if not _coconut_match_check_5:  #366 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("old" not in _coconut_match_kwargs) and ("now" not in _coconut_match_kwargs):  #366 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #366 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[4]  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                    _coconut_match_check_5 = True  #366 (line in Coconut source)
            if _coconut_match_check_5:  #366 (line in Coconut source)
                old = _coconut_match_set_name_old  #366 (line in Coconut source)
                now = _coconut_match_set_name_now  #366 (line in Coconut source)

                return _coconut_tail_call_of(_answer)(ChangedStore(), AnswerDirect(old.version, now))  #366 (line in Coconut source)



        if _coconut_match_check_5 is False:  #351 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compare', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)




@_coconut_tco  #369 (line in Coconut source)
def _answer(changed: RunChanged, answer: Answer) -> Action[RunResult[FileR]]:  #369 (line in Coconut source)
    return _coconut_tail_call_of(pure)(RunResult(changed, _put_answer(answer), _file_result(answer)))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #369 (line in Coconut source)


if TYPE_CHECKING:  #373 (line in Coconut source)
    def _file_result(answer: Answer) -> FileR:  #373 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #373 (line in Coconut source)
            if _coconut.isinstance(answer, AnswerPhony) or _coconut.isinstance(answer, AnswerDirect) or _coconut.isinstance(answer, AnswerForward):  #373 (line in Coconut source)
                pass  #373 (line in Coconut source)
            else:  #373 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #373 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerPhony):  #375 (line in Coconut source)
            return FileR(nothing, False)  #375 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerDirect):  #376 (line in Coconut source)
            _coconut_case_file_2 = answer.file  #376 (line in Coconut source)
            return FileR(Just(_coconut_case_file_2), True)  #376 (line in Coconut source)
        if _coconut.isinstance(answer, AnswerForward):  #377 (line in Coconut source)
            _coconut_case_file_3 = answer.file  #377 (line in Coconut source)
            return FileR(Just(_coconut_case_file_3), False)  #377 (line in Coconut source)


        raise _coconut.NotImplementedError  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'Answer', "return": 'FileR'})  #373 (line in Coconut source)
    def _file_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        if not _coconut_match_check_6:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, AnswerPhony):  #375 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is AnswerPhony and _coconut.len(_coconut_match_temp_53) == 0 else _coconut_match_data_fields(_coconut_match_temp_53, AnswerPhony, 'AnswerPhony', 0)  #375 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_6 = True  #375 (line in Coconut source)
            if _coconut_match_check_6:  #375 (line in Coconut source)

                return FileR(nothing, False)  #375 (line in Coconut source)

        if not _coconut_match_check_6:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, AnswerDirect):  #376 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is AnswerDirect and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, AnswerDirect, 'AnswerDirect', 2)  #376 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_56[1]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_6 = True  #376 (line in Coconut source)
            if _coconut_match_check_6:  #376 (line in Coconut source)
                file = _coconut_match_set_name_file  #376 (line in Coconut source)

                return FileR(Just(file), True)  #376 (line in Coconut source)

        if not _coconut_match_check_6:  #377 (line in Coconut source)
            if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, AnswerForward):  #377 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is AnswerForward and _coconut.len(_coconut_match_temp_57) == 2 else _coconut_match_data_fields(_coconut_match_temp_57, AnswerForward, 'AnswerForward', 2)  #377 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #377 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_58[1]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_6 = True  #377 (line in Coconut source)
            if _coconut_match_check_6:  #377 (line in Coconut source)
                file = _coconut_match_set_name_file  #377 (line in Coconut source)

                return FileR(Just(file), False)  #377 (line in Coconut source)



        if _coconut_match_check_6 is False:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)




@_coconut_tco  #380 (line in Coconut source)
def _rebuild(  #380 (line in Coconut source)
    opts: ShakeOptions,  #381 (line in Coconut source)
    key: FileQ,  #382 (line in Coconut source)
    rules: UserRules[Mode],  #383 (line in Coconut source)
    old: Maybe[Answer]  #384 (line in Coconut source)
    ) -> Action[RunResult[FileR]]:  #385 (line in Coconut source)
    return _coconut_tail_call_of((bind))(putWhen(Verbose(), f"# {key.path}"),  #386 (line in Coconut source)
        (lambda _: _rebuild_with(opts, key, rules, old, rules.matches)))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #380 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _new_answer(  #391 (line in Coconut source)
    opts: ShakeOptions,  #392 (line in Coconut source)
    old: Maybe[Answer],  #393 (line in Coconut source)
    answer: Answer  #394 (line in Coconut source)
    ) -> Action[RunResult[FileR]]:  #395 (line in Coconut source)
    _coconut_where_before_0 = (bind)(old, (lambda kept: _file_result(kept).answer))  #402 (line in Coconut source)


    return _coconut_tail_call_of(_answer)(  #396 (line in Coconut source)
        ChangedRecomputeSame() if (isinstance)(_coconut_where_before_0, Just) and fileEqualValue(  #397 (line in Coconut source)
            opts, _coconut_where_before_0.x, T.cast(T.Any, answer).file  #398 (line in Coconut source)
        ) != NotEqual() else ChangedRecomputeDiff(),  #399 (line in Coconut source)
        answer)  #400 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_answer)  #391 (line in Coconut source)


if TYPE_CHECKING:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    def _rebuild_with(opts: ShakeOptions, key: FileQ, rules: UserRules[Mode], old: Maybe[Answer], matches: T.List[(_coconut.typing.Tuple[int, Mode])]) -> Action[RunResult[FileR]]:  #405 (line in Coconut source)

        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 0:  #413 (line in Coconut source)
            return (bind)(liftAction(_made(opts, True, "Error, file does not exist and no rule available:", key)),  #414 (line in Coconut source)
                (lambda made: _new_answer(opts, old, AnswerDirect(0, fromJust(made)))))  #415 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #417 (line in Coconut source)
            _coconut_case_item_4 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #417 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #417 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #417 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #417 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, ModeForward)  #417 (line in Coconut source)
            _coconut_case_version_4 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #417 (line in Coconut source)
            _coconut_case_act_0 = _coconut_case_item_5.act  #417 (line in Coconut source)
            return (bind)(_coconut_case_act_0, _coconut_lambda_partial(maybe,  #417 (line in Coconut source)
                _answer(ChangedRecomputeDiff(), AnswerPhony()),  #418 (line in Coconut source)
                lambda file: _new_answer(opts, old, AnswerForward(_coconut_case_version_4, file))))  #419 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #421 (line in Coconut source)
            _coconut_case_item_6 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #421 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #421 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #421 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #421 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, ModeDirect)  #421 (line in Coconut source)
            _coconut_case_version_5 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #421 (line in Coconut source)
            _coconut_case_act_1 = _coconut_case_item_7.act  #421 (line in Coconut source)
            return (bind)((seqM)(withHistory(_coconut_case_version_5, (seqM)(_coconut_case_act_1, producesUnchecked([key.path,])), pure(())), liftAction(_made(  #422 (line in Coconut source)
                opts, False, "Error, rule finished running but did not produce file:", key))),  #423 (line in Coconut source)
                _coconut_lambda_partial(maybe,  #424 (line in Coconut source)
                _answer(ChangedRecomputeDiff(), AnswerPhony()),  #425 (line in Coconut source)
                lambda file: _new_answer(opts, old, AnswerDirect(_coconut_case_version_5, file))))  #426 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1 and _coconut.bool():  #428 (line in Coconut source)
            _coconut_case_item_8 = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #428 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #428 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #428 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #428 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, ModePhony)  #428 (line in Coconut source)
            _coconut_case_act_2 = _coconut_case_item_9.act  #428 (line in Coconut source)
            return (seqM)((seqM)(alwaysRerun, _coconut_case_act_2), _answer(ChangedRecomputeDiff(), AnswerPhony()))  #429 (line in Coconut source)
        return throwAction(rules.problem)  #430 (line in Coconut source)


else:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    @_coconut_match_params('5 opts, key, rules, old, matches', {"opts": 'ShakeOptions', "key": 'FileQ', "rules": 'UserRules[Mode]', "old": 'Maybe[Answer]', "matches": 'T.List[(_coconut.typing.Tuple[int, Mode])]', "return": 'Action[RunResult[FileR]]'})  #405 (line in Coconut source)
    def _rebuild_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #405 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #405 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #405 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #405 (line in Coconut source)
        if not _coconut_match_check_7:  #413 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #413 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #413 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #413 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[3]  #413 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[4]  #413 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 0):  #413 (line in Coconut source)
                    if not _coconut_match_kwargs:  #413 (line in Coconut source)
                        _coconut_match_check_7 = True  #413 (line in Coconut source)
            if _coconut_match_check_7:  #413 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #413 (line in Coconut source)
                key = _coconut_match_set_name_key  #413 (line in Coconut source)
                old = _coconut_match_set_name_old  #413 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #413 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, key, _, old, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #413 (line in Coconut source)

                return _coconut_tail_call_of((bind))(liftAction(_made(opts, True, "Error, file does not exist and no rule available:", key)),  #414 (line in Coconut source)
                    (lambda made: _new_answer(opts, old, AnswerDirect(0, fromJust(made)))))  #415 (line in Coconut source)

        if not _coconut_match_check_7:  #417 (line in Coconut source)
            if not TYPE_CHECKING:  #417 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[4]) if (_coconut.isinstance(_coconut_match_args[4], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[4], _coconut.list) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 5 else -1  #417 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #417 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #417 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #417 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[3]  #417 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[4]  #417 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_60) == 1):  #417 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60[0]  #417 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #417 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_61[0]  #417 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #417 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, ModeForward):  #417 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is ModeForward and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, ModeForward, 'ModeForward', 1)  #417 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #417 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_63[0]  #417 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #417 (line in Coconut source)
                                        _coconut_match_check_7 = True  #417 (line in Coconut source)
                if _coconut_match_check_7:  #417 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #417 (line in Coconut source)
                    old = _coconut_match_set_name_old  #417 (line in Coconut source)
                    version = _coconut_match_set_name_version  #417 (line in Coconut source)
                    act = _coconut_match_set_name_act  #417 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #417 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, _, _, old, [(version, ModeForward(act))])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(act, _coconut_lambda_partial(maybe,  #417 (line in Coconut source)
                        _answer(ChangedRecomputeDiff(), AnswerPhony()),  #418 (line in Coconut source)
                        lambda file: _new_answer(opts, old, AnswerForward(version, file))))  #419 (line in Coconut source)

        if not _coconut_match_check_7:  #421 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #421 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("opts" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #421 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_args[0]  #421 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[1]  #421 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[3]  #421 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[4]  #421 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 1):  #421 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64[0]  #421 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2):  #421 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_65[0]  #421 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65[1]  #421 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_66, ModeDirect):  #421 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is ModeDirect and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, ModeDirect, 'ModeDirect', 1)  #421 (line in Coconut source)
                                if _coconut_match_temp_67 is not None:  #421 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_67[0]  #421 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #421 (line in Coconut source)
                                        _coconut_match_check_7 = True  #421 (line in Coconut source)
                if _coconut_match_check_7:  #421 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #421 (line in Coconut source)
                    key = _coconut_match_set_name_key  #421 (line in Coconut source)
                    old = _coconut_match_set_name_old  #421 (line in Coconut source)
                    version = _coconut_match_set_name_version  #421 (line in Coconut source)
                    act = _coconut_match_set_name_act  #421 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #421 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(opts, key, _, old, [(version, ModeDirect(act))])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #421 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(  #424 (line in Coconut source)
                        (seqM)(withHistory(version, (seqM)(act, producesUnchecked([key.path,])), pure(())), liftAction(_made(  #422 (line in Coconut source)
                        opts, False, "Error, rule finished running but did not produce file:", key))),  #423 (line in Coconut source)
                        _coconut_lambda_partial(maybe,  #424 (line in Coconut source)
                        _answer(ChangedRecomputeDiff(), AnswerPhony()),  #425 (line in Coconut source)
                        lambda file: _new_answer(opts, old, AnswerDirect(version, file))))  #426 (line in Coconut source)

        if not _coconut_match_check_7:  #428 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #428 (line in Coconut source)
                if _coconut_match_args_len == 5:  #428 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[4]  #428 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 1):  #428 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68[0]  #428 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 2):  #428 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut_match_temp_69[1]  #428 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_70, ModePhony):  #428 (line in Coconut source)
                                _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is ModePhony and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, ModePhony, 'ModePhony', 1)  #428 (line in Coconut source)
                                if _coconut_match_temp_71 is not None:  #428 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_71[0]  #428 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #428 (line in Coconut source)
                                        _coconut_match_check_7 = True  #428 (line in Coconut source)
                if _coconut_match_check_7:  #428 (line in Coconut source)
                    act = _coconut_match_set_name_act  #428 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #428 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, _, _, [(_, ModePhony(act))])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #428 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))((seqM)(alwaysRerun, act), _answer(ChangedRecomputeDiff(), AnswerPhony()))  #429 (line in Coconut source)

        if not _coconut_match_check_7:  #430 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("rules" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_args[2]  #430 (line in Coconut source)
                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                    _coconut_match_check_7 = True  #430 (line in Coconut source)
            if _coconut_match_check_7:  #430 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #430 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(rules.problem)  #430 (line in Coconut source)



        if _coconut_match_check_7 is False:  #405 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rebuild_with', _coconut_match_args, _coconut_match_kwargs)  #405 (line in Coconut source)




@_coconut_tco  #433 (line in Coconut source)
def _made(opts: ShakeOptions, is_input: bool, msg: str, key: FileQ) -> IO[Maybe[FileA]]:  #433 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda made: (  #434 (line in Coconut source)
        error(f"{msg}\n  {key.path}")  #439 (line in Coconut source)
        if made == nothing and (is_input or opts.shakeCreationCheck)  #440 (line in Coconut source)
        else made),  #441 (line in Coconut source)
        fileStoredValue(  #434 (line in Coconut source)
        opts if is_input or opts.shakeChange != ChangeModtimeAndDigestInput()  #435 (line in Coconut source)
        else opts._replace(shakeChange=ChangeModtime()),  #436 (line in Coconut source)
        key))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #433 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def _put_path(key: FileQ) -> bytes:  #445 (line in Coconut source)
    return _coconut_tail_call_of(key.path.encode)("utf-8", "surrogateescape")  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_path)  #445 (line in Coconut source)


def _get_path(data: bytes) -> FileQ:  #448 (line in Coconut source)
    return FileQ(data.decode("utf-8", "surrogateescape"))  #448 (line in Coconut source)


#: defaultRuleFile :: Rules ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_path)  #448 (line in Coconut source)


defaultRuleFile: Rules[Unit] = (bind)(getShakeOptionsRules, (lambda opts: addBuiltinRuleEx(  #452 (line in Coconut source)
    FileQ,  #453 (line in Coconut source)
    BinaryOp(_put_path, _get_path),  #454 (line in Coconut source)
    _coconut_partial(_lint, opts),  #455 (line in Coconut source)
    _coconut_partial(_identity, opts),  #456 (line in Coconut source)
    _coconut_partial(_run_file, opts))))  #457 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #452 (line in Coconut source)


# Needing files:


@_coconut_tco  #464 (line in Coconut source)
def need(paths: _coconut.typing.Iterable[str]) -> Action[Unit]:  #464 (line in Coconut source)
    """
    need :: [FilePath] -> Action ()
    -- builds files that the rule uses, if they're out of date, and builds
    --  what the rule makes again if they change
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), apply(map(fileQ, paths)))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(need)  #464 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def needHasChanged(paths: _coconut.typing.Sequence[str]) -> Action[T.List[str]]:  #473 (line in Coconut source)
    """
    needHasChanged :: [FilePath] -> Action [FilePath]
    -- need, and which of them have changed since the rule was last run
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)((bind)(need(paths), (lambda _: getEnv)), (lambda env: maybe(pure(nothing), getDatabaseValue, topKey(env)))), _coconut_lambda_partial(maybe,  #478 (line in Coconut source)
        pure(list(paths)),  #479 (line in Coconut source)
        lambda own: (fmap)(lambda results: [  #480 (line in Coconut source)
            path for path, result in zip(paths, results)  #481 (line in Coconut source)
            if maybe(False, lambda r: r.changed > own.built, result)],  #482 (line in Coconut source)
        T.cast(T.Any, _mapA(lambda path: getDatabaseValue(fileQ(path)), paths)))))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needHasChanged)  #473 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _mapA(func: _coconut.typing.Callable[[str], Action[T.Any]], paths: _coconut.typing.Sequence[str]) -> Action[T.List[T.Any]]:  #487 (line in Coconut source)
    from prelude.base.foldable import mapM  #488 (line in Coconut source)
    if paths:  #489 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(func, list(paths))  #489 (line in Coconut source)
    return _coconut_tail_call_of(pure)([])  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapA)  #487 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def needed(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #492 (line in Coconut source)
    """
    needed :: [FilePath] -> Action ()
    -- need, for files that were already used: with lint, it's an error if
    --  they were out of date
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #498 (line in Coconut source)
        (lambda opts: need(paths) if (isinstance)(opts.shakeLint, Nothing) else _needed_check(  #499 (line in Coconut source)
            opts, [fileQ(path) for path in paths])))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needed)  #492 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def _needed_check(opts: ShakeOptions, keys: T.List[FileQ]) -> Action[Unit]:  #505 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftAction(IO(lambda: [storedValue(opts, key) for key in keys])), (lambda before: (bind)(apply(keys),  #506 (line in Coconut source)
        (lambda after: maybe(  #507 (line in Coconut source)
            pure(()), throwAction, _first_change(opts, zip(keys, before, after)))))))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needed_check)  #505 (line in Coconut source)


def _first_change(  #513 (line in Coconut source)
    opts: ShakeOptions,  #514 (line in Coconut source)
    files: _coconut.typing.Iterable[(_coconut.typing.Tuple[FileQ, Maybe[FileA], FileR])]  #515 (line in Coconut source)
    ) -> Maybe[BaseException]:  #516 (line in Coconut source)
    return next((  #517 (line in Coconut source)
        Just(errorStructured(  #518 (line in Coconut source)
            "Lint checking error - 'needed' file required rebuilding", [  #519 (line in Coconut source)
                ("File", Just(key.path)), (  #521 (line in Coconut source)
                    "Error",  #523 (line in Coconut source)
                    Just("File change" if (isinstance)(old, Just) else "File created"))],  #524 (line in Coconut source)
            ""))  #527 (line in Coconut source)
        for key, old, new in files  #529 (line in Coconut source)
        if (isinstance)(new.answer, Just) and  #530 (line in Coconut source)
            ((isinstance)(old, Nothing)  #532 (line in Coconut source)
            or fileEqualValue(opts, old.x, new.answer.x) == NotEqual()))  #533 (line in Coconut source)
        , nothing)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_change)  #513 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def want(paths: _coconut.typing.Sequence[str]) -> Rules[Unit]:  #538 (line in Coconut source)
    """
    want :: [FilePath] -> Rules ()
    -- what to build
    """  #542 (line in Coconut source)
    if paths:  #543 (line in Coconut source)
        return _coconut_tail_call_of(action)(need(paths))  #543 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(want)  #538 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def resultHasChanged(path: str) -> Action[bool]:  #546 (line in Coconut source)
    """
    resultHasChanged :: FilePath -> Action Bool
    -- whether something else has changed a file since it was last built
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: (bind)(getDatabaseValue(fileQ(path)),  #551 (line in Coconut source)
        (lambda result: (fmap)(  #552 (line in Coconut source)
            _coconut_partial(_differs, opts, (bind)(result, _last_file)),  #553 (line in Coconut source)
        liftAction(fileStoredValue(opts, fileQ(path))))))))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultHasChanged)  #546 (line in Coconut source)


def _last_file(result: T.Any) -> Maybe[FileA]:  #558 (line in Coconut source)
    return _file_result(  #558 (line in Coconut source)
        _get_answer(result.store)  #559 (line in Coconut source)
        ).answer  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_file)  #558 (line in Coconut source)


if TYPE_CHECKING:  #563 (line in Coconut source)
    def _differs(opts: ShakeOptions, old: Maybe[FileA], new: Maybe[FileA]) -> bool:  #563 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #565 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.isinstance(new, Just):  #565 (line in Coconut source)
            _coconut_case_old_7 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #565 (line in Coconut source)
            _coconut_case_new_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(new))[0]  #565 (line in Coconut source)
            return fileEqualValue(opts, _coconut_case_old_7, _coconut_case_new_0) == NotEqual()  #565 (line in Coconut source)
        return True  #566 (line in Coconut source)


# For lint:


else:  #563 (line in Coconut source)
    @_coconut_match_params('3 opts, old, new', {"opts": 'ShakeOptions', "old": 'Maybe[FileA]', "new": 'Maybe[FileA]', "return": 'bool'})  #563 (line in Coconut source)
    def _differs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #563 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #563 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #563 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #563 (line in Coconut source)
        if not _coconut_match_check_8:  #565 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs):  #565 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #565 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #565 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2]  #565 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_72, Just)) and (_coconut.isinstance(_coconut_match_temp_73, Just)):  #565 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_72, Just, 'Just', 1)  # type: _coconut_matched_fields  #565 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #565 (line in Coconut source)
                    if (_coconut_match_temp_74 is not None) and (_coconut_match_temp_75 is not None):  #565 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_74[0]  #565 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_75[0]  #565 (line in Coconut source)
                        if not _coconut_match_kwargs:  #565 (line in Coconut source)
                            _coconut_match_check_8 = True  #565 (line in Coconut source)
            if _coconut_match_check_8:  #565 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #565 (line in Coconut source)
                old = _coconut_match_set_name_old  #565 (line in Coconut source)
                new = _coconut_match_set_name_new  #565 (line in Coconut source)

                return fileEqualValue(opts, old, new) == NotEqual()  #565 (line in Coconut source)

        if not _coconut_match_check_8:  #566 (line in Coconut source)
            if _coconut_match_args_len == 3:  #566 (line in Coconut source)
                if not _coconut_match_kwargs:  #566 (line in Coconut source)
                    _coconut_match_check_8 = True  #566 (line in Coconut source)
            if _coconut_match_check_8:  #566 (line in Coconut source)

                return True  #566 (line in Coconut source)






        if _coconut_match_check_8 is False:  #563 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _differs', _coconut_match_args, _coconut_match_kwargs)  #563 (line in Coconut source)




@_coconut_tco  #572 (line in Coconut source)
def _track(tracker: _coconut.typing.Callable[[T.List[FileQ]], Action[Unit]], paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #572 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #573 (line in Coconut source)
        (lambda opts: tracker(  #574 (line in Coconut source)
            [fileQ(path) for path in paths if not matchesAny(opts.shakeLintIgnore, path)])))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_track)  #572 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def trackRead(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #580 (line in Coconut source)
    """
    trackRead :: [FilePath] -> Action ()
    -- says that the rule has read files, so that lint can check that it
    --  needs them
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(_track)(lintTrackRead, paths)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackRead)  #580 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def trackWrite(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #589 (line in Coconut source)
    """
    trackWrite :: [FilePath] -> Action ()
    -- says that the rule has written files, which lint doesn't let any
    --  other rule use
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(_track)(lintTrackWrite, paths)  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackWrite)  #589 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def trackAllow(patterns: _coconut.typing.Sequence[FilePattern]) -> Action[Unit]:  #598 (line in Coconut source)
    """
    trackAllow :: [FilePattern] -> Action ()
    -- lets the rule read and write files that match any of patterns
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(lintTrackAllow)(lambda key: (isinstance)(key, FileQ) and matchesAny(patterns, key.path))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackAllow)  #598 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def produces(paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #606 (line in Coconut source)
    """
    produces :: [FilePath] -> Action ()
    -- says that the rule makes files besides the one that it's for
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(producesChecked(paths), trackWrite(paths))  #611 (line in Coconut source)


# Defining rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(produces)  #606 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def makeDirectories(paths: _coconut.typing.Iterable[str]) -> IO[Unit]:  #617 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #618 (line in Coconut source)
        lambda: (lambda _: ())(  #622 (line in Coconut source)
        consume(  #618 (line in Coconut source)
        (_os.makedirs(directory, exist_ok=True)  #619 (line in Coconut source)
        for directory in {_os.path.dirname(path) for path in paths}  #620 (line in Coconut source)
        if directory))))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeDirectories)  #617 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def _file_rule(  #625 (line in Coconut source)
    name: str,  #626 (line in Coconut source)
    matches: _coconut.typing.Callable[[str], bool],  #627 (line in Coconut source)
    act: _coconut.typing.Callable[[str], Action[T.Any]]  #628 (line in Coconut source)
    ) -> Rules[Unit]:  #629 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, lambda path: (  #630 (line in Coconut source)
        Just(ModeDirect((bind)(liftAction(makeDirectories([path,])), (lambda _: act(path)))))  #631 (line in Coconut source)
        if matches(path)  #632 (line in Coconut source)
        else nothing)))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_rule)  #625 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def fileForward(name: str, act: _coconut.typing.Callable[[str], Maybe[Action[Maybe[FileA]]]]) -> Rules[Unit]:  #637 (line in Coconut source)
    """
    fileForward :: String -> (FilePath -> Maybe (Action (Maybe FileA))) -> Rules ()
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, _coconut_base_compose(act, (_coconut_partial(fmap, ModeForward), 0, False))))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileForward)  #637 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def _phony_rule(name: str, act: _coconut.typing.Callable[[str], Maybe[Action[T.Any]]]) -> Rules[Unit]:  #644 (line in Coconut source)
    return _coconut_tail_call_of(addUserRule)(FileRule(name, _coconut_base_compose(act, (_coconut_partial(fmap, ModePhony), 0, False))))  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phony_rule)  #644 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def _phony_named(name: str, shown: str, act: Action[T.Any]) -> Rules[Unit]:  #648 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(addTarget(name), _phony_rule(  #649 (line in Coconut source)
        shown, lambda path: Just(act) if path == toStandard(name) else nothing))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_phony_named)  #648 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def phony(name: str, act: Action[T.Any]) -> Rules[Unit]:  #654 (line in Coconut source)
    """
    phony :: String -> Action () -> Rules ()
    -- something to do that has a name, but doesn't make a file: it's done
    --  once in every build that needs it
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(_phony_named)(name, f"phony {name} at {ruleLocation()}", act)  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phony)  #654 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def _coconut_op_U7e_U3e(name: str, act: Action[T.Any]) -> Rules[Unit]:  #663 (line in Coconut source)
    """
    (~>) :: String -> Action () -> Rules ()
    -- phony
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(_phony_named)(name, f"{name} ~> at {ruleLocation()}", act)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3e)  #663 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def phonys(act: _coconut.typing.Callable[[str], Maybe[Action[T.Any]]]) -> Rules[Unit]:  #671 (line in Coconut source)
    """
    phonys :: (String -> Maybe (Action ())) -> Rules ()
    -- phony, for any name for which act gives something to do
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(_phony_rule)(f"phonys at {ruleLocation()}", act)  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phonys)  #671 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def _coconut_op_U25_U3e(pattern: FilePattern, act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #679 (line in Coconut source)
    """
    (%>) :: FilePattern -> (FilePath -> Action ()) -> Rules ()
    -- how to make files that match pattern:
    --  "*.o" %> (out => need([out -<.> "c"]) `seqM` cmd_("gcc -c -o", [out], [out -<.> "c"]))
    """  #684 (line in Coconut source)
    _coconut_where_rule_0 = (seqM)(addTarget(pattern), _file_rule(  #686 (line in Coconut source)
        f"{pattern} %> at {ruleLocation()}", (lambda path: (_coconut_op_U3f_U3d_U3d)(pattern, path)), act))  #687 (line in Coconut source)


    if simple(pattern):  #685 (line in Coconut source)
        return _coconut_where_rule_0  #685 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, _coconut_where_rule_0)  #685 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U3e)  #679 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def _coconut_op_U7c_U25_U3e(patterns: _coconut.typing.Sequence[FilePattern], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #691 (line in Coconut source)
    """
    (|%>) :: [FilePattern] -> (FilePath -> Action ()) -> Rules ()
    -- how to make files that match any of patterns
    """  #695 (line in Coconut source)
    _coconut_where_simples_0, _coconut_where_others_0 = partition(simple, patterns)  #703 (line in Coconut source)
    _coconut_where_names_0 = frozenset(map(toStandard, _coconut_where_simples_0))  #704 (line in Coconut source)
    _coconut_where_name_0 = f"{list(patterns)} |%> at {ruleLocation()}"  #705 (line in Coconut source)


    return _coconut_tail_call_of((seqM))((seqM)(mapM_(addTarget, patterns), (  #696 (line in Coconut source)
        _file_rule(_coconut_where_name_0, (_coconut_complex_partial(_coconut_in, {1: _coconut_where_names_0}, 2, ())), act) if _coconut_where_names_0 else pure(()))), (  #697 (line in Coconut source)
        priority(0.5, _file_rule(_coconut_where_name_0, (lambda path: matchesAny(_coconut_where_others_0, path)), act))  #699 (line in Coconut source)
        if  #700 (line in Coconut source)
        _coconut_where_others_0 else pure(())))  #701 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U25_U3e)  #691 (line in Coconut source)


@_coconut_tco  #708 (line in Coconut source)
def _coconut_op_U3f_U3e(test: _coconut.typing.Callable[[str], bool], act: _coconut.typing.Callable[[str], Action[T.Any]]) -> Rules[Unit]:  #708 (line in Coconut source)
    """
    (?>) :: (FilePath -> Bool) -> (FilePath -> Action ()) -> Rules ()
    -- how to make files for which test is true
    """  #712 (line in Coconut source)
    return _coconut_tail_call_of(priority)(0.5, _file_rule(f"?> at {ruleLocation()}", test, act))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U3e)  #708 (line in Coconut source)


__all__ = [  #716 (line in Coconut source)
    "FileA",  #717 (line in Coconut source)
    "FileR",  #718 (line in Coconut source)
    "FileQ",  #719 (line in Coconut source)
    "fileQ",  #720 (line in Coconut source)
    "fileStoredValue",  #721 (line in Coconut source)
    "EqualCost",  #722 (line in Coconut source)
    "fileEqualValue",  #723 (line in Coconut source)
    "Answer",  #724 (line in Coconut source)
    "putFileA",  #725 (line in Coconut source)
    "getFileA",  #726 (line in Coconut source)
    "Mode",  #727 (line in Coconut source)
    "FileRule",  #728 (line in Coconut source)
    "defaultRuleFile",  #729 (line in Coconut source)
    "need",  #730 (line in Coconut source)
    "needHasChanged",  #731 (line in Coconut source)
    "needed",  #732 (line in Coconut source)
    "want",  #733 (line in Coconut source)
    "resultHasChanged",  #734 (line in Coconut source)
    "trackRead",  #735 (line in Coconut source)
    "trackWrite",  #736 (line in Coconut source)
    "trackAllow",  #737 (line in Coconut source)
    "produces",  #738 (line in Coconut source)
    "makeDirectories",  #739 (line in Coconut source)
    "fileForward",  #740 (line in Coconut source)
    "phony",  #741 (line in Coconut source)
    "phonys", "_coconut_op_U7e_U3e", "_coconut_op_U25_U3e", "_coconut_op_U7c_U25_U3e", "_coconut_op_U3f_U3e",  #742 (line in Coconut source)
    "EqualCheap",  #747 (line in Coconut source)
    "EqualExpensive",  #748 (line in Coconut source)
    "NotEqual",  #749 (line in Coconut source)
    "AnswerPhony",  #750 (line in Coconut source)
    "AnswerDirect",  #751 (line in Coconut source)
    "AnswerForward",  #752 (line in Coconut source)
    "ModePhony",  #753 (line in Coconut source)
    "ModeDirect",  #754 (line in Coconut source)
    "ModeForward"]  #755 (line in Coconut source)
