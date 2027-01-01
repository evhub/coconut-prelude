#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc710ec91

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Run: running a build.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import os as _os  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import putStr  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.io import writeFile  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.Control.Monad import when  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #16 (line in Coconut source)
from prelude.Control.Exception import finally_  #17 (line in Coconut source)
from prelude.Control.Exception import throwIO  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import closeInternalState  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import createInternalState  #18 (line in Coconut source)
from prelude.Data.IORef import IORef  #23 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import newIORef  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #23 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #23 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintCurrentDirectory  #24 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackFinished  #24 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import producesCheck  #24 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BinaryOp  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Database  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Entry  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Env  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Failed  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Global  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Loaded  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Local  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Missing  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Ready  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Result  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Running  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import SRules  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Status  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Trace  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import _last_result  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import flattenDepends  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import mergeLocals  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import runRules  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import shakeException  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import showKey  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import statusOf  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import ShakeException  #54 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorComplexRecursion  #54 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorStructured  #54 (line in Coconut source)
from prelude.Development.Shake.Internal.History import kindName  #59 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import runAction  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Diagnostic  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Info  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Progress  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeAbbreviationsApply  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import Pool  #70 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolStart  #70 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import addPool  #70 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import runPool  #70 (line in Coconut source)
from prelude.Development.Shake.Internal.Profile import writeProfile  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Default import defaultRules  #72 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getDirectoryFilesIO  #73 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import FileQ  #74 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import Record  #75 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import closeStorage  #75 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import openStorage  #75 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import writeRecord  #75 (line in Coconut source)
from prelude.GHC.Conc import getNumProcessors  #81 (line in Coconut source)
from prelude.System.Directory import getCurrentDirectory  #82 (line in Coconut source)
from prelude.System.Time.Extra import offsetTime  #83 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  #83 (line in Coconut source)


class RunState(_coconut.NamedTuple("RunState", [("opts", 'ShakeOptions'), ("rules", 'SRules'), ("database", 'Database'), ("directory", 'str')])):  #86 (line in Coconut source)
    """An open database, and the rules for it."""  #87 (line in Coconut source)


    # The records with these numbers aren't of rules: they say which build was the
    #  last, and what its actions needed.


    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('opts', 'rules', 'database', 'directory')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        opts: ShakeOptions  #86 (line in Coconut source)
        rules: SRules  #86 (line in Coconut source)
        database: Database  #86 (line in Coconut source)
        directory: str  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, rules, database, directory,) = _coconut.data_field_getters(4)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'rules', 'database', 'directory'))  #86 (line in Coconut source)

class _StepQ(_coconut.collections.namedtuple("_StepQ", ())):  #94 (line in Coconut source)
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



class _RootQ(_coconut.collections.namedtuple("_RootQ", ())):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ()  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)

    def __show__(self) -> str:  #98 (line in Coconut source)
        return "Root"  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

_step_number = 0  #101 (line in Coconut source)
_root_number = 1  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def openState(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[RunState]:  #105 (line in Coconut source)
    """
    open :: Cleanup -> ShakeOptions -> Rules () -> IO RunState
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_with_threads(opts), (lambda set_opts: (bind)(runRules(set_opts, (bind)(rules, (lambda _: defaultRules))),  #109 (line in Coconut source)
        (lambda found: (bind)(_open_database(set_opts, found),  #110 (line in Coconut source)
            (lambda database: (fmap)(  #111 (line in Coconut source)
                lambda directory: RunState(set_opts, found, database, directory), getCurrentDirectory)))))))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openState)  #105 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _with_threads(opts: ShakeOptions) -> IO[ShakeOptions]:  #118 (line in Coconut source)
    if opts.shakeThreads:  #119 (line in Coconut source)
        return _coconut_tail_call_of(pure)(opts)  #119 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda threads: opts._replace(shakeThreads=threads), getNumProcessors)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_threads)  #118 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _open_database(opts: ShakeOptions, rules: SRules) -> IO[Database]:  #124 (line in Coconut source)
    _coconut_where_kinds_0 = {  #136 (line in Coconut source)
        "$step": (_StepQ, BinaryOp(lambda _: b"", lambda _: _StepQ())),  #137 (line in Coconut source)
        "$root": (_RootQ, BinaryOp(lambda _: b"", lambda _: _RootQ())), **{  #138 (line in Coconut source)
            kindName(tp, rule): (tp, rule.binary)  #140 (line in Coconut source)
            for tp, rule in rules.builtinRules.items()}}  #141 (line in Coconut source)


    return _coconut_tail_call_of((bind))(openStorage(opts.shakeFiles, None if opts.shakeVersionIgnore else opts.shakeVersion, list(_coconut_where_kinds_0)),  #125 (line in Coconut source)
        (lambda storage:  #126 (line in Coconut source)
        (seqM)((  #130 (line in Coconut source)
            opts.shakeOutput(Info(), storage.note)  #127 (line in Coconut source)
            if storage.note and opts.shakeVerbosity >= Info()  #128 (line in Coconut source)
            else pure(())),  #129 (line in Coconut source)
        _load(  #130 (line in Coconut source)
            {tp: storage.kinds.index(kind) for kind, (tp, _) in _coconut_where_kinds_0.items()},  #131 (line in Coconut source)
            {storage.kinds.index(kind): binary for kind, (_, binary) in _coconut_where_kinds_0.items()},  #132 (line in Coconut source)
            storage))))  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_database)  #124 (line in Coconut source)


def _decoded(binaries: T.Dict[int, BinaryOp], record: Record) -> _coconut.typing.Iterable[T.Any]:  #146 (line in Coconut source)
    # (nothing, for a kind of rule that isn't there any more, or whose keys were different)
    _coconut_case_match_to_0 = safe_call(binaries[record.kind].getOp, record.encoded) if record.kind in binaries else None  #148 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #149 (line in Coconut source)
        key = _coconut.unmatched  #149 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #149 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('result', 'error'))  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #149 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.getattr(_coconut_case_match_to_0, 'result', _coconut_sentinel)  #149 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.getattr(_coconut_case_match_to_0, 'error', _coconut_sentinel)  #149 (line in Coconut source)
            if (_coconut_match_temp_1 is not _coconut_sentinel) and (_coconut_match_temp_2 is not _coconut_sentinel) and (_coconut_match_temp_2 is None):  #149 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1  #149 (line in Coconut source)
                _coconut_case_match_check_0 = True  #149 (line in Coconut source)
    if _coconut_case_match_check_0:  #149 (line in Coconut source)
        key = _coconut_match_set_name_key  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
        return [key,]  #149 (line in Coconut source)
    return []  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _load(  #153 (line in Coconut source)
    kinds: T.Dict[type, int],  #154 (line in Coconut source)
    binaries: T.Dict[int, BinaryOp],  #155 (line in Coconut source)
    storage: T.Any  #156 (line in Coconut source)
    ) -> IO[Database]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _load_database(kinds, binaries, storage))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _load_database(  #161 (line in Coconut source)
    kinds: T.Dict[type, int],  #162 (line in Coconut source)
    binaries: T.Dict[int, BinaryOp],  #163 (line in Coconut source)
    storage: T.Any  #164 (line in Coconut source)
    ) -> Database:  #165 (line in Coconut source)
    keys = {r.key: key for r in storage.records for key in _decoded(binaries, r)}  #166 (line in Coconut source)
    # (if a key has been given two numbers, the later one counts)
    number = {key: n for n, key in keys.items()}  #168 (line in Coconut source)
    entries = {  #169 (line in Coconut source)
        key: Entry(n, key, unIO(newIORef(Missing()))) for key, n in number.items()}  #170 (line in Coconut source)
    known = {n: entries[key] for n, key in keys.items()}  #172 (line in Coconut source)
    consume(  #173 (line in Coconut source)
        (unIO(writeIORef(known[r.key].status, Loaded(_loaded(r, known))))  #174 (line in Coconut source)
        for r in storage.records if r.key in known and all(  #175 (line in Coconut source)
            (n in known for group in r.depends for n in group))))  #176 (line in Coconut source)
    return _coconut_tail_call_of(Database)(  #179 (line in Coconut source)
        entries, iter(count(max(keys, default=_root_number) + 1)), kinds, storage)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_database)  #161 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _loaded(r: Record, known: T.Dict[int, Entry]) -> Result:  #184 (line in Coconut source)
    return _coconut_tail_call_of(Result)(  #184 (line in Coconut source)
        None,  #185 (line in Coconut source)
        r.store,  #186 (line in Coconut source)
        r.built,  #187 (line in Coconut source)
        r.changed,  #188 (line in Coconut source)
        tuple((tuple((known[n] for n in group)) for group in r.depends)),  #189 (line in Coconut source)
        r.execution,  #190 (line in Coconut source)
        tuple((Trace(*trace) for trace in r.traces)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loaded)  #184 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def closeState(state: RunState) -> IO[Unit]:  #195 (line in Coconut source)
    return _coconut_tail_call_of(closeStorage)(state.database.storage)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeState)  #195 (line in Coconut source)


def _entries(state: RunState) -> T.List[Entry]:  #198 (line in Coconut source)
    return [  #199 (line in Coconut source)
        entry  #200 (line in Coconut source)
        for entry in list(state.database.entries.values())  #201 (line in Coconut source)
        if not (_coconut.isinstance)(entry.key, (_StepQ, _RootQ))]  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #198 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _reset(status: Status) -> Status:  #206 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #208 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(Ready)(status))[0]  #208 (line in Coconut source)
            return Loaded(result)  #208 (line in Coconut source)
        if (_coconut.isinstance(status, Failed) or _coconut.isinstance(status, Running)):  #209 (line in Coconut source)
            before = _coconut_sentinel  #209 (line in Coconut source)
            return (Missing() if before is None else Loaded(before))  #210 (line in Coconut source)
        return status  #212 (line in Coconut source)


else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('0 status', {"status": 'Status', "return": 'Status'})  #206 (line in Coconut source)
    def _reset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_0:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Ready if TYPE_CHECKING or _coconut_type(Ready) is _coconut_type else _coconut_checkable(Ready)):  #208 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_4[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_0 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #208 (line in Coconut source)
                        _coconut_match_check_0 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Ready, 'Ready', 1, ())  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)
                result = _coconut_match_set_name_result  #208 (line in Coconut source)

                return _coconut_tail_call_of(Loaded)(result)  #208 (line in Coconut source)

        if not _coconut_match_check_0:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                _coconut_match_check_0 = False  #209 (line in Coconut source)
                if not _coconut_match_check_0:  #209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Failed if TYPE_CHECKING or _coconut_type(Failed) is _coconut_type else _coconut_checkable(Failed)):  #209 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #209 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_6[1]  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
                    if _coconut_match_check_0:  #209 (line in Coconut source)
                        before = _coconut_match_set_name_before  #209 (line in Coconut source)

                if not _coconut_match_check_0:  #209 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5  #209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Running if TYPE_CHECKING or _coconut_type(Running) is _coconut_type else _coconut_checkable(Running)):  #209 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Running, 'Running', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #209 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_8[1]  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
                    if _coconut_match_check_0:  #209 (line in Coconut source)
                        before = _coconut_match_set_name_before  #209 (line in Coconut source)

            if _coconut_match_check_0:  #209 (line in Coconut source)

                if before is None:  #210 (line in Coconut source)
                    return _coconut_tail_call_of(Missing)()  #210 (line in Coconut source)
                return _coconut_tail_call_of(Loaded)(before)  #210 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #212 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_9  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                status = _coconut_match_set_name_status  #212 (line in Coconut source)

                return status  #212 (line in Coconut source)



        if not _coconut_match_check_0:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reset', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #206 (line in Coconut source)




@_coconut_tco  #215 (line in Coconut source)
def resetState(state: RunState) -> IO[Unit]:  #215 (line in Coconut source)
    """
    reset :: RunState -> IO ()
    -- goes on from what's in memory, rather than loading it again
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #220 (line in Coconut source)
        lambda: (lambda _: ())(  #223 (line in Coconut source)
        consume(  #220 (line in Coconut source)
        (unIO(atomicModifyIORef(entry.status, lambda status: (_reset(status), ())))  #221 (line in Coconut source)
        for entry in _entries(state)))))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetState)  #215 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _next_step(database: Database) -> IO[int]:  #226 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: ((lambda entry: 1 if entry is None else (  #227 (line in Coconut source)
        (maybe)(1, lambda result: result.built + 1, _last_result(statusOf(entry)))))(  #228 (line in Coconut source)
        database.entries.get(_StepQ())))),  #227 (line in Coconut source)
        (lambda step: (fmap)(lambda _: step, _record_special(database, _StepQ(), _step_number, step, (), ()))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_step)  #226 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _record_special(  #232 (line in Coconut source)
    database: Database,  #233 (line in Coconut source)
    key: T.Any,  #234 (line in Coconut source)
    number: int,  #235 (line in Coconut source)
    step: int,  #236 (line in Coconut source)
    depends: T.Any,  #237 (line in Coconut source)
    traces: T.Tuple[Trace, ...]  #238 (line in Coconut source)
    ) -> IO[Unit]:  #239 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(newIORef(Ready(Result((), b"", step, step, depends, 0.0, traces))), (lambda status: IO(  #240 (line in Coconut source)
        lambda: database.entries.update({key: Entry(number, key, status)})))),  #241 (line in Coconut source)
        writeRecord(database.storage, Record(  #242 (line in Coconut source)
        number,  #243 (line in Coconut source)
        database.kinds[type(key)],  #244 (line in Coconut source)
        b"",  #245 (line in Coconut source)
        b"",  #246 (line in Coconut source)
        step,  #247 (line in Coconut source)
        step,  #248 (line in Coconut source)
        0.0,  #249 (line in Coconut source)
        tuple((tuple([_coconut_obj.number for _coconut_obj in group]) for group in depends)),  #250 (line in Coconut source)
        tuple(((t.traceMessage, t.traceStart, t.traceEnd) for t in traces)))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_special)  #232 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def progressOf(state: RunState, step: int, failure: Maybe[str]) -> Progress:  #255 (line in Coconut source)
    """
    progress :: Database -> Step -> IO Progress
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: Progress.__mappend__, 2: Progress(failure)}, 3, ())))(  #259 (line in Coconut source)
        (map)(_coconut_base_compose(statusOf, (_coconut_partial(_progress_of, step), 0, False)),  #261 (line in Coconut source)
        _entries(state)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progressOf)  #255 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _progress_of(step: int, status: Status) -> Progress:  #266 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Loaded, 'Loaded', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #268 (line in Coconut source)
            _coconut_case_result_0 = _coconut.data_fields_tuple(_coconut.fields_of(Ready)(status))[0]  #268 (line in Coconut source)
            if _coconut_case_result_0.built == step:  #268 (line in Coconut source)
                return Progress(  #268 (line in Coconut source)
                    countBuilt=1, timeBuilt=_coconut_case_result_0.execution)  #269 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #271 (line in Coconut source)
            _coconut_case_result_1 = _coconut.data_fields_tuple(_coconut.fields_of(Ready)(status))[0]  #271 (line in Coconut source)
            return Progress(countSkipped=1, timeSkipped=_coconut_case_result_1.execution)  #271 (line in Coconut source)
        if _coconut.isinstance(status, Loaded):  #272 (line in Coconut source)
            _coconut_case_result_2 = _coconut.data_fields_tuple(_coconut.fields_of(Loaded)(status))[0]  #272 (line in Coconut source)
            return Progress(countUnknown=1, timeUnknown=_coconut_case_result_2.execution)  #272 (line in Coconut source)
        if _coconut.isinstance(status, Running) and _coconut.bool():  #273 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Running)(status))[1]  #273 (line in Coconut source)
            assert _coconut_case_item_0 is None  #273 (line in Coconut source)
            return Progress(countTodo=1, timeTodo=(0.0, 1))  #273 (line in Coconut source)
        if _coconut.isinstance(status, Running):  #274 (line in Coconut source)
            before = _coconut_sentinel  #274 (line in Coconut source)
            return Progress(countTodo=1, timeTodo=(before.execution, 0))  #274 (line in Coconut source)
        return Progress()  #275 (line in Coconut source)


# Running:


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('2 step, status', {"step": 'int', "status": 'Status', "return": 'Progress'})  #266 (line in Coconut source)
    def _progress_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        if not TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_temp_11 = _coconut_sentinel  #266 (line in Coconut source)
        if not _coconut_match_check_1:  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("step" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Ready if TYPE_CHECKING or _coconut_type(Ready) is _coconut_type else _coconut_checkable(Ready)):  #268 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_12, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_10[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_1 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #268 (line in Coconut source)
                        _coconut_match_check_1 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Ready, 'Ready', 1, ())  #268 (line in Coconut source)
            if _coconut_match_check_1:  #268 (line in Coconut source)
                step = _coconut_match_set_name_step  #268 (line in Coconut source)
                result = _coconut_match_set_name_result  #268 (line in Coconut source)
                if result.built == step:  #268 (line in Coconut source)

                    return _coconut_tail_call_of(Progress)(  #268 (line in Coconut source)
                        countBuilt=1, timeBuilt=result.execution)  #269 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_1 = False  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            if _coconut_match_args_len == 2:  #271 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #271 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, Ready if TYPE_CHECKING or _coconut_type(Ready) is _coconut_type else _coconut_checkable(Ready))):  #271 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Ready, 'Ready', 1) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_14[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_1 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #271 (line in Coconut source)
                        _coconut_match_check_1 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Ready, 'Ready', 1, ())  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)
                result = _coconut_match_set_name_result  #271 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countSkipped=1, timeSkipped=result.execution)  #271 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            if _coconut_match_args_len == 2:  #272 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Loaded if TYPE_CHECKING or _coconut_type(Loaded) is _coconut_type else _coconut_checkable(Loaded)):  #272 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Loaded, 'Loaded', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_16[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_1 = True  #272 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #272 (line in Coconut source)
                        _coconut_match_check_1 = None  #272 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, Loaded, 'Loaded', 1, ())  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)
                result = _coconut_match_set_name_result  #272 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countUnknown=1, timeUnknown=result.execution)  #272 (line in Coconut source)

        if not _coconut_match_check_1:  #273 (line in Coconut source)
            if not TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Running if TYPE_CHECKING or _coconut_type(Running) is _coconut_type else _coconut_checkable(Running))) if _coconut_match_args_len == 2 else False  #273 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #273 (line in Coconut source)
                if _coconut_match_args_len == 2:  #273 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #273 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Running if TYPE_CHECKING or _coconut_type(Running) is _coconut_type else _coconut_checkable(Running))):  #273 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_17, Running, 'Running', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                        if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[1] is None):  #273 (line in Coconut source)
                            if not _coconut_match_kwargs:  #273 (line in Coconut source)
                                _coconut_match_check_1 = True  #273 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #273 (line in Coconut source)
                            _coconut_match_check_1 = None  #273 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_17, Running, 'Running', 2, ())  #273 (line in Coconut source)
                if _coconut_match_check_1:  #273 (line in Coconut source)

                    return _coconut_tail_call_of(Progress)(countTodo=1, timeTodo=(0.0, 1))  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #274 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #274 (line in Coconut source)
                if _coconut_match_args_len == 2:  #274 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #274 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, Running if TYPE_CHECKING or _coconut_type(Running) is _coconut_type else _coconut_checkable(Running))):  #274 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Running, 'Running', 2) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #274 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #274 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_19[1]  #274 (line in Coconut source)
                            if not _coconut_match_kwargs:  #274 (line in Coconut source)
                                _coconut_match_check_1 = True  #274 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #274 (line in Coconut source)
                            _coconut_match_check_1 = None  #274 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_18, Running, 'Running', 2, ())  #274 (line in Coconut source)
                if _coconut_match_check_1:  #274 (line in Coconut source)
                    before = _coconut_match_set_name_before  #274 (line in Coconut source)

                    return _coconut_tail_call_of(Progress)(countTodo=1, timeTodo=(before.execution, 0))  #274 (line in Coconut source)

        if not _coconut_match_check_1:  #275 (line in Coconut source)
            if _coconut_match_args_len == 2:  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)

                return _coconut_tail_call_of(Progress)()  #275 (line in Coconut source)






        if not _coconut_match_check_1:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _progress_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #266 (line in Coconut source)




if TYPE_CHECKING:  #281 (line in Coconut source)
    _Output = _coconut.TypeAliasType("_Output", '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    _Output = _coconut_type_alias('_Output', '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]', _coconut.globals())  #281 (line in Coconut source)



@_coconut_tco  #284 (line in Coconut source)
def _locked_output(opts: ShakeOptions) -> IO[_Output]:  #284 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda lock: lambda level, msg: (  #285 (line in Coconut source)
        withMVar(lock, lambda _: opts.shakeOutput(level, shakeAbbreviationsApply(opts, msg)))),  #286 (line in Coconut source)
        newMVar(()))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_locked_output)  #284 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _diagnostic(opts: ShakeOptions, output: _Output, msg: _coconut.typing.Callable[[], str]) -> IO[Unit]:  #290 (line in Coconut source)
    if opts.shakeVerbosity >= Diagnostic():  #292 (line in Coconut source)
        return _coconut_tail_call_of(output)(Diagnostic(), f"% {msg()}")  #291 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diagnostic)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def runState(  #297 (line in Coconut source)
    state: RunState,  #298 (line in Coconut source)
    one_shot: bool,  #299 (line in Coconut source)
    actions: T.List[Action[T.Any]]  #300 (line in Coconut source)
    ) -> IO[T.List[IO[T.Any]]]:  #301 (line in Coconut source)
    """
    run :: RunState -> Bool -> [Action ()] -> IO [IO ()]
    -- runs the rules' actions and these, and gives what's left to do once the
    --  database is closed
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_locked_output(state.opts),  #307 (line in Coconut source)
        (lambda output: (bind)(createInternalState, (lambda cleanup:  #308 (line in Coconut source)
            ((finally_)(  #310 (line in Coconut source)
            _run(state, one_shot, actions, output, cleanup),  #309 (line in Coconut source)
            closeInternalState(cleanup)))))))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #297 (line in Coconut source)


@do  #315 (line in Coconut source)
@_coconut_lazy_annotated  #316 (line in Coconut source)
async def _run(  #316 (line in Coconut source)
    state: RunState,  #317 (line in Coconut source)
    one_shot: bool,  #318 (line in Coconut source)
    actions: T.List[Action[T.Any]],  #319 (line in Coconut source)
    output: _Output,  #320 (line in Coconut source)
    cleanup: InternalState  #321 (line in Coconut source)
    ) -> IO[T.List[IO[T.Any]]]:  #322 (line in Coconut source)
    opts = state.opts  #323 (line in Coconut source)
    time = await offsetTime  #324 (line in Coconut source)
    failure: IORef[Maybe[(_coconut.typing.Tuple[str, BaseException])]] = await newIORef(nothing)  #325 (line in Coconut source)
    after = await newIORef(())  #326 (line in Coconut source)
    absent = await newIORef(())  #327 (line in Coconut source)
    locals_ = await newIORef(())  #328 (line in Coconut source)
    step = await _next_step(state.database)  #329 (line in Coconut source)
    progress = (fmap)(  #330 (line in Coconut source)
        lambda failed: progressOf(state, step, (fmap)(_coconut.operator.itemgetter((0)), failed)),  #331 (line in Coconut source)
        readIORef(failure))  #330 (line in Coconut source)
    await _in_directory(state, "When running")  #333 (line in Coconut source)
    watch = await _watch(opts.shakeLintWatch)  #334 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    def _coconut_lambda_0(pool: Pool):  #335 (line in Coconut source)
        return _coconut_tail_call_of(Global)(  #335 (line in Coconut source)
            opts,  #336 (line in Coconut source)
            state.database,  #337 (line in Coconut source)
            pool,  #338 (line in Coconut source)
            state.rules,  #339 (line in Coconut source)
            output,  #340 (line in Coconut source)
            _coconut_partial(_diagnostic, opts, output),  #341 (line in Coconut source)
            lambda: unIO(time),  #342 (line in Coconut source)
            _coconut_partial(_after_rule, state, watch),  #343 (line in Coconut source)
            after,  #344 (line in Coconut source)
            absent,  #345 (line in Coconut source)
            cleanup,  #346 (line in Coconut source)
            progress,  #347 (line in Coconut source)
            step,  #348 (line in Coconut source)
            one_shot)  #349 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Pool": lambda: Pool})  #335 (line in Coconut source)



    shared = (_coconut_lambda_0)  #335 (line in Coconut source)
    roots = [*state.rules.actions, *actions]  #351 (line in Coconut source)
    await _timing(opts, output, "Running rules", withAsync(  #352 (line in Coconut source)
        opts.shakeProgress(progress),  #353 (line in Coconut source)
        lambda _: runPool(  #354 (line in Coconut source)
            opts.shakeThreads, lambda pool: _start_all(shared(pool), roots, failure, locals_))))  #355 (line in Coconut source)
    if TYPE_CHECKING:  #358 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(throwIO(exc)) for [_coconut_wildcard, exc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #358 (line in Coconut source)
    else:  #358 (line in Coconut source)
        @_coconut_tco  #358 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #358 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut.unmatched  #358 (line in Coconut source)
                exc = _coconut.unmatched  #358 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #358 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, exc))', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #358 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #358 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, exc))', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_match_temp_20[1]  #358 (line in Coconut source)
            if _coconut_match_kwargs:  #358 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, exc))', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #358 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #358 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, exc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #358 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(exc)  #358 (line in Coconut source)

    await maybe(pure(()), (((lambda _coconut_lambda_arg_0: ([(throwIO(exc)) for [_coconut_wildcard, exc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), await readIORef(failure))  #358 (line in Coconut source)
    await _check_finished(state)  #359 (line in Coconut source)
    if not roots and opts.shakeVerbosity >= Info():  #360 (line in Coconut source)
        await output(Info(), "Warning: No want/action statements, nothing to do")  #361 (line in Coconut source)
    end = await time  #362 (line in Coconut source)
    done = mergeLocals(Local(), await readIORef(locals_))  #363 (line in Coconut source)
    await _record_special(  #364 (line in Coconut source)
        state.database,  #365 (line in Coconut source)
        _RootQ(),  #366 (line in Coconut source)
        _root_number,  #367 (line in Coconut source)
        step,  #368 (line in Coconut source)
        flattenDepends(done.depends),  #369 (line in Coconut source)
        (*done.traces, Trace("", end, end)))  #370 (line in Coconut source)
    if (isinstance)(opts.shakeLint, Just):  #372 (line in Coconut source)
        await _timing(  #373 (line in Coconut source)
            opts, output, "Lint checking", _lint(state, await readIORef(absent)))  #374 (line in Coconut source)
        await when(  #376 (line in Coconut source)
            opts.shakeVerbosity >= Verbose(),  #377 (line in Coconut source)
            output(Verbose(), "Lint checking succeeded"))  #378 (line in Coconut source)
    await mapM_((lambda path:  #380 (line in Coconut source)
        ((seqM)(  #382 (line in Coconut source)
        ((when_at)(output(Info(), f"Writing report to {path}"), (Info(), opts))),  #381 (line in Coconut source)
        profileState(state, path))))  #382 (line in Coconut source)
        , opts.shakeReport)  #383 (line in Coconut source)
    await mapM_((lambda path:  #384 (line in Coconut source)
        ((seqM)(  #386 (line in Coconut source)
        ((when_at)(output(Info(), f"Writing live list to {path}"), (Info(), opts))),  #385 (line in Coconut source)
        _write_live(path, liveFiles(state)))))  #386 (line in Coconut source)
        , opts.shakeLiveFiles)  #387 (line in Coconut source)
    return pure(list(await readIORef(after)))  #388 (line in Coconut source)



if TYPE_CHECKING:  #391 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    def when_at(io: IO[Unit], at: (_coconut.typing.Tuple[Verbosity, ShakeOptions])) -> IO[Unit]:  #391 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #391 (line in Coconut source)
            if _coconut.isinstance(at, _coconut.tuple) and _coconut.len(at) == 2:  #391 (line in Coconut source)
                pass  #391 (line in Coconut source)
            else:  #391 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(at, at if not _coconut.isinstance(at, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #391 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #393 (line in Coconut source)
        if _coconut.isinstance(at, _coconut.abc.Sequence) and _coconut.len(at) == 2:  #393 (line in Coconut source)
            level = at[0]  # pyright: ignore[reportGeneralTypeIssues]  #393 (line in Coconut source)
            opts = at[1]  # pyright: ignore[reportGeneralTypeIssues]  #393 (line in Coconut source)
            return when(opts.shakeVerbosity >= level, io)  #393 (line in Coconut source)


        raise _coconut.NotImplementedError  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    @_coconut_match_params('2 io, at', {"io": 'IO[Unit]', "at": '(_coconut.typing.Tuple[Verbosity, ShakeOptions])', "return": 'IO[Unit]'})  #391 (line in Coconut source)
    def when_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #391 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #391 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
        if not _coconut_match_check_2:  #393 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("io" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #393 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #393 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_21[0]  #393 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_21[1]  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_2 = True  #393 (line in Coconut source)
            if _coconut_match_check_2:  #393 (line in Coconut source)
                io = _coconut_match_set_name_io  #393 (line in Coconut source)
                level = _coconut_match_set_name_level  #393 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #393 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #393 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(io, (level, opts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)

                return _coconut_tail_call_of(when)(opts.shakeVerbosity >= level, io)  #393 (line in Coconut source)



        if _coconut_match_check_2 is False:  #391 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def when_at', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def _timing(opts: ShakeOptions, output: _Output, what: str, io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #396 (line in Coconut source)
    if opts.shakeTimings and opts.shakeVerbosity >= Info():  #403 (line in Coconut source)
        return _coconut_tail_call_of((bind))(offsetTime, (lambda time: (bind)(io,  #397 (line in Coconut source)
                (lambda x: (bind)(time,  #398 (line in Coconut source)
                    (lambda seconds:  #399 (line in Coconut source)
                    (fmap)(lambda _: x,  #401 (line in Coconut source)
                    output(  #399 (line in Coconut source)
                        Info(), f"{what} took {showDuration(seconds)}"))))))))  #400 (line in Coconut source)
    return io  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timing)  #396 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _in_directory(state: RunState, when_: str) -> IO[Unit]:  #408 (line in Coconut source)
    if (isinstance)(state.opts.shakeLint, Just):  #410 (line in Coconut source)
        return _coconut_tail_call_of(lintCurrentDirectory)(state.directory, when_)  #409 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_directory)  #408 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _after_rule(state: RunState, watch: _coconut.typing.Callable[[str], IO[Unit]], key: T.Any) -> Action[Unit]:  #415 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(producesCheck, ((seqM)(  #416 (line in Coconut source)
        liftAction(_in_directory(state, showKey(key))), lintTrackFinished) if  #417 (line in Coconut source)
        (isinstance)(state.opts.shakeLint, Just)  #418 (line in Coconut source)
        else pure(()))),  #419 (line in Coconut source)
        (liftAction(watch(showKey(key))) if state.opts.shakeLintWatch else pure(())))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_rule)  #415 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def _start_all(  #423 (line in Coconut source)
    shared: Global,  #424 (line in Coconut source)
    roots: T.List[Action[T.Any]],  #425 (line in Coconut source)
    failure: IORef[T.Any],  #426 (line in Coconut source)
    locals_: IORef[T.Tuple[Local, ...]]  #427 (line in Coconut source)
    ) -> IO[Unit]:  #428 (line in Coconut source)
    if roots:  #436 (line in Coconut source)
        return _coconut_tail_call_of(mapM_)(lambda root: (bind)(newIORef(Local()), (lambda local: addPool(PoolStart, shared.pool, runAction(  #429 (line in Coconut source)
            Env(shared, None, 0, shared.opts.shakeVerbosity, nothing, local), root, _coconut_lambda_partial(either  #430 (line in Coconut source)
                , lambda exc: (bind)(shakeException(shared, None, exc), _coconut_partial(_fail, shared.opts, failure)),  #431 (line in Coconut source)
                lambda _: (bind)(readIORef(local),  #432 (line in Coconut source)
                    (lambda did: atomicModifyIORef(locals_, lambda others: ((*others, did), ()))))))))),  #433 (line in Coconut source)
            roots)  #436 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_all)  #423 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def _fail(opts: ShakeOptions, failure: IORef[T.Any], exc: ShakeException) -> IO[Unit]:  #439 (line in Coconut source)
    if opts.shakeStaunch:  #442 (line in Coconut source)
        return _coconut_tail_call_of(atomicModifyIORef)(failure, lambda first: (first if (isinstance)(first, Just) else Just((  #440 (line in Coconut source)
                shakeAbbreviationsApply(opts, exc.shakeExceptionTarget), exc)), ()))  #441 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(exc)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #439 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _check_finished(state: RunState) -> IO[Unit]:  #447 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: [showKey(entry.key) for entry in _entries(state) if (isinstance)(statusOf(entry), Running)]),  #448 (line in Coconut source)
        (lambda stuck: throwIO(errorComplexRecursion(stuck)) if stuck else pure(())))  #449 (line in Coconut source)


# Lint's checks at the end:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_finished)  #447 (line in Coconut source)


def _file_times(patterns: _coconut.typing.Sequence[str]) -> T.Dict[str, int]:  #456 (line in Coconut source)
    return {  #457 (line in Coconut source)
        path: _os.stat(path).st_mtime_ns  #458 (line in Coconut source)
        for path in unIO(getDirectoryFilesIO(".", patterns))}  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_times)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def _watch(patterns: _coconut.typing.Sequence[str]) -> IO[_coconut.typing.Callable[[str], IO[Unit]]]:  #463 (line in Coconut source)
    if patterns:  #470 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda before: lambda key: (bind)(IO(lambda: _file_times(patterns)),  #464 (line in Coconut source)
                (lambda now: pure(()) if now == before else throwIO(errorStructured(  #465 (line in Coconut source)
                    "Lint checking error - watched files have changed",  #466 (line in Coconut source)
                    [("When", Just(key)), *_file_changes(before, now)],  #467 (line in Coconut source)
                    "")))),  #468 (line in Coconut source)
            IO(lambda: _file_times(patterns)))  #464 (line in Coconut source)
    return _coconut_tail_call_of(pure)(lambda _: pure(()))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #463 (line in Coconut source)


def _file_changes(  #475 (line in Coconut source)
    before: T.Dict[str, int],  #476 (line in Coconut source)
    now: T.Dict[str, int]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Maybe[str]])]:  #477 (line in Coconut source)
    return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #479 (line in Coconut source)
        (lambda: [("Created", Just(path)) for path in now if path not in before],  #480 (line in Coconut source)
        lambda: [("Deleted", Just(path)) for path in before if path not in now],  #481 (line in Coconut source)
        lambda: [  #482 (line in Coconut source)
            ("Changed", Just(path))  #483 (line in Coconut source)
            for path in now  #484 (line in Coconut source)
            if path in before and before[path] != now[path]]))))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_changes)  #475 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def _lint(state: RunState, absent: T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]) -> IO[Unit]:  #490 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_in_directory(state, "After completion"), IO(  #491 (line in Coconut source)
        lambda: (_and_then)(_check_values(state), _check_absent(state, absent))))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #490 (line in Coconut source)


def _and_then(first: Unit, second: Unit) -> Unit:  #496 (line in Coconut source)
    return second  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #496 (line in Coconut source)


def _check_values(state: RunState) -> (_coconut.typing.Tuple[()]):  #499 (line in Coconut source)
    """Checks that everything still has the value that rules used."""  #500 (line in Coconut source)
    changed = [  #501 (line in Coconut source)
        (entry.key, status.result.value, now.x)  #502 (line in Coconut source)
        for entry in _entries(state) for status in [  #503 (line in Coconut source)
            statusOf(entry),] if  #504 (line in Coconut source)
        (isinstance)(status, Ready)  #505 (line in Coconut source)
        for now in [  #506 (line in Coconut source)
            unIO(  #507 (line in Coconut source)
                state.rules.builtinRules[type(entry.key)].lint(  #508 (line in Coconut source)
                    entry.key, status.result.value)),] if  #509 (line in Coconut source)
        (isinstance)(now, Just)]  #513 (line in Coconut source)
    if changed:  #515 (line in Coconut source)
        raise errorStructured(  #516 (line in Coconut source)
            "Lint checking error - "  #517 (line in Coconut source)
            + ("value has" if len(changed) == 1 else f"{len(changed)} values have")  #518 (line in Coconut source)
            + " changed since being depended upon",  #519 (line in Coconut source)
            [line for key, old, now in changed for line in (  #520 (line in Coconut source)
                ("Key", Just(showKey(key))), ("Old", Just(show(old))), ("New", Just(now)))],  #521 (line in Coconut source)
            "")  #523 (line in Coconut source)
    return ()  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_values)  #499 (line in Coconut source)


def _check_absent(state: RunState, absent: T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]) -> (_coconut.typing.Tuple[()]):  #528 (line in Coconut source)
    """Checks that nothing was written that has a rule, or that something needs."""  #529 (line in Coconut source)
    bad = [  #530 (line in Coconut source)
        (by, key) for by, key in dict.fromkeys(absent) if key in state.database.entries]  #531 (line in Coconut source)
    if bad:  #533 (line in Coconut source)
        raise errorStructured(  #534 (line in Coconut source)
            "Lint checking error - "  #535 (line in Coconut source)
            + (  #536 (line in Coconut source)
                "value did not have its"  #537 (line in Coconut source)
                if len(bad) == 1  #538 (line in Coconut source)
                else f"{len(bad)} values did not have their")  #539 (line in Coconut source)
            + " creation tracked", [  #541 (line in Coconut source)
                line  #543 (line in Coconut source)
                for by, key in bad  #544 (line in Coconut source)
                for line in (  #545 (line in Coconut source)
                    ("Rule", Just(showKey(by))), ("Created", Just(showKey(key))))],  #546 (line in Coconut source)
            "")  #549 (line in Coconut source)
    return ()  #551 (line in Coconut source)


# What can be found out about a build:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_absent)  #528 (line in Coconut source)


def liveFiles(state: RunState) -> T.List[str]:  #557 (line in Coconut source)
    """
    liveFiles :: Database -> IO [FilePath]
    -- every file that was needed
    """  #561 (line in Coconut source)
    return [  #562 (line in Coconut source)
        entry.key.path  #563 (line in Coconut source)
        for entry in _entries(state)  #564 (line in Coconut source)
        if (isinstance)(entry.key, FileQ) and (isinstance)(statusOf(entry), Ready)]  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liveFiles)  #557 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def _write_live(path: str, files: T.List[str]) -> IO[Unit]:  #569 (line in Coconut source)
    return _coconut_tail_call_of((putStr if path == "-" else _coconut_partial(writeFile, path)))("".join([f"{file}\n" for file in files]))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_live)  #569 (line in Coconut source)


def errorsOf(state: RunState) -> T.List[(_coconut.typing.Tuple[str, BaseException])]:  #573 (line in Coconut source)
    """
    errorsState :: RunState -> IO [(String, SomeException)]
    """  #576 (line in Coconut source)
    return [(showKey(entry.key), status.error) for entry in _entries(state) for status in [statusOf(entry),] if  #577 (line in Coconut source)
        (isinstance)(status, Failed)]  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorsOf)  #573 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def profileState(state: RunState, path: str) -> IO[Unit]:  #581 (line in Coconut source)
    """
    profileState :: RunState -> FilePath -> IO ()
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: {  #585 (line in Coconut source)
        entry: result.x  #586 (line in Coconut source)
        for entry in list(  #587 (line in Coconut source)
            state.database.entries.values()  #588 (line in Coconut source)
        ) if not (_coconut.isinstance)(entry.key, _StepQ)  #589 (line in Coconut source)
        for result in [_last_result(statusOf(entry)),] if (isinstance)(result, Just)}),  #590 (line in Coconut source)
        _coconut_partial(writeProfile, path))  #591 (line in Coconut source)


# What it's all for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(profileState)  #581 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def shakeRunAfter(opts: ShakeOptions, after: T.List[IO[T.Any]]) -> IO[Unit]:  #597 (line in Coconut source)
    """
    shakeRunAfter :: ShakeOptions -> [IO ()] -> IO ()
    -- does what runAfter was given
    """  #601 (line in Coconut source)
    if after:  #607 (line in Coconut source)
        return _coconut_tail_call_of(_timing)(  #602 (line in Coconut source)
            opts,  #603 (line in Coconut source)
            lambda _, msg: opts.shakeOutput(Info(), msg),  #604 (line in Coconut source)
            f"Running {len(after)} after actions",  #605 (line in Coconut source)
            mapM_(ident, after[::-1]))  #606 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeRunAfter)  #597 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def getTargets(  #610 (line in Coconut source)
    opts: ShakeOptions,  #611 (line in Coconut source)
    rules: Rules[T.Any]  #612 (line in Coconut source)
    ) -> IO[T.List[(_coconut.typing.Tuple[str, Maybe[str]])]]:  #613 (line in Coconut source)
    """
    getTargets :: ShakeOptions -> Rules () -> IO [(String, Maybe String)]
    -- the names and patterns of rules, with what withTargetDocs said about them
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: [tuple(target) for target in found.targets], runRules(opts, rules))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTargets)  #610 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def getHelpSuffix(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[T.List[str]]:  #621 (line in Coconut source)
    """
    getHelpSuffix :: ShakeOptions -> Rules () -> IO [String]
    """  #624 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.helpSuffix) if TYPE_CHECKING else _coconut.operator.attrgetter("helpSuffix")), (list, 0, False)), runRules(opts, rules))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHelpSuffix)  #621 (line in Coconut source)


__all__ = [  #628 (line in Coconut source)
    "RunState",  #629 (line in Coconut source)
    "openState",  #630 (line in Coconut source)
    "closeState",  #631 (line in Coconut source)
    "resetState",  #632 (line in Coconut source)
    "progressOf",  #633 (line in Coconut source)
    "runState",  #634 (line in Coconut source)
    "liveFiles",  #635 (line in Coconut source)
    "errorsOf",  #636 (line in Coconut source)
    "profileState",  #637 (line in Coconut source)
    "shakeRunAfter",  #638 (line in Coconut source)
    "getTargets",  #639 (line in Coconut source)
    "getHelpSuffix"]  #640 (line in Coconut source)
