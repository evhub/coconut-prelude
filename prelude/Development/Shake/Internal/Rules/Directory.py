#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9547797f

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../../prelude-source/Development/Shake/Internal/Rules/Directory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Rules.Directory: finding out about directories and
environment variables, so that rules run again if that changes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import hashlib as _hashlib  #6 (line in Coconut source)
import json as _json  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import shutil as _shutil  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Development.Shake.FilePath import toStandard  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putWhen  #16 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import runAfter  #16 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BinaryOp  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedNothing  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeDiff  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunResult  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addBuiltinRuleEx  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply1  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import FilePattern  #27 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import Walk  #27 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import walk  #27 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #28 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #29 (line in Coconut source)


class DoesFileExistQ(_coconut.NamedTuple("DoesFileExistQ", [("path", 'str')]), RuleResult[bool]):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('path',)  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        path: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)

    def __show__(self) -> str:  #33 (line in Coconut source)
        return f"doesFileExist {self.path}"  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #33 (line in Coconut source)

class DoesDirectoryExistQ(_coconut.NamedTuple("DoesDirectoryExistQ", [("path", 'str')]), RuleResult[bool]):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('path',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        path: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)

    def __show__(self) -> str:  #37 (line in Coconut source)
        return f"doesDirectoryExist {self.path}"  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #37 (line in Coconut source)

class GetEnvQ(_coconut.NamedTuple("GetEnvQ", [("name", 'str')]), RuleResult[Maybe[str]]):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('name',)  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        name: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #40 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #40 (line in Coconut source)
        __iter_getitem__ = None  #40 (line in Coconut source)

    def __show__(self) -> str:  #41 (line in Coconut source)
        return f"getEnv {self.name}"  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #41 (line in Coconut source)

class GetDirectoryContentsQ(_coconut.NamedTuple("GetDirectoryContentsQ", [("path", 'str')]), RuleResult[T.List[str]]):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('path',)  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        path: str  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #44 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #44 (line in Coconut source)
        __iter_getitem__ = None  #44 (line in Coconut source)

    def __show__(self) -> str:  #45 (line in Coconut source)
        return f"getDirectoryContents {self.path}"  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #45 (line in Coconut source)

class GetDirectoryFilesQ(_coconut.NamedTuple("GetDirectoryFilesQ", [("path", 'str'), ("patterns", 'T.Tuple[str, ...]')]),  #48 (line in Coconut source)
    RuleResult[T.List[str]]):  #51 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('path', 'patterns')  #48 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        path: str  #48 (line in Coconut source)
        patterns: T.Tuple[str, ...]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, patterns,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #48 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #48 (line in Coconut source)
        __iter_getitem__ = None  #48 (line in Coconut source)

    def __show__(self) -> str:  #52 (line in Coconut source)
        return (f"getDirectoryFiles {self.path} [{' '.join(self.patterns)}]")  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'patterns'))  #52 (line in Coconut source)

class GetDirectoryDirsQ(_coconut.NamedTuple("GetDirectoryDirsQ", [("path", 'str')]), RuleResult[T.List[str]]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('path',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        path: str  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)

    def __show__(self) -> str:  #58 (line in Coconut source)
        return f"getDirectoryDirs {self.path}"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #58 (line in Coconut source)

def _contents(path: str) -> T.List[str]:  #61 (line in Coconut source)
    return sorted(_os.listdir(path or "."))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #61 (line in Coconut source)


def _directories(path: str) -> T.List[str]:  #64 (line in Coconut source)
    return [name for name in _contents(path) if _os.path.isdir(_os.path.join(path, name))]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directories)  #64 (line in Coconut source)


def _files(root: str, directory: str, found: Walk) -> T.List[str]:  #68 (line in Coconut source)
    _coconut_where_inside_0 = (lambda name: f"{directory}/{name}" if directory else name)  #77 (line in Coconut source)
    _coconut_where_files_0, _coconut_where_directories_0 = _step(_os.path.join(root, directory), found)  #78 (line in Coconut source)


    return ([path  #70 (line in Coconut source)
            for path in map(_coconut_where_inside_0, _coconut_where_files_0)  #71 (line in Coconut source)
            if _os.path.isfile(_os.path.join(root, path))]  #72 (line in Coconut source)
        + [path for name, rest in _coconut_where_directories_0 if _os.path.isdir(_os.path.join(root, _coconut_where_inside_0(name)))  #74 (line in Coconut source)
           for path in _files(root, _coconut_where_inside_0(name), rest)])  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_files)  #68 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _step(directory: str, found: Walk) -> (_coconut.typing.Tuple[T.List[str], T.List[(_coconut.typing.Tuple[str, Walk])]]):  #81 (line in Coconut source)
    return _coconut_tail_call_of(found.matching)(_contents(directory) if found.names is None else found.names)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #81 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def getDirectoryFilesIO(root: str, patterns: _coconut.typing.Iterable[FilePattern]) -> IO[T.List[str]]:  #85 (line in Coconut source)
    """
    getDirectoryFilesIO :: FilePath -> [FilePattern] -> IO [FilePath]
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _files(root, "", walk(patterns)[1]))  #89 (line in Coconut source)


# Their rules, which always find out again, but only count as changed if the
#  answer is different:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDirectoryFilesIO)  #85 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _query_rule(  #96 (line in Coconut source)
    tp: type,  #97 (line in Coconut source)
    get: _coconut.typing.Callable[..., T.Any],  #98 (line in Coconut source)
    ask: _coconut.typing.Callable[[T.Any], T.Any],  #99 (line in Coconut source)
    witness: _coconut.typing.Callable[[T.Any], bytes]  #100 (line in Coconut source)
    ) -> Rules[Unit]:  #101 (line in Coconut source)
    return _coconut_tail_call_of(addBuiltinRuleEx)(  #102 (line in Coconut source)
        tp,  #103 (line in Coconut source)
        BinaryOp(_put_fields, lambda data: get(*_json.loads(data))),  #104 (line in Coconut source)
        lambda key, old: (fmap)(  #105 (line in Coconut source)
            lambda new: nothing if new == old else Just(repr(new)),  #106 (line in Coconut source)
        IO(lambda: ask(key))),  #105 (line in Coconut source)
        lambda _, value: Just(witness(value)),  #108 (line in Coconut source)
        lambda key, old, _: (fmap)(  #109 (line in Coconut source)
            _coconut_partial(_answered, witness, old),  #110 (line in Coconut source)
        liftAction(IO(lambda: ask(key)))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_rule)  #96 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _put_fields(key: T.Any) -> bytes:  #115 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(tuple(key)).encode)("utf-8")  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_fields)  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _answered(  #118 (line in Coconut source)
    witness: _coconut.typing.Callable[[T.Any], bytes],  #119 (line in Coconut source)
    old: Maybe[bytes],  #120 (line in Coconut source)
    new: T.Any  #121 (line in Coconut source)
    ) -> RunResult[T.Any]:  #122 (line in Coconut source)
    _coconut_where_kept_0 = witness(new)  #126 (line in Coconut source)


    return _coconut_tail_call_of(RunResult)(  #123 (line in Coconut source)
        ChangedNothing() if old == Just(_coconut_where_kept_0) else ChangedRecomputeDiff(), _coconut_where_kept_0, new)  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answered)  #118 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _shown(value: T.Any) -> bytes:  #129 (line in Coconut source)
    return _coconut_tail_call_of(repr(value).encode)("utf-8", "surrogateescape")  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _hashed(value: T.Any) -> bytes:  #132 (line in Coconut source)
    return _coconut_tail_call_of(_hashlib.blake2b(  #132 (line in Coconut source)
        _shown(value), digest_size=16  #133 (line in Coconut source)
        ).digest)()  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashed)  #132 (line in Coconut source)


def _get_files_q(path: str, patterns: T.List[str]) -> GetDirectoryFilesQ:  #137 (line in Coconut source)
    return (GetDirectoryFilesQ(path, tuple(patterns)))  #138 (line in Coconut source)


#: defaultRuleDirectory :: Rules ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_files_q)  #137 (line in Coconut source)


defaultRuleDirectory: Rules[Unit] = ((seqM)((seqM)((seqM)((seqM)((seqM)(  #143 (line in Coconut source)
    _query_rule(  #144 (line in Coconut source)
        DoesFileExistQ, DoesFileExistQ, (lambda key: _os.path.isfile(key.path)), _shown),  #145 (line in Coconut source)
    _query_rule(  #147 (line in Coconut source)
        DoesDirectoryExistQ,  #148 (line in Coconut source)
        DoesDirectoryExistQ,  #149 (line in Coconut source)
        (lambda key: _os.path.isdir(key.path)),  #150 (line in Coconut source)
        _shown)),  #151 (line in Coconut source)
    _query_rule(GetEnvQ, GetEnvQ, (lambda key: _environment(key.name)), _hashed)),  #153 (line in Coconut source)
    _query_rule(  #154 (line in Coconut source)
        GetDirectoryContentsQ,  #155 (line in Coconut source)
        GetDirectoryContentsQ,  #156 (line in Coconut source)
        (lambda key: _contents(key.path)),  #157 (line in Coconut source)
        _hashed)),  #158 (line in Coconut source)
    _query_rule(  #160 (line in Coconut source)
        GetDirectoryFilesQ,  #161 (line in Coconut source)
        _get_files_q,  #162 (line in Coconut source)
        (lambda key: _files(key.path, "", walk(key.patterns)[1])),  #163 (line in Coconut source)
        _hashed)),  #164 (line in Coconut source)
    _query_rule(  #166 (line in Coconut source)
        GetDirectoryDirsQ, GetDirectoryDirsQ, (lambda key: _directories(key.path)), _hashed)))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _environment(name: str) -> Maybe[str]:  #172 (line in Coconut source)
    if name in _os.environ:  #173 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_os.environ[name])  #173 (line in Coconut source)
    return nothing  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment)  #172 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def doesFileExist(path: str) -> Action[bool]:  #177 (line in Coconut source)
    """
    doesFileExist :: FilePath -> Action Bool
    -- runs the rule again if that changes (as do the ones below). Don't use
    --  these for files that the build makes.
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(apply1)(DoesFileExistQ(toStandard(path)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesFileExist)  #177 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def doesDirectoryExist(path: str) -> Action[bool]:  #186 (line in Coconut source)
    """
    doesDirectoryExist :: FilePath -> Action Bool
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(apply1)(DoesDirectoryExistQ(toStandard(path)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesDirectoryExist)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def getEnv(name: str) -> Action[Maybe[str]]:  #193 (line in Coconut source)
    """
    getEnv :: String -> Action (Maybe String)
    -- an environment variable
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(apply1)(GetEnvQ(name))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEnv)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def getEnvWithDefault(default: str, name: str) -> Action[str]:  #201 (line in Coconut source)
    """
    getEnvWithDefault :: String -> String -> Action String
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(getEnv(name).__fmap__)(_coconut_partial(maybe, default, ident))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEnvWithDefault)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def getEnvError(name: str) -> Action[str]:  #208 (line in Coconut source)
    """
    getEnvError :: String -> Action String
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(getEnv(name).__fmap__)(lambda value: (  #212 (line in Coconut source)
        value.x  #213 (line in Coconut source)
        if (isinstance)(value, Just)  #214 (line in Coconut source)
        else error(f"getEnvError: Environment variable {name} is undefined")))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEnvError)  #208 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def getDirectoryContents(path: str) -> Action[T.List[str]]:  #219 (line in Coconut source)
    """
    getDirectoryContents :: FilePath -> Action [FilePath]
    -- everything in a directory, sorted
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(apply1)(GetDirectoryContentsQ(path))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDirectoryContents)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def getDirectoryFiles(path: str, patterns: _coconut.typing.Sequence[FilePattern]) -> Action[T.List[str]]:  #227 (line in Coconut source)
    """
    getDirectoryFiles :: FilePath -> [FilePattern] -> Action [FilePath]
    -- the files under path that match any of patterns, relative to it
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(apply1)(GetDirectoryFilesQ(path, tuple(patterns)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDirectoryFiles)  #227 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def getDirectoryDirs(path: str) -> Action[T.List[str]]:  #235 (line in Coconut source)
    """
    getDirectoryDirs :: FilePath -> Action [FilePath]
    -- the directories in a directory
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(apply1)(GetDirectoryDirsQ(path))  #240 (line in Coconut source)


# Removing files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDirectoryDirs)  #235 (line in Coconut source)


def _remove_directory(path: str) -> None:  #246 (line in Coconut source)
    _shutil.rmtree(path) if not _os.path.islink(path) else _os.remove(path)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_directory)  #246 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _remove_item(path: str) -> None:  #250 (line in Coconut source)
    if _os.path.isdir(path):  #252 (line in Coconut source)
        return _coconut_tail_call_of(_remove_directory)(path)  #251 (line in Coconut source)
    if _os.path.lexists(path):  #254 (line in Coconut source)
        return _coconut_tail_call_of(_os.remove)(path)  #253 (line in Coconut source)
    return None  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_item)  #250 (line in Coconut source)


def _remove(directory: str, found: Walk) -> None:  #259 (line in Coconut source)
    files, directories = _step(directory, found)  #260 (line in Coconut source)
    consume(map(lambda name: _remove_item(_os.path.join(directory, name)), files))  #261 (line in Coconut source)
    consume(  #262 (line in Coconut source)
        (_remove(path, rest) for name, rest in directories if name not in files  #263 (line in Coconut source)
        for path in [_os.path.join(directory, name),] if _os.path.isdir(path)))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #259 (line in Coconut source)


def _remove_files(directory: str, patterns: _coconut.typing.Iterable[FilePattern]) -> (_coconut.typing.Tuple[()]):  #268 (line in Coconut source)
    if _os.path.isdir(directory):  #269 (line in Coconut source)
        everything, found = walk(patterns)  #270 (line in Coconut source)
        _remove_directory(directory) if everything else _remove(directory, found)  #271 (line in Coconut source)
    return ()  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_files)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def removeFiles(directory: str, patterns: _coconut.typing.Sequence[FilePattern]) -> IO[Unit]:  #275 (line in Coconut source)
    """
    removeFiles :: FilePath -> [FilePattern] -> IO ()
    -- removes the files (and whole directories) under directory that match
    --  any of patterns: removeFiles("output", ["**"]) removes directory itself
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _remove_files(directory, patterns))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeFiles)  #275 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def removeFilesAfter(directory: str, patterns: _coconut.typing.Sequence[FilePattern]) -> Action[Unit]:  #284 (line in Coconut source)
    """
    removeFilesAfter :: FilePath -> [FilePattern] -> Action ()
    -- removes files once the build has finished, for a rule that cleans up
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(putWhen(Verbose(), f"Will remove {' '.join(patterns)} from {directory}"), runAfter(  #289 (line in Coconut source)
        removeFiles(directory, patterns)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeFilesAfter)  #284 (line in Coconut source)


__all__ = [  #294 (line in Coconut source)
    "DoesFileExistQ",  #295 (line in Coconut source)
    "DoesDirectoryExistQ",  #296 (line in Coconut source)
    "GetEnvQ",  #297 (line in Coconut source)
    "GetDirectoryContentsQ",  #298 (line in Coconut source)
    "GetDirectoryFilesQ",  #299 (line in Coconut source)
    "GetDirectoryDirsQ",  #300 (line in Coconut source)
    "getDirectoryFilesIO",  #301 (line in Coconut source)
    "defaultRuleDirectory",  #302 (line in Coconut source)
    "doesFileExist",  #303 (line in Coconut source)
    "doesDirectoryExist",  #304 (line in Coconut source)
    "getEnv",  #305 (line in Coconut source)
    "getEnvWithDefault",  #306 (line in Coconut source)
    "getEnvError",  #307 (line in Coconut source)
    "getDirectoryContents",  #308 (line in Coconut source)
    "getDirectoryFiles",  #309 (line in Coconut source)
    "getDirectoryDirs",  #310 (line in Coconut source)
    "removeFiles",  #311 (line in Coconut source)
    "removeFilesAfter"]  #312 (line in Coconut source)
