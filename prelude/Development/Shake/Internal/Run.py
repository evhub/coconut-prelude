#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf203aec9

# Compiled with Coconut version 3.4.0-post_dev36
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



import os as _os  #5 (line in Coconut source)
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
from prelude.Data.IORef import IORef  #19 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintCurrentDirectory  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import lintTrackFinished  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import producesCheck  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BinaryOp  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Database  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Entry  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Env  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Failed  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Global  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Loaded  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Local  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Missing  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Ready  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Result  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Running  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import SRules  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Status  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Trace  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import _last_result  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import flattenDepends  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import mergeLocals  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import runRules  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import shakeException  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import showKey  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import statusOf  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import ShakeException  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorComplexRecursion  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorStructured  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.History import kindName  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #48 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #48 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import runAction  #48 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Diagnostic  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Info  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Progress  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeAbbreviationsApply  #49 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import Pool  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolStart  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import addPool  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import runPool  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Profile import writeProfile  #59 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Default import defaultRules  #60 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getDirectoryFilesIO  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import FileQ  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import Record  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import closeStorage  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import openStorage  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import writeRecord  #63 (line in Coconut source)
from prelude.GHC.Conc import getNumProcessors  #64 (line in Coconut source)
from prelude.System.Directory import getCurrentDirectory  #65 (line in Coconut source)
from prelude.System.Time.Extra import offsetTime  #66 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  #66 (line in Coconut source)


class RunState(_coconut.typing.NamedTuple("RunState", [("opts", 'ShakeOptions'), ("rules", 'SRules'), ("database", 'Database'), ("directory", 'str')])):  #69 (line in Coconut source)
    """An open database, and the rules for it."""  #70 (line in Coconut source)


# The records with these numbers aren't of rules: they say which build was the
#  last, and what its actions needed.


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('opts', 'rules', 'database', 'directory')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        opts: ShakeOptions  #69 (line in Coconut source)
        rules: SRules  #69 (line in Coconut source)
        database: Database  #69 (line in Coconut source)
        directory: str  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, rules, database, directory,) = _coconut.data_field_getters(4)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'rules', 'database', 'directory'))  #69 (line in Coconut source)

class _StepQ(_coconut.collections.namedtuple("_StepQ", ())):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)



class _RootQ(_coconut.collections.namedtuple("_RootQ", ())):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    def __show__(self) -> str:  #81 (line in Coconut source)
        return "Root"  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

_step_number = 0  #84 (line in Coconut source)
_root_number = 1  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def openState(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[RunState]:  #88 (line in Coconut source)
    """
    open :: Cleanup -> ShakeOptions -> Rules () -> IO RunState
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_with_threads(opts), (lambda set_opts: (bind)(runRules(set_opts, (bind)(rules, (lambda _: defaultRules))),  #92 (line in Coconut source)
        (lambda found: (bind)(_open_database(set_opts, found),  #93 (line in Coconut source)
            (lambda database: (fmap)(lambda directory: RunState(set_opts, found, database, directory), getCurrentDirectory)))))))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openState)  #88 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _with_threads(opts: ShakeOptions) -> IO[ShakeOptions]:  #99 (line in Coconut source)
    if opts.shakeThreads:  #101 (line in Coconut source)
        return _coconut_tail_call_of(pure)(opts)  #101 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda threads: opts._replace(shakeThreads=threads), getNumProcessors)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_threads)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _open_database(opts: ShakeOptions, rules: SRules) -> IO[Database]:  #106 (line in Coconut source)
    _coconut_where_kinds_0 = {  #116 (line in Coconut source)
        "$step": (_StepQ, BinaryOp(lambda _: b"", lambda _: _StepQ())),  #117 (line in Coconut source)
        "$root": (_RootQ, BinaryOp(lambda _: b"", lambda _: _RootQ())),  #118 (line in Coconut source)
        **{kindName(tp, rule): (tp, rule.binary) for tp, rule in rules.builtinRules.items()}}  #119 (line in Coconut source)


    return _coconut_tail_call_of((bind))(openStorage(opts.shakeFiles, None if opts.shakeVersionIgnore else opts.shakeVersion, list(_coconut_where_kinds_0)),  #107 (line in Coconut source)
        (lambda storage:  #108 (line in Coconut source)
        (seqM)((  #110 (line in Coconut source)
            opts.shakeOutput(Info(), storage.note) if storage.note and opts.shakeVerbosity >= Info() else pure(())),  #109 (line in Coconut source)
        _load(  #110 (line in Coconut source)
            {tp: storage.kinds.index(kind) for kind, (tp, _) in _coconut_where_kinds_0.items()},  #111 (line in Coconut source)
            {storage.kinds.index(kind): binary for kind, (_, binary) in _coconut_where_kinds_0.items()},  #112 (line in Coconut source)
            storage))))  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_database)  #106 (line in Coconut source)


def _decoded(binaries: T.Dict[int, BinaryOp], record: Record) -> _coconut.typing.Iterable[T.Any]:  #123 (line in Coconut source)
# (nothing, for a kind of rule that isn't there any more, or whose keys were different)
    _coconut_case_match_to_0 = safe_call(binaries[record.kind].getOp, record.encoded) if record.kind in binaries else None  #125 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #126 (line in Coconut source)
        key = _coconut_sentinel  #126 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #126 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('result', 'error'))  #126 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #126 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.getattr(_coconut_case_match_to_0, 'result', _coconut_sentinel)  #126 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.getattr(_coconut_case_match_to_0, 'error', _coconut_sentinel)  #126 (line in Coconut source)
            if (_coconut_match_temp_1 is not _coconut_sentinel) and (_coconut_match_temp_2 is not _coconut_sentinel) and (_coconut_match_temp_2 is None):  #126 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1  #126 (line in Coconut source)
                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
    if _coconut_case_match_check_0:  #126 (line in Coconut source)
        key = _coconut_match_set_name_key  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
        return [key,]  #126 (line in Coconut source)
    return []  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _load(kinds: T.Dict[type, int], binaries: T.Dict[int, BinaryOp], storage: T.Any) -> IO[Database]:  #130 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _load_database(kinds, binaries, storage))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #130 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _load_database(kinds: T.Dict[type, int], binaries: T.Dict[int, BinaryOp], storage: T.Any) -> Database:  #134 (line in Coconut source)
    keys = {r.key: key for r in storage.records for key in _decoded(binaries, r)}  #135 (line in Coconut source)
# (if a key has been given two numbers, the later one counts)
    number = {key: n for n, key in keys.items()}  #137 (line in Coconut source)
    entries = {key: Entry(n, key, unIO(newIORef(Missing()))) for key, n in number.items()}  #138 (line in Coconut source)
    known = {n: entries[key] for n, key in keys.items()}  #139 (line in Coconut source)
    consume(  #140 (line in Coconut source)
        (unIO(writeIORef(known[r.key].status, Loaded(_loaded(r, known))))  #141 (line in Coconut source)
        for r in storage.records if r.key in known and all((n in known for group in r.depends for n in group))))  #142 (line in Coconut source)
    return _coconut_tail_call_of(Database)(entries, iter(count(max(keys, default=_root_number) + 1)), kinds, storage)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_database)  #134 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _loaded(r: Record, known: T.Dict[int, Entry]) -> Result:  #147 (line in Coconut source)
    return _coconut_tail_call_of(Result)(  #147 (line in Coconut source)
        None,  #148 (line in Coconut source)
        r.store,  #149 (line in Coconut source)
        r.built,  #150 (line in Coconut source)
        r.changed,  #151 (line in Coconut source)
        tuple((tuple((known[n] for n in group)) for group in r.depends)),  #152 (line in Coconut source)
        r.execution,  #153 (line in Coconut source)
        tuple((Trace(*trace) for trace in r.traces)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loaded)  #147 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def closeState(state: RunState) -> IO[Unit]:  #158 (line in Coconut source)
    return _coconut_tail_call_of(closeStorage)(state.database.storage)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeState)  #158 (line in Coconut source)


def _entries(state: RunState) -> T.List[Entry]:  #161 (line in Coconut source)
    return [entry for entry in list(state.database.entries.values()) if not (isinstance)(entry.key, (_StepQ, _RootQ))]  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #161 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _reset(status: Status) -> Status:  #165 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #167 (line in Coconut source)
            result = _coconut.fields_of(Ready)(status)[0]  #167 (line in Coconut source)
            return Loaded(result)  #167 (line in Coconut source)
        if (_coconut.isinstance(status, Failed) or _coconut.isinstance(status, Running)):  #168 (line in Coconut source)
            before = _coconut_sentinel  #168 (line in Coconut source)
            return Missing() if before is None else Loaded(before)  #168 (line in Coconut source)
        return status  #169 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 status', {"status": 'Status', "return": 'Status'})  #166 (line in Coconut source)
    def _reset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_0:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Ready):  #167 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_4[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                result = _coconut_match_set_name_result  #167 (line in Coconut source)

                return _coconut_tail_call_of(Loaded)(result)  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                _coconut_match_check_0 = False  #168 (line in Coconut source)
                if not _coconut_match_check_0:  #168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Failed):  #168 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #168 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_6[1]  #168 (line in Coconut source)
                            _coconut_match_check_0 = True  #168 (line in Coconut source)
                    if _coconut_match_check_0:  #168 (line in Coconut source)
                        before = _coconut_match_set_name_before  #168 (line in Coconut source)

                if not _coconut_match_check_0:  #168 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5  #168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Running):  #168 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Running, 'Running', 2)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #168 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_8[1]  #168 (line in Coconut source)
                            _coconut_match_check_0 = True  #168 (line in Coconut source)
                    if _coconut_match_check_0:  #168 (line in Coconut source)
                        before = _coconut_match_set_name_before  #168 (line in Coconut source)


            if _coconut_match_check_0:  #168 (line in Coconut source)

                if before is None:  #168 (line in Coconut source)
                    return _coconut_tail_call_of(Missing)()  #168 (line in Coconut source)
                return _coconut_tail_call_of(Loaded)(before)  #168 (line in Coconut source)

        if not _coconut_match_check_0:  #169 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #169 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_9  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_0 = True  #169 (line in Coconut source)
            if _coconut_match_check_0:  #169 (line in Coconut source)
                status = _coconut_match_set_name_status  #169 (line in Coconut source)

                return status  #169 (line in Coconut source)



        if _coconut_match_check_0 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reset:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




@_coconut_tco  #172 (line in Coconut source)
def resetState(state: RunState) -> IO[Unit]:  #172 (line in Coconut source)
    """
    reset :: RunState -> IO ()
    -- goes on from what's in memory, rather than loading it again
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #177 (line in Coconut source)
        lambda: (lambda _: ())(  #179 (line in Coconut source)
        consume(  #177 (line in Coconut source)
        (unIO(atomicModifyIORef(entry.status, lambda status: (_reset(status), ()))) for entry in _entries(state)))))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetState)  #172 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _next_step(database: Database) -> IO[int]:  #182 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: ((lambda entry: 1 if entry is None else (  #183 (line in Coconut source)
        (maybe)(1, lambda result: result.built + 1, _last_result(statusOf(entry)))))(  #184 (line in Coconut source)
        database.entries.get(_StepQ())))),  #183 (line in Coconut source)
        (lambda step: (fmap)(lambda _: step, _record_special(database, _StepQ(), _step_number, step, (), ()))))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_step)  #182 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _record_special(  #188 (line in Coconut source)
    database: Database, key: T.Any, number: int, step: int, depends: T.Any, traces: T.Tuple[Trace, ...]  #189 (line in Coconut source)
    ) -> IO[Unit]:  #190 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(newIORef(Ready(Result((), b"", step, step, depends, 0.0, traces))), (lambda status: IO(  #191 (line in Coconut source)
        lambda: database.entries.update({key: Entry(number, key, status)})))),  #192 (line in Coconut source)
        writeRecord(database.storage, Record(  #193 (line in Coconut source)
        number,  #194 (line in Coconut source)
        database.kinds[type(key)],  #195 (line in Coconut source)
        b"",  #196 (line in Coconut source)
        b"",  #197 (line in Coconut source)
        step,  #198 (line in Coconut source)
        step,  #199 (line in Coconut source)
        0.0,  #200 (line in Coconut source)
        tuple((tuple(map(((lambda _coconut_obj: _coconut_obj.number) if TYPE_CHECKING else _coconut.operator.attrgetter("number")), group)) for group in depends)),  #201 (line in Coconut source)
        tuple(((t.traceMessage, t.traceStart, t.traceEnd) for t in traces)))))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_special)  #188 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def progressOf(state: RunState, step: int, failure: Maybe[str]) -> Progress:  #206 (line in Coconut source)
    """
    progress :: Database -> Step -> IO Progress
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: Progress.__mappend__, 2: Progress(failure)}, 3, ())))(  #210 (line in Coconut source)
        (map)(_coconut_base_compose(statusOf, (_coconut_partial(_progress_of, step), 0, False)),  #212 (line in Coconut source)
        _entries(state)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progressOf)  #206 (line in Coconut source)


if TYPE_CHECKING:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def _progress_of(step: int, status: Status) -> Progress:  #217 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Loaded, 'Loaded', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Running, 'Running', 2)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #219 (line in Coconut source)
            _coconut_case_result_0 = _coconut.fields_of(Ready)(status)[0]  #219 (line in Coconut source)
            if _coconut_case_result_0.built == step:  #219 (line in Coconut source)
                return Progress(countBuilt=1, timeBuilt=_coconut_case_result_0.execution)  #219 (line in Coconut source)
        if _coconut.isinstance(status, Ready):  #220 (line in Coconut source)
            _coconut_case_result_1 = _coconut.fields_of(Ready)(status)[0]  #220 (line in Coconut source)
            return Progress(countSkipped=1, timeSkipped=_coconut_case_result_1.execution)  #220 (line in Coconut source)
        if _coconut.isinstance(status, Loaded):  #221 (line in Coconut source)
            _coconut_case_result_2 = _coconut.fields_of(Loaded)(status)[0]  #221 (line in Coconut source)
            return Progress(countUnknown=1, timeUnknown=_coconut_case_result_2.execution)  #221 (line in Coconut source)
        if _coconut.isinstance(status, Running) and _coconut.bool():  #222 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Running)(status)[1]  #222 (line in Coconut source)
            assert _coconut_case_item_0 is None  #222 (line in Coconut source)
            return Progress(countTodo=1, timeTodo=(0.0, 1))  #222 (line in Coconut source)
        if _coconut.isinstance(status, Running):  #223 (line in Coconut source)
            before = _coconut_sentinel  #223 (line in Coconut source)
            return Progress(countTodo=1, timeTodo=(before.execution, 0))  #223 (line in Coconut source)
        return Progress()  #224 (line in Coconut source)


# Running:


else:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    @_coconut_match_params('2 step, status', {"step": 'int', "status": 'Status', "return": 'Progress'})  #218 (line in Coconut source)
    def _progress_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        if not _coconut_match_check_1:  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("step" not in _coconut_match_kwargs):  #219 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #219 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Ready):  #219 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #219 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_11[0]  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                step = _coconut_match_set_name_step  #219 (line in Coconut source)
                result = _coconut_match_set_name_result  #219 (line in Coconut source)
                if result.built == step:  #219 (line in Coconut source)

                    return _coconut_tail_call_of(Progress)(countBuilt=1, timeBuilt=result.execution)  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            if _coconut_match_args_len == 2:  #220 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Ready):  #220 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Ready, 'Ready', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #220 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_13[0]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                result = _coconut_match_set_name_result  #220 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countSkipped=1, timeSkipped=result.execution)  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            if _coconut_match_args_len == 2:  #221 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Loaded):  #221 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Loaded, 'Loaded', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_15[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                result = _coconut_match_set_name_result  #221 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countUnknown=1, timeUnknown=result.execution)  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 2:  #222 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Running):  #222 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Running, 'Running', 2)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[1] is None):  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countTodo=1, timeTodo=(0.0, 1))  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            if _coconut_match_args_len == 2:  #223 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Running):  #223 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Running, 'Running', 2)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_19[1]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                before = _coconut_match_set_name_before  #223 (line in Coconut source)

                return _coconut_tail_call_of(Progress)(countTodo=1, timeTodo=(before.execution, 0))  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            if _coconut_match_args_len == 2:  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)

                return _coconut_tail_call_of(Progress)()  #224 (line in Coconut source)






        if _coconut_match_check_1 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _progress_of:', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    _Output = _coconut.TypeAliasType("_Output", '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    _Output = _coconut_type_alias('_Output', '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]', _coconut.globals())  #230 (line in Coconut source)



@_coconut_tco  #233 (line in Coconut source)
def _locked_output(opts: ShakeOptions) -> IO[_Output]:  #233 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda lock: lambda level, msg: (  #234 (line in Coconut source)
        withMVar(lock, lambda _: opts.shakeOutput(level, shakeAbbreviationsApply(opts, msg)))),  #235 (line in Coconut source)
        newMVar(()))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_locked_output)  #233 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _diagnostic(opts: ShakeOptions, output: _Output, msg: _coconut.typing.Callable[[], str]) -> IO[Unit]:  #239 (line in Coconut source)
    if opts.shakeVerbosity >= Diagnostic():  #240 (line in Coconut source)
        return _coconut_tail_call_of(output)(Diagnostic(), f"% {msg()}")  #240 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diagnostic)  #239 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def runState(state: RunState, one_shot: bool, actions: T.List[Action[T.Any]]) -> IO[T.List[IO[T.Any]]]:  #243 (line in Coconut source)
    """
    run :: RunState -> Bool -> [Action ()] -> IO [IO ()]
    -- runs the rules' actions and these, and gives what's left to do once the
    --  database is closed
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_locked_output(state.opts),  #249 (line in Coconut source)
        (lambda output: (bind)(createInternalState  #250 (line in Coconut source)
            , (lambda cleanup: ((finally_)(_run(state, one_shot, actions, output, cleanup), closeInternalState(cleanup)))))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #243 (line in Coconut source)


@do  #256 (line in Coconut source)
async def _run(  #257 (line in Coconut source)
    state: RunState, one_shot: bool, actions: T.List[Action[T.Any]], output: _Output, cleanup: InternalState  #258 (line in Coconut source)
    ) -> IO[T.List[IO[T.Any]]]:  #259 (line in Coconut source)
    opts = state.opts  #260 (line in Coconut source)
    time = await offsetTime  #261 (line in Coconut source)
    failure: IORef[Maybe[(_coconut.typing.Tuple[str, BaseException])]] = await newIORef(nothing)  #262 (line in Coconut source)
    after = await newIORef(())  #263 (line in Coconut source)
    absent = await newIORef(())  #264 (line in Coconut source)
    locals_ = await newIORef(())  #265 (line in Coconut source)
    step = await _next_step(state.database)  #266 (line in Coconut source)
    progress = (fmap)(lambda failed: progressOf(state, step, (fmap)(_coconut.operator.itemgetter((0)), failed)), readIORef(failure))  #267 (line in Coconut source)
    await _in_directory(state, "When running")  #268 (line in Coconut source)
    watch = await _watch(opts.shakeLintWatch)  #269 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def _coconut_lambda_0(pool: Pool):  #270 (line in Coconut source)
        return _coconut_tail_call_of(Global)(  #270 (line in Coconut source)
            opts,  #271 (line in Coconut source)
            state.database,  #272 (line in Coconut source)
            pool,  #273 (line in Coconut source)
            state.rules,  #274 (line in Coconut source)
            output,  #275 (line in Coconut source)
            _coconut_partial(_diagnostic, opts, output),  #276 (line in Coconut source)
            lambda: unIO(time),  #277 (line in Coconut source)
            _coconut_partial(_after_rule, state, watch),  #278 (line in Coconut source)
            after,  #279 (line in Coconut source)
            absent,  #280 (line in Coconut source)
            cleanup,  #281 (line in Coconut source)
            progress,  #282 (line in Coconut source)
            step,  #283 (line in Coconut source)
            one_shot)  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Pool": lambda: Pool})  #270 (line in Coconut source)



    shared = (_coconut_lambda_0)  #270 (line in Coconut source)
    roots = [*state.rules.actions, *actions]  #286 (line in Coconut source)
    await _timing(opts, output, "Running rules", withAsync(  #287 (line in Coconut source)
        opts.shakeProgress(progress),  #288 (line in Coconut source)
        lambda _: runPool(opts.shakeThreads, lambda pool: _start_all(shared(pool), roots, failure, locals_))))  #289 (line in Coconut source)
    if TYPE_CHECKING:  #291 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(throwIO(exc)) for [_coconut_wildcard, exc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #291 (line in Coconut source)
    else:  #291 (line in Coconut source)
        @_coconut_tco  #291 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #291 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)
            _coconut_match_check_2 = False  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #291 (line in Coconut source)
                exc = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #291 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #291 (line in Coconut source)
            if _coconut_match_args_len == 1:  #291 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #291 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #291 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_20[1]  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_2 = True  #291 (line in Coconut source)
            if _coconut_match_check_2:  #291 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #291 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #291 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'await maybe(\\pure(()), (def ((_, exc)) => throwIO(exc)), await readIORef(failure))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #291 (line in Coconut source)
            if _coconut_match_check_2 is False:  #291 (line in Coconut source)
                raise _coconut_FunctionMatchError('await maybe(\\pure(()), (def ((_, exc)) => throwIO(exc)), await readIORef(failure))', _coconut_match_args, _coconut_match_kwargs)  #291 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(exc)  #291 (line in Coconut source)

    await maybe(pure(()), (((lambda _coconut_lambda_arg_0: ([(throwIO(exc)) for [_coconut_wildcard, exc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), await readIORef(failure))  #291 (line in Coconut source)
    await _check_finished(state)  #292 (line in Coconut source)
    if not roots and opts.shakeVerbosity >= Info():  #293 (line in Coconut source)
        await output(Info(), "Warning: No want/action statements, nothing to do")  #294 (line in Coconut source)
    end = await time  #295 (line in Coconut source)
    done = mergeLocals(Local(), await readIORef(locals_))  #296 (line in Coconut source)
    await _record_special(  #297 (line in Coconut source)
        state.database, _RootQ(), _root_number, step, flattenDepends(done.depends), (*done.traces, Trace("", end, end)))  #298 (line in Coconut source)
    if (isinstance)(opts.shakeLint, Just):  #300 (line in Coconut source)
        await _timing(opts, output, "Lint checking", _lint(state, await readIORef(absent)))  #301 (line in Coconut source)
        await when(opts.shakeVerbosity >= Verbose(), output(Verbose(), "Lint checking succeeded"))  #302 (line in Coconut source)
    await mapM_((lambda path:  #303 (line in Coconut source)
        ((seqM)(((when_at)(output(Info(), f"Writing report to {path}"), (Info(), opts))), profileState(state, path))))  #304 (line in Coconut source)
        , opts.shakeReport)  #305 (line in Coconut source)
    await mapM_((lambda path:  #306 (line in Coconut source)
        ((seqM)(  #308 (line in Coconut source)
        ((when_at)(output(Info(), f"Writing live list to {path}"), (Info(), opts))),  #307 (line in Coconut source)
        _write_live(path, liveFiles(state)))))  #308 (line in Coconut source)
        , opts.shakeLiveFiles)  #309 (line in Coconut source)
    return pure(list(await readIORef(after)))  #310 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #256 (line in Coconut source)


if TYPE_CHECKING:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    def when_at(io: IO[Unit], at: (_coconut.typing.Tuple[Verbosity, ShakeOptions])) -> IO[Unit]:  #313 (line in Coconut source)

        if _coconut.isinstance(at, _coconut.abc.Sequence) and _coconut.len(at) == 2:  #315 (line in Coconut source)
            level = at[0]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            opts = at[1]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            return when(opts.shakeVerbosity >= level, io)  #315 (line in Coconut source)


        raise _coconut.NotImplementedError  #313 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(io: IO[Unit], at: (_coconut.typing.Tuple[Verbosity, ShakeOptions])) -> None:  #313 (line in Coconut source)
        if _coconut.isinstance(at, _coconut.tuple) and _coconut.len(at) == 2:  #313 (line in Coconut source)
            pass  #313 (line in Coconut source)
        else:  #313 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(at, at if not _coconut.isinstance(at, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #313 (line in Coconut source)

else:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    @_coconut_match_params('2 io, at', {"io": 'IO[Unit]', "at": '(_coconut.typing.Tuple[Verbosity, ShakeOptions])', "return": 'IO[Unit]'})  #314 (line in Coconut source)
    def when_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        if not _coconut_match_check_3:  #315 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("io" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_match_args[0]  #315 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #315 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #315 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_21[0]  #315 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_21[1]  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_3 = True  #315 (line in Coconut source)
            if _coconut_match_check_3:  #315 (line in Coconut source)
                io = _coconut_match_set_name_io  #315 (line in Coconut source)
                level = _coconut_match_set_name_level  #315 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #315 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #315 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def when_at:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #315 (line in Coconut source)

                return _coconut_tail_call_of(when)(opts.shakeVerbosity >= level, io)  #315 (line in Coconut source)



        if _coconut_match_check_3 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def when_at:', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def _timing(opts: ShakeOptions, output: _Output, what: str, io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #318 (line in Coconut source)
    if opts.shakeTimings and opts.shakeVerbosity >= Info():  #322 (line in Coconut source)
        return _coconut_tail_call_of((bind))(offsetTime, (lambda time: (bind)(io,  #320 (line in Coconut source)
                (lambda x: (bind)(time, (lambda seconds: (fmap)(lambda _: x, output(Info(), f"{what} took {showDuration(seconds)}"))))))))  #321 (line in Coconut source)
    return io  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timing)  #318 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _in_directory(state: RunState, when_: str) -> IO[Unit]:  #327 (line in Coconut source)
    if (isinstance)(state.opts.shakeLint, Just):  #328 (line in Coconut source)
        return _coconut_tail_call_of(lintCurrentDirectory)(state.directory, when_)  #328 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_directory)  #327 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _after_rule(state: RunState, watch: _coconut.typing.Callable[[str], IO[Unit]], key: T.Any) -> Action[Unit]:  #331 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(producesCheck, ((seqM)(  #332 (line in Coconut source)
        liftAction(_in_directory(state, showKey(key))), lintTrackFinished) if  #333 (line in Coconut source)
        (isinstance)(state.opts.shakeLint, Just)  #334 (line in Coconut source)
        else pure(()))),  #335 (line in Coconut source)
        (liftAction(watch(showKey(key))) if state.opts.shakeLintWatch else pure(())))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_rule)  #331 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _start_all(  #339 (line in Coconut source)
    shared: Global, roots: T.List[Action[T.Any]], failure: IORef[T.Any], locals_: IORef[T.Tuple[Local, ...]]  #340 (line in Coconut source)
    ) -> IO[Unit]:  #341 (line in Coconut source)
    if roots:  #347 (line in Coconut source)
        return _coconut_tail_call_of(mapM_)(lambda root: (bind)(newIORef(Local()), (lambda local: addPool(PoolStart, shared.pool, runAction(  #342 (line in Coconut source)
            Env(shared, None, 0, shared.opts.shakeVerbosity, nothing, local), root, _coconut_lambda_partial(either  #343 (line in Coconut source)
                , lambda exc: (bind)(shakeException(shared, None, exc), _coconut_partial(_fail, shared.opts, failure)),  #344 (line in Coconut source)
                lambda _: (bind)(readIORef(local), (lambda did: atomicModifyIORef(locals_, lambda others: ((*others, did), ()))))))))),  #345 (line in Coconut source)
            roots)  #347 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_all)  #339 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _fail(opts: ShakeOptions, failure: IORef[T.Any], exc: ShakeException) -> IO[Unit]:  #350 (line in Coconut source)
    if opts.shakeStaunch:  #354 (line in Coconut source)
        return _coconut_tail_call_of(atomicModifyIORef)(failure, lambda first: (first if (isinstance)(first, Just) else Just((  #352 (line in Coconut source)
                shakeAbbreviationsApply(opts, exc.shakeExceptionTarget), exc)), ()))  #353 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(exc)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #350 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _check_finished(state: RunState) -> IO[Unit]:  #359 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: [showKey(entry.key) for entry in _entries(state) if (isinstance)(statusOf(entry), Running)]),  #360 (line in Coconut source)
        (lambda stuck: throwIO(errorComplexRecursion(stuck)) if stuck else pure(())))  #361 (line in Coconut source)


# Lint's checks at the end:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_finished)  #359 (line in Coconut source)


def _file_times(patterns: _coconut.typing.Sequence[str]) -> T.Dict[str, int]:  #368 (line in Coconut source)
    return {path: _os.stat(path).st_mtime_ns for path in unIO(getDirectoryFilesIO(".", patterns))}  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_times)  #368 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _watch(patterns: _coconut.typing.Sequence[str]) -> IO[_coconut.typing.Callable[[str], IO[Unit]]]:  #372 (line in Coconut source)
    if patterns:  #380 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda before: lambda key: (bind)(IO(lambda: _file_times(patterns)),  #374 (line in Coconut source)
                (lambda now: pure(()) if now == before else throwIO(errorStructured(  #375 (line in Coconut source)
                    "Lint checking error - watched files have changed",  #376 (line in Coconut source)
                    [("When", Just(key)), *_file_changes(before, now)],  #377 (line in Coconut source)
                    "")))),  #378 (line in Coconut source)
            IO(lambda: _file_times(patterns)))  #374 (line in Coconut source)
    return _coconut_tail_call_of(pure)(lambda _: pure(()))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #372 (line in Coconut source)


def _file_changes(before: T.Dict[str, int], now: T.Dict[str, int]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Maybe[str]])]:  #385 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #386 (line in Coconut source)
        (lambda: [("Created", Just(path)) for path in now if path not in before],  #387 (line in Coconut source)
        lambda: [("Deleted", Just(path)) for path in before if path not in now],  #388 (line in Coconut source)
        lambda: [("Changed", Just(path)) for path in now if path in before and before[path] != now[path]]))))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_changes)  #385 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _lint(state: RunState, absent: T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]) -> IO[Unit]:  #393 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_in_directory(state, "After completion"), IO(  #394 (line in Coconut source)
        lambda: (_and_then)(_check_values(state), _check_absent(state, absent))))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #393 (line in Coconut source)


def _and_then(first: Unit, second: Unit) -> Unit:  #399 (line in Coconut source)
    return second  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #399 (line in Coconut source)


def _check_values(state: RunState) -> (_coconut.typing.Tuple[()]):  #402 (line in Coconut source)
    """Checks that everything still has the value that rules used."""  #403 (line in Coconut source)
    changed = [  #404 (line in Coconut source)
        (entry.key, status.result.value, now.x)  #405 (line in Coconut source)
        for entry in _entries(state) for status in [statusOf(entry),] if (isinstance)(status, Ready)  #406 (line in Coconut source)
        for now in [unIO(state.rules.builtinRules[type(entry.key)].lint(entry.key, status.result.value)),] if  #407 (line in Coconut source)
        (isinstance)(now, Just)]  #408 (line in Coconut source)
    if changed:  #410 (line in Coconut source)
        raise errorStructured(  #411 (line in Coconut source)
            "Lint checking error - "  #412 (line in Coconut source)
            + ("value has" if len(changed) == 1 else f"{len(changed)} values have")  #413 (line in Coconut source)
            + " changed since being depended upon",  #414 (line in Coconut source)
            [line for key, old, now in changed for line in (  #415 (line in Coconut source)
                ("Key", Just(showKey(key))), ("Old", Just(show(old))), ("New", Just(now)))],  #416 (line in Coconut source)
            "")  #418 (line in Coconut source)
    return ()  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_values)  #402 (line in Coconut source)


def _check_absent(state: RunState, absent: T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]) -> (_coconut.typing.Tuple[()]):  #423 (line in Coconut source)
    """Checks that nothing was written that has a rule, or that something needs."""  #424 (line in Coconut source)
    bad = [(by, key) for by, key in dict.fromkeys(absent) if key in state.database.entries]  #425 (line in Coconut source)
    if bad:  #426 (line in Coconut source)
        raise errorStructured(  #427 (line in Coconut source)
            "Lint checking error - "  #428 (line in Coconut source)
            + ("value did not have its" if len(bad) == 1 else f"{len(bad)} values did not have their")  #429 (line in Coconut source)
            + " creation tracked",  #430 (line in Coconut source)
            [line for by, key in bad for line in (("Rule", Just(showKey(by))), ("Created", Just(showKey(key))))],  #431 (line in Coconut source)
            "")  #432 (line in Coconut source)
    return ()  #434 (line in Coconut source)


# What can be found out about a build:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_absent)  #423 (line in Coconut source)


def liveFiles(state: RunState) -> T.List[str]:  #440 (line in Coconut source)
    """
    liveFiles :: Database -> IO [FilePath]
    -- every file that was needed
    """  #444 (line in Coconut source)
    return [  #445 (line in Coconut source)
        entry.key.path  #446 (line in Coconut source)
        for entry in _entries(state)  #447 (line in Coconut source)
        if (isinstance)(entry.key, FileQ) and (isinstance)(statusOf(entry), Ready)]  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liveFiles)  #440 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _write_live(path: str, files: T.List[str]) -> IO[Unit]:  #452 (line in Coconut source)
    return _coconut_tail_call_of((putStr if path == "-" else _coconut_partial(writeFile, path)))("".join((f"{file}\n" for file in files)))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_live)  #452 (line in Coconut source)


def errorsOf(state: RunState) -> T.List[(_coconut.typing.Tuple[str, BaseException])]:  #456 (line in Coconut source)
    """
    errorsState :: RunState -> IO [(String, SomeException)]
    """  #459 (line in Coconut source)
    return [(showKey(entry.key), status.error) for entry in _entries(state) for status in [statusOf(entry),] if  #460 (line in Coconut source)
        (isinstance)(status, Failed)]  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorsOf)  #456 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def profileState(state: RunState, path: str) -> IO[Unit]:  #464 (line in Coconut source)
    """
    profileState :: RunState -> FilePath -> IO ()
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: {  #468 (line in Coconut source)
        entry: result.x  #469 (line in Coconut source)
        for entry in list(state.database.entries.values()) if not (isinstance)(entry.key, _StepQ)  #470 (line in Coconut source)
        for result in [_last_result(statusOf(entry)),] if (isinstance)(result, Just)}),  #471 (line in Coconut source)
        _coconut_partial(writeProfile, path))  #472 (line in Coconut source)


# What it's all for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(profileState)  #464 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def shakeRunAfter(opts: ShakeOptions, after: T.List[IO[T.Any]]) -> IO[Unit]:  #478 (line in Coconut source)
    """
    shakeRunAfter :: ShakeOptions -> [IO ()] -> IO ()
    -- does what runAfter was given
    """  #482 (line in Coconut source)
    if after:  #488 (line in Coconut source)
        return _coconut_tail_call_of(_timing)(  #483 (line in Coconut source)
            opts,  #484 (line in Coconut source)
            lambda _, msg: opts.shakeOutput(Info(), msg),  #485 (line in Coconut source)
            f"Running {len(after)} after actions",  #486 (line in Coconut source)
            mapM_(ident, after[::-1]))  #487 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeRunAfter)  #478 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def getTargets(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[T.List[(_coconut.typing.Tuple[str, Maybe[str]])]]:  #491 (line in Coconut source)
    """
    getTargets :: ShakeOptions -> Rules () -> IO [(String, Maybe String)]
    -- the names and patterns of rules, with what withTargetDocs said about them
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: [tuple(target) for target in found.targets], runRules(opts, rules))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTargets)  #491 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def getHelpSuffix(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[T.List[str]]:  #499 (line in Coconut source)
    """
    getHelpSuffix :: ShakeOptions -> Rules () -> IO [String]
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.helpSuffix) if TYPE_CHECKING else _coconut.operator.attrgetter("helpSuffix")), (list, 0, False)), runRules(opts, rules))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHelpSuffix)  #499 (line in Coconut source)


__all__ = [  #506 (line in Coconut source)
    "RunState",  #507 (line in Coconut source)
    "openState",  #508 (line in Coconut source)
    "closeState",  #509 (line in Coconut source)
    "resetState",  #510 (line in Coconut source)
    "progressOf",  #511 (line in Coconut source)
    "runState",  #512 (line in Coconut source)
    "liveFiles",  #513 (line in Coconut source)
    "errorsOf",  #514 (line in Coconut source)
    "profileState",  #515 (line in Coconut source)
    "shakeRunAfter",  #516 (line in Coconut source)
    "getTargets",  #517 (line in Coconut source)
    "getHelpSuffix"]  #518 (line in Coconut source)
