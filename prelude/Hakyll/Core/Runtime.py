#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x81286c6f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hakyll/Core/Runtime.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Runtime (the hakyll package): makes the items that are out of date,
several at a time, each when what it needs is ready.

What there is to do is a Scheduler, an immutable record, which the threads
change with atomicModifyIORef.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #16 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #17 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #18 (line in Coconut source)
from prelude.Control.Exception import try_  #19 (line in Coconut source)
from prelude.Control.Monad import mapM_  #20 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #20 (line in Coconut source)
from prelude.Control.Monad import unless  #20 (line in Coconut source)
from prelude.Control.Monad import void  #20 (line in Coconut source)
from prelude.Control.Monad import when  #20 (line in Coconut source)
from prelude.Data.Graph import CyclicSCC  #21 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #21 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #22 (line in Coconut source)
from prelude.Data.IORef import IORef  #22 (line in Coconut source)
from prelude.Data.IORef import newIORef  #22 (line in Coconut source)
from prelude.Data.IORef import readIORef  #22 (line in Coconut source)
from prelude.Data.Set import Set  #23 (line in Coconut source)
from prelude.GHC.Conc import getNumCapabilities  #24 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerDone  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerError  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerErrorMessages  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerRead  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerRequire  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerResult  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerResult  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerSnapshot  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerWrite  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import runCompiler  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Snapshot  #25 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import save  #39 (line in Coconut source)
from prelude.Hakyll.Core.Configuration import Configuration  #40 (line in Coconut source)
from prelude.Hakyll.Core.Configuration import shouldIgnoreFile  #40 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import Dependency  #41 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import DependencyFacts  #41 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import outOfDate  #41 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #42 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #43 (line in Coconut source)
from prelude.Hakyll.Core.Provider import newProvider  #44 (line in Coconut source)
from prelude.Hakyll.Core.Provider import Provider  #44 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceModified  #44 (line in Coconut source)
from prelude.Hakyll.Core.Routes import Routes  #45 (line in Coconut source)
from prelude.Hakyll.Core.Routes import runRoutes  #45 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import Rules  #46 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import RuleSet  #46 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import runRules  #46 (line in Coconut source)
from prelude.Hakyll.Core.Store import Found  #47 (line in Coconut source)
from prelude.Hakyll.Core.Store import Store  #47 (line in Coconut source)
from prelude.Hakyll.Core.Util.File import makeDirectories  #48 (line in Coconut source)
from prelude.Hakyll.Core.Util.File import removeDirectory  #48 (line in Coconut source)
from prelude.Hakyll.Core.Writable import write  #49 (line in Coconut source)
from prelude.System.Exit import ExitCode  #50 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #50 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #50 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #51 (line in Coconut source)
import prelude.Hakyll.Core.Logger as Logger  #52 (line in Coconut source)
import prelude.Hakyll.Core.Store as Stores  #53 (line in Coconut source)

_FACTS = ["Hakyll.Core.Runtime.run", "facts"]  #55 (line in Coconut source)


class _coconut_union_RunMode(_coconut.union_base):  #58 (line in Coconut source)
    """
    data RunMode = RunModeNormal | RunModePrintOutOfDate
    """  #61 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RunModeNormal], _coconut.typing.Type[RunModePrintOutOfDate]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RunMode]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('RunModeNormal', 'RunModePrintOutOfDate')  #58 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RunMode = _coconut.class_named(_coconut_py_str('RunMode'))(_coconut_union_RunMode)  #58 (line in Coconut source)
class RunModeNormal(_coconut_union_RunMode, _coconut.collections.namedtuple("RunModeNormal", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class RunModePrintOutOfDate(_coconut_union_RunMode, _coconut.collections.namedtuple("RunModePrintOutOfDate", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)



#: What there is to make, and how
if TYPE_CHECKING:  #58 (line in Coconut source)
    RunMode = RunModeNormal | RunModePrintOutOfDate  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_RunMode.__union_variants__ = (RunModeNormal, RunModePrintOutOfDate)  #58 (line in Coconut source)
    _coconut_union_RunMode.__union__ = _coconut_union_RunMode  #58 (line in Coconut source)
    RunMode = _coconut_union_RunMode  #58 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    _Todo = _coconut.TypeAliasType("_Todo", 'T.Mapping[Identifier, Compiler[Item[T.Any]]]')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _Todo = _coconut_type_alias('_Todo', 'T.Mapping[Identifier, Compiler[Item[T.Any]]]', _coconut.globals())  #67 (line in Coconut source)



class Scheduler(_coconut.NamedTuple("Scheduler", [("schedulerQueue", 'T.Tuple[Identifier, ...]'), ("schedulerTodo", '_Todo'), ("schedulerWorking", 'Set[Identifier]'), ("schedulerDone", 'Set[Identifier]'), ("schedulerSnapshots", 'Set[(_coconut.typing.Tuple[Identifier, Snapshot])]'), ("schedulerRoutes", 'T.Mapping[str, Identifier]'), ("schedulerBlocked", 'Set[Identifier]'), ("schedulerTriggers", 'T.Mapping[Identifier, Set[Identifier]]'), ("schedulerStarved", 'int'), ("schedulerFacts", 'DependencyFacts'), ("schedulerErrors", 'T.Tuple[(_coconut.typing.Tuple[Maybe[Identifier], str]), ...]')])):  #70 (line in Coconut source)
    """
    data Scheduler = Scheduler {
        schedulerQueue :: Seq Identifier,  -- what to do next, maybe more than once
        schedulerTodo :: Map Identifier (Compiler SomeItem),  -- what isn't done
        schedulerWorking :: Set Identifier,
        schedulerDone :: Set Identifier,
        schedulerSnapshots :: Set (Identifier, Snapshot),
        schedulerRoutes :: Map FilePath Identifier,  -- what was written, and by which
        schedulerBlocked :: Set Identifier,  -- waiting for others
        schedulerTriggers :: Map Identifier (Set Identifier),  -- what waits for each
        schedulerStarved :: Int,  -- how many threads stopped, having nothing to do
        schedulerFacts :: DependencyFacts,
        schedulerErrors :: [(Maybe Identifier, String)]
    }
    """  #97 (line in Coconut source)


    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('schedulerQueue', 'schedulerTodo', 'schedulerWorking', 'schedulerDone', 'schedulerSnapshots', 'schedulerRoutes', 'schedulerBlocked', 'schedulerTriggers', 'schedulerStarved', 'schedulerFacts', 'schedulerErrors')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        schedulerQueue: T.Tuple[Identifier, ...]  #70 (line in Coconut source)
        schedulerTodo: _Todo  #70 (line in Coconut source)
        schedulerWorking: Set[Identifier]  #70 (line in Coconut source)
        schedulerDone: Set[Identifier]  #70 (line in Coconut source)
        schedulerSnapshots: Set[(_coconut.typing.Tuple[Identifier, Snapshot])]  #70 (line in Coconut source)
        schedulerRoutes: T.Mapping[str, Identifier]  #70 (line in Coconut source)
        schedulerBlocked: Set[Identifier]  #70 (line in Coconut source)
        schedulerTriggers: T.Mapping[Identifier, Set[Identifier]]  #70 (line in Coconut source)
        schedulerStarved: int  #70 (line in Coconut source)
        schedulerFacts: DependencyFacts  #70 (line in Coconut source)
        schedulerErrors: T.Tuple[(_coconut.typing.Tuple[Maybe[Identifier], str]), ...]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schedulerQueue, schedulerTodo, schedulerWorking, schedulerDone, schedulerSnapshots, schedulerRoutes, schedulerBlocked, schedulerTriggers, schedulerStarved, schedulerFacts, schedulerErrors,) = _coconut.data_field_getters(11)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    def __new__(cls,  #70 (line in Coconut source)
        schedulerQueue: T.Tuple[Identifier, ...]=(),  #71 (line in Coconut source)
        schedulerTodo: _Todo=frozendict(),  #72 (line in Coconut source)
        schedulerWorking: Set[Identifier]=frozenset(),  #73 (line in Coconut source)
        schedulerDone: Set[Identifier]=frozenset(),  #74 (line in Coconut source)
        schedulerSnapshots: Set[(_coconut.typing.Tuple[Identifier, Snapshot])]=frozenset(),  #75 (line in Coconut source)
        schedulerRoutes: T.Mapping[str, Identifier]=frozendict(),  #76 (line in Coconut source)
        schedulerBlocked: Set[Identifier]=frozenset(),  #77 (line in Coconut source)
        schedulerTriggers: T.Mapping[Identifier, Set[Identifier]]=frozendict(),  #78 (line in Coconut source)
        schedulerStarved: int=0,  #79 (line in Coconut source)
        schedulerFacts: DependencyFacts=frozendict(),  #80 (line in Coconut source)
        schedulerErrors: T.Tuple[(_coconut.typing.Tuple[Maybe[Identifier], str]), ...]=()):  #81 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (schedulerQueue, schedulerTodo, schedulerWorking, schedulerDone, schedulerSnapshots, schedulerRoutes, schedulerBlocked, schedulerTriggers, schedulerStarved, schedulerFacts, schedulerErrors))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #70 (line in Coconut source)
        _field_defaults = {"schedulerQueue": __new__.__defaults__[0], "schedulerTodo": __new__.__defaults__[1], "schedulerWorking": __new__.__defaults__[2], "schedulerDone": __new__.__defaults__[3], "schedulerSnapshots": __new__.__defaults__[4], "schedulerRoutes": __new__.__defaults__[5], "schedulerBlocked": __new__.__defaults__[6], "schedulerTriggers": __new__.__defaults__[7], "schedulerStarved": __new__.__defaults__[8], "schedulerFacts": __new__.__defaults__[9], "schedulerErrors": __new__.__defaults__[10]}  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schedulerQueue', 'schedulerTodo', 'schedulerWorking', 'schedulerDone', 'schedulerSnapshots', 'schedulerRoutes', 'schedulerBlocked', 'schedulerTriggers', 'schedulerStarved', 'schedulerFacts', 'schedulerErrors'))  #70 (line in Coconut source)

class _coconut_union_SchedulerStep(_coconut.union_base):  #100 (line in Coconut source)
    """
    data SchedulerStep = SchedulerWork Identifier (Compiler SomeItem) Int | SchedulerStarve | SchedulerFinish | SchedulerError
    -- what a thread does next. The Int is how many other threads can start again
    """  #104 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SchedulerWork], _coconut.typing.Type[SchedulerStarve], _coconut.typing.Type[SchedulerFinish], _coconut.typing.Type[SchedulerError]], ...]]'  #100 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SchedulerStep]]'  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        _coconut_union_variants = ('SchedulerWork', 'SchedulerStarve', 'SchedulerFinish', 'SchedulerError')  #100 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SchedulerStep = _coconut.class_named(_coconut_py_str('SchedulerStep'))(_coconut_union_SchedulerStep)  #100 (line in Coconut source)
class SchedulerWork(_coconut_union_SchedulerStep, _coconut.NamedTuple("SchedulerWork", [("name", 'Identifier'), ("compiler", 'Compiler[Item[T.Any]]'), ("resume", 'int')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('name', 'compiler', 'resume')  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        name: Identifier  #105 (line in Coconut source)
        compiler: Compiler[Item[T.Any]]  #105 (line in Coconut source)
        resume: int  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, compiler, resume,) = _coconut.data_field_getters(3)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'compiler', 'resume'))  #105 (line in Coconut source)
class SchedulerStarve(_coconut_union_SchedulerStep, _coconut.collections.namedtuple("SchedulerStarve", ()), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ()  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

class SchedulerFinish(_coconut_union_SchedulerStep, _coconut.collections.namedtuple("SchedulerFinish", ()), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class SchedulerError(_coconut_union_SchedulerStep, _coconut.collections.namedtuple("SchedulerError", ()), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ()  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)



if TYPE_CHECKING:  #100 (line in Coconut source)
    SchedulerStep = SchedulerWork | SchedulerStarve | SchedulerFinish | SchedulerError  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _coconut_union_SchedulerStep.__union_variants__ = (SchedulerWork, SchedulerStarve, SchedulerFinish, SchedulerError)  #100 (line in Coconut source)
    _coconut_union_SchedulerStep.__union__ = _coconut_union_SchedulerStep  #100 (line in Coconut source)
    SchedulerStep = _coconut_union_SchedulerStep  #100 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def _with_error(name: Maybe[Identifier], message: str, s: Scheduler) -> Scheduler:  #111 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(schedulerErrors=(*s.schedulerErrors, (name, message)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_error)  #111 (line in Coconut source)


def _mark_out_of_date(  #115 (line in Coconut source)
    universe: _Todo,  #116 (line in Coconut source)
    content: Set[Identifier],  #117 (line in Coconut source)
    metadata: Set[Identifier],  #118 (line in Coconut source)
    s: Scheduler) -> (  #119 (line in Coconut source)
    _coconut.typing.Tuple[Scheduler, T.List[str]]):  #120 (line in Coconut source)
    old, facts, messages = outOfDate(list(universe), content, metadata, s.schedulerFacts)  #121 (line in Coconut source)
    todo = {name: compiler for name, compiler in universe.items() if name in old}  #122 (line in Coconut source)
    return s._replace(  #123 (line in Coconut source)
        schedulerQueue=(*s.schedulerQueue, *todo),  #124 (line in Coconut source)
        schedulerDone=s.schedulerDone | frozenset(  #125 (line in Coconut source)
            (name for name in universe if name not in old)),  #126 (line in Coconut source)
        schedulerTodo=frozendict({**s.schedulerTodo, **todo}),  #128 (line in Coconut source)
        schedulerFacts=facts), messages  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mark_out_of_date)  #115 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _pop(s: Scheduler) -> (_coconut.typing.Tuple[Scheduler, SchedulerStep]):  #133 (line in Coconut source)
    """The next thing to do."""  #134 (line in Coconut source)
    busy = (  #135 (line in Coconut source)
        s.schedulerDone | s.schedulerWorking | s.schedulerBlocked  #136 (line in Coconut source)
        if s.schedulerQueue  #137 (line in Coconut source)
        else frozenset())  #138 (line in Coconut source)
    position = next(  #140 (line in Coconut source)
        (i for i, name in enumerate(s.schedulerQueue) if name not in busy), None)  #141 (line in Coconut source)
    if position is None:  #143 (line in Coconut source)
        return _coconut_tail_call_of(_pop_nothing)(s._replace(schedulerQueue=()))  #144 (line in Coconut source)
    name = s.schedulerQueue[position]  #145 (line in Coconut source)
    rest = s._replace(schedulerQueue=s.schedulerQueue[position + 1:])  #146 (line in Coconut source)
    if name not in s.schedulerTodo:  #147 (line in Coconut source)
        return _with_error(Just(name), "Compiler not found", rest), SchedulerError()  #148 (line in Coconut source)
    return (  #149 (line in Coconut source)
        rest._replace(schedulerWorking=s.schedulerWorking | {name}),  #150 (line in Coconut source)
        SchedulerWork(name, s.schedulerTodo[name], 0))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop)  #133 (line in Coconut source)


def _pop_nothing(s: Scheduler) -> (_coconut.typing.Tuple[Scheduler, SchedulerStep]):  #155 (line in Coconut source)
    if s.schedulerWorking:  #156 (line in Coconut source)
        return s._replace(schedulerStarved=s.schedulerStarved + 1), SchedulerStarve()  #157 (line in Coconut source)
    if not s.schedulerBlocked:  #158 (line in Coconut source)
        return s, SchedulerFinish()  #159 (line in Coconut source)
    cycles = _cycles(s)  #160 (line in Coconut source)
    return _with_error(  #161 (line in Coconut source)
        Nothing(),  #162 (line in Coconut source)
        "Dependency cycles: " + "; ".join(  #163 (line in Coconut source)
            (" -> ".join(map(show, names)) for names in cycles))  #164 (line in Coconut source)
        if cycles  #166 (line in Coconut source)
        else "Possible dependency cycle in: " + ", ".join(  #167 (line in Coconut source)
            map(show, sorted(s.schedulerBlocked))),  #168 (line in Coconut source)
        s), SchedulerError()  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop_nothing)  #155 (line in Coconut source)


def _cycles(s: Scheduler) -> T.List[T.List[Identifier]]:  #174 (line in Coconut source)
    _coconut_where_edges_0 = collectby(_coconut.operator.itemgetter((0)), [  #178 (line in Coconut source)
        (name, needed)  #179 (line in Coconut source)
        for needed, names in s.schedulerTriggers.items()  #180 (line in Coconut source)
        for name in names]  #181 (line in Coconut source)
        , _coconut.operator.itemgetter((1)))  #182 (line in Coconut source)


    return [found.vertices for found in stronglyConnComp([  #175 (line in Coconut source)
        (name, name, sorted(needed)) for name, needed in _coconut_where_edges_0.items()  #176 (line in Coconut source)
        ]) if (isinstance)(found, CyclicSCC)]  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cycles)  #174 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _block(  #185 (line in Coconut source)
    name: Identifier,  #186 (line in Coconut source)
    needed: _coconut.typing.Sequence[(_coconut.typing.Tuple[Identifier, Snapshot])],  #187 (line in Coconut source)
    compiler: Compiler[Item[T.Any]],  #188 (line in Coconut source)
    s: Scheduler) -> (  #189 (line in Coconut source)
    _coconut.typing.Tuple[Scheduler, SchedulerStep]):  #190 (line in Coconut source)
    """Waits for what something needs, if any of that isn't done."""  #191 (line in Coconut source)
    missing = [  #192 (line in Coconut source)
        needed_name for needed_name, snapshot in needed  #193 (line in Coconut source)
        if needed_name not in s.schedulerDone and (  #194 (line in Coconut source)
            needed_name, snapshot  #195 (line in Coconut source)
        ) not in s.schedulerSnapshots]  #196 (line in Coconut source)
    if not missing:  #198 (line in Coconut source)
        return s, SchedulerWork(name, compiler, 0)  #199 (line in Coconut source)
    waiting = {  #200 (line in Coconut source)
        other: s.schedulerTriggers.get(other, frozenset()) | {name} for other in missing}  #201 (line in Coconut source)
    return _coconut_tail_call_of(_pop)(s._replace(  #203 (line in Coconut source)
        schedulerQueue=(*missing, *s.schedulerQueue, name),  #204 (line in Coconut source)
        schedulerTodo=frozendict({  #205 (line in Coconut source)
            **s.schedulerTodo, name: compilerResult(CompilerRequire(needed, compiler))}),  #206 (line in Coconut source)
        schedulerWorking=s.schedulerWorking - {name},  #208 (line in Coconut source)
        schedulerBlocked=s.schedulerBlocked | {name},  #209 (line in Coconut source)
        schedulerTriggers=frozendict({**s.schedulerTriggers, **waiting})))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #185 (line in Coconut source)


def _unblock(name: Identifier, s: Scheduler) -> (_coconut.typing.Tuple[Scheduler, int]):  #214 (line in Coconut source)
    """Lets what waits for something see whether it's ready, and says how many threads can start again."""  #215 (line in Coconut source)
    waiting = s.schedulerTriggers.get(name, frozenset())  #216 (line in Coconut source)
    return s._replace(  #217 (line in Coconut source)
        schedulerQueue=(*s.schedulerQueue, *sorted(waiting)),  #218 (line in Coconut source)
        schedulerStarved=0,  #219 (line in Coconut source)
        schedulerBlocked=s.schedulerBlocked - waiting - {name},  #220 (line in Coconut source)
        schedulerTriggers=frozendict({  #221 (line in Coconut source)
            other: names for other, names in s.schedulerTriggers.items() if other != name  #222 (line in Coconut source)
        }) if waiting else s.schedulerTriggers), s.schedulerStarved  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unblock)  #214 (line in Coconut source)


def _add_snapshot(  #227 (line in Coconut source)
    name: Identifier,  #228 (line in Coconut source)
    snapshot: Snapshot,  #229 (line in Coconut source)
    compiler: Compiler[Item[T.Any]],  #230 (line in Coconut source)
    s: Scheduler) -> (  #231 (line in Coconut source)
    _coconut.typing.Tuple[Scheduler, SchedulerStep]):  #232 (line in Coconut source)
    unblocked, resume = _unblock(  #233 (line in Coconut source)
        name, s._replace(schedulerSnapshots=s.schedulerSnapshots | {(name, snapshot)}))  #234 (line in Coconut source)
    return unblocked, SchedulerWork(name, compiler, resume)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_snapshot)  #227 (line in Coconut source)


def _finish(  #239 (line in Coconut source)
    name: Identifier,  #240 (line in Coconut source)
    dependencies: T.Tuple[Dependency, ...],  #241 (line in Coconut source)
    s: Scheduler) -> (  #242 (line in Coconut source)
    _coconut.typing.Tuple[Scheduler, SchedulerStep]):  #243 (line in Coconut source)
    unblocked, resume = _unblock(name, s._replace(  #244 (line in Coconut source)
        schedulerWorking=s.schedulerWorking - {name},  #245 (line in Coconut source)
        schedulerFacts=frozendict({**s.schedulerFacts, name: dependencies}),  #246 (line in Coconut source)
        schedulerDone=s.schedulerDone | {name}))  #247 (line in Coconut source)
    popped, step = _pop(unblocked)  #249 (line in Coconut source)
    return (  #250 (line in Coconut source)
        popped,  #251 (line in Coconut source)
        step._replace(  #252 (line in Coconut source)
            resume=step.resume + resume  #253 (line in Coconut source)
        ) if (isinstance)(step, SchedulerWork) else step)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #239 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _add_route(name: Identifier, path: str, s: Scheduler) -> Scheduler:  #258 (line in Coconut source)
    other = s.schedulerRoutes.get(path, name)  #259 (line in Coconut source)
    if other != name:  #260 (line in Coconut source)
        return _coconut_tail_call_of(_with_error)(  #261 (line in Coconut source)
            Just(name),  #262 (line in Coconut source)
            f"multiple writes for route {path}: {show(name)} and {show(other)}",  #263 (line in Coconut source)
            s)  #264 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(schedulerRoutes=frozendict({**s.schedulerRoutes, path: name}))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_route)  #258 (line in Coconut source)


class RuntimeRead(_coconut.NamedTuple("RuntimeRead", [("runtimeConfiguration", 'Configuration'), ("runtimeLogger", 'Logger.Logger'), ("runtimeProvider", 'Provider'), ("runtimeModifiedMeta", 'Set[Identifier]'), ("runtimeStore", 'Store'), ("runtimeRoutes", 'Routes'), ("runtimeUniverse", '_Todo'), ("runtimeNames", 'Set[Identifier]'), ("runtimeScheduler", 'IORef[Scheduler]')])):  #269 (line in Coconut source)
    """What every thread uses."""  #280 (line in Coconut source)


    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('runtimeConfiguration', 'runtimeLogger', 'runtimeProvider', 'runtimeModifiedMeta', 'runtimeStore', 'runtimeRoutes', 'runtimeUniverse', 'runtimeNames', 'runtimeScheduler')  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        runtimeConfiguration: Configuration  #269 (line in Coconut source)
        runtimeLogger: Logger.Logger  #269 (line in Coconut source)
        runtimeProvider: Provider  #269 (line in Coconut source)
        runtimeModifiedMeta: Set[Identifier]  #269 (line in Coconut source)
        runtimeStore: Store  #269 (line in Coconut source)
        runtimeRoutes: Routes  #269 (line in Coconut source)
        runtimeUniverse: _Todo  #269 (line in Coconut source)
        runtimeNames: Set[Identifier]  #269 (line in Coconut source)
        runtimeScheduler: IORef[Scheduler]  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runtimeConfiguration, runtimeLogger, runtimeProvider, runtimeModifiedMeta, runtimeStore, runtimeRoutes, runtimeUniverse, runtimeNames, runtimeScheduler,) = _coconut.data_field_getters(9)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runtimeConfiguration', 'runtimeLogger', 'runtimeProvider', 'runtimeModifiedMeta', 'runtimeStore', 'runtimeRoutes', 'runtimeUniverse', 'runtimeNames', 'runtimeScheduler'))  #269 (line in Coconut source)

@do  #283 (line in Coconut source)
async def run(  #284 (line in Coconut source)
    mode: RunMode,  #285 (line in Coconut source)
    config: Configuration,  #286 (line in Coconut source)
    logger: Logger.Logger,  #287 (line in Coconut source)
    rules: Rules[T.Any]  #288 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, RuleSet])]:  #289 (line in Coconut source)
    """
    run :: RunMode -> Configuration -> Logger -> Rules a -> IO (ExitCode, RuleSet)
    -- makes a site, or just says what of it's out of date
    """  #293 (line in Coconut source)
    await Logger.header(logger, "Initialising...")  #294 (line in Coconut source)
    await Logger.message(logger, "Creating store...")  #295 (line in Coconut source)
    store = await Stores.new(config.inMemoryCache, config.storeDirectory)  #296 (line in Coconut source)
    await Logger.message(logger, "Creating provider...")  #297 (line in Coconut source)
    provider, changed = await newProvider(  #298 (line in Coconut source)
        store, _coconut_partial(shouldIgnoreFile, config), config.providerDirectory)  #299 (line in Coconut source)
    await Logger.message(logger, "Running rules...")  #301 (line in Coconut source)
    rule_set = await runRules(rules, provider)  #302 (line in Coconut source)
    old_facts = await Stores.get(store, _FACTS)  #303 (line in Coconut source)
    scheduler = await newIORef(Scheduler(  #304 (line in Coconut source)
        schedulerFacts=old_facts.value if (isinstance)(old_facts, Found) else frozendict()))  #305 (line in Coconut source)
    universe = dict(rule_set.rulesCompilers)  #307 (line in Coconut source)
    await _build(mode, RuntimeRead(  #308 (line in Coconut source)
        config,  #309 (line in Coconut source)
        logger,  #310 (line in Coconut source)
        provider,  #311 (line in Coconut source)
        frozenset(changed),  #312 (line in Coconut source)
        store,  #313 (line in Coconut source)
        rule_set.rulesRoutes,  #314 (line in Coconut source)
        universe,  #315 (line in Coconut source)
        frozenset(universe), scheduler))  #316 (line in Coconut source)
    final = await readIORef(scheduler)  #318 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Logger.error(  #320 (line in Coconut source)
                logger, f"{show(name.x)}: {message}" if (isinstance)(name, Just) else message)) for  #321 (line in Coconut source)
            [name, message] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #320 (line in Coconut source)
    else:  #319 (line in Coconut source)
        @_coconut_tco  #319 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #319 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #319 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_sentinel  #319 (line in Coconut source)
                name = _coconut_sentinel  #319 (line in Coconut source)
                message = _coconut_sentinel  #319 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #319 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, message))', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #319 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #319 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, message))', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #319 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_0[1]  #319 (line in Coconut source)
            if _coconut_match_kwargs:  #319 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, message))', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)
            name = _coconut_match_set_name_name  #319 (line in Coconut source)
            message = _coconut_match_set_name_message  #319 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #319 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, message))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #319 (line in Coconut source)
            return _coconut_tail_call_of(Logger.error)(  #320 (line in Coconut source)
                    logger, f"{show(name.x)}: {message}" if (isinstance)(name, Just) else message)  #321 (line in Coconut source)

    await mapM_(  #319 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(Logger.error(  #320 (line in Coconut source)
            logger, f"{show(name.x)}: {message}" if (isinstance)(name, Just) else message)) for  #321 (line in Coconut source)
        [name, message] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #320 (line in Coconut source)
        final.schedulerErrors)  #323 (line in Coconut source)
    await unless(bool(final.schedulerErrors), (  #325 (line in Coconut source)
        (seqM)(  #327 (line in Coconut source)
        Logger.debug(logger, "Removing tmp directory..."),  #326 (line in Coconut source)
        removeDirectory(config.tmpDirectory))))  #327 (line in Coconut source)
    await Logger.flush(logger)  #329 (line in Coconut source)
    return pure((ExitFailure(1) if final.schedulerErrors else ExitSuccess(), rule_set))  #330 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #283 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def _changing(read: RuntimeRead, func: _coconut.typing.Callable[[Scheduler], Scheduler]) -> IO[Unit]:  #333 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(read.runtimeScheduler, lambda s: (func(s), ()))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #333 (line in Coconut source)


@do  #337 (line in Coconut source)
async def _build(mode: RunMode, read: RuntimeRead) -> IO[Unit]:  #338 (line in Coconut source)
    logger = read.runtimeLogger  #339 (line in Coconut source)
    await Logger.header(logger, "Checking for out-of-date items")  #340 (line in Coconut source)
    messages = await atomicModifyIORef(read.runtimeScheduler, _coconut_partial(_mark_out_of_date,  #341 (line in Coconut source)
        read.runtimeUniverse,  #342 (line in Coconut source)
        frozenset(  #343 (line in Coconut source)
            (name  #344 (line in Coconut source)
            for name in read.runtimeUniverse  #345 (line in Coconut source)
            if resourceModified(read.runtimeProvider, name))),  #346 (line in Coconut source)
        read.runtimeModifiedMeta))  #348 (line in Coconut source)
    await mapM_(_coconut_partial(Logger.debug, logger), messages)  #350 (line in Coconut source)
    _coconut_case_match_to_0 = mode  #351 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #352 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, RunModeNormal):  #352 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is RunModeNormal and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, RunModeNormal, 'RunModeNormal', 0)  #352 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #352 (line in Coconut source)
            _coconut_case_match_check_0 = True  #352 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #352 (line in Coconut source)
        await Logger.header(logger, "Compiling")  #353 (line in Coconut source)
        await _work_together(read)  #354 (line in Coconut source)
        final = await readIORef(read.runtimeScheduler)  #355 (line in Coconut source)
        await when(not final.schedulerErrors, Logger.header(logger, "Success"))  #356 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #357 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, RunModePrintOutOfDate):  #357 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is RunModePrintOutOfDate and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, RunModePrintOutOfDate, 'RunModePrintOutOfDate', 0)  #357 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #357 (line in Coconut source)
                _coconut_case_match_check_0 = True  #357 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #357 (line in Coconut source)
            await Logger.header(logger, "Out of date items:")  #358 (line in Coconut source)
            marked = await readIORef(read.runtimeScheduler)  #359 (line in Coconut source)
            await mapM_(_coconut_base_compose(show, (_coconut_partial(Logger.message, logger), 0, False)), list(marked.schedulerTodo))  #360 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #351 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, RunModeNormal) or _coconut.isinstance(_coconut_case_match_to_0, RunModePrintOutOfDate):  #351 (line in Coconut source)
                _coconut.match_already_handled()  #351 (line in Coconut source)
            else:  #351 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #351 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #351 (line in Coconut source)

    return _save_facts(read)  #361 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #337 (line in Coconut source)


@do  #364 (line in Coconut source)
async def _save_facts(read: RuntimeRead) -> IO[Unit]:  #365 (line in Coconut source)
    """Keeps what each item that's done was made from. The others are new again the next time."""  #366 (line in Coconut source)
    final = await readIORef(read.runtimeScheduler)  #367 (line in Coconut source)
    return Stores.set_(read.runtimeStore, _FACTS, frozendict({  #368 (line in Coconut source)
        name: dependencies for name, dependencies in final.schedulerFacts.items()  #369 (line in Coconut source)
        if name in final.schedulerDone}))  #370 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save_facts)  #364 (line in Coconut source)


@do  #374 (line in Coconut source)
async def _work_together(read: RuntimeRead) -> IO[Unit]:  #375 (line in Coconut source)
    """Works in as many threads as there are processors, until everything is done or something fails."""  #376 (line in Coconut source)
    threads = await getNumCapabilities  #377 (line in Coconut source)
    await Logger.message(  #378 (line in Coconut source)
        read.runtimeLogger, f"Using async runtime with {threads} threads...")  #379 (line in Coconut source)
    signal = await newEmptyMVar  #381 (line in Coconut source)
    await _spawn(read, signal, threads)  #382 (line in Coconut source)
    return readMVar(signal)  #383 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work_together)  #374 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _spawn(read: RuntimeRead, signal: MVar[Unit], number: int) -> IO[Unit]:  #386 (line in Coconut source)
    return _coconut_tail_call_of(replicateM_)(  #386 (line in Coconut source)
        number,  #387 (line in Coconut source)
        forkIO(atomicModifyIORef(read.runtimeScheduler, _pop).__bind__(_coconut_partial(_go, read, signal))))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spawn)  #386 (line in Coconut source)


if TYPE_CHECKING:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _go(read: RuntimeRead, signal: MVar[Unit], step: SchedulerStep) -> IO[Unit]:  #392 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #392 (line in Coconut source)
            if _coconut.isinstance(step, SchedulerStarve) or _coconut.isinstance(step, SchedulerFinish) or _coconut.isinstance(step, SchedulerError) or _coconut.isinstance(step, SchedulerWork):  #392 (line in Coconut source)
                pass  #392 (line in Coconut source)
            else:  #392 (line in Coconut source)
                _coconut.match_must_be_total(step)  #392 (line in Coconut source)
        if _coconut.isinstance(step, SchedulerStarve):  #394 (line in Coconut source)
            return pure(())  #394 (line in Coconut source)
        if _coconut.isinstance(step, SchedulerFinish):  #395 (line in Coconut source)
            return void(tryPutMVar(signal, ()))  #395 (line in Coconut source)
        if _coconut.isinstance(step, SchedulerError):  #396 (line in Coconut source)
            return void(tryPutMVar(signal, ()))  #396 (line in Coconut source)
        if _coconut.isinstance(step, SchedulerWork):  #397 (line in Coconut source)
            name = step.name  #397 (line in Coconut source)
            compiler = step.compiler  #397 (line in Coconut source)
            resume = step.resume  #397 (line in Coconut source)
            return ((seqM)(  #399 (line in Coconut source)
                _spawn(read, signal, resume),  #398 (line in Coconut source)
                _work(read, name, compiler).__bind__(_coconut_partial(_go, read, signal))))  #399 (line in Coconut source)


        raise _coconut.NotImplementedError  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    @_coconut_match_params('3 read, signal, step', {"read": 'RuntimeRead', "signal": 'MVar[Unit]', "step": 'SchedulerStep', "return": 'IO[Unit]'})  #392 (line in Coconut source)
    def _go(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #392 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
        if not _coconut_match_check_0:  #394 (line in Coconut source)
            if _coconut_match_args_len == 3:  #394 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, SchedulerStarve):  #394 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is SchedulerStarve and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, SchedulerStarve, 'SchedulerStarve', 0)  #394 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_0 = True  #394 (line in Coconut source)
            if _coconut_match_check_0:  #394 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #394 (line in Coconut source)

        if not _coconut_match_check_0:  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("signal" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_signal = _coconut_match_args[1]  #395 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SchedulerFinish):  #395 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is SchedulerFinish and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, SchedulerFinish, 'SchedulerFinish', 0)  #395 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_0 = True  #395 (line in Coconut source)
            if _coconut_match_check_0:  #395 (line in Coconut source)
                signal = _coconut_match_set_name_signal  #395 (line in Coconut source)

                return _coconut_tail_call_of(void)(tryPutMVar(signal, ()))  #395 (line in Coconut source)

        if not _coconut_match_check_0:  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("signal" not in _coconut_match_kwargs):  #396 (line in Coconut source)
                _coconut_match_set_name_signal = _coconut_match_args[1]  #396 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, SchedulerError):  #396 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is SchedulerError and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, SchedulerError, 'SchedulerError', 0)  #396 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_0 = True  #396 (line in Coconut source)
            if _coconut_match_check_0:  #396 (line in Coconut source)
                signal = _coconut_match_set_name_signal  #396 (line in Coconut source)

                return _coconut_tail_call_of(void)(tryPutMVar(signal, ()))  #396 (line in Coconut source)

        if not _coconut_match_check_0:  #397 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("read" not in _coconut_match_kwargs) and ("signal" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_match_args[0]  #397 (line in Coconut source)
                _coconut_match_set_name_signal = _coconut_match_args[1]  #397 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SchedulerWork):  #397 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is SchedulerWork and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, SchedulerWork, 'SchedulerWork', 3)  #397 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #397 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #397 (line in Coconut source)
                        _coconut_match_set_name_compiler = _coconut_match_temp_10[1]  #397 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_10[2]  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_0 = True  #397 (line in Coconut source)
            if _coconut_match_check_0:  #397 (line in Coconut source)
                read = _coconut_match_set_name_read  #397 (line in Coconut source)
                signal = _coconut_match_set_name_signal  #397 (line in Coconut source)
                name = _coconut_match_set_name_name  #397 (line in Coconut source)
                compiler = _coconut_match_set_name_compiler  #397 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #397 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #399 (line in Coconut source)
                    _spawn(read, signal, resume),  #398 (line in Coconut source)
                    _work(read, name, compiler).__bind__(_coconut_partial(_go, read, signal)))  #399 (line in Coconut source)



        if _coconut_match_check_0 is False:  #392 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go', _coconut_match_args, _coconut_match_kwargs)  #392 (line in Coconut source)




@do  #403 (line in Coconut source)
async def _work(  #404 (line in Coconut source)
    read: RuntimeRead,  #405 (line in Coconut source)
    name: Identifier,  #406 (line in Coconut source)
    compiler: Compiler[Item[T.Any]]  #407 (line in Coconut source)
    ) -> IO[SchedulerStep]:  #408 (line in Coconut source)
    """Does what can be done of an item, and says what to do then."""  #409 (line in Coconut source)
    result: CompilerResult[Item[T.Any]] = await runCompiler(compiler, CompilerRead(  #410 (line in Coconut source)
        read.runtimeConfiguration,  #411 (line in Coconut source)
        name,  #412 (line in Coconut source)
        read.runtimeProvider,  #413 (line in Coconut source)
        read.runtimeNames,  #414 (line in Coconut source)
        read.runtimeRoutes,  #415 (line in Coconut source)
        read.runtimeStore, read.runtimeLogger))  #416 (line in Coconut source)
    _coconut_case_match_to_1 = result  #418 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #419 (line in Coconut source)
    if TYPE_CHECKING:  #419 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #419 (line in Coconut source)
        _coconut_match_set_name_errors = _coconut_sentinel  #419 (line in Coconut source)
        errors = _coconut_sentinel  #419 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, CompilerError):  #419 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, CompilerError, 'CompilerError', 1)  # type: _coconut_matched_fields  #419 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #419 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_match_temp_11[0]  #419 (line in Coconut source)
            _coconut_case_match_check_1 = True  #419 (line in Coconut source)
    if _coconut_case_match_check_1:  #419 (line in Coconut source)
        errors = _coconut_match_set_name_errors  #419 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #419 (line in Coconut source)
        messages = compilerErrorMessages(errors) or [  #420 (line in Coconut source)
            "Compiler failed but no info given, try running with -v?",]  #421 (line in Coconut source)
        await mapM_(  #423 (line in Coconut source)
            lambda message: _changing(read, _coconut_partial(_with_error, Just(name), message)), messages)  #424 (line in Coconut source)
        return pure(SchedulerError())  #426 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #427 (line in Coconut source)
        if TYPE_CHECKING:  #427 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #427 (line in Coconut source)
            _coconut_match_set_name_snapshot = _coconut_sentinel  #427 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #427 (line in Coconut source)
            snapshot = _coconut_sentinel  #427 (line in Coconut source)
            rest = _coconut_sentinel  #427 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, CompilerSnapshot):  #427 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, CompilerSnapshot, 'CompilerSnapshot', 2)  # type: _coconut_matched_fields  #427 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #427 (line in Coconut source)
                _coconut_match_set_name_snapshot = _coconut_match_temp_12[0]  #427 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_12[1]  #427 (line in Coconut source)
                _coconut_case_match_check_1 = True  #427 (line in Coconut source)
        if _coconut_case_match_check_1:  #427 (line in Coconut source)
            snapshot = _coconut_match_set_name_snapshot  #427 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #427 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #427 (line in Coconut source)
            return atomicModifyIORef(  #428 (line in Coconut source)
                read.runtimeScheduler, _coconut_partial(_add_snapshot, name, snapshot, rest))  #429 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #431 (line in Coconut source)
            _coconut_match_set_name_needed = _coconut_sentinel  #431 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #431 (line in Coconut source)
            needed = _coconut_sentinel  #431 (line in Coconut source)
            rest = _coconut_sentinel  #431 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, CompilerRequire):  #431 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, CompilerRequire, 'CompilerRequire', 2)  # type: _coconut_matched_fields  #431 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #431 (line in Coconut source)
                _coconut_match_set_name_needed = _coconut_match_temp_13[0]  #431 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_13[1]  #431 (line in Coconut source)
                _coconut_case_match_check_1 = True  #431 (line in Coconut source)
        if _coconut_case_match_check_1:  #431 (line in Coconut source)
            needed = _coconut_match_set_name_needed  #431 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #431 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #431 (line in Coconut source)
            return atomicModifyIORef(read.runtimeScheduler, _coconut_partial(_block, name, needed, rest))  #432 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #433 (line in Coconut source)
            _coconut_match_set_name_item = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_match_set_name_written = _coconut_sentinel  #433 (line in Coconut source)
            item = _coconut_sentinel  #433 (line in Coconut source)
            written = _coconut_sentinel  #433 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, CompilerDone):  #433 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, CompilerDone, 'CompilerDone', 2)  # type: _coconut_matched_fields  #433 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #433 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_14[0]  #433 (line in Coconut source)
                _coconut_match_set_name_written = _coconut_match_temp_14[1]  #433 (line in Coconut source)
                _coconut_case_match_check_1 = True  #433 (line in Coconut source)
        if _coconut_case_match_check_1:  #433 (line in Coconut source)
            item = _coconut_match_set_name_item  #433 (line in Coconut source)
            written = _coconut_match_set_name_written  #433 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #433 (line in Coconut source)
            return _keep(read, name, item, written)  #434 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #418 (line in Coconut source)
        if TYPE_CHECKING:  #418 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #418 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(CompilerError, 1)[0] or CompilerError) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(CompilerSnapshot, 2)[0] or CompilerSnapshot) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(CompilerRequire, 2)[0] or CompilerRequire) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(CompilerDone, 2)[0] or CompilerDone):  #418 (line in Coconut source)
                _coconut.match_already_handled()  #418 (line in Coconut source)
            else:  #418 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #418 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #418 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(CompilerError, 1)[0] or CompilerError, _coconut.unhandled_data_type(CompilerSnapshot, 2)[0] or CompilerSnapshot, _coconut.unhandled_data_type(CompilerRequire, 2)[0] or CompilerRequire, _coconut.unhandled_data_type(CompilerDone, 2)[0] or CompilerDone))  #418 (line in Coconut source)
            finally: pass  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work)  #403 (line in Coconut source)


@do  #437 (line in Coconut source)
async def _keep(  #438 (line in Coconut source)
    read: RuntimeRead,  #439 (line in Coconut source)
    name: Identifier,  #440 (line in Coconut source)
    item: Item[T.Any],  #441 (line in Coconut source)
    written: CompilerWrite  #442 (line in Coconut source)
    ) -> IO[SchedulerStep]:  #443 (line in Coconut source)
    """Writes an item that's done, and says what to do then."""  #444 (line in Coconut source)
    await Logger.message(  #445 (line in Coconut source)
        read.runtimeLogger,  #446 (line in Coconut source)
        ("cached  " if written.compilerCacheHits else "updated ") + show(name))  #447 (line in Coconut source)
    if item.itemIdentifier != name:  #449 (line in Coconut source)
        await _changing(read, _coconut_partial(_with_error,  #450 (line in Coconut source)
            Just(name),  #451 (line in Coconut source)
            f"The compiler yielded an Item with Identifier {show(item.itemIdentifier)}, but we were expecting "  #452 (line in Coconut source)
            + f"an Item with Identifier {show(name)} (you probably want to call makeItem to solve this problem)"))  #453 (line in Coconut source)

    @do  #456 (line in Coconut source)
    async def persist() -> IO[Maybe[str]]:  #457 (line in Coconut source)
        path, _ = await runRoutes(read.runtimeRoutes, read.runtimeProvider, name)  #458 (line in Coconut source)
        if (isinstance)(path, Just):  #459 (line in Coconut source)
            full = (_coconut_op_U3c_U2f_U3e)(read.runtimeConfiguration.destinationDirectory, path.x)  #460 (line in Coconut source)
            await _changing(read, _coconut_partial(_add_route, name, path.x))  #461 (line in Coconut source)
            await makeDirectories(full)  #462 (line in Coconut source)
            await write(full, item)  #463 (line in Coconut source)
        await save(read.runtimeStore, item)  #464 (line in Coconut source)
        return pure(path)  #465 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(persist, None, lambda: {"IO": lambda: IO, "Maybe": lambda: Maybe, "str": lambda: str})  #456 (line in Coconut source)


    result = await try_(persist())  #467 (line in Coconut source)
    _coconut_case_match_to_2 = result  #468 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #469 (line in Coconut source)
    if TYPE_CHECKING:  #469 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #469 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #469 (line in Coconut source)
        err = _coconut_sentinel  #469 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #469 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #469 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #469 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_15[0]  #469 (line in Coconut source)
            _coconut_case_match_check_2 = True  #469 (line in Coconut source)
    if _coconut_case_match_check_2:  #469 (line in Coconut source)
        err = _coconut_match_set_name_err  #469 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #469 (line in Coconut source)
        await _changing(read, _coconut_partial(_with_error,  #470 (line in Coconut source)
            Just(name),  #471 (line in Coconut source)
            f"An exception was thrown when persisting the compiler result: {type(err).__name__}: {err}"))  #472 (line in Coconut source)
        return pure(SchedulerError())  #474 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #475 (line in Coconut source)
        if TYPE_CHECKING:  #475 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #475 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #475 (line in Coconut source)
            path = _coconut_sentinel  #475 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #475 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #475 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_16[0]  #475 (line in Coconut source)
                _coconut_case_match_check_2 = True  #475 (line in Coconut source)
        if _coconut_case_match_check_2:  #475 (line in Coconut source)
            path = _coconut_match_set_name_path  #475 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #475 (line in Coconut source)
            await when((isinstance)(path, Just), Logger.debug(  #476 (line in Coconut source)
                read.runtimeLogger, f"Routed to {show(fromMaybe('', path))}"))  #477 (line in Coconut source)
            return atomicModifyIORef(  #479 (line in Coconut source)
                read.runtimeScheduler, _coconut_partial(_finish, name, written.compilerDependencies))  #480 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #468 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #468 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #468 (line in Coconut source)
                _coconut.match_already_handled()  #468 (line in Coconut source)
            else:  #468 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #468 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #468 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #468 (line in Coconut source)
            finally: pass  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #437 (line in Coconut source)


__all__ = [  #484 (line in Coconut source)
    "RunMode",  #485 (line in Coconut source)
    "RunModeNormal",  #486 (line in Coconut source)
    "RunModePrintOutOfDate",  #487 (line in Coconut source)
    "Scheduler",  #488 (line in Coconut source)
    "SchedulerStep",  #489 (line in Coconut source)
    "SchedulerWork",  #490 (line in Coconut source)
    "SchedulerStarve",  #491 (line in Coconut source)
    "SchedulerFinish",  #492 (line in Coconut source)
    "SchedulerError",  #493 (line in Coconut source)
    "RuntimeRead",  #494 (line in Coconut source)
    "run"]  #495 (line in Coconut source)
