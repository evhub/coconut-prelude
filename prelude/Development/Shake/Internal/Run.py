#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb51d7ec8

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    if opts.shakeThreads:  #120 (line in Coconut source)
        return _coconut_tail_call_of(pure)(opts)  #120 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda threads: opts._replace(shakeThreads=threads), getNumProcessors)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_threads)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _open_database(opts: ShakeOptions, rules: SRules) -> IO[Database]:  #125 (line in Coconut source)
    _coconut_where_kinds_0 = {  #137 (line in Coconut source)
        "$step": (_StepQ, BinaryOp(lambda _: b"", lambda _: _StepQ())),  #138 (line in Coconut source)
        "$root": (_RootQ, BinaryOp(lambda _: b"", lambda _: _RootQ())), **{  #139 (line in Coconut source)
            kindName(tp, rule): (tp, rule.binary)  #141 (line in Coconut source)
            for tp, rule in rules.builtinRules.items()}}  #142 (line in Coconut source)


    return _coconut_tail_call_of((bind))(openStorage(opts.shakeFiles, None if opts.shakeVersionIgnore else opts.shakeVersion, list(_coconut_where_kinds_0)),  #126 (line in Coconut source)
        (lambda storage:  #127 (line in Coconut source)
        (seqM)((  #131 (line in Coconut source)
            opts.shakeOutput(Info(), storage.note)  #128 (line in Coconut source)
            if storage.note and opts.shakeVerbosity >= Info()  #129 (line in Coconut source)
            else pure(())),  #130 (line in Coconut source)
        _load(  #131 (line in Coconut source)
            {tp: storage.kinds.index(kind) for kind, (tp, _) in _coconut_where_kinds_0.items()},  #132 (line in Coconut source)
            {storage.kinds.index(kind): binary for kind, (_, binary) in _coconut_where_kinds_0.items()},  #133 (line in Coconut source)
            storage))))  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_database)  #125 (line in Coconut source)


def _decoded(binaries: T.Dict[int, BinaryOp], record: Record) -> _coconut.typing.Iterable[T.Any]:  #147 (line in Coconut source)
    # (nothing, for a kind of rule that isn't there any more, or whose keys were different)
    _coconut_case_match_to_0 = safe_call(binaries[record.kind].getOp, record.encoded) if record.kind in binaries else None  #149 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #150 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #150 (line in Coconut source)
        key = _coconut_sentinel  #150 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #150 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('result', 'error'))  #150 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #150 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.getattr(_coconut_case_match_to_0, 'result', _coconut_sentinel)  #150 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.getattr(_coconut_case_match_to_0, 'error', _coconut_sentinel)  #150 (line in Coconut source)
            if (_coconut_match_temp_1 is not _coconut_sentinel) and (_coconut_match_temp_2 is not _coconut_sentinel) and (_coconut_match_temp_2 is None):  #150 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1  #150 (line in Coconut source)
                _coconut_case_match_check_0 = True  #150 (line in Coconut source)
    if _coconut_case_match_check_0:  #150 (line in Coconut source)
        key = _coconut_match_set_name_key  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
        return [key,]  #150 (line in Coconut source)
    return []  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _load(  #154 (line in Coconut source)
    kinds: T.Dict[type, int],  #155 (line in Coconut source)
    binaries: T.Dict[int, BinaryOp],  #156 (line in Coconut source)
    storage: T.Any  #157 (line in Coconut source)
    ) -> IO[Database]:  #158 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _load_database(kinds, binaries, storage))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _load_database(  #162 (line in Coconut source)
    kinds: T.Dict[type, int],  #163 (line in Coconut source)
    binaries: T.Dict[int, BinaryOp],  #164 (line in Coconut source)
    storage: T.Any  #165 (line in Coconut source)
    ) -> Database:  #166 (line in Coconut source)
    keys = {r.key: key for r in storage.records for key in _decoded(binaries, r)}  #167 (line in Coconut source)
    # (if a key has been given two numbers, the later one counts)
    number = {key: n for n, key in keys.items()}  #169 (line in Coconut source)
    entries = {  #170 (line in Coconut source)
        key: Entry(n, key, unIO(newIORef(Missing()))) for key, n in number.items()}  #171 (line in Coconut source)
    known = {n: entries[key] for n, key in keys.items()}  #173 (line in Coconut source)
    consume(  #174 (line in Coconut source)
        (unIO(writeIORef(known[r.key].status, Loaded(_loaded(r, known))))  #175 (line in Coconut source)
        for r in storage.records if r.key in known and all(  #176 (line in Coconut source)
            (n in known for group in r.depends for n in group))))  #177 (line in Coconut source)
    return _coconut_tail_call_of(Database)(  #180 (line in Coconut source)
        entries, iter(count(max(keys, default=_root_number) + 1)), kinds, storage)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_database)  #162 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _loaded(r: Record, known: T.Dict[int, Entry]) -> Result:  #185 (line in Coconut source)
    return _coconut_tail_call_of(Result)(  #185 (line in Coconut source)
        None,  #186 (line in Coconut source)
        r.store,  #187 (line in Coconut source)
        r.built,  #188 (line in Coconut source)
        r.changed,  #189 (line in Coconut source)
        tuple((tuple((known[n] for n in group)) for group in r.depends)),  #190 (line in Coconut source)
        r.execution,  #191 (line in Coconut source)
        tuple((Trace(*trace) for trace in r.traces)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loaded)  #185 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def closeState(state: RunState) -> IO[Unit]:  #196 (line in Coconut source)
    return _coconut_tail_call_of(closeStorage)(state.database.storage)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeState)  #196 (line in Coconut source)


def _entries(state: RunState) -> T.List[Entry]:  #199 (line in Coconut source)
    return [  #200 (line in Coconut source)
        entry  #201 (line in Coconut source)
        for entry in list(state.database.entries.values())  #202 (line in Coconut source)
        if not (isinstance)(entry.key, (_StepQ, _RootQ))]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #199 (line in Coconut source)


if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def _reset(status: Status) -> Status:  #207 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #209 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(Ready)(status))[0]  #209 (line in Coconut source)
            return Loaded(result)  #209 (line in Coconut source)
        if (_coconut.isinstance(status, Failed) or _coconut.isinstance(status, Running)):  #210 (line in Coconut source)
            before = _coconut_sentinel  #210 (line in Coconut source)
            return (Missing() if before is None else Loaded(before))  #211 (line in Coconut source)
        return status  #213 (line in Coconut source)


else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('0 status', {"status": 'Status', "return": 'Status'})  #207 (line in Coconut source)
    def _reset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
        if not _coconut_match_check_0:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Ready):  #209 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_4[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                result = _coconut_match_set_name_result  #209 (line in Coconut source)

                return _coconut_tail_call_of(Loaded)(result)  #209 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                _coconut_match_check_0 = False  #210 (line in Coconut source)
                if not _coconut_match_check_0:  #210 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Failed):  #210 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #210 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_6[1]  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
                    if _coconut_match_check_0:  #210 (line in Coconut source)
                        before = _coconut_match_set_name_before  #210 (line in Coconut source)

                if not _coconut_match_check_0:  #210 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5  #210 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Running):  #210 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Running, 'Running', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #210 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_8[1]  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
                    if _coconut_match_check_0:  #210 (line in Coconut source)
                        before = _coconut_match_set_name_before  #210 (line in Coconut source)

            if _coconut_match_check_0:  #210 (line in Coconut source)

                if before is None:  #211 (line in Coconut source)
                    return _coconut_tail_call_of(Missing)()  #211 (line in Coconut source)
                return _coconut_tail_call_of(Loaded)(before)  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #213 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_9  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                status = _coconut_match_set_name_status  #213 (line in Coconut source)

                return status  #213 (line in Coconut source)



        if _coconut_match_check_0 is False:  #207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reset', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)




@_coconut_tco  #216 (line in Coconut source)
def resetState(state: RunState) -> IO[Unit]:  #216 (line in Coconut source)
    """
    reset :: RunState -> IO ()
    -- goes on from what's in memory, rather than loading it again
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #221 (line in Coconut source)
        lambda: (lambda _: ())(  #224 (line in Coconut source)
        consume(  #221 (line in Coconut source)
        (unIO(atomicModifyIORef(entry.status, lambda status: (_reset(status), ())))  #222 (line in Coconut source)
        for entry in _entries(state)))))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetState)  #216 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _next_step(database: Database) -> IO[int]:  #227 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: ((lambda entry: 1 if entry is None else (  #228 (line in Coconut source)
        (maybe)(1, lambda result: result.built + 1, _last_result(statusOf(entry)))))(  #229 (line in Coconut source)
        database.entries.get(_StepQ())))),  #228 (line in Coconut source)
        (lambda step: (fmap)(lambda _: step, _record_special(database, _StepQ(), _step_number, step, (), ()))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_step)  #227 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _record_special(  #233 (line in Coconut source)
    database: Database,  #234 (line in Coconut source)
    key: T.Any,  #235 (line in Coconut source)
    number: int,  #236 (line in Coconut source)
    step: int,  #237 (line in Coconut source)
    depends: T.Any,  #238 (line in Coconut source)
    traces: T.Tuple[Trace, ...]  #239 (line in Coconut source)
    ) -> IO[Unit]:  #240 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(newIORef(Ready(Result((), b"", step, step, depends, 0.0, traces))), (lambda status: IO(  #241 (line in Coconut source)
        lambda: database.entries.update({key: Entry(number, key, status)})))),  #242 (line in Coconut source)
        writeRecord(database.storage, Record(  #243 (line in Coconut source)
        number,  #244 (line in Coconut source)
        database.kinds[type(key)],  #245 (line in Coconut source)
        b"",  #246 (line in Coconut source)
        b"",  #247 (line in Coconut source)
        step,  #248 (line in Coconut source)
        step,  #249 (line in Coconut source)
        0.0,  #250 (line in Coconut source)
        tuple((tuple(map(((lambda _coconut_obj: _coconut_obj.number) if TYPE_CHECKING else _coconut.operator.attrgetter("number")), group)) for group in depends)),  #251 (line in Coconut source)
        tuple(((t.traceMessage, t.traceStart, t.traceEnd) for t in traces)))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_special)  #233 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def progressOf(state: RunState, step: int, failure: Maybe[str]) -> Progress:  #256 (line in Coconut source)
    """
    progress :: Database -> Step -> IO Progress
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: Progress.__mappend__, 2: Progress(failure)}, 3, ())))(  #260 (line in Coconut source)
        (map)(_coconut_base_compose(statusOf, (_coconut_partial(_progress_of, step), 0, False)),  #262 (line in Coconut source)
        _entries(state)))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progressOf)  #256 (line in Coconut source)


if TYPE_CHECKING:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def _progress_of(step: int, status: Status) -> Progress:  #267 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Loaded, 'Loaded', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #269 (line in Coconut source)
            _coconut_case_result_0 = _coconut.data_fields_tuple(_coconut.fields_of(Ready)(status))[0]  #269 (line in Coconut source)
            if _coconut_case_result_0.built == step:  #269 (line in Coconut source)
                return Progress(  #269 (line in Coconut source)
                    countBuilt=1, timeBuilt=_coconut_case_result_0.execution)  #270 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #272 (line in Coconut source)
            _coconut_case_result_1 = _coconut.data_fields_tuple(_coconut.fields_of(Ready)(status))[0]  #272 (line in Coconut source)
            return Progress(countSkipped=1, timeSkipped=_coconut_case_result_1.execution)  #272 (line in Coconut source)
        if _coconut.isinstance(status, Loaded):  #273 (line in Coconut source)
            _coconut_case_result_2 = _coconut.data_fields_tuple(_coconut.fields_of(Loaded)(status))[0]  #273 (line in Coconut source)
            return Progress(countUnknown=1, timeUnknown=_coconut_case_result_2.execution)  #273 (line in Coconut source)
        if _coconut.isinstance(status, Running) and _coconut.bool():  #274 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Running)(status))[1]  #274 (line in Coconut source)
            assert _coconut_case_item_0 is None  #274 (line in Coconut source)
            return Progress(countTodo=1, timeTodo=(0.0, 1))  #274 (line in Coconut source)
        if _coconut.isinstance(status, Running):  #275 (line in Coconut source)
            before = _coconut_sentinel  #275 (line in Coconut source)
            return Progress(countTodo=1, timeTodo=(before.execution, 0))  #275 (line in Coconut source)
        return Progress()  #276 (line in Coconut source)


# Running:


else:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    @_coconut_match_params('2 step, status', {"step": 'int', "status": 'Status', "return": 'Progress'})  #267 (line in Coconut source)
    def _progress_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
        if not _coconut_match_check_1:  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("step" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Ready):  #269 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_11[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_1 = True  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                step = _coconut_match_set_name_step  #269 (line in Coconut source)
                result = _coconut_match_set_name_result  #269 (line in Coconut source)
                if result.built == step:  #269 (line in Coconut source)

                    return _coconut_tail_call_of(Progress)(  #269 (line in Coconut source)
                        countBuilt=1, timeBuilt=result.execution)  #270 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_1 = False  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            if _coconut_match_args_len == 2:  #272 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Ready):  #272 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_13[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_1 = True  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)
                result = _coconut_match_set_name_result  #272 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countSkipped=1, timeSkipped=result.execution)  #272 (line in Coconut source)

        if not _coconut_match_check_1:  #273 (line in Coconut source)
            if _coconut_match_args_len == 2:  #273 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Loaded):  #273 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Loaded, 'Loaded', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_15[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)
                result = _coconut_match_set_name_result  #273 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countUnknown=1, timeUnknown=result.execution)  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #274 (line in Coconut source)
            if _coconut_match_args_len == 2:  #274 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Running):  #274 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Running, 'Running', 2)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[1] is None):  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_1 = True  #274 (line in Coconut source)
            if _coconut_match_check_1:  #274 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countTodo=1, timeTodo=(0.0, 1))  #274 (line in Coconut source)

        if not _coconut_match_check_1:  #275 (line in Coconut source)
            if _coconut_match_args_len == 2:  #275 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Running):  #275 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Running, 'Running', 2)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_19[1]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)
                before = _coconut_match_set_name_before  #275 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countTodo=1, timeTodo=(before.execution, 0))  #275 (line in Coconut source)

        if not _coconut_match_check_1:  #276 (line in Coconut source)
            if _coconut_match_args_len == 2:  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_1 = True  #276 (line in Coconut source)
            if _coconut_match_check_1:  #276 (line in Coconut source)

                return _coconut_tail_call_of(Progress)()  #276 (line in Coconut source)






        if _coconut_match_check_1 is False:  #267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _progress_of', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)




if TYPE_CHECKING:  #282 (line in Coconut source)
    _Output = _coconut.TypeAliasType("_Output", '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    _Output = _coconut_type_alias('_Output', '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]', _coconut.globals())  #282 (line in Coconut source)



@_coconut_tco  #285 (line in Coconut source)
def _locked_output(opts: ShakeOptions) -> IO[_Output]:  #285 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda lock: lambda level, msg: (  #286 (line in Coconut source)
        withMVar(lock, lambda _: opts.shakeOutput(level, shakeAbbreviationsApply(opts, msg)))),  #287 (line in Coconut source)
        newMVar(()))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_locked_output)  #285 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _diagnostic(opts: ShakeOptions, output: _Output, msg: _coconut.typing.Callable[[], str]) -> IO[Unit]:  #291 (line in Coconut source)
    if opts.shakeVerbosity >= Diagnostic():  #294 (line in Coconut source)
        return _coconut_tail_call_of(output)(Diagnostic(), f"% {msg()}")  #293 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diagnostic)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def runState(  #299 (line in Coconut source)
    state: RunState,  #300 (line in Coconut source)
    one_shot: bool,  #301 (line in Coconut source)
    actions: T.List[Action[T.Any]]  #302 (line in Coconut source)
    ) -> IO[T.List[IO[T.Any]]]:  #303 (line in Coconut source)
    """
    run :: RunState -> Bool -> [Action ()] -> IO [IO ()]
    -- runs the rules' actions and these, and gives what's left to do once the
    --  database is closed
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_locked_output(state.opts),  #309 (line in Coconut source)
        (lambda output: (bind)(createInternalState, (lambda cleanup:  #310 (line in Coconut source)
            ((finally_)(  #312 (line in Coconut source)
            _run(state, one_shot, actions, output, cleanup),  #311 (line in Coconut source)
            closeInternalState(cleanup)))))))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #299 (line in Coconut source)


@do  #317 (line in Coconut source)
async def _run(  #318 (line in Coconut source)
    state: RunState,  #319 (line in Coconut source)
    one_shot: bool,  #320 (line in Coconut source)
    actions: T.List[Action[T.Any]],  #321 (line in Coconut source)
    output: _Output,  #322 (line in Coconut source)
    cleanup: InternalState  #323 (line in Coconut source)
    ) -> IO[T.List[IO[T.Any]]]:  #324 (line in Coconut source)
    opts = state.opts  #325 (line in Coconut source)
    time = await offsetTime  #326 (line in Coconut source)
    failure: IORef[Maybe[(_coconut.typing.Tuple[str, BaseException])]] = await newIORef(nothing)  #327 (line in Coconut source)
    after = await newIORef(())  #328 (line in Coconut source)
    absent = await newIORef(())  #329 (line in Coconut source)
    locals_ = await newIORef(())  #330 (line in Coconut source)
    step = await _next_step(state.database)  #331 (line in Coconut source)
    progress = (fmap)(  #332 (line in Coconut source)
        lambda failed: progressOf(state, step, (fmap)(_coconut.operator.itemgetter((0)), failed)),  #333 (line in Coconut source)
        readIORef(failure))  #332 (line in Coconut source)
    await _in_directory(state, "When running")  #335 (line in Coconut source)
    watch = await _watch(opts.shakeLintWatch)  #336 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def _coconut_lambda_0(pool: Pool):  #337 (line in Coconut source)
        return _coconut_tail_call_of(Global)(  #337 (line in Coconut source)
            opts,  #338 (line in Coconut source)
            state.database,  #339 (line in Coconut source)
            pool,  #340 (line in Coconut source)
            state.rules,  #341 (line in Coconut source)
            output,  #342 (line in Coconut source)
            _coconut_partial(_diagnostic, opts, output),  #343 (line in Coconut source)
            lambda: unIO(time),  #344 (line in Coconut source)
            _coconut_partial(_after_rule, state, watch),  #345 (line in Coconut source)
            after,  #346 (line in Coconut source)
            absent,  #347 (line in Coconut source)
            cleanup,  #348 (line in Coconut source)
            progress,  #349 (line in Coconut source)
            step,  #350 (line in Coconut source)
            one_shot)  #351 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Pool": lambda: Pool})  #337 (line in Coconut source)



    shared = (_coconut_lambda_0)  #337 (line in Coconut source)
    roots = [*state.rules.actions, *actions]  #353 (line in Coconut source)
    await _timing(opts, output, "Running rules", withAsync(  #354 (line in Coconut source)
        opts.shakeProgress(progress),  #355 (line in Coconut source)
        lambda _: runPool(  #356 (line in Coconut source)
            opts.shakeThreads, lambda pool: _start_all(shared(pool), roots, failure, locals_))))  #357 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(throwIO(exc)) for [_coconut_wildcard, exc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #360 (line in Coconut source)
    else:  #360 (line in Coconut source)
        @_coconut_tco  #360 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #360 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #360 (line in Coconut source)
                exc = _coconut_sentinel  #360 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #360 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, exc))', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #360 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, exc))', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_match_temp_20[1]  #360 (line in Coconut source)
            if _coconut_match_kwargs:  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, exc))', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #360 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #360 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, exc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(exc)  #360 (line in Coconut source)

    await maybe(pure(()), (((lambda _coconut_lambda_arg_0: ([(throwIO(exc)) for [_coconut_wildcard, exc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), await readIORef(failure))  #360 (line in Coconut source)
    await _check_finished(state)  #361 (line in Coconut source)
    if not roots and opts.shakeVerbosity >= Info():  #362 (line in Coconut source)
        await output(Info(), "Warning: No want/action statements, nothing to do")  #363 (line in Coconut source)
    end = await time  #364 (line in Coconut source)
    done = mergeLocals(Local(), await readIORef(locals_))  #365 (line in Coconut source)
    await _record_special(  #366 (line in Coconut source)
        state.database,  #367 (line in Coconut source)
        _RootQ(),  #368 (line in Coconut source)
        _root_number,  #369 (line in Coconut source)
        step,  #370 (line in Coconut source)
        flattenDepends(done.depends),  #371 (line in Coconut source)
        (*done.traces, Trace("", end, end)))  #372 (line in Coconut source)
    if (isinstance)(opts.shakeLint, Just):  #374 (line in Coconut source)
        await _timing(  #375 (line in Coconut source)
            opts, output, "Lint checking", _lint(state, await readIORef(absent)))  #376 (line in Coconut source)
        await when(  #378 (line in Coconut source)
            opts.shakeVerbosity >= Verbose(),  #379 (line in Coconut source)
            output(Verbose(), "Lint checking succeeded"))  #380 (line in Coconut source)
    await mapM_((lambda path:  #382 (line in Coconut source)
        ((seqM)(  #384 (line in Coconut source)
        ((when_at)(output(Info(), f"Writing report to {path}"), (Info(), opts))),  #383 (line in Coconut source)
        profileState(state, path))))  #384 (line in Coconut source)
        , opts.shakeReport)  #385 (line in Coconut source)
    await mapM_((lambda path:  #386 (line in Coconut source)
        ((seqM)(  #388 (line in Coconut source)
        ((when_at)(output(Info(), f"Writing live list to {path}"), (Info(), opts))),  #387 (line in Coconut source)
        _write_live(path, liveFiles(state)))))  #388 (line in Coconut source)
        , opts.shakeLiveFiles)  #389 (line in Coconut source)
    return pure(list(await readIORef(after)))  #390 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #317 (line in Coconut source)


if TYPE_CHECKING:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def when_at(io: IO[Unit], at: (_coconut.typing.Tuple[Verbosity, ShakeOptions])) -> IO[Unit]:  #393 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #393 (line in Coconut source)
            if _coconut.isinstance(at, _coconut.tuple) and _coconut.len(at) == 2:  #393 (line in Coconut source)
                pass  #393 (line in Coconut source)
            else:  #393 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(at, at if not _coconut.isinstance(at, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #393 (line in Coconut source)
        if _coconut.isinstance(at, _coconut.abc.Sequence) and _coconut.len(at) == 2:  #395 (line in Coconut source)
            level = at[0]  # pyright: ignore[reportGeneralTypeIssues]  #395 (line in Coconut source)
            opts = at[1]  # pyright: ignore[reportGeneralTypeIssues]  #395 (line in Coconut source)
            return when(opts.shakeVerbosity >= level, io)  #395 (line in Coconut source)


        raise _coconut.NotImplementedError  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('2 io, at', {"io": 'IO[Unit]', "at": '(_coconut.typing.Tuple[Verbosity, ShakeOptions])', "return": 'IO[Unit]'})  #393 (line in Coconut source)
    def when_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        if not _coconut_match_check_2:  #395 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("io" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #395 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #395 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_21[0]  #395 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_21[1]  #395 (line in Coconut source)
                    if not _coconut_match_kwargs:  #395 (line in Coconut source)
                        _coconut_match_check_2 = True  #395 (line in Coconut source)
            if _coconut_match_check_2:  #395 (line in Coconut source)
                io = _coconut_match_set_name_io  #395 (line in Coconut source)
                level = _coconut_match_set_name_level  #395 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #395 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #395 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(io, (level, opts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #395 (line in Coconut source)

                return _coconut_tail_call_of(when)(opts.shakeVerbosity >= level, io)  #395 (line in Coconut source)



        if _coconut_match_check_2 is False:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def when_at', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def _timing(opts: ShakeOptions, output: _Output, what: str, io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #398 (line in Coconut source)
    if opts.shakeTimings and opts.shakeVerbosity >= Info():  #406 (line in Coconut source)
        return _coconut_tail_call_of((bind))(offsetTime, (lambda time: (bind)(io,  #400 (line in Coconut source)
                (lambda x: (bind)(time,  #401 (line in Coconut source)
                    (lambda seconds:  #402 (line in Coconut source)
                    (fmap)(lambda _: x,  #404 (line in Coconut source)
                    output(  #402 (line in Coconut source)
                        Info(), f"{what} took {showDuration(seconds)}"))))))))  #403 (line in Coconut source)
    return io  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timing)  #398 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def _in_directory(state: RunState, when_: str) -> IO[Unit]:  #411 (line in Coconut source)
    if (isinstance)(state.opts.shakeLint, Just):  #414 (line in Coconut source)
        return _coconut_tail_call_of(lintCurrentDirectory)(state.directory, when_)  #413 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_directory)  #411 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def _after_rule(state: RunState, watch: _coconut.typing.Callable[[str], IO[Unit]], key: T.Any) -> Action[Unit]:  #419 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(producesCheck, ((seqM)(  #420 (line in Coconut source)
        liftAction(_in_directory(state, showKey(key))), lintTrackFinished) if  #421 (line in Coconut source)
        (isinstance)(state.opts.shakeLint, Just)  #422 (line in Coconut source)
        else pure(()))),  #423 (line in Coconut source)
        (liftAction(watch(showKey(key))) if state.opts.shakeLintWatch else pure(())))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_rule)  #419 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _start_all(  #427 (line in Coconut source)
    shared: Global,  #428 (line in Coconut source)
    roots: T.List[Action[T.Any]],  #429 (line in Coconut source)
    failure: IORef[T.Any],  #430 (line in Coconut source)
    locals_: IORef[T.Tuple[Local, ...]]  #431 (line in Coconut source)
    ) -> IO[Unit]:  #432 (line in Coconut source)
    if roots:  #440 (line in Coconut source)
        return _coconut_tail_call_of(mapM_)(lambda root: (bind)(newIORef(Local()), (lambda local: addPool(PoolStart, shared.pool, runAction(  #433 (line in Coconut source)
            Env(shared, None, 0, shared.opts.shakeVerbosity, nothing, local), root, _coconut_lambda_partial(either  #434 (line in Coconut source)
                , lambda exc: (bind)(shakeException(shared, None, exc), _coconut_partial(_fail, shared.opts, failure)),  #435 (line in Coconut source)
                lambda _: (bind)(readIORef(local),  #436 (line in Coconut source)
                    (lambda did: atomicModifyIORef(locals_, lambda others: ((*others, did), ()))))))))),  #437 (line in Coconut source)
            roots)  #440 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_all)  #427 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def _fail(opts: ShakeOptions, failure: IORef[T.Any], exc: ShakeException) -> IO[Unit]:  #443 (line in Coconut source)
    if opts.shakeStaunch:  #447 (line in Coconut source)
        return _coconut_tail_call_of(atomicModifyIORef)(failure, lambda first: (first if (isinstance)(first, Just) else Just((  #445 (line in Coconut source)
                shakeAbbreviationsApply(opts, exc.shakeExceptionTarget), exc)), ()))  #446 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(exc)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #443 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _check_finished(state: RunState) -> IO[Unit]:  #452 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: [showKey(entry.key) for entry in _entries(state) if (isinstance)(statusOf(entry), Running)]),  #453 (line in Coconut source)
        (lambda stuck: throwIO(errorComplexRecursion(stuck)) if stuck else pure(())))  #454 (line in Coconut source)


# Lint's checks at the end:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_finished)  #452 (line in Coconut source)


def _file_times(patterns: _coconut.typing.Sequence[str]) -> T.Dict[str, int]:  #461 (line in Coconut source)
    return {  #462 (line in Coconut source)
        path: _os.stat(path).st_mtime_ns  #463 (line in Coconut source)
        for path in unIO(getDirectoryFilesIO(".", patterns))}  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_times)  #461 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def _watch(patterns: _coconut.typing.Sequence[str]) -> IO[_coconut.typing.Callable[[str], IO[Unit]]]:  #468 (line in Coconut source)
    if patterns:  #476 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda before: lambda key: (bind)(IO(lambda: _file_times(patterns)),  #470 (line in Coconut source)
                (lambda now: pure(()) if now == before else throwIO(errorStructured(  #471 (line in Coconut source)
                    "Lint checking error - watched files have changed",  #472 (line in Coconut source)
                    [("When", Just(key)), *_file_changes(before, now)],  #473 (line in Coconut source)
                    "")))),  #474 (line in Coconut source)
            IO(lambda: _file_times(patterns)))  #470 (line in Coconut source)
    return _coconut_tail_call_of(pure)(lambda _: pure(()))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #468 (line in Coconut source)


def _file_changes(  #481 (line in Coconut source)
    before: T.Dict[str, int],  #482 (line in Coconut source)
    now: T.Dict[str, int]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Maybe[str]])]:  #483 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #485 (line in Coconut source)
        (lambda: [("Created", Just(path)) for path in now if path not in before],  #486 (line in Coconut source)
        lambda: [("Deleted", Just(path)) for path in before if path not in now],  #487 (line in Coconut source)
        lambda: [  #488 (line in Coconut source)
            ("Changed", Just(path))  #489 (line in Coconut source)
            for path in now  #490 (line in Coconut source)
            if path in before and before[path] != now[path]]))))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_changes)  #481 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def _lint(state: RunState, absent: T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]) -> IO[Unit]:  #496 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_in_directory(state, "After completion"), IO(  #497 (line in Coconut source)
        lambda: (_and_then)(_check_values(state), _check_absent(state, absent))))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #496 (line in Coconut source)


def _and_then(first: Unit, second: Unit) -> Unit:  #502 (line in Coconut source)
    return second  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #502 (line in Coconut source)


def _check_values(state: RunState) -> (_coconut.typing.Tuple[()]):  #505 (line in Coconut source)
    """Checks that everything still has the value that rules used."""  #506 (line in Coconut source)
    changed = [  #507 (line in Coconut source)
        (entry.key, status.result.value, now.x)  #508 (line in Coconut source)
        for entry in _entries(state) for status in [  #509 (line in Coconut source)
            statusOf(entry),] if  #510 (line in Coconut source)
        (isinstance)(status, Ready)  #511 (line in Coconut source)
        for now in [  #512 (line in Coconut source)
            unIO(  #513 (line in Coconut source)
                state.rules.builtinRules[type(entry.key)].lint(  #514 (line in Coconut source)
                    entry.key, status.result.value)),] if  #515 (line in Coconut source)
        (isinstance)(now, Just)]  #519 (line in Coconut source)
    if changed:  #521 (line in Coconut source)
        raise errorStructured(  #522 (line in Coconut source)
            "Lint checking error - "  #523 (line in Coconut source)
            + ("value has" if len(changed) == 1 else f"{len(changed)} values have")  #524 (line in Coconut source)
            + " changed since being depended upon",  #525 (line in Coconut source)
            [line for key, old, now in changed for line in (  #526 (line in Coconut source)
                ("Key", Just(showKey(key))), ("Old", Just(show(old))), ("New", Just(now)))],  #527 (line in Coconut source)
            "")  #529 (line in Coconut source)
    return ()  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_values)  #505 (line in Coconut source)


def _check_absent(state: RunState, absent: T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]) -> (_coconut.typing.Tuple[()]):  #534 (line in Coconut source)
    """Checks that nothing was written that has a rule, or that something needs."""  #535 (line in Coconut source)
    bad = [  #536 (line in Coconut source)
        (by, key) for by, key in dict.fromkeys(absent) if key in state.database.entries]  #537 (line in Coconut source)
    if bad:  #539 (line in Coconut source)
        raise errorStructured(  #540 (line in Coconut source)
            "Lint checking error - "  #541 (line in Coconut source)
            + (  #542 (line in Coconut source)
                "value did not have its"  #543 (line in Coconut source)
                if len(bad) == 1  #544 (line in Coconut source)
                else f"{len(bad)} values did not have their")  #545 (line in Coconut source)
            + " creation tracked", [  #547 (line in Coconut source)
                line  #549 (line in Coconut source)
                for by, key in bad  #550 (line in Coconut source)
                for line in (  #551 (line in Coconut source)
                    ("Rule", Just(showKey(by))), ("Created", Just(showKey(key))))],  #552 (line in Coconut source)
            "")  #555 (line in Coconut source)
    return ()  #557 (line in Coconut source)


# What can be found out about a build:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_absent)  #534 (line in Coconut source)


def liveFiles(state: RunState) -> T.List[str]:  #563 (line in Coconut source)
    """
    liveFiles :: Database -> IO [FilePath]
    -- every file that was needed
    """  #567 (line in Coconut source)
    return [  #568 (line in Coconut source)
        entry.key.path  #569 (line in Coconut source)
        for entry in _entries(state)  #570 (line in Coconut source)
        if (isinstance)(entry.key, FileQ) and (isinstance)(statusOf(entry), Ready)]  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liveFiles)  #563 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def _write_live(path: str, files: T.List[str]) -> IO[Unit]:  #575 (line in Coconut source)
    return _coconut_tail_call_of((putStr if path == "-" else _coconut_partial(writeFile, path)))("".join((f"{file}\n" for file in files)))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_live)  #575 (line in Coconut source)


def errorsOf(state: RunState) -> T.List[(_coconut.typing.Tuple[str, BaseException])]:  #579 (line in Coconut source)
    """
    errorsState :: RunState -> IO [(String, SomeException)]
    """  #582 (line in Coconut source)
    return [(showKey(entry.key), status.error) for entry in _entries(state) for status in [statusOf(entry),] if  #583 (line in Coconut source)
        (isinstance)(status, Failed)]  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorsOf)  #579 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def profileState(state: RunState, path: str) -> IO[Unit]:  #587 (line in Coconut source)
    """
    profileState :: RunState -> FilePath -> IO ()
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: {  #591 (line in Coconut source)
        entry: result.x  #592 (line in Coconut source)
        for entry in list(  #593 (line in Coconut source)
            state.database.entries.values()  #594 (line in Coconut source)
        ) if not (isinstance)(entry.key, _StepQ)  #595 (line in Coconut source)
        for result in [_last_result(statusOf(entry)),] if (isinstance)(result, Just)}),  #596 (line in Coconut source)
        _coconut_partial(writeProfile, path))  #597 (line in Coconut source)


# What it's all for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(profileState)  #587 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def shakeRunAfter(opts: ShakeOptions, after: T.List[IO[T.Any]]) -> IO[Unit]:  #603 (line in Coconut source)
    """
    shakeRunAfter :: ShakeOptions -> [IO ()] -> IO ()
    -- does what runAfter was given
    """  #607 (line in Coconut source)
    if after:  #613 (line in Coconut source)
        return _coconut_tail_call_of(_timing)(  #608 (line in Coconut source)
            opts,  #609 (line in Coconut source)
            lambda _, msg: opts.shakeOutput(Info(), msg),  #610 (line in Coconut source)
            f"Running {len(after)} after actions",  #611 (line in Coconut source)
            mapM_(ident, after[::-1]))  #612 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeRunAfter)  #603 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def getTargets(  #616 (line in Coconut source)
    opts: ShakeOptions,  #617 (line in Coconut source)
    rules: Rules[T.Any]  #618 (line in Coconut source)
    ) -> IO[T.List[(_coconut.typing.Tuple[str, Maybe[str]])]]:  #619 (line in Coconut source)
    """
    getTargets :: ShakeOptions -> Rules () -> IO [(String, Maybe String)]
    -- the names and patterns of rules, with what withTargetDocs said about them
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: [tuple(target) for target in found.targets], runRules(opts, rules))  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTargets)  #616 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def getHelpSuffix(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[T.List[str]]:  #627 (line in Coconut source)
    """
    getHelpSuffix :: ShakeOptions -> Rules () -> IO [String]
    """  #630 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.helpSuffix) if TYPE_CHECKING else _coconut.operator.attrgetter("helpSuffix")), (list, 0, False)), runRules(opts, rules))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHelpSuffix)  #627 (line in Coconut source)


__all__ = [  #634 (line in Coconut source)
    "RunState",  #635 (line in Coconut source)
    "openState",  #636 (line in Coconut source)
    "closeState",  #637 (line in Coconut source)
    "resetState",  #638 (line in Coconut source)
    "progressOf",  #639 (line in Coconut source)
    "runState",  #640 (line in Coconut source)
    "liveFiles",  #641 (line in Coconut source)
    "errorsOf",  #642 (line in Coconut source)
    "profileState",  #643 (line in Coconut source)
    "shakeRunAfter",  #644 (line in Coconut source)
    "getTargets",  #645 (line in Coconut source)
    "getHelpSuffix"]  #646 (line in Coconut source)
