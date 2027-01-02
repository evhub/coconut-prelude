#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5655d8d0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/counting.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Counting words with Cloud Haskell: a master, and workers that are programs of
their own, which could as well be on other computers. Each worker has a
foreman, a process next to the master's that has it count one text after
another. If a worker dies, what it was doing goes to somebody else.

    python -m prelude.examples.counting 3 README.md docs/*.md

The workers start with the address of the master's node, and tell it theirs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import subprocess  #12 (line in Coconut source)
import sys  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
from collections import Counter  #15 (line in Coconut source)

from prelude import do  #17 (line in Coconut source)
from prelude import Either  #17 (line in Coconut source)
from prelude import either  #17 (line in Coconut source)
from prelude import IO  #17 (line in Coconut source)
from prelude import Left  #17 (line in Coconut source)
from prelude import Right  #17 (line in Coconut source)
from prelude import Unit  #17 (line in Coconut source)
from prelude import mapM  #17 (line in Coconut source)
from prelude import mapM_  #17 (line in Coconut source)
from prelude import pure  #17 (line in Coconut source)
from prelude import unIO  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import call  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import expect  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfNode  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfPid  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import liftIO  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import link  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import linkNode  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import match  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import NodeId  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import NodeLinkException  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import nsendRemote  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveWait  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import register  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnLocal  #18 (line in Coconut source)
from prelude.Control.Distributed.Process import try_  #18 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkClosure  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import remotable  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import closeLocalNode  #39 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import initRemoteTable  #39 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import newLocalNode  #39 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import runProcess  #39 (line in Coconut source)
from prelude.Control.Exception import finally_  #42 (line in Coconut source)
from prelude.Control.Exception import throwIO  #42 (line in Coconut source)
from prelude.Control.Exception import try_ as try_io  #42 (line in Coconut source)
from prelude.Control.Monad import replicateM  #43 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #43 (line in Coconut source)
from prelude.Data.IORef import IORef  #44 (line in Coconut source)
from prelude.Data.IORef import newIORef  #44 (line in Coconut source)
from prelude.Data.IORef import readIORef  #44 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #44 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import putStrLn  #45 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import readFile  #45 (line in Coconut source)
from prelude.Network.Transport import EndPointAddress  #46 (line in Coconut source)
from prelude.Network.Transport.TCP import createTransport  #47 (line in Coconut source)
from prelude.Network.Transport.TCP import defaultTCPAddr  #47 (line in Coconut source)
from prelude.Network.Transport.TCP import defaultTCPParameters  #47 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    Counts = _coconut.TypeAliasType("Counts", 'T.Mapping[str, int]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    Counts = _coconut_type_alias('Counts', 'T.Mapping[str, int]', _coconut.globals())  #53 (line in Coconut source)


class Joined(_coconut.NamedTuple("Joined", [("worker", 'NodeId')])):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('worker',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        worker: NodeId  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (worker,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('worker',))  #55 (line in Coconut source)
class Idle(_coconut.NamedTuple("Idle", [("foreman", 'ProcessId')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('foreman',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        foreman: ProcessId  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreman,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreman',))  #56 (line in Coconut source)
class Work(_coconut.NamedTuple("Work", [("text", 'str')])):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('text',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        text: str  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #57 (line in Coconut source)
class Counted(_coconut.NamedTuple("Counted", [("counts", 'Counts')])):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('counts',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        counts: Counts  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (counts,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('counts',))  #58 (line in Coconut source)
class Failed(_coconut.NamedTuple("Failed", [("text", 'str')])):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('text',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        text: str  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #59 (line in Coconut source)


@remotable  #62 (line in Coconut source)
@_coconut_tco  #63 (line in Coconut source)
@_coconut_lazy_annotated  #63 (line in Coconut source)
def count_words(text: str) -> Process[Counts]:  #63 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(dict(Counter(text.lower().split())))  #64 (line in Coconut source)



@do  #67 (line in Coconut source)
@_coconut_lazy_annotated  #68 (line in Coconut source)
async def foreman(master: ProcessId, worker: NodeId) -> Process[Unit]:  #68 (line in Coconut source)
    await link(master)  #69 (line in Coconut source)
    await send(master, Idle(await getSelfPid))  #70 (line in Coconut source)
    work = await expect(Work)  #71 (line in Coconut source)
    result = await try_(call(worker, mkClosure(count_words)(work.text)), OSError)  #72 (line in Coconut source)
    return after(result, master, worker, work)  #73 (line in Coconut source)



if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def after(result: Either[OSError, Counts], master: ProcessId, worker: NodeId, work: Work) -> Process[Unit]:  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(result)  #76 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #83 (line in Coconut source)
            counts = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #83 (line in Coconut source)
            return send(master, Counted(counts)).__bind__(lambda _: foreman(master, worker))  #84 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #85 (line in Coconut source)
            return send(master, Failed(work.text))  #85 (line in Coconut source)


        # (the texts that nobody has yet, foremen without anything to do, and how many
        #  texts and foremen there are in all)
        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('1 result, master, worker, work', {"result": 'Either[OSError, Counts]', "master": 'ProcessId', "worker": 'NodeId', "work": 'Work', "return": 'Process[Unit]'})  #76 (line in Coconut source)
    def after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("master" not in _coconut_match_kwargs) and ("worker" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_set_name_master = _coconut_match_args[1]  #83 (line in Coconut source)
                _coconut_match_set_name_worker = _coconut_match_args[2]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #83 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_counts = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                counts = _coconut_match_set_name_counts  #83 (line in Coconut source)
                master = _coconut_match_set_name_master  #83 (line in Coconut source)
                worker = _coconut_match_set_name_worker  #83 (line in Coconut source)

                return _coconut_tail_call_of(send(master, Counted(counts)).__bind__)(lambda _: foreman(master, worker))  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("master" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("work" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_set_name_master = _coconut_match_args[1]  #85 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("work")  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #85 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    _coconut_match_set_name_work = _coconut_match_temp_3  #85 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                master = _coconut_match_set_name_master  #85 (line in Coconut source)
                work = _coconut_match_set_name_work  #85 (line in Coconut source)

                return _coconut_tail_call_of(send)(master, Failed(work.text))  #85 (line in Coconut source)





        if not _coconut_match_check_0:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #76 (line in Coconut source)




class Job(_coconut.NamedTuple("Job", [("texts", '_coconut.typing.Sequence[str]'), ("idle", '_coconut.typing.Sequence[ProcessId]'), ("unfinished", 'int'), ("foremen", 'int'), ("counts", 'Counts')])):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('texts', 'idle', 'unfinished', 'foremen', 'counts')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        texts: _coconut.typing.Sequence[str]  #90 (line in Coconut source)
        idle: _coconut.typing.Sequence[ProcessId]  #90 (line in Coconut source)
        unfinished: int  #90 (line in Coconut source)
        foremen: int  #90 (line in Coconut source)
        counts: Counts  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (texts, idle, unfinished, foremen, counts,) = _coconut.data_field_getters(5)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('texts', 'idle', 'unfinished', 'foremen', 'counts'))  #90 (line in Coconut source)


@do  #93 (line in Coconut source)
@_coconut_lazy_annotated  #94 (line in Coconut source)
async def supervise(job: Job) -> Process[Counts]:  #94 (line in Coconut source)
    """Hand out texts until all of them are counted."""  #95 (line in Coconut source)
    if not job.unfinished:  #96 (line in Coconut source)
        return pure(job.counts)  #97 (line in Coconut source)
    if not job.foremen:  #98 (line in Coconut source)
        return liftIO(throwIO(OSError("every worker is gone")))  #99 (line in Coconut source)
    if job.texts and job.idle:  #100 (line in Coconut source)
        await send(job.idle[0], Work(job.texts[0]))  #101 (line in Coconut source)
        return supervise(job._replace(texts=job.texts[1:], idle=job.idle[1:]))  #102 (line in Coconut source)
    return receiveWait([  #103 (line in Coconut source)
        match(Idle, lambda msg: pure(job._replace(idle=[*job.idle, msg.foreman]))),  #104 (line in Coconut source)
        match(Counted, lambda msg: pure(job._replace(  #105 (line in Coconut source)
            unfinished=job.unfinished - 1,  #106 (line in Coconut source)
            counts=Counter(job.counts) + Counter(msg.counts)))),  #107 (line in Coconut source)
        match(Failed, lambda msg: pure(job._replace(  #109 (line in Coconut source)
            texts=[*job.texts, msg.text], foremen=job.foremen - 1)))  #110 (line in Coconut source)
        ]).__bind__(supervise)  #112 (line in Coconut source)



@do  #115 (line in Coconut source)
@_coconut_lazy_annotated  #116 (line in Coconut source)
async def master(n: int, texts: _coconut.typing.Sequence[str], start: _coconut.typing.Callable[[NodeId], IO[T.Any]]) -> Process[Counts]:  #116 (line in Coconut source)
    """Start n workers and count the words of some texts."""  #117 (line in Coconut source)
    us, here = await getSelfPid, await getSelfNode  #118 (line in Coconut source)
    await register("master", us)  #119 (line in Coconut source)
    await replicateM_(n, liftIO(start(here)))  #120 (line in Coconut source)
    workers = await replicateM(n, expect(Joined))  #121 (line in Coconut source)
    await mapM_(lambda joined: spawnLocal(foreman(us, joined.worker)), workers)  #122 (line in Coconut source)
    return supervise(Job(texts, [], len(texts), n, {}))  #123 (line in Coconut source)



@do  #126 (line in Coconut source)
@_coconut_lazy_annotated  #127 (line in Coconut source)
async def work_for(there: NodeId) -> Process[T.Any]:  #127 (line in Coconut source)
    """What a worker does: it waits, while processes are started on its node, until the master's is gone."""  #128 (line in Coconut source)
    await linkNode(there)  #129 (line in Coconut source)
    await nsendRemote(there, "master", Joined(await getSelfNode))  #130 (line in Coconut source)
    return expect(Unit)  #131 (line in Coconut source)


# The programs:



@do  #137 (line in Coconut source)
@_coconut_lazy_annotated  #138 (line in Coconut source)
async def with_node(proc: Process[T.Any]) -> IO[T.Any]:  #138 (line in Coconut source)
    """What a process gives, on a node of its own."""  #139 (line in Coconut source)
    made = await createTransport(defaultTCPAddr("127.0.0.1", "0"), defaultTCPParameters)  #140 (line in Coconut source)
    transport = await either(throwIO, pure, made)  #141 (line in Coconut source)
    node = await newLocalNode(transport, initRemoteTable)  #142 (line in Coconut source)
    result: IORef[T.Any] = await newIORef(None)  #143 (line in Coconut source)
    await (  #144 (line in Coconut source)
        (finally_)(  #147 (line in Coconut source)
        (finally_)(  #146 (line in Coconut source)
        runProcess(node, proc.__bind__(lambda x: liftIO(writeIORef(result, x)))),  #145 (line in Coconut source)
        closeLocalNode(node)),  #146 (line in Coconut source)
        transport.closeTransport))  #147 (line in Coconut source)
    return readIORef(result)  #149 (line in Coconut source)



@_coconut_tco  #152 (line in Coconut source)
def worker_program(address: str) -> IO[T.Any]:  #152 (line in Coconut source)
    return _coconut_tail_call_of(try_io)(  #152 (line in Coconut source)
        with_node(work_for(NodeId(EndPointAddress(address.encode())))), NodeLinkException)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(worker_program)  #152 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def start_program(there: NodeId) -> IO[T.Any]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: subprocess.Popen([  #157 (line in Coconut source)
        sys.executable, "-m", "prelude.examples.counting", "--worker",  #158 (line in Coconut source)
        there.nodeAddress.endPointAddressToByteString.decode()]))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start_program)  #157 (line in Coconut source)


@do  #163 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
async def main(n: int, paths: _coconut.typing.Sequence[str]) -> IO[Unit]:  #164 (line in Coconut source)
    texts = await mapM(readFile, paths)  #165 (line in Coconut source)
    counts = await with_node(master(n, list(texts), start_program))  #166 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(putStrLn(f"{m:6} {word}")) for [word, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #168 (line in Coconut source)
    else:  #167 (line in Coconut source)
        @_coconut_tco  #167 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #167 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_set_name_word = _coconut.unmatched  #167 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #167 (line in Coconut source)
                word = _coconut.unmatched  #168 (line in Coconut source)
                m = _coconut.unmatched  #168 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((word, m))', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #167 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((word, m))', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            _coconut_match_set_name_word = _coconut_match_temp_5[0]  #167 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_match_temp_5[1]  #167 (line in Coconut source)
            if _coconut_match_kwargs:  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((word, m))', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            word = _coconut_match_set_name_word  #167 (line in Coconut source)
            m = _coconut_match_set_name_m  #167 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #167 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((word, m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"{m:6} {word}")  #168 (line in Coconut source)

    return mapM_(  #167 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(putStrLn(f"{m:6} {word}")) for [word, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), Counter(counts).most_common(10))  #168 (line in Coconut source)



if __name__ == "__main__":  #172 (line in Coconut source)
    _coconut_case_match_to_0 = sys.argv[1:]  #173 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #174 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #174 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #174 (line in Coconut source)
            _coconut_match_set_name_address = _coconut.unmatched  #174 (line in Coconut source)
            address = _coconut.unmatched  #174 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "--worker"):  #174 (line in Coconut source)
            _coconut_match_set_name_address = _coconut_case_match_to_0[1]  #174 (line in Coconut source)
            _coconut_case_match_check_0 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_0:  #174 (line in Coconut source)
            address = _coconut_match_set_name_address  #174 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #174 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["--worker", address]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #174 (line in Coconut source)
        unIO(worker_program(address))  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #176 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #176 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #176 (line in Coconut source)
                _coconut_match_set_name_paths = _coconut.unmatched  #176 (line in Coconut source)
                n = _coconut.unmatched  #176 (line in Coconut source)
                paths = _coconut.unmatched  #176 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #176 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_0[0]  #176 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.list(_coconut_case_match_to_0)[1:]  #176 (line in Coconut source)
                _coconut_match_set_name_paths = _coconut_match_temp_6  #176 (line in Coconut source)
                _coconut_case_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_case_match_check_0:  #176 (line in Coconut source)
                n = _coconut_match_set_name_n  #176 (line in Coconut source)
                paths = _coconut_match_set_name_paths  #176 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #176 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [n] + paths\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
            unIO(main(int(n), paths))  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
        sys.exit("usage: counting WORKERS TEXT...")  #179 (line in Coconut source)
