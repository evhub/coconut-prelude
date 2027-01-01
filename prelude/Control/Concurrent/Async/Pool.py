#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x348b2136

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Concurrent/Async/Pool.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Async.Pool (from the async-pool package): Asyncs that wait
for their turn, so that no more than some number of threads run at a time.

    @do
    async def sizes(urls: str[]) -> IO[int[]]:
        return withTaskGroup(4, group => mapTasks(group, [size(url) for url in urls]))

A TaskGroup has a number of slots, and each task takes one while it runs. The
tasks of all the groups of a Pool can depend on each other: asyncAfter starts
one once another is over. What the names that this module shares with
Control.Concurrent.Async do is the same, except that they take the group first.

This differs from Haskell's where that would leave somebody waiting: canceling
a task that hasn't started gives the exception to who waits for it, canceling
one waits for its thread to end, and leaving a group cancels only that group's
tasks and not the whole pool's.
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

import prelude.Control.Concurrent.Async as _Async  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import liftA2  #23 (line in Coconut source)
from prelude.base.classes import liftIO  #23 (line in Coconut source)
from prelude.base.classes import mappend  #23 (line in Coconut source)
from prelude.base.classes import mempty  #23 (line in Coconut source)
from prelude.base.classes import Monadic  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.classes import seqM  #23 (line in Coconut source)
from prelude.base.do_notation import do  #35 (line in Coconut source)
from prelude.base.foldable import mapM  #36 (line in Coconut source)
from prelude.base.foldable import mapM_  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)
from prelude.base.types import Either  #38 (line in Coconut source)
from prelude.base.types import either  #38 (line in Coconut source)
from prelude.base.types import error  #38 (line in Coconut source)
from prelude.base.types import Just  #38 (line in Coconut source)
from prelude.base.types import Left  #38 (line in Coconut source)
from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.base.types import nothing  #38 (line in Coconut source)
from prelude.base.types import Right  #38 (line in Coconut source)
from prelude.base.types import Unit  #38 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #49 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #49 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #49 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #49 (line in Coconut source)
from prelude.Control.Concurrent.Async import AsyncCancelled  #50 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTMVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import TMVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryPutTMVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #51 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #51 (line in Coconut source)
from prelude.Control.Exception import bracket  #67 (line in Coconut source)
from prelude.Control.Exception import bracket_  #67 (line in Coconut source)
from prelude.Control.Exception import finally_  #67 (line in Coconut source)
from prelude.Control.Exception import mask  #67 (line in Coconut source)
from prelude.Control.Exception import throwTo  #67 (line in Coconut source)
from prelude.Control.Exception import try_  #67 (line in Coconut source)
from prelude.Control.Monad import foldM  #68 (line in Coconut source)
from prelude.Control.Monad import forever  #68 (line in Coconut source)
from prelude.Control.Monad import void  #68 (line in Coconut source)
from prelude.Control.Monad import when  #68 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import delEdges  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import delNode  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import empty as _no_tasks  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import gelem  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import inn  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import insEdge  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import insEdges  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import insNode  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labNodes  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import outdeg  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import pre  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import suc  #69 (line in Coconut source)
from prelude.Data.Graph.Inductive.Query.BFS import esp  #84 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    Handle = _coconut.TypeAliasType("Handle", 'int')  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    Handle = _coconut_type_alias('Handle', 'int', _coconut.globals())  #86 (line in Coconut source)



class _coconut_union_State(_coconut.union_base):  #89 (line in Coconut source)
    """
    data State = Ready | Starting | Started ThreadId SomeTMVar
    """  #92 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ready], _coconut.typing.Type[Starting], _coconut.typing.Type[Started]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_State]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('Ready', 'Starting', 'Started')  #89 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_State = _coconut.class_named(_coconut_py_str('State'))(_coconut_union_State)  #89 (line in Coconut source)
class Ready(_coconut_union_State, _coconut.collections.namedtuple("Ready", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

class Starting(_coconut_union_State, _coconut.collections.namedtuple("Starting", ()), _coconut.union_variant):  #94 (line in Coconut source)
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

class Started(_coconut_union_State, _coconut.NamedTuple("Started", [("thread", 'ThreadId')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('thread',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        thread: ThreadId  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thread,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thread',))  #95 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    State: _coconut.typing.TypeAlias = Ready | Starting | Started  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union_State.__union_variants__ = (Ready, Starting, Started)  #89 (line in Coconut source)
    _coconut_union_State.__union__ = _coconut_union_State  #89 (line in Coconut source)
    State = _coconut_union_State  #89 (line in Coconut source)

class _coconut_union_Status(_coconut.union_base):  #98 (line in Coconut source)
    """
    data Status = Pending | Completed
    -- whether what an edge comes from is over
    """  #102 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pending], _coconut.typing.Type[Completed]], ...]]'  #98 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Status]]'  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        _coconut_union_variants = ('Pending', 'Completed')  #98 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Status = _coconut.class_named(_coconut_py_str('Status'))(_coconut_union_Status)  #98 (line in Coconut source)
class Pending(_coconut_union_Status, _coconut.collections.namedtuple("Pending", ()), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

class Completed(_coconut_union_Status, _coconut.collections.namedtuple("Completed", ()), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ()  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)



if TYPE_CHECKING:  #98 (line in Coconut source)
    Status: _coconut.typing.TypeAlias = Pending | Completed  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    _coconut_union_Status.__union_variants__ = (Pending, Completed)  #98 (line in Coconut source)
    _coconut_union_Status.__union__ = _coconut_union_Status  #98 (line in Coconut source)
    Status = _coconut_union_Status  #98 (line in Coconut source)

class _Task():  #107 (line in Coconut source)
    """What a pool knows about a task: whose it is, how to start it, and what it's doing."""  #108 (line in Coconut source)

    def __init__(  #110 (line in Coconut source)
        self,  #111 (line in Coconut source)
        group: TaskGroup,  #112 (line in Coconut source)
        start: IO[ThreadId],  #113 (line in Coconut source)
        result: TMVar,  #114 (line in Coconut source)
        state: TVar[State]  #115 (line in Coconut source)
        ) -> None:  #116 (line in Coconut source)
        self.group = group  #117 (line in Coconut source)
        self.start = start  #118 (line in Coconut source)
        self.result = result  #119 (line in Coconut source)
        self.state = state  #120 (line in Coconut source)


    def __repr__(self) -> str:  #122 (line in Coconut source)
        return "Task"  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    TaskGraph = _coconut.TypeAliasType("TaskGraph", 'Gr[_Task, Status]')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    TaskGraph = _coconut_type_alias('TaskGraph', 'Gr[_Task, Status]', _coconut.globals())  #125 (line in Coconut source)



class Pool(_coconut.NamedTuple("Pool", [("tasks", 'TVar[TaskGraph]'), ("tokens", 'TVar[int]')])):  #128 (line in Coconut source)
    """
    data Pool = Pool { tasks :: TVar TaskGraph, tokens :: TVar Int }
    -- the tasks that aren't over, with an edge to each from those that it
    --  waits for, and the next task's Handle
    """  #133 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('tasks', 'tokens')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        tasks: TVar[TaskGraph]  #128 (line in Coconut source)
        tokens: TVar[int]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tasks, tokens,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tasks', 'tokens'))  #128 (line in Coconut source)

class TaskGroup():  #136 (line in Coconut source)
    """
    data TaskGroup = TaskGroup
        { pool :: Pool, avail :: TVar Int, pending :: TVar (IntMap (IO ThreadId, SomeTMVar)) }
    -- avail is how many more tasks can start. The pending ones are those of
    --  the pool whose state is Ready.
    """  #142 (line in Coconut source)

    def __init__(self, pool: Pool, avail: TVar[int]) -> None:  #144 (line in Coconut source)
        self.pool = pool  #145 (line in Coconut source)
        self.avail = avail  #146 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #146 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #161 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.Tuple['TaskGroup', 'Handle', 'STM[Either[BaseException, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #149 (line in Coconut source)
        __match_args__ = ('taskGroup', 'taskHandle', 'asyncWait')  #149 (line in Coconut source)
        def __new__(cls,  #149 (line in Coconut source)
            taskGroup: 'TaskGroup',  #150 (line in Coconut source)
            taskHandle: 'Handle',  #151 (line in Coconut source)
            asyncWait: 'STM[Either[BaseException, _coconut_typevar_A_0]]'):  #152 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def taskGroup(self) -> 'TaskGroup':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def taskHandle(self) -> 'Handle':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def asyncWait(self) -> 'STM[Either[BaseException, _coconut_typevar_A_0]]':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.NamedTuple("Async", [("taskGroup", 'TaskGroup'), ("taskHandle", 'Handle'), ("asyncWait", 'STM[Either[BaseException, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #149 (line in Coconut source)
        __slots__ = ()  #149 (line in Coconut source)
class Async(_coconut_data_fields_Async[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #149 (line in Coconut source)
    """
    data Async a = Async
        { taskGroup :: TaskGroup, taskHandle :: Handle, _asyncWait :: STM (Either SomeException a) }
    -- a task, which may not have started yet. A Functor, as
    --  Control.Concurrent.Async's is.
    """  #159 (line in Coconut source)

    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('taskGroup', 'taskHandle', 'asyncWait')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        taskGroup: TaskGroup  #149 (line in Coconut source)
        taskHandle: Handle  #149 (line in Coconut source)
        asyncWait: STM[Either[BaseException, _coconut_typevar_A_0]]  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (taskGroup, taskHandle, asyncWait,) = _coconut.data_field_getters(3)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Async[_coconut_typevar_B_0]:  #161 (line in Coconut source)
        return Async(  #161 (line in Coconut source)
            self.taskGroup,  #162 (line in Coconut source)
            self.taskHandle,  #163 (line in Coconut source)
            self.asyncWait.__fmap__(lambda result: result.__fmap__(func)))  #164 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #167 (line in Coconut source)
        return ((_coconut.isinstance)(other, Async)  #168 (line in Coconut source)
            and self.taskGroup.pool is other.taskGroup.pool  #169 (line in Coconut source)
            and self.taskHandle == other.taskHandle)  #170 (line in Coconut source)


    def __hash__(self) -> int:  #173 (line in Coconut source)
        return hash(self.taskHandle)  #173 (line in Coconut source)


    def __repr__(self) -> str:  #175 (line in Coconut source)
        return f"<Async {self.taskHandle}>"  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('taskGroup', 'taskHandle', 'asyncWait'))  #175 (line in Coconut source)

def taskHandle(a: Async[T.Any]) -> Handle:  #178 (line in Coconut source)
    """
    taskHandle :: Async a -> Handle
    """  #181 (line in Coconut source)
    return a.taskHandle  #182 (line in Coconut source)


# Pools and groups:


#: createPool :: IO Pool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(taskHandle)  #178 (line in Coconut source)


createPool: IO[Pool] = newTVarIO(T.cast(TaskGraph, _no_tasks)).__bind__(  #189 (line in Coconut source)
    lambda tasks: newTVarIO(0).__fmap__(_coconut_partial(Pool, tasks)))  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def createTaskGroup(pool: Pool, slots: int) -> IO[TaskGroup]:  #194 (line in Coconut source)
    """
    createTaskGroup :: Pool -> Int -> IO TaskGroup
    -- a group in which at most slots tasks run at a time, once runTaskGroup
    --  runs it
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(newTVarIO(slots).__fmap__)(_coconut_partial(TaskGroup, pool))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTaskGroup)  #194 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def runTaskGroup(group: TaskGroup) -> IO[Unit]:  #203 (line in Coconut source)
    """
    runTaskGroup :: TaskGroup -> IO ()
    -- starts the group's tasks when they can start, forever
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(forever)(atomically(_ready_tasks(group)).__bind__(_coconut_partial(mapM_, _start)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTaskGroup)  #203 (line in Coconut source)


@do  #211 (line in Coconut source)
@_coconut_lazy_annotated  #212 (line in Coconut source)
async def _ready_tasks(group: TaskGroup) -> STM[T.List[_Task]]:  #212 (line in Coconut source)
    """Take a slot for each task that can start, the oldest first, or wait until one can."""  #213 (line in Coconut source)
    avail = await readTVar(group.avail)  #214 (line in Coconut source)
    await check(avail > 0)  #215 (line in Coconut source)
    graph = await readTVar(group.pool.tasks)  #216 (line in Coconut source)
    waiting = [  #217 (line in Coconut source)
        task for h, task in labNodes(graph)  #218 (line in Coconut source)
        if task.group is group  #219 (line in Coconut source)
        and all(((_coconut.isinstance)(status, Completed) for _, _, status in inn(graph, h)))]  #220 (line in Coconut source)
    ready = await foldM(  #222 (line in Coconut source)
        lambda found, task: pure(found) if len(found) == avail else (  #223 (line in Coconut source)
            readTVar(task.state).__fmap__(  #224 (line in Coconut source)
                lambda state: found + [task,] if (_coconut.isinstance)(state, Ready) else found)),  #225 (line in Coconut source)
        T.cast(T.List[_Task], []),  #228 (line in Coconut source)
        waiting)  #229 (line in Coconut source)
    await check(ready != [])  #231 (line in Coconut source)
    await writeTVar(group.avail, avail - len(ready))  #232 (line in Coconut source)
    await mapM_(lambda task: writeTVar(task.state, Starting()), ready)  #233 (line in Coconut source)
    return pure(ready)  #234 (line in Coconut source)



@_coconut_tco  #237 (line in Coconut source)
def _start(task: _Task) -> IO[Unit]:  #237 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: task.start.__bind__(  #237 (line in Coconut source)
        lambda thread: atomically(writeTVar(task.state, Started(thread)))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #237 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def withTaskGroupIn(pool: Pool, slots: int, func: _coconut.typing.Callable[[TaskGroup], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #242 (line in Coconut source)
    """
    withTaskGroupIn :: Pool -> Int -> (TaskGroup -> IO b) -> IO b
    -- runs func with a group of tasks, of which those that aren't over when
    --  it is are canceled
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(createTaskGroup(pool, slots).__bind__)(lambda group: _Async.withAsync(  #248 (line in Coconut source)
        runTaskGroup(group), lambda _: (finally_)(func(group), cancelAll(group))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTaskGroupIn)  #242 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def withTaskGroup(slots: int, func: _coconut.typing.Callable[[TaskGroup], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #253 (line in Coconut source)
    """
    withTaskGroup :: Int -> (TaskGroup -> IO b) -> IO b
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(createPool.__bind__)(lambda pool: withTaskGroupIn(pool, slots, func))  #257 (line in Coconut source)


# Tasks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTaskGroup)  #253 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def _async_using(  #263 (line in Coconut source)
    group: TaskGroup,  #264 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]], IO[_coconut_typevar_A_3]]  #265 (line in Coconut source)
    ) -> STM[Async[_coconut_typevar_A_3]]:  #266 (line in Coconut source)
    """A new task for body(unmask), which is masked where unmask isn't used."""  #267 (line in Coconut source)

    @do  #269 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Handle": lambda: not TYPE_CHECKING and Handle, "TMVar": lambda: not TYPE_CHECKING and TMVar, "T": lambda: not TYPE_CHECKING and T, "STM": lambda: not TYPE_CHECKING and STM, "Unit": lambda: not TYPE_CHECKING and Unit})  #270 (line in Coconut source)
    async def over(h: Handle, result: TMVar, x: T.Any) -> STM[Unit]:  #270 (line in Coconut source)
        # (unless it was canceled while it was starting)
        await tryPutTMVar(result, x)  #272 (line in Coconut source)
        await modifyTVar(group.avail, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #273 (line in Coconut source)
        return modifyTVar(group.pool.tasks, _coconut_partial(_complete, h))  #274 (line in Coconut source)


    @do  #276 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"STM": lambda: not TYPE_CHECKING and STM, "Async": lambda: not TYPE_CHECKING and Async, "_coconut_typevar_A_3": lambda: not TYPE_CHECKING and _coconut_typevar_A_3})  #277 (line in Coconut source)
    async def make() -> STM[Async[_coconut_typevar_A_3]]:  #277 (line in Coconut source)
        h = await readTVar(group.pool.tokens)  #278 (line in Coconut source)
        await writeTVar(group.pool.tokens, h + 1)  #279 (line in Coconut source)
        result: TMVar = await newEmptyTMVar  #280 (line in Coconut source)
        state = await newTVar(T.cast(State, Ready()))  #281 (line in Coconut source)
        start = forkIOWithUnmask(  #282 (line in Coconut source)
            lambda unmask: try_(body(unmask), BaseException).__bind__(  #283 (line in Coconut source)
                lambda x: atomically(over(h, result, x))))  #284 (line in Coconut source)
        await modifyTVar(  #287 (line in Coconut source)
            group.pool.tasks, _coconut_partial(insNode, (h, _Task(group, start, result, state))))  #288 (line in Coconut source)
        return pure(Async(group, h, readTMVar(result)))  #290 (line in Coconut source)


    return _coconut_tail_call_of(make)()  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_using)  #263 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _complete(h: Handle, graph: TaskGraph) -> TaskGraph:  #295 (line in Coconut source)
    """The graph once a task is over: it stays while others wait for something else."""  #296 (line in Coconut source)
    after = suc(graph, h) if gelem(h, graph) else []  #297 (line in Coconut source)
    if not after:  #298 (line in Coconut source)
        return _coconut_tail_call_of(_drop)(h, graph)  #298 (line in Coconut source)
    return _coconut_tail_call_of(insEdges)(  #298 (line in Coconut source)
        [(h, k, Completed()) for k in after], delEdges([(h, k) for k in after], graph))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_complete)  #295 (line in Coconut source)


def _drop(h: Handle, graph: TaskGraph) -> TaskGraph:  #303 (line in Coconut source)
    """The graph without a task, or those before it that nobody else waits for."""  #304 (line in Coconut source)
    return reduce(  #305 (line in Coconut source)
        lambda g, k: _drop(k, g) if gelem(k, g) and outdeg(g, k) == 0 else g,  #306 (line in Coconut source)
        pre(graph, h),  #307 (line in Coconut source)
        delNode(h, graph)  #308 (line in Coconut source)
        ) if gelem(h, graph) else graph  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop)  #303 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def asyncSTM(group: TaskGroup, action: IO[_coconut_typevar_A_4]) -> STM[Async[_coconut_typevar_A_4]]:  #312 (line in Coconut source)
    """
    asyncSTM :: TaskGroup -> IO a -> STM (Async a)
    -- a task that nobody knows of until the transaction is over, so that
    --  makeDependent can come first
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(group, lambda unmask: unmask(action))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncSTM)  #312 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def async_(group: TaskGroup, action: IO[_coconut_typevar_A_5]) -> IO[Async[_coconut_typevar_A_5]]:  #321 (line in Coconut source)
    """
    async :: TaskGroup -> IO a -> IO (Async a)
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(asyncSTM(group, action))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(async_)  #321 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def asyncBound(group: TaskGroup, action: IO[_coconut_typevar_A_6]) -> IO[Async[_coconut_typevar_A_6]]:  #328 (line in Coconut source)
    """
    asyncBound :: TaskGroup -> IO a -> IO (Async a)
    -- (each of Python's threads is one of the system's)
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(async_)(group, action)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncBound)  #328 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def asyncOn(group: TaskGroup, cpu: int, action: IO[_coconut_typevar_A_7]) -> IO[Async[_coconut_typevar_A_7]]:  #336 (line in Coconut source)
    """
    asyncOn :: TaskGroup -> Int -> IO a -> IO (Async a)
    -- (threads can't be put on a processor)
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(async_)(group, action)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncOn)  #336 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def asyncWithUnmask(  #344 (line in Coconut source)
    group: TaskGroup,  #345 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]], IO[_coconut_typevar_A_8]]  #346 (line in Coconut source)
    ) -> IO[Async[_coconut_typevar_A_8]]:  #347 (line in Coconut source)
    """
    asyncWithUnmask :: TaskGroup -> ((forall b. IO b -> IO b) -> IO a) -> IO (Async a)
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_async_using(group, body))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncWithUnmask)  #344 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #362 (line in Coconut source)
def asyncAfterAll(  #354 (line in Coconut source)
    group: TaskGroup,  #355 (line in Coconut source)
    parents: _coconut.typing.Iterable[Handle],  #356 (line in Coconut source)
    action: IO[_coconut_typevar_A_9]  #357 (line in Coconut source)
    ) -> IO[Async[_coconut_typevar_A_9]]:  #358 (line in Coconut source)
    """
    asyncAfterAll :: TaskGroup -> [Handle] -> IO a -> IO (Async a)
    -- a task that starts once others are over, whether or not they failed
    """  #362 (line in Coconut source)

    @do  #364 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"STM": lambda: not TYPE_CHECKING and STM, "Async": lambda: not TYPE_CHECKING and Async, "_coconut_typevar_A_9": lambda: not TYPE_CHECKING and _coconut_typevar_A_9})  #365 (line in Coconut source)
    async def make() -> STM[Async[_coconut_typevar_A_9]]:  #365 (line in Coconut source)
        child = await asyncSTM(group, action)  #366 (line in Coconut source)
        await mapM_(_coconut_partial(unsafeMakeDependent, group.pool, child.taskHandle), parents)  #367 (line in Coconut source)
        return pure(child)  #368 (line in Coconut source)


    return _coconut_tail_call_of(atomically)(make())  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncAfterAll)  #354 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def asyncAfter(  #373 (line in Coconut source)
    group: TaskGroup,  #374 (line in Coconut source)
    parent: Async[T.Any],  #375 (line in Coconut source)
    action: IO[_coconut_typevar_A_10]  #376 (line in Coconut source)
    ) -> IO[Async[_coconut_typevar_A_10]]:  #377 (line in Coconut source)
    """
    asyncAfter :: TaskGroup -> Async b -> IO a -> IO (Async a)
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(asyncAfterAll)(group, [parent.taskHandle,], action)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncAfter)  #373 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def makeDependent(pool: Pool, child: Handle, parent: Handle) -> STM[Unit]:  #384 (line in Coconut source)
    """
    makeDependent :: Pool -> Handle -> Handle -> STM ()
    -- child won't start until parent is over. It's an error if parent already
    --  waits for child.
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(pool.tasks).__bind__)(lambda graph: (  #390 (line in Coconut source)
        STM.__pure__(error("makeDependent: Cycle in task graph"))  #391 (line in Coconut source)
        if gelem(parent, graph) and gelem(child, graph) and esp(child, parent, graph)  #392 (line in Coconut source)
        else unsafeMakeDependent(pool, child, parent)))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeDependent)  #384 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def unsafeMakeDependent(pool: Pool, child: Handle, parent: Handle) -> STM[Unit]:  #397 (line in Coconut source)
    """
    unsafeMakeDependent :: Pool -> Handle -> Handle -> STM ()
    -- makeDependent without looking for cycles, whose tasks never start
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(  #402 (line in Coconut source)
        pool.tasks,  #403 (line in Coconut source)
        lambda graph: insEdge((parent, child, Pending()), graph)  #404 (line in Coconut source)
        if gelem(parent, graph) and gelem(child, graph) else graph)  #405 (line in Coconut source)


# Canceling:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeMakeDependent)  #397 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def cancelWith(a: Async[T.Any], exc: BaseException) -> IO[Unit]:  #412 (line in Coconut source)
    """
    cancelWith :: Exception e => Async a -> e -> IO ()
    -- throws exc to a task and those that wait for it, or keeps them from
    --  starting, and waits for them to end
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(_cancel)(a.taskGroup.pool, exc, lambda graph: [a.taskHandle,])  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWith)  #412 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def cancel(a: Async[T.Any]) -> IO[Unit]:  #421 (line in Coconut source)
    """
    cancel :: Async a -> IO ()
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(cancelWith)(a, AsyncCancelled())  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #421 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def cancelAll(group: TaskGroup) -> IO[Unit]:  #428 (line in Coconut source)
    """
    cancelAll :: TaskGroup -> IO ()
    -- cancels all of the group's tasks, and those that wait for them
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(_cancel)(group.pool, AsyncCancelled(), lambda graph: [  #433 (line in Coconut source)
        h for h, task in labNodes(graph) if task.group is group])  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelAll)  #428 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _cancel(  #438 (line in Coconut source)
    pool: Pool,  #439 (line in Coconut source)
    exc: BaseException,  #440 (line in Coconut source)
    which: _coconut.typing.Callable[[TaskGraph], T.List[Handle]]  #441 (line in Coconut source)
    ) -> IO[Unit]:  #442 (line in Coconut source)
    """Cancel some tasks and those after them, in one step."""  #443 (line in Coconut source)

    @do  #445 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_Task": lambda: not TYPE_CHECKING and _Task, "STM": lambda: not TYPE_CHECKING and STM, "_coconut": lambda: not TYPE_CHECKING and _coconut, "ThreadId": lambda: not TYPE_CHECKING and ThreadId})  #446 (line in Coconut source)
    async def stop(task: _Task) -> STM[_coconut.typing.Sequence[ThreadId]]:  #446 (line in Coconut source)
        """End a task that hasn't started, or find the thread of one that has."""  #447 (line in Coconut source)
        state = await readTVar(task.state)  #448 (line in Coconut source)
        await when((_coconut.isinstance)(state, Ready), tryPutTMVar(task.result, Left(exc)))  #449 (line in Coconut source)
        return retry if (_coconut.isinstance)(state, Starting) else pure(_threads(state))  #450 (line in Coconut source)


    @do  #452 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"STM": lambda: not TYPE_CHECKING and STM, "_coconut": lambda: not TYPE_CHECKING and _coconut, "ThreadId": lambda: not TYPE_CHECKING and ThreadId, "TMVar": lambda: not TYPE_CHECKING and TMVar})  #453 (line in Coconut source)
    async def forget() -> STM[_coconut.typing.Sequence[(_coconut.typing.Tuple[ThreadId, TMVar])]]:  #453 (line in Coconut source)
        graph = await readTVar(pool.tasks)  #454 (line in Coconut source)
        gone = _after([h for h in which(graph) if gelem(h, graph)], graph)  #455 (line in Coconut source)
        tasks = [task for h, task in labNodes(graph) if h in gone]  #456 (line in Coconut source)
        threads = await mapM(stop, tasks)  #457 (line in Coconut source)
        await writeTVar(pool.tasks, reduce(lambda g, h: delNode(h, g), gone, graph))  #458 (line in Coconut source)
        return pure([  #459 (line in Coconut source)
            (thread, task.result)  #460 (line in Coconut source)
            for task, found in zip(tasks, threads)  #461 (line in Coconut source)
            for thread in found])  #462 (line in Coconut source)


    @do  #465 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #466 (line in Coconut source)
    async def end() -> IO[Unit]:  #466 (line in Coconut source)
        running = await atomically(forget())  #467 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(throwTo(thread, exc)) for [thread, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #468 (line in Coconut source)
        else:  #468 (line in Coconut source)
            @_coconut_tco  #468 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #468 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
                if TYPE_CHECKING:  #468 (line in Coconut source)
                    _coconut_match_set_name_thread = _coconut.unmatched  #468 (line in Coconut source)
                    thread = _coconut.unmatched  #468 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #468 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((thread, _))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #468 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #468 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((thread, _))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut_match_temp_0[0]  #468 (line in Coconut source)
                if _coconut_match_kwargs:  #468 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((thread, _))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
                thread = _coconut_match_set_name_thread  #468 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #468 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((thread, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #468 (line in Coconut source)
                return _coconut_tail_call_of(throwTo)(thread, exc)  #468 (line in Coconut source)

        await mapM_((((lambda _coconut_lambda_arg_0: ([(throwTo(thread, exc)) for [thread, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), running)  #468 (line in Coconut source)
        if TYPE_CHECKING:  #469 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(atomically(readTMVar(result))) for [_coconut_wildcard, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #469 (line in Coconut source)
        else:  #469 (line in Coconut source)
            @_coconut_tco  #469 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #469 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #469 (line in Coconut source)
                if TYPE_CHECKING:  #469 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut.unmatched  #469 (line in Coconut source)
                    result = _coconut.unmatched  #469 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #469 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #469 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #469 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, result))', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #469 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #469 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, result))', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_1[1]  #469 (line in Coconut source)
                if _coconut_match_kwargs:  #469 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, result))', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)
                result = _coconut_match_set_name_result  #469 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #469 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #469 (line in Coconut source)
                return _coconut_tail_call_of(atomically)(readTMVar(result))  #469 (line in Coconut source)

        await mapM_((((lambda _coconut_lambda_arg_0: ([(atomically(readTMVar(result))) for [_coconut_wildcard, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), running)  #469 (line in Coconut source)
        return pure(())  #470 (line in Coconut source)


    return _coconut_tail_call_of(end)()  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cancel)  #438 (line in Coconut source)


if TYPE_CHECKING:  #475 (line in Coconut source)
    def _threads(state: State) -> _coconut.typing.Sequence[ThreadId]:  #475 (line in Coconut source)

        if _coconut.isinstance(state, Started):  #477 (line in Coconut source)
            thread = state.thread  #477 (line in Coconut source)
            return [thread,]  #477 (line in Coconut source)
        return []  #478 (line in Coconut source)


else:  #475 (line in Coconut source)
    @_coconut_match_params('1 state', {"state": 'State', "return": '_coconut.typing.Sequence[ThreadId]'})  #475 (line in Coconut source)
    def _threads(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #475 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #475 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #475 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #475 (line in Coconut source)
        if not _coconut_match_check_0:  #477 (line in Coconut source)
            if _coconut_match_args_len == 1:  #477 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #477 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Started):  #477 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Started and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Started, 'Started', 1)  #477 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #477 (line in Coconut source)
                        _coconut_match_set_name_thread = _coconut_match_temp_3[0]  #477 (line in Coconut source)
                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                            _coconut_match_check_0 = True  #477 (line in Coconut source)
            if _coconut_match_check_0:  #477 (line in Coconut source)
                thread = _coconut_match_set_name_thread  #477 (line in Coconut source)

                return [thread,]  #477 (line in Coconut source)

        if not _coconut_match_check_0:  #478 (line in Coconut source)
            if _coconut_match_args_len == 1:  #478 (line in Coconut source)
                if not _coconut_match_kwargs:  #478 (line in Coconut source)
                    _coconut_match_check_0 = True  #478 (line in Coconut source)
            if _coconut_match_check_0:  #478 (line in Coconut source)

                return []  #478 (line in Coconut source)



        if _coconut_match_check_0 is False:  #475 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _threads', _coconut_match_args, _coconut_match_kwargs)  #475 (line in Coconut source)




@_coconut_tco  #481 (line in Coconut source)
def _after(  #481 (line in Coconut source)
    hs: T.List[Handle],  #482 (line in Coconut source)
    graph: TaskGraph,  #483 (line in Coconut source)
    found: T.FrozenSet[Handle]=frozenset()  #484 (line in Coconut source)
    ) -> T.FrozenSet[Handle]:  #485 (line in Coconut source)
    """Some tasks and all that wait for them."""  #486 (line in Coconut source)
    while True:  #481 (line in Coconut source)
        if not hs:  #487 (line in Coconut source)
            return found  #487 (line in Coconut source)
        try:  #487 (line in Coconut source)
            _coconut_tre_check_0 = _after is _coconut_recursive_func_0  #487 (line in Coconut source)
        except _coconut.NameError:  #487 (line in Coconut source)
            _coconut_tre_check_0 = False  #487 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #487 (line in Coconut source)
            (hs, graph, found,) = (  #487 (line in Coconut source)
                [k for h in hs for k in suc(graph, h) if k not in found and k not in hs],  #488 (line in Coconut source)
                graph,  #489 (line in Coconut source)
                found | frozenset(hs),)  #490 (line in Coconut source)
            continue  #487 (line in Coconut source)
        else:  #487 (line in Coconut source)
            return _coconut_tail_call_of(_after)(  #487 (line in Coconut source)
                [k for h in hs for k in suc(graph, h) if k not in found and k not in hs],  #488 (line in Coconut source)
                graph,  #489 (line in Coconut source)
                found | frozenset(hs))  #490 (line in Coconut source)
        return None  #481 (line in Coconut source)





_coconut_recursive_func_0 = _after  #481 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #481 (line in Coconut source)


# Tasks that are canceled in the end:
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #497 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #497 (line in Coconut source)

@_coconut_tco  #501 (line in Coconut source)
def withAsync(group: TaskGroup, action: IO[_coconut_typevar_A_11], inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_11]], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #497 (line in Coconut source)
    """
    withAsync :: TaskGroup -> IO a -> (Async a -> IO b) -> IO b
    -- runs inner with a task, and cancels it if it isn't over by then
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(async_(group, action), cancel, inner)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsync)  #497 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #505 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def withAsyncBound(  #505 (line in Coconut source)
    group: TaskGroup,  #506 (line in Coconut source)
    action: IO[_coconut_typevar_A_12],  #507 (line in Coconut source)
    inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_12]], IO[_coconut_typevar_B_2]]  #508 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_2]:  #509 (line in Coconut source)
    """
    withAsyncBound :: TaskGroup -> IO a -> (Async a -> IO b) -> IO b
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(group, action, inner)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncBound)  #505 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #516 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #524 (line in Coconut source)
def withAsyncOn(  #516 (line in Coconut source)
    group: TaskGroup,  #517 (line in Coconut source)
    cpu: int,  #518 (line in Coconut source)
    action: IO[_coconut_typevar_A_13],  #519 (line in Coconut source)
    inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_13]], IO[_coconut_typevar_B_3]]  #520 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_3]:  #521 (line in Coconut source)
    """
    withAsyncOn :: TaskGroup -> Int -> IO a -> (Async a -> IO b) -> IO b
    """  #524 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(group, action, inner)  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncOn)  #516 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #528 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #528 (line in Coconut source)

@_coconut_tco  #535 (line in Coconut source)
def withAsyncWithUnmask(  #528 (line in Coconut source)
    group: TaskGroup,  #529 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]], IO[_coconut_typevar_A_14]],  #530 (line in Coconut source)
    inner: _coconut.typing.Callable[[Async[_coconut_typevar_A_14]], IO[_coconut_typevar_B_4]]  #531 (line in Coconut source)
    ) -> IO[_coconut_typevar_B_4]:  #532 (line in Coconut source)
    """
    withAsyncWithUnmask :: TaskGroup -> ((forall c. IO c -> IO c) -> IO a) -> (Async a -> IO b) -> IO b
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(asyncWithUnmask(group, body), cancel, inner)  #536 (line in Coconut source)


# Waiting, which is the same as for any other Async:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsyncWithUnmask)  #528 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #542 (line in Coconut source)

@_coconut_tco  #545 (line in Coconut source)
def waitSTM(a: Async[_coconut_typevar_A_15]) -> STM[_coconut_typevar_A_15]:  #542 (line in Coconut source)
    """
    waitSTM :: Async a -> STM a
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(_Async.waitSTM)(T.cast(T.Any, a))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitSTM)  #542 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #549 (line in Coconut source)

def waitCatchSTM(a: Async[_coconut_typevar_A_16]) -> STM[Either[BaseException, _coconut_typevar_A_16]]:  #549 (line in Coconut source)
    """
    waitCatchSTM :: Async a -> STM (Either SomeException a)
    """  #552 (line in Coconut source)
    return a.asyncWait  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatchSTM)  #549 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #556 (line in Coconut source)

@_coconut_tco  #559 (line in Coconut source)
def pollSTM(a: Async[_coconut_typevar_A_17]) -> STM[Maybe[Either[BaseException, _coconut_typevar_A_17]]]:  #556 (line in Coconut source)
    """
    pollSTM :: Async a -> STM (Maybe (Either SomeException a))
    """  #559 (line in Coconut source)
    return _coconut_tail_call_of(_Async.pollSTM)(T.cast(T.Any, a))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pollSTM)  #556 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #563 (line in Coconut source)

@_coconut_tco  #566 (line in Coconut source)
def wait(a: Async[_coconut_typevar_A_18]) -> IO[_coconut_typevar_A_18]:  #563 (line in Coconut source)
    """
    wait :: Async a -> IO a
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitSTM(a))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #563 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #570 (line in Coconut source)

@_coconut_tco  #573 (line in Coconut source)
def waitCatch(a: Async[_coconut_typevar_A_19]) -> IO[Either[BaseException, _coconut_typevar_A_19]]:  #570 (line in Coconut source)
    """
    waitCatch :: Async a -> IO (Either SomeException a)
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(a.asyncWait)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatch)  #570 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #577 (line in Coconut source)

@_coconut_tco  #580 (line in Coconut source)
def poll(a: Async[_coconut_typevar_A_20]) -> IO[Maybe[Either[BaseException, _coconut_typevar_A_20]]]:  #577 (line in Coconut source)
    """
    poll :: Async a -> IO (Maybe (Either SomeException a))
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(pollSTM(a))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poll)  #577 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #584 (line in Coconut source)

def waitAny(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_21]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_21], _coconut_typevar_A_21])]:  #584 (line in Coconut source)
    """
    waitAny :: [Async a] -> IO (Async a, a)
    """  #587 (line in Coconut source)
    return T.cast(T.Any, _Async.waitAny)(asyncs)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAny)  #584 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #591 (line in Coconut source)

def waitAnyCatch(asyncs: _coconut.typing.Iterable[Async[_coconut_typevar_A_22]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_22], Either[BaseException, _coconut_typevar_A_22]])]:  #591 (line in Coconut source)
    """
    waitAnyCatch :: [Async a] -> IO (Async a, Either SomeException a)
    """  #594 (line in Coconut source)
    return T.cast(T.Any, _Async.waitAnyCatch)(asyncs)  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatch)  #591 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #598 (line in Coconut source)

@_coconut_tco  #601 (line in Coconut source)
def waitAnyCancel(asyncs: _coconut.typing.Sequence[Async[_coconut_typevar_A_23]]) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_23], _coconut_typevar_A_23])]:  #598 (line in Coconut source)
    """
    waitAnyCancel :: [Async a] -> IO (Async a, a)
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(waitAny(asyncs), mapM_(cancel, asyncs))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCancel)  #598 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #605 (line in Coconut source)

@_coconut_tco  #610 (line in Coconut source)
def waitAnyCatchCancel(  #605 (line in Coconut source)
    asyncs: _coconut.typing.Sequence[Async[_coconut_typevar_A_24]]  #606 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_24], Either[BaseException, _coconut_typevar_A_24]])]:  #607 (line in Coconut source)
    """
    waitAnyCatchCancel :: [Async a] -> IO (Async a, Either SomeException a)
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(waitAnyCatch(asyncs), mapM_(cancel, asyncs))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatchCancel)  #605 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #614 (line in Coconut source)

@_coconut_tco  #617 (line in Coconut source)
def waitEither(a: Async[_coconut_typevar_A_25], b: Async[_coconut_typevar_B_5]) -> IO[Either[_coconut_typevar_A_25, _coconut_typevar_B_5]]:  #614 (line in Coconut source)
    """
    waitEither :: Async a -> Async b -> IO (Either a b)
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(_Async.waitEither)(T.cast(T.Any, a), T.cast(T.Any, b))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither)  #614 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def waitEither_(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #621 (line in Coconut source)
    """
    waitEither_ :: Async a -> Async b -> IO ()
    """  #624 (line in Coconut source)
    return _coconut_tail_call_of(void)(waitEither(a, b))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither_)  #621 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #628 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #628 (line in Coconut source)

@_coconut_tco  #635 (line in Coconut source)
def waitEitherCatch(  #628 (line in Coconut source)
    a: Async[_coconut_typevar_A_26],  #629 (line in Coconut source)
    b: Async[_coconut_typevar_B_6]  #630 (line in Coconut source)
    ) -> IO[Either[Either[BaseException, _coconut_typevar_A_26], Either[BaseException, _coconut_typevar_B_6]]]:  #631 (line in Coconut source)
    """
    waitEitherCatch :: Async a -> Async b
        -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(_Async.waitEitherCatch)(T.cast(T.Any, a), T.cast(T.Any, b))  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatch)  #628 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #639 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #639 (line in Coconut source)

@_coconut_tco  #642 (line in Coconut source)
def waitEitherCancel(a: Async[_coconut_typevar_A_27], b: Async[_coconut_typevar_B_7]) -> IO[Either[_coconut_typevar_A_27, _coconut_typevar_B_7]]:  #639 (line in Coconut source)
    """
    waitEitherCancel :: Async a -> Async b -> IO (Either a b)
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(waitEither(a, b), mapM_(cancel, [a, b]))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCancel)  #639 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #646 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #646 (line in Coconut source)

@_coconut_tco  #653 (line in Coconut source)
def waitEitherCatchCancel(  #646 (line in Coconut source)
    a: Async[_coconut_typevar_A_28],  #647 (line in Coconut source)
    b: Async[_coconut_typevar_B_8]  #648 (line in Coconut source)
    ) -> IO[Either[Either[BaseException, _coconut_typevar_A_28], Either[BaseException, _coconut_typevar_B_8]]]:  #649 (line in Coconut source)
    """
    waitEitherCatchCancel :: Async a -> Async b
        -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(waitEitherCatch(a, b), mapM_(cancel, [a, b]))  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatchCancel)  #646 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #657 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #657 (line in Coconut source)

@_coconut_tco  #660 (line in Coconut source)
def waitBoth(a: Async[_coconut_typevar_A_29], b: Async[_coconut_typevar_B_9]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_29, _coconut_typevar_B_9])]:  #657 (line in Coconut source)
    """
    waitBoth :: Async a -> Async b -> IO (a, b)
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(_Async.waitBoth)(T.cast(T.Any, a), T.cast(T.Any, b))  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBoth)  #657 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def link(a: Async[T.Any]) -> IO[Unit]:  #664 (line in Coconut source)
    """
    link :: Async a -> IO ()
    -- throws an ExceptionInLinkedThread to this thread if the task fails
    --  (but not if it's canceled)
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(_Async.link)(T.cast(T.Any, a))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #664 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def link2(a: Async[T.Any], b: Async[T.Any]) -> IO[Unit]:  #673 (line in Coconut source)
    """
    link2 :: Async a -> Async b -> IO ()
    -- if one of two tasks fails, the other is canceled with its exception
    """  #677 (line in Coconut source)
    return _coconut_tail_call_of(void)(forkIO(waitEitherCatch(a, b).__bind__(_coconut_partial(_other_too, a, b))))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link2)  #673 (line in Coconut source)


if TYPE_CHECKING:  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    def _other_too(a: Async[T.Any], b: Async[T.Any], result: T.Any) -> IO[Unit]:  #681 (line in Coconut source)
        """What link2 does once one of its tasks is over."""  #681 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #685 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #685 (line in Coconut source)
        if _coconut.isinstance(result, Left) and _coconut.bool():  #684 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #684 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #684 (line in Coconut source)
            _coconut_case_exc_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #684 (line in Coconut source)
            return cancelWith(b, _coconut_case_exc_0)  #684 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #685 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #685 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Left)  #685 (line in Coconut source)
            _coconut_case_exc_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_1))[0]  #685 (line in Coconut source)
            return cancelWith(a, _coconut_case_exc_1)  #685 (line in Coconut source)
        return pure(())  #686 (line in Coconut source)


# Many tasks:


else:  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    @_coconut_match_params('3 a, b, result', {"a": 'Async[T.Any]', "b": 'Async[T.Any]', "result": 'T.Any', "return": 'IO[Unit]'})  #681 (line in Coconut source)
    def _other_too(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #681 (line in Coconut source)
        """What link2 does once one of its tasks is over."""  #681 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #681 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #681 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #681 (line in Coconut source)
        if not TYPE_CHECKING:  #681 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_sentinel  #681 (line in Coconut source)
        if not _coconut_match_check_1:  #684 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("b" not in _coconut_match_kwargs):  #684 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_args[1]  #684 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #684 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #684 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #684 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #684 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #684 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #684 (line in Coconut source)
                                _coconut_match_set_name_exc = _coconut_match_temp_4[0]  #684 (line in Coconut source)
                                if not _coconut_match_kwargs:  #684 (line in Coconut source)
                                    _coconut_match_check_1 = True  #684 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #684 (line in Coconut source)
                                _coconut_match_check_1 = None  #684 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_7, Left, 'Left', 1, ())  #684 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #684 (line in Coconut source)
                        _coconut_match_check_1 = None  #684 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Left, 'Left', 1, ())  #684 (line in Coconut source)
            if _coconut_match_check_1:  #684 (line in Coconut source)
                b = _coconut_match_set_name_b  #684 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #684 (line in Coconut source)

                return _coconut_tail_call_of(cancelWith)(b, exc)  #684 (line in Coconut source)

        if not _coconut_match_check_1:  #685 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("a" not in _coconut_match_kwargs):  #685 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #685 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #685 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #685 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #685 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #685 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #685 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #685 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #685 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #685 (line in Coconut source)
                                _coconut_match_set_name_exc = _coconut_match_temp_11[0]  #685 (line in Coconut source)
                                if not _coconut_match_kwargs:  #685 (line in Coconut source)
                                    _coconut_match_check_1 = True  #685 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #685 (line in Coconut source)
                                _coconut_match_check_1 = None  #685 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #685 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #685 (line in Coconut source)
                        _coconut_match_check_1 = None  #685 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #685 (line in Coconut source)
            if _coconut_match_check_1:  #685 (line in Coconut source)
                a = _coconut_match_set_name_a  #685 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #685 (line in Coconut source)

                return _coconut_tail_call_of(cancelWith)(a, exc)  #685 (line in Coconut source)

        if not _coconut_match_check_1:  #686 (line in Coconut source)
            if _coconut_match_args_len == 3:  #686 (line in Coconut source)
                if not _coconut_match_kwargs:  #686 (line in Coconut source)
                    _coconut_match_check_1 = True  #686 (line in Coconut source)
            if _coconut_match_check_1:  #686 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #686 (line in Coconut source)






        if not _coconut_match_check_1:  #681 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _other_too', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #681 (line in Coconut source)




_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #692 (line in Coconut source)

@_coconut_tco  #696 (line in Coconut source)
def _helped(group: TaskGroup, action: IO[_coconut_typevar_A_30]) -> IO[_coconut_typevar_A_30]:  #692 (line in Coconut source)
    """
    action with one more slot, for what waits for tasks in a task: it doesn't
    do anything itself, and has a slot of its own.
    """  #696 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(  #697 (line in Coconut source)
        atomically(modifyTVar(group.avail, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))),  #698 (line in Coconut source)
        atomically(modifyTVar(group.avail, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))),  #699 (line in Coconut source)
        action)  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_helped)  #692 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #704 (line in Coconut source)

@_coconut_tco  #709 (line in Coconut source)
def _each(  #704 (line in Coconut source)
    group: TaskGroup,  #705 (line in Coconut source)
    actions: T.Any,  #706 (line in Coconut source)
    finish: _coconut.typing.Callable[[Async[T.Any]], IO[_coconut_typevar_B_10]]  #707 (line in Coconut source)
    ) -> IO[T.Any]:  #708 (line in Coconut source)
    """Start a task for each action, and then finish each of them."""  #709 (line in Coconut source)
    return _coconut_tail_call_of(_helped)(group, mapM(_coconut_partial(async_, group), actions).__bind__(_coconut_partial(mapM, finish)))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #704 (line in Coconut source)


@_coconut_tco  #713 (line in Coconut source)
def mapTasks(group: TaskGroup, actions: T.Any) -> IO[T.Any]:  #713 (line in Coconut source)
    """
    mapTasks :: Traversable t => TaskGroup -> t (IO a) -> IO (t a)
    -- the results of many actions, in whatever they were in. It can be
    --  called in one of the group's tasks, since there's one more slot while
    --  it waits.
    """  #719 (line in Coconut source)
    return _coconut_tail_call_of(_each)(group, actions, wait)  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTasks)  #713 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def mapTasksE(group: TaskGroup, actions: T.Any) -> IO[T.Any]:  #723 (line in Coconut source)
    """
    mapTasksE :: Traversable t => TaskGroup -> t (IO a) -> IO (t (Either SomeException a))
    """  #726 (line in Coconut source)
    return _coconut_tail_call_of(_each)(group, actions, waitCatch)  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTasksE)  #723 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def mapTasks_(group: TaskGroup, actions: _coconut.typing.Iterable[IO[T.Any]]) -> IO[Unit]:  #730 (line in Coconut source)
    """
    mapTasks_ :: Foldable t => TaskGroup -> t (IO a) -> IO ()
    -- starts a task for each action, without waiting for them
    """  #734 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_partial(async_, group), actions)  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTasks_)  #730 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def mapTasksE_(group: TaskGroup, actions: T.Any) -> IO[T.Any]:  #738 (line in Coconut source)
    """
    mapTasksE_ :: Traversable t => TaskGroup -> t (IO a) -> IO (t (Maybe SomeException))
    -- what each action failed with, if it did
    """  #742 (line in Coconut source)
    return _coconut_tail_call_of(_each)(group, actions, lambda a: waitCatch(a).__fmap__(_coconut_lambda_partial(either, Just, lambda _: nothing)))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTasksE_)  #738 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def mapConcurrently(group: TaskGroup, func: _coconut.typing.Callable[[T.Any], IO[T.Any]], xs: T.Any) -> IO[T.Any]:  #746 (line in Coconut source)
    """
    mapConcurrently :: Traversable t => TaskGroup -> (a -> IO b) -> t a -> IO (t b)
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(_each)(group, fmap(func, xs), wait)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently)  #746 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #753 (line in Coconut source)

@_coconut_tco  #760 (line in Coconut source)
def mapRace(  #753 (line in Coconut source)
    group: TaskGroup,  #754 (line in Coconut source)
    actions: _coconut.typing.Iterable[IO[_coconut_typevar_A_31]]  #755 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Async[_coconut_typevar_A_31], Either[BaseException, _coconut_typevar_A_31]])]:  #756 (line in Coconut source)
    """
    mapRace :: Foldable t => TaskGroup -> t (IO a) -> IO (Async a, Either SomeException a)
    -- the first of many actions to end, which ends the others
    """  #760 (line in Coconut source)
    return _coconut_tail_call_of(atomically(_all(group, actions)).__bind__)(waitAnyCatchCancel)  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRace)  #753 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #764 (line in Coconut source)

@_coconut_tco  #765 (line in Coconut source)
def _all(group: TaskGroup, actions: _coconut.typing.Iterable[IO[_coconut_typevar_A_32]]) -> STM[T.List[Async[_coconut_typevar_A_32]]]:  #764 (line in Coconut source)
    """A task for each action."""  #765 (line in Coconut source)
    return _coconut_tail_call_of(mapM(_coconut_partial(asyncSTM, group), list(actions)).__fmap__)(list)  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #764 (line in Coconut source)


@_coconut_tco  #769 (line in Coconut source)
def mapReduce(group: TaskGroup, actions: _coconut.typing.Iterable[IO[T.Any]]) -> STM[Async[T.Any]]:  #769 (line in Coconut source)
    """
    mapReduce :: (Foldable t, Monoid a) => TaskGroup -> t (IO a) -> STM (Async a)
    -- a task whose result is that of all of the actions together. Tasks that
    --  join two results are as many levels deep as there have to be.
    """  #774 (line in Coconut source)
    return _coconut_tail_call_of(_all(group, actions).__bind__)(_coconut_partial(_joined, group))  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReduce)  #769 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def _joined(group: TaskGroup, tasks: T.List[Async[T.Any]]) -> STM[Async[T.Any]]:  #778 (line in Coconut source)
    _coconut_case_match_to_0 = tasks  #779 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #780 (line in Coconut source)
    if not TYPE_CHECKING:  #780 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #780 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #780 (line in Coconut source)
        if TYPE_CHECKING:  #780 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #780 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #780 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #780 (line in Coconut source)
            _coconut_case_match_check_0 = True  #780 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #780 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #780 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #780 (line in Coconut source)
        return _coconut_tail_call_of(asyncSTM)(group, pure(mempty))  #780 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #781 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #781 (line in Coconut source)
            if TYPE_CHECKING:  #781 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #781 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #781 (line in Coconut source)
                _coconut_match_set_name_one = _coconut.unmatched  #781 (line in Coconut source)
                one = _coconut.unmatched  #781 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #781 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_case_match_to_0[0]  #781 (line in Coconut source)
                _coconut_case_match_check_0 = True  #781 (line in Coconut source)
            if _coconut_case_match_check_0:  #781 (line in Coconut source)
                one = _coconut_match_set_name_one  #781 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #781 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [one]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #781 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #781 (line in Coconut source)
            return _coconut_tail_call_of(pure)(one)  #781 (line in Coconut source)
    return _coconut_tail_call_of(mapM(_coconut_partial(_pair, group), [*groupsof(2, tasks),]).__bind__)(  #782 (line in Coconut source)
        lambda joined: _joined(group, list(joined)))  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #778 (line in Coconut source)


if TYPE_CHECKING:  #787 (line in Coconut source)
    @_coconut_tco  #787 (line in Coconut source)
    def _pair(group: TaskGroup, tasks: T.Any) -> STM[Async[T.Any]]:  #787 (line in Coconut source)
        """The task that joins the results of two."""  #787 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #787 (line in Coconut source)
            if _coconut.isinstance(tasks, _coconut.tuple) and _coconut.len(tasks) == 1 or _coconut.isinstance(tasks, _coconut.tuple) and _coconut.len(tasks) == 2:  #787 (line in Coconut source)
                pass  #787 (line in Coconut source)
            else:  #787 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(tasks, tasks if not _coconut.isinstance(tasks, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #787 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tasks,)))  #790 (line in Coconut source)
        if _coconut.isinstance(tasks, _coconut.abc.Sequence) and not _coconut.isinstance(tasks, (_coconut.str, _coconut.bytes)) and _coconut.len(tasks) == 1:  #790 (line in Coconut source)
            one = tasks[0]  # pyright: ignore[reportGeneralTypeIssues]  #790 (line in Coconut source)
            return pure(one)  #790 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tasks,)))  #791 (line in Coconut source)
        if _coconut.isinstance(tasks, _coconut.abc.Sequence) and not _coconut.isinstance(tasks, (_coconut.str, _coconut.bytes)) and _coconut.len(tasks) == 2:  #791 (line in Coconut source)
            a = tasks[0]  # pyright: ignore[reportGeneralTypeIssues]  #791 (line in Coconut source)
            b = tasks[1]  # pyright: ignore[reportGeneralTypeIssues]  #791 (line in Coconut source)
            return asyncSTM(group, liftA2(mappend, wait(a), wait(b))).__bind__(  #792 (line in Coconut source)
                lambda joined:  #793 (line in Coconut source)
                (seqM)(  #796 (line in Coconut source)
                mapM_(  #793 (line in Coconut source)
                    lambda x: unsafeMakeDependent(group.pool, joined.taskHandle, x.taskHandle),  #794 (line in Coconut source)
                    [a, b]),  #795 (line in Coconut source)
                pure(joined)))  #796 (line in Coconut source)


        raise _coconut.NotImplementedError  #787 (line in Coconut source)
else:  #787 (line in Coconut source)
    @_coconut_tco  #787 (line in Coconut source)
    @_coconut_match_params('2 group, tasks', {"group": 'TaskGroup', "tasks": 'T.Any', "return": 'STM[Async[T.Any]]'})  #787 (line in Coconut source)
    def _pair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #787 (line in Coconut source)
        """The task that joins the results of two."""  #787 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #787 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #787 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #787 (line in Coconut source)
        if not _coconut_match_check_2:  #790 (line in Coconut source)
            if not TYPE_CHECKING:  #790 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #790 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #790 (line in Coconut source)
                if _coconut_match_args_len == 2:  #790 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #790 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 1):  #790 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_12[0]  #790 (line in Coconut source)
                        if not _coconut_match_kwargs:  #790 (line in Coconut source)
                            _coconut_match_check_2 = True  #790 (line in Coconut source)
                if _coconut_match_check_2:  #790 (line in Coconut source)
                    one = _coconut_match_set_name_one  #790 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #790 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (one,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #790 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(one)  #790 (line in Coconut source)

        if not _coconut_match_check_2:  #791 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #791 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("group" not in _coconut_match_kwargs):  #791 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut_match_args[0]  #791 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #791 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #791 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_13[0]  #791 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_13[1]  #791 (line in Coconut source)
                        if not _coconut_match_kwargs:  #791 (line in Coconut source)
                            _coconut_match_check_2 = True  #791 (line in Coconut source)
                if _coconut_match_check_2:  #791 (line in Coconut source)
                    group = _coconut_match_set_name_group  #791 (line in Coconut source)
                    a = _coconut_match_set_name_a  #791 (line in Coconut source)
                    b = _coconut_match_set_name_b  #791 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #791 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(group, (a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #791 (line in Coconut source)

                    return _coconut_tail_call_of(asyncSTM(group, liftA2(mappend, wait(a), wait(b))).__bind__)(  #792 (line in Coconut source)
                        lambda joined:  #793 (line in Coconut source)
                        (seqM)(  #796 (line in Coconut source)
                        mapM_(  #793 (line in Coconut source)
                            lambda x: unsafeMakeDependent(group.pool, joined.taskHandle, x.taskHandle),  #794 (line in Coconut source)
                            [a, b]),  #795 (line in Coconut source)
                        pure(joined)))  #796 (line in Coconut source)



        if _coconut_match_check_2 is False:  #787 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pair', _coconut_match_args, _coconut_match_kwargs)  #787 (line in Coconut source)




@_coconut_tco  #800 (line in Coconut source)
def scatterFoldMapM(  #800 (line in Coconut source)
    group: TaskGroup,  #801 (line in Coconut source)
    actions: _coconut.typing.Iterable[IO[T.Any]],  #802 (line in Coconut source)
    func: _coconut.typing.Callable[[Either[BaseException, T.Any]], T.Any]  #803 (line in Coconut source)
    ) -> T.Any:  #804 (line in Coconut source)
    """
    scatterFoldMapM :: (Foldable t, Monoid b, MonadBaseControl IO m)
        => TaskGroup -> t (IO a) -> (Either SomeException a -> m b) -> m b
    -- joins what func gives for each result, as they come. func can be in
    --  any monad over IO, and can't be called by two threads at once.
    """  #810 (line in Coconut source)

    @do  #812 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Async": lambda: not TYPE_CHECKING and Async})  #813 (line in Coconut source)
    async def go(acc: T.Any, left: T.List[Async[T.Any]]) -> T.Any:  #813 (line in Coconut source)
        if not left:  #814 (line in Coconut source)
            return pure(acc)  #815 (line in Coconut source)
        done, result = await liftIO(waitAnyCatch(left))  #816 (line in Coconut source)
        x = await func(result)  #817 (line in Coconut source)
        return go(mappend(acc, x), [a for a in left if a != done])  #818 (line in Coconut source)


    return _coconut_tail_call_of((bind))(liftIO(atomically(_all(group, actions))), (_coconut_partial(go, mempty)))  #820 (line in Coconut source)


# Two actions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scatterFoldMapM)  #800 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #826 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #826 (line in Coconut source)

@_coconut_tco  #829 (line in Coconut source)
def race(group: TaskGroup, a: IO[_coconut_typevar_A_33], b: IO[_coconut_typevar_B_11]) -> IO[Either[_coconut_typevar_A_33, _coconut_typevar_B_11]]:  #826 (line in Coconut source)
    """
    race :: TaskGroup -> IO a -> IO b -> IO (Either a b)
    """  #829 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(group, a, lambda x: withAsync(group, b, lambda y: waitEither(x, y)))  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #826 (line in Coconut source)


@_coconut_tco  #833 (line in Coconut source)
def race_(group: TaskGroup, a: IO[T.Any], b: IO[T.Any]) -> IO[Unit]:  #833 (line in Coconut source)
    """
    race_ :: TaskGroup -> IO a -> IO b -> IO ()
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(void)(race(group, a, b))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race_)  #833 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #840 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #840 (line in Coconut source)

@_coconut_tco  #843 (line in Coconut source)
def concurrently(group: TaskGroup, a: IO[_coconut_typevar_A_34], b: IO[_coconut_typevar_B_12]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_34, _coconut_typevar_B_12])]:  #840 (line in Coconut source)
    """
    concurrently :: TaskGroup -> IO a -> IO b -> IO (a, b)
    """  #843 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(group, a, lambda x: withAsync(group, b, lambda y: waitBoth(x, y)))  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently)  #840 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #847 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #854 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #867 (line in Coconut source)
if TYPE_CHECKING:  #847 (line in Coconut source)
    class _coconut_data_fields_Concurrently(_coconut.typing.Tuple['_coconut.typing.Callable[[TaskGroup], IO[_coconut_typevar_A_35]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_35]):  #847 (line in Coconut source)
        __match_args__ = ('runConcurrently',)  #847 (line in Coconut source)
        def __new__(cls, runConcurrently: '_coconut.typing.Callable[[TaskGroup], IO[_coconut_typevar_A_35]]'):  #847 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #847 (line in Coconut source)
        @_coconut.property  #847 (line in Coconut source)
        def runConcurrently(self) -> '_coconut.typing.Callable[[TaskGroup], IO[_coconut_typevar_A_35]]':  #847 (line in Coconut source)
            raise _coconut.NotImplementedError()  #847 (line in Coconut source)
else:  #847 (line in Coconut source)
    class _coconut_data_fields_Concurrently(_coconut.NamedTuple("Concurrently", [("runConcurrently", '_coconut.typing.Callable[[TaskGroup], IO[_coconut_typevar_A_35]]')]), _coconut.typing.Generic[_coconut_typevar_A_35]):  #847 (line in Coconut source)
        __slots__ = ()  #847 (line in Coconut source)
class Concurrently(_coconut_data_fields_Concurrently[_coconut_typevar_A_35], _coconut.typing.Generic[_coconut_typevar_A_35]):  #847 (line in Coconut source)
    """
    newtype Concurrently a = Concurrently { runConcurrently :: TaskGroup -> IO a }
    -- an Applicative whose sides run at the same time, and an Alternative
    --  that races them
    """  #852 (line in Coconut source)

    __slots__ = ()  #847 (line in Coconut source)
    _coconut_is_data = True  #847 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #847 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #847 (line in Coconut source)
    def __eq__(self, other):  #847 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #847 (line in Coconut source)
    def __hash__(self):  #847 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #847 (line in Coconut source)
    if not TYPE_CHECKING:  #847 (line in Coconut source)
        runConcurrently: _coconut.typing.Callable[[TaskGroup], IO[_coconut_typevar_A_35]]  #847 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #847 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #847 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #847 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #847 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #847 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #847 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #847 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #847 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_35], _coconut_typevar_B_13]) -> Concurrently[_coconut_typevar_B_13]:  #854 (line in Coconut source)
        return Concurrently(  #854 (line in Coconut source)
            lambda group: self.runConcurrently(group).__fmap__(func))  #855 (line in Coconut source)


    @staticmethod  #858 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently[T.Any]:  #859 (line in Coconut source)
        return Concurrently(lambda _: pure(x))  #859 (line in Coconut source)


    def __ap__(self, other: Concurrently[T.Any]) -> Concurrently[T.Any]:  #861 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #861 (line in Coconut source)
            if TYPE_CHECKING:  #861 (line in Coconut source)
                group = _coconut.typing.cast(_coconut.typing.Any, None)  #861 (line in Coconut source)
            else:  #861 (line in Coconut source)
                try: group = _coconut_lambda_locals_0['group'] if 'group' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #861 (line in Coconut source)
                except _coconut.NameError: pass  #861 (line in Coconut source)
            if TYPE_CHECKING:  #861 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, f)(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #864 (line in Coconut source)
            else:  #861 (line in Coconut source)
                @_coconut_tco  #861 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #861 (line in Coconut source)
                def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #861 (line in Coconut source)
                    if TYPE_CHECKING:  #861 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut.unmatched  #861 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #861 (line in Coconut source)
                        f = _coconut.unmatched  #864 (line in Coconut source)
                        x = _coconut.unmatched  #864 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #861 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #861 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #861 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #861 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #861 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #861 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #861 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #861 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #861 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_14[0]  #861 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14[1]  #861 (line in Coconut source)
                    if _coconut_match_kwargs:  #861 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #861 (line in Coconut source)
                    f = _coconut_match_set_name_f  #861 (line in Coconut source)
                    x = _coconut_match_set_name_x  #861 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #861 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #861 (line in Coconut source)
                    return _coconut_tail_call_of(T.cast(T.Any, f))(x)  #864 (line in Coconut source)

            return _coconut_lambda_2  #861 (line in Coconut source)
        return Concurrently(  #861 (line in Coconut source)
            lambda group: concurrently(  #862 (line in Coconut source)
                group, self.runConcurrently(group), other.runConcurrently(group)  #863 (line in Coconut source)
            ).__fmap__(((lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, f)(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: group, ))))))  #864 (line in Coconut source)


    def __alt__(  #867 (line in Coconut source)
            self, other:  #869 (line in Coconut source)
        Concurrently[_coconut_typevar_B_14]) -> Concurrently[_coconut.Union[_coconut_typevar_A_35, _coconut_typevar_B_14]]:  #867 (line in Coconut source)
        return Concurrently(  #867 (line in Coconut source)
            lambda group: race(  #868 (line in Coconut source)
                group, self.runConcurrently(group), other.runConcurrently(group)  #869 (line in Coconut source)
            ).__fmap__(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x"))))  #870 (line in Coconut source)


    @staticmethod  #873 (line in Coconut source)
    def __empty__() -> Concurrently[T.Any]:  #874 (line in Coconut source)
        return Concurrently(lambda _: forever(threadDelay(10**9)))  #875 (line in Coconut source)


    # The Task monad:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrently',))  #875 (line in Coconut source)

_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #881 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #888 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #907 (line in Coconut source)
if TYPE_CHECKING:  #881 (line in Coconut source)
    class _coconut_data_fields_Task(_coconut.typing.Tuple['_coconut.typing.Callable[[TaskGroup], IO[IO[_coconut_typevar_A_36]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_36]):  #881 (line in Coconut source)
        __match_args__ = ('runTask_',)  #881 (line in Coconut source)
        def __new__(cls, runTask_: '_coconut.typing.Callable[[TaskGroup], IO[IO[_coconut_typevar_A_36]]]'):  #881 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #881 (line in Coconut source)
        @_coconut.property  #881 (line in Coconut source)
        def runTask_(self) -> '_coconut.typing.Callable[[TaskGroup], IO[IO[_coconut_typevar_A_36]]]':  #881 (line in Coconut source)
            raise _coconut.NotImplementedError()  #881 (line in Coconut source)
else:  #881 (line in Coconut source)
    class _coconut_data_fields_Task(_coconut.NamedTuple("Task", [("runTask_", '_coconut.typing.Callable[[TaskGroup], IO[IO[_coconut_typevar_A_36]]]')]), _coconut.typing.Generic[_coconut_typevar_A_36]):  #881 (line in Coconut source)
        __slots__ = ()  #881 (line in Coconut source)
class Task(_coconut_data_fields_Task[_coconut_typevar_A_36], Monadic[_coconut_typevar_A_36], _coconut.typing.Generic[_coconut_typevar_A_36]):  #881 (line in Coconut source)
    """
    newtype Task a = Task { runTask' :: TaskGroup -> IO (IO a) }
    -- actions for runTask: the two sides of <*> run at the same time, and
    --  what's bound to another runs after it
    """  #886 (line in Coconut source)

    __slots__ = ()  #881 (line in Coconut source)
    _coconut_is_data = True  #881 (line in Coconut source)
    __match_args__ = ('runTask_',)  #881 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #881 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #881 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #881 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #881 (line in Coconut source)
    def __eq__(self, other):  #881 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #881 (line in Coconut source)
    def __hash__(self):  #881 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #881 (line in Coconut source)
    if not TYPE_CHECKING:  #881 (line in Coconut source)
        runTask_: _coconut.typing.Callable[[TaskGroup], IO[IO[_coconut_typevar_A_36]]]  #881 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #881 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #881 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #881 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #881 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #881 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #881 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runTask_,) = _coconut.data_field_getters(1)  #881 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #881 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #881 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #881 (line in Coconut source)
        __iter_getitem__ = None  #881 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_36], _coconut_typevar_B_15]) -> Task[_coconut_typevar_B_15]:  #888 (line in Coconut source)
        return Task(  #888 (line in Coconut source)
            lambda group: self.runTask_(group).__fmap__(lambda action: action.__fmap__(func)))  #889 (line in Coconut source)


    @staticmethod  #892 (line in Coconut source)
    def __pure__(x: T.Any) -> Task[T.Any]:  #893 (line in Coconut source)
        return Task(lambda _: pure(pure(x)))  #893 (line in Coconut source)


    @staticmethod  #895 (line in Coconut source)
    @_coconut_tco  #896 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> Task[T.Any]:  #896 (line in Coconut source)
        return _coconut_tail_call_of(task)(io)  #896 (line in Coconut source)


    def __ap__(self, other: Task[T.Any]) -> Task[T.Any]:  #898 (line in Coconut source)
        @do  #899 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"TaskGroup": lambda: not TYPE_CHECKING and TaskGroup, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #900 (line in Coconut source)
        async def both(group: TaskGroup) -> IO[IO[T.Any]]:  #900 (line in Coconut source)
            right = await async_(group, await other.runTask_(group))  #901 (line in Coconut source)
            left = await self.runTask_(group)  #902 (line in Coconut source)
            return IO.__pure__(liftA2(lambda f, x: T.cast(T.Any, f)(x), left, wait(right)))  #903 (line in Coconut source)


        return Task(both)  #905 (line in Coconut source)


    def __bind__(self  #907 (line in Coconut source)
            , func: _coconut.typing.Callable[[_coconut_typevar_A_36],  #909 (line in Coconut source)
        Task[_coconut_typevar_B_16]]) -> Task[_coconut_typevar_B_16]:  #907 (line in Coconut source)
        return Task(  #907 (line in Coconut source)
            lambda group: self.runTask_(group).__bind__(lambda x: x).__bind__(  #908 (line in Coconut source)
                lambda x: T.cast(Task[_coconut_typevar_B_16], (asTypeOf)(func(x), self)).runTask_(group)))  #909 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runTask_',))  #907 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #914 (line in Coconut source)

@_coconut_tco  #917 (line in Coconut source)
def runTask(group: TaskGroup, x: Task[_coconut_typevar_A_37]) -> IO[_coconut_typevar_A_37]:  #914 (line in Coconut source)
    """
    runTask :: TaskGroup -> Task a -> IO a
    """  #917 (line in Coconut source)
    return _coconut_tail_call_of(_helped)(group, x.runTask_(group).__bind__(lambda y: y))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTask)  #914 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #921 (line in Coconut source)

def task(action: IO[_coconut_typevar_A_38]) -> Task[_coconut_typevar_A_38]:  #921 (line in Coconut source)
    """
    task :: IO a -> Task a
    """  #924 (line in Coconut source)
    return Task(lambda _: IO.__pure__(action))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(task)  #921 (line in Coconut source)


__all__ = [  #928 (line in Coconut source)
    "Async",  #929 (line in Coconut source)
    "withTaskGroup",  #930 (line in Coconut source)
    "withTaskGroupIn",  #931 (line in Coconut source)
    "Pool",  #932 (line in Coconut source)
    "createPool",  #933 (line in Coconut source)
    "TaskGroup",  #934 (line in Coconut source)
    "createTaskGroup",  #935 (line in Coconut source)
    "runTaskGroup",  #936 (line in Coconut source)
    "Handle",  #937 (line in Coconut source)
    "async_",  #938 (line in Coconut source)
    "asyncBound",  #939 (line in Coconut source)
    "asyncOn",  #940 (line in Coconut source)
    "asyncWithUnmask",  #941 (line in Coconut source)
    "asyncSTM",  #942 (line in Coconut source)
    "taskHandle",  #943 (line in Coconut source)
    "asyncAfter",  #944 (line in Coconut source)
    "asyncAfterAll",  #945 (line in Coconut source)
    "makeDependent",  #946 (line in Coconut source)
    "unsafeMakeDependent",  #947 (line in Coconut source)
    "withAsync",  #948 (line in Coconut source)
    "withAsyncBound",  #949 (line in Coconut source)
    "withAsyncOn",  #950 (line in Coconut source)
    "withAsyncWithUnmask",  #951 (line in Coconut source)
    "wait",  #952 (line in Coconut source)
    "poll",  #953 (line in Coconut source)
    "waitCatch",  #954 (line in Coconut source)
    "cancel",  #955 (line in Coconut source)
    "cancelWith",  #956 (line in Coconut source)
    "cancelAll",  #957 (line in Coconut source)
    "waitSTM",  #958 (line in Coconut source)
    "pollSTM",  #959 (line in Coconut source)
    "waitCatchSTM",  #960 (line in Coconut source)
    "waitAny",  #961 (line in Coconut source)
    "waitAnyCatch",  #962 (line in Coconut source)
    "waitAnyCancel",  #963 (line in Coconut source)
    "waitAnyCatchCancel",  #964 (line in Coconut source)
    "waitEither",  #965 (line in Coconut source)
    "waitEitherCatch",  #966 (line in Coconut source)
    "waitEitherCancel",  #967 (line in Coconut source)
    "waitEitherCatchCancel",  #968 (line in Coconut source)
    "waitEither_",  #969 (line in Coconut source)
    "waitBoth",  #970 (line in Coconut source)
    "link",  #971 (line in Coconut source)
    "link2",  #972 (line in Coconut source)
    "mapTasks",  #973 (line in Coconut source)
    "mapTasks_",  #974 (line in Coconut source)
    "mapTasksE",  #975 (line in Coconut source)
    "mapTasksE_",  #976 (line in Coconut source)
    "mapRace",  #977 (line in Coconut source)
    "mapReduce",  #978 (line in Coconut source)
    "scatterFoldMapM",  #979 (line in Coconut source)
    "Task",  #980 (line in Coconut source)
    "runTask",  #981 (line in Coconut source)
    "task",  #982 (line in Coconut source)
    "race",  #983 (line in Coconut source)
    "race_",  #984 (line in Coconut source)
    "concurrently",  #985 (line in Coconut source)
    "mapConcurrently",  #986 (line in Coconut source)
    "Concurrently"]  #987 (line in Coconut source)
