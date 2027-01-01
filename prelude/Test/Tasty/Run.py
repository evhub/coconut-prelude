#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b64bb81

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/Tasty/Run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Run: running test trees.

Tests run in a pool of threads. A test waits for those that it depends on,
and the first of the tests that use a resource acquires it, and the last one
releases it.

If tests are blocked on each other forever, a test fails with
BlockedIndefinitelyOnMVar or BlockedIndefinitelyOnSTM, rather than whoever is
waiting for it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import time as _time  #14 (line in Coconut source)

from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import seqM  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.foldable import mapM  #18 (line in Coconut source)
from prelude.base.foldable import mapM_  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import either  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #31 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #32 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnSTM  #33 (line in Coconut source)
from prelude.Control.Exception import mask  #33 (line in Coconut source)
from prelude.Control.Exception import onException  #33 (line in Coconut source)
from prelude.Control.Exception import throwIO  #33 (line in Coconut source)
from prelude.Control.Exception import try_  #33 (line in Coconut source)
from prelude.Control.Monad import forever  #40 (line in Coconut source)
from prelude.Control.Monad import foldM  #40 (line in Coconut source)
from prelude.Control.Monad import join  #40 (line in Coconut source)
from prelude.Control.Monad.Extra import untilJustM  #41 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #42 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #42 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #42 (line in Coconut source)
from prelude.Control.Monad.STM import check  #42 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #42 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #42 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #42 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #42 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #42 (line in Coconut source)
from prelude.Data.Graph import CyclicSCC  #45 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #45 (line in Coconut source)
from prelude.System.Timeout import timeout  #46 (line in Coconut source)
from prelude.Test.Tasty.Core import AllFinish  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import Dependent  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import DependencyType  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import ExecutionMode  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import Failure  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import Independent  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import InParallel  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import NonParallel  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import Progress  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import ResourceSpec  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import Result  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import TestDepFailed  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTimedOut  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import PlusTestOptions  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import TreeFold  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import UnexpectedState  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import UseOutsideOfTest  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import emptyProgress  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import exceptionResult  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #47 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #47 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #68 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #68 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import HideProgress  #69 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NoTimeout  #69 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #69 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import Timeout  #69 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #69 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Expr  #76 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Path  #76 (line in Coconut source)
from prelude.Test.Tasty.Patterns import exprMatches  #76 (line in Coconut source)


class _coconut_union_Status(_coconut.union_base):  #79 (line in Coconut source)
    """
    data Status = NotStarted | Executing Progress | Done Result
    """  #82 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NotStarted], _coconut.typing.Type[Executing], _coconut.typing.Type[Done]], ...]]'  #79 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Status]]'  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        _coconut_union_variants = ('NotStarted', 'Executing', 'Done')  #79 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Status = _coconut.class_named(_coconut_py_str('Status'))(_coconut_union_Status)  #79 (line in Coconut source)
class NotStarted(_coconut_union_Status, _coconut.collections.namedtuple("NotStarted", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class Executing(_coconut_union_Status, _coconut.NamedTuple("Executing", [("progress", 'Progress')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('progress',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        progress: Progress  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (progress,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('progress',))  #84 (line in Coconut source)
class Done(_coconut_union_Status, _coconut.NamedTuple("Done", [("result", 'Result')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('result',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        result: Result  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #85 (line in Coconut source)


#: type StatusMap = IntMap (TVar Status), by the order of the tests in the tree
if TYPE_CHECKING:  #79 (line in Coconut source)
    Status: _coconut.typing.TypeAlias = NotStarted | Executing | Done  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _coconut_union_Status.__union_variants__ = (NotStarted, Executing, Done)  #79 (line in Coconut source)
    _coconut_union_Status.__union__ = _coconut_union_Status  #79 (line in Coconut source)
    Status = _coconut_union_Status  #79 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    StatusMap = _coconut.TypeAliasType("StatusMap", 'T.Mapping[int, TVar[T.Any]]')  # type: _coconut.typing.TypeAlias  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    StatusMap = _coconut_type_alias('StatusMap', 'T.Mapping[int, TVar[T.Any]]', _coconut.globals())  #89 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def patiently(io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #92 (line in Coconut source)
    """
    Waits for a test: if it's blocked forever, that's for the test to find
    out, so this tries again (not in Haskell).
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(untilJustM)(  #97 (line in Coconut source)
        (fmap)(_coconut_partial(either, const(nothing), Just), try_(io, BlockedIndefinitelyOnSTM)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patiently)  #92 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #103 (line in Coconut source)

@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def timed(io: IO[_coconut_typevar_A_1]) -> IO[(_coconut.typing.Tuple[Time, _coconut_typevar_A_1])]:  #103 (line in Coconut source)
    """
    timed :: IO a -> IO (Time, a)
    """  #106 (line in Coconut source)
    start = await getTime  #107 (line in Coconut source)
    result = await io  #108 (line in Coconut source)
    end = await getTime  #109 (line in Coconut source)
    return pure((end - start, result))  #110 (line in Coconut source)


#: getTime :: IO Time

getTime: IO[Time] = IO(_time.monotonic)  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


# Resources:


class _coconut_union__State(_coconut.union_base):  #120 (line in Coconut source)
    """The state of a resource."""  #121 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_NotCreated], _coconut.typing.Type[_BeingCreated], _coconut.typing.Type[_FailedToCreate], _coconut.typing.Type[_Created], _coconut.typing.Type[_BeingDestroyed], _coconut.typing.Type[_Destroyed]], ...]]'  #120 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__State]]'  #120 (line in Coconut source)
    else:  #120 (line in Coconut source)
        _coconut_union_variants = ('_NotCreated', '_BeingCreated', '_FailedToCreate', '_Created', '_BeingDestroyed', '_Destroyed')  #120 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__State = _coconut.class_named(_coconut_py_str('_State'))(_coconut_union__State)  #120 (line in Coconut source)
class _NotCreated(_coconut_union__State, _coconut.collections.namedtuple("_NotCreated", ()), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ()  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

class _BeingCreated(_coconut_union__State, _coconut.collections.namedtuple("_BeingCreated", ()), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

class _FailedToCreate(_coconut_union__State, _coconut.NamedTuple("_FailedToCreate", [("exception", 'BaseException')]), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('exception',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        exception: BaseException  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #124 (line in Coconut source)
class _Created(_coconut_union__State, _coconut.NamedTuple("_Created", [("value", 'T.Any')]), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('value',)  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        value: T.Any  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #125 (line in Coconut source)
class _BeingDestroyed(_coconut_union__State, _coconut.collections.namedtuple("_BeingDestroyed", ()), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ()  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)

class _Destroyed(_coconut_union__State, _coconut.collections.namedtuple("_Destroyed", ()), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ()  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)



if TYPE_CHECKING:  #120 (line in Coconut source)
    _State: _coconut.typing.TypeAlias = _NotCreated | _BeingCreated | _FailedToCreate | _Created | _BeingDestroyed | _Destroyed  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    _coconut_union__State.__union_variants__ = (_NotCreated, _BeingCreated, _FailedToCreate, _Created, _BeingDestroyed, _Destroyed)  #120 (line in Coconut source)
    _coconut_union__State.__union__ = _coconut_union__State  #120 (line in Coconut source)
    _State = _coconut_union__State  #120 (line in Coconut source)

class _Resource(_coconut.NamedTuple("_Resource", [("spec", 'ResourceSpec'), ("state", 'TVar[T.Any]'), ("users", 'TVar[int]')])):  #130 (line in Coconut source)
    """A resource, and how many tests will still use it."""  #131 (line in Coconut source)


    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('spec', 'state', 'users')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        spec: ResourceSpec  #130 (line in Coconut source)
        state: TVar[T.Any]  #130 (line in Coconut source)
        users: TVar[int]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec, state, users,) = _coconut.data_field_getters(3)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec', 'state', 'users'))  #130 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def _acquire(resource: _Resource) -> IO[T.Any]:  #134 (line in Coconut source)
    """Creates a resource if it hasn't been, or waits for it if another test is creating it."""  #135 (line in Coconut source)
    return _coconut_tail_call_of(join)(atomically((bind)(readTVar(resource.state), _coconut_partial(_next_step, resource))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acquire)  #134 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _next_step(resource: _Resource, state: _State) -> STM[T.Any]:  #139 (line in Coconut source)

        if _coconut.isinstance(state, _NotCreated):  #142 (line in Coconut source)
            return ((seqM)(writeTVar(resource.state, _BeingCreated()), pure(_create(resource))))  #142 (line in Coconut source)
        if _coconut.isinstance(state, _BeingCreated):  #144 (line in Coconut source)
            return retry  #144 (line in Coconut source)
        if _coconut.isinstance(state, _Created):  #145 (line in Coconut source)
            return pure(IO.__pure__(()))  #145 (line in Coconut source)
        if _coconut.isinstance(state, _FailedToCreate):  #146 (line in Coconut source)
            exc = state.exception  #146 (line in Coconut source)
            return pure(throwIO(exc))  #146 (line in Coconut source)
        # (the tests are being stopped)
        return pure(forever(threadDelay(10**7)))  #148 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('2 resource, state', {"resource": '_Resource', "state": '_State', "return": 'STM[T.Any]'})  #139 (line in Coconut source)
    def _next_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_0:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("resource" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _NotCreated):  #141 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _NotCreated and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _NotCreated, '_NotCreated', 0)  #141 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #141 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(resource.state, _BeingCreated()), pure(_create(resource)))  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            if _coconut_match_args_len == 2:  #144 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _BeingCreated):  #144 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _BeingCreated and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _BeingCreated, '_BeingCreated', 0)  #144 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)

                return retry  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if _coconut_match_args_len == 2:  #145 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Created):  #145 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Created and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Created, '_Created', 1)  #145 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)

                return _coconut_tail_call_of(pure)(IO.__pure__(()))  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            if _coconut_match_args_len == 2:  #146 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _FailedToCreate):  #146 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _FailedToCreate and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _FailedToCreate, '_FailedToCreate', 1)  #146 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_7[0]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #146 (line in Coconut source)

                return _coconut_tail_call_of(pure)(throwIO(exc))  #146 (line in Coconut source)


        if not _coconut_match_check_0:  #148 (line in Coconut source)
            if _coconut_match_args_len == 2:  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)

                return _coconut_tail_call_of(pure)(forever(threadDelay(10**7)))  #148 (line in Coconut source)



        if _coconut_match_check_0 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_step', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




@do  #151 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
async def _create(resource: _Resource) -> IO[Unit]:  #152 (line in Coconut source)
    result = await try_(resource.spec.acquire, BaseException)  #153 (line in Coconut source)
    _coconut_case_match_to_0 = result  #154 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #155 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #155 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #155 (line in Coconut source)
        value = _coconut.unmatched  #155 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #155 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #155 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_8[0]  #155 (line in Coconut source)
            _coconut_case_match_check_0 = True  #155 (line in Coconut source)
    if _coconut_case_match_check_0:  #155 (line in Coconut source)
        value = _coconut_match_set_name_value  #155 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #155 (line in Coconut source)
        return atomically(writeTVar(resource.state, _Created(value)))  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut.unmatched  #157 (line in Coconut source)
            exc = _coconut.unmatched  #157 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #157 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #157 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_9[0]  #157 (line in Coconut source)
                _coconut_case_match_check_0 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_0:  #157 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
            await atomically(writeTVar(resource.state, _FailedToCreate(exc)))  #158 (line in Coconut source)
            return throwIO(exc)  #159 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #154 (line in Coconut source)
                _coconut.match_already_handled()  #154 (line in Coconut source)
            else:  #154 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #154 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #154 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _get(state: TVar[T.Any]) -> IO[T.Any]:  #162 (line in Coconut source)
    """The value of a resource, for a test."""  #163 (line in Coconut source)
    return _coconut_tail_call_of(atomically)((bind)(readTVar(state), _value))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #162 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def _value(state: _State) -> STM[T.Any]:  #167 (line in Coconut source)

        if _coconut.isinstance(state, _Created):  #169 (line in Coconut source)
            value = state.value  #169 (line in Coconut source)
            return pure(value)  #169 (line in Coconut source)
        if _coconut.isinstance(state, _Destroyed):  #170 (line in Coconut source)
            return throwSTM(UseOutsideOfTest())  #170 (line in Coconut source)
        return throwSTM(  #171 (line in Coconut source)
            UnexpectedState("getResource", type(state).__name__.strip("_")))  #172 (line in Coconut source)


else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 state', {"state": '_State', "return": 'STM[T.Any]'})  #167 (line in Coconut source)
    def _value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        if not _coconut_match_check_1:  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Created):  #169 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Created and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, _Created, '_Created', 1)  #169 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_11[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                value = _coconut_match_set_name_value  #169 (line in Coconut source)

                return _coconut_tail_call_of(pure)(value)  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Destroyed):  #170 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Destroyed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _Destroyed, '_Destroyed', 0)  #170 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)

                return _coconut_tail_call_of(throwSTM)(UseOutsideOfTest())  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #171 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_14  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                state = _coconut_match_set_name_state  #171 (line in Coconut source)

                return _coconut_tail_call_of(throwSTM)(  #171 (line in Coconut source)
                    UnexpectedState("getResource", type(state).__name__.strip("_")))  #172 (line in Coconut source)



        if _coconut_match_check_1 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




if TYPE_CHECKING:  #176 (line in Coconut source)
    _Restore = _coconut.TypeAliasType("_Restore", '_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    _Restore = _coconut_type_alias('_Restore', '_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]', _coconut.globals())  #176 (line in Coconut source)



@_coconut_tco  #179 (line in Coconut source)
def _destroy(restore: _Restore, resource: _Resource) -> IO[Maybe[BaseException]]:  #179 (line in Coconut source)
    """Releases a resource, if it was ever acquired, for the exception if that fails."""  #180 (line in Coconut source)
    return _coconut_tail_call_of(join)(  #181 (line in Coconut source)
        patiently(  #182 (line in Coconut source)
            atomically((bind)(readTVar(resource.state), _coconut_partial(_last_step, restore, resource)))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_destroy)  #179 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def _last_step(restore: _Restore, resource: _Resource, state: _State) -> STM[T.Any]:  #188 (line in Coconut source)

        if _coconut.isinstance(state, _Created):  #190 (line in Coconut source)
            value = state.value  #190 (line in Coconut source)
            return (seqM)(writeTVar(resource.state, _BeingDestroyed()), pure(  #191 (line in Coconut source)
                _release(restore, resource, value)))  #192 (line in Coconut source)
        if (_coconut.isinstance(state, _BeingCreated) or _coconut.isinstance(state, _BeingDestroyed)):  #194 (line in Coconut source)
            return retry  #194 (line in Coconut source)
        if _coconut.isinstance(state, _NotCreated):  #196 (line in Coconut source)
            return ((seqM)(writeTVar(resource.state, _Destroyed()), pure(IO.__pure__(nothing))))  #196 (line in Coconut source)
        return pure(IO.__pure__(nothing))  #198 (line in Coconut source)


else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('3 restore, resource, state', {"restore": '_Restore', "resource": '_Resource', "state": '_State', "return": 'STM[T.Any]'})  #188 (line in Coconut source)
    def _last_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("restore" not in _coconut_match_kwargs) and ("resource" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_match_args[1]  #190 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Created):  #190 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Created and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Created, '_Created', 1)  #190 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_16[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                restore = _coconut_match_set_name_restore  #190 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #190 (line in Coconut source)
                value = _coconut_match_set_name_value  #190 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(resource.state, _BeingDestroyed()), pure(  #191 (line in Coconut source)
                    _release(restore, resource, value)))  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #194 (line in Coconut source)
            if _coconut_match_args_len == 3:  #194 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)
                _coconut_match_check_2 = False  #194 (line in Coconut source)
                if not _coconut_match_check_2:  #194 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _BeingCreated):  #194 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _BeingCreated and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, _BeingCreated, '_BeingCreated', 0)  #194 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #194 (line in Coconut source)
                            _coconut_match_check_2 = True  #194 (line in Coconut source)

                if not _coconut_match_check_2:  #194 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17  #194 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _BeingDestroyed):  #194 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _BeingDestroyed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _BeingDestroyed, '_BeingDestroyed', 0)  #194 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #194 (line in Coconut source)
                            _coconut_match_check_2 = True  #194 (line in Coconut source)

            if _coconut_match_check_2:  #194 (line in Coconut source)

                return retry  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("resource" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_match_args[1]  #195 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _NotCreated):  #195 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _NotCreated and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, _NotCreated, '_NotCreated', 0)  #195 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_2 = True  #195 (line in Coconut source)
            if _coconut_match_check_2:  #195 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #195 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(resource.state, _Destroyed()), pure(IO.__pure__(nothing)))  #196 (line in Coconut source)

        if not _coconut_match_check_2:  #198 (line in Coconut source)
            if _coconut_match_args_len == 3:  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)

                return _coconut_tail_call_of(pure)(IO.__pure__(nothing))  #198 (line in Coconut source)



        if _coconut_match_check_2 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _last_step', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




@do  #201 (line in Coconut source)
@_coconut_lazy_annotated  #202 (line in Coconut source)
async def _release(  #202 (line in Coconut source)
    restore: _Restore,  #203 (line in Coconut source)
    resource: _Resource,  #204 (line in Coconut source)
    value: T.Any  #205 (line in Coconut source)
    ) -> IO[Maybe[BaseException]]:  #206 (line in Coconut source)
    result = await try_(restore(resource.spec.release(value)), BaseException)  #207 (line in Coconut source)
    await atomically(writeTVar(resource.state, _Destroyed()))  #208 (line in Coconut source)
    _coconut_case_match_to_1 = result  #209 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #210 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #210 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut.unmatched  #210 (line in Coconut source)
        exc = _coconut.unmatched  #210 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #210 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #210 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_match_temp_23[0]  #210 (line in Coconut source)
            _coconut_case_match_check_1 = True  #210 (line in Coconut source)
    if _coconut_case_match_check_1:  #210 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #210 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #210 (line in Coconut source)
        return pure(Just(exc))  #211 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #212 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #212 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #212 (line in Coconut source)
                _coconut_case_match_check_1 = True  #212 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #212 (line in Coconut source)
            return pure(nothing)  #213 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #209 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #209 (line in Coconut source)
                _coconut.match_already_handled()  #209 (line in Coconut source)
            else:  #209 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #209 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #209 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #209 (line in Coconut source)


def _is_alive(state: _State) -> bool:  #216 (line in Coconut source)
    return (_coconut.isinstance)(state, (  #216 (line in Coconut source)
        _BeingCreated, _Created, _BeingDestroyed))  #217 (line in Coconut source)


# Running a test:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_alive)  #216 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    _Run = _coconut.TypeAliasType("_Run", '_coconut.typing.Callable[[_coconut.typing.Callable[[Progress], IO[T.Any]]], IO[Result]]')  # type: _coconut.typing.TypeAlias  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    _Run = _coconut_type_alias('_Run', '_coconut.typing.Callable[[_coconut.typing.Callable[[Progress], IO[T.Any]]], IO[Result]]', _coconut.globals())  #224 (line in Coconut source)



@_coconut_tco  #227 (line in Coconut source)
def _report(status: TVar[T.Any], hide: HideProgress, progress: Progress) -> IO[Unit]:  #227 (line in Coconut source)
    if hide.getHideProgress or progress == emptyProgress:  #228 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #228 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(writeTVar(status, Executing(progress)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #227 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def _with_timeout(limit: Timeout, io: IO[Result]) -> IO[Result]:  #233 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #233 (line in Coconut source)
            if _coconut.isinstance(limit, _coconut.unhandled_data_type(NoTimeout, 0)[0] or NoTimeout) or _coconut.isinstance(limit, _coconut.unhandled_data_type(TimeoutAfter, 2)[0] or TimeoutAfter):  #233 (line in Coconut source)
                pass  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(limit)  #233 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NoTimeout, 'NoTimeout', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TimeoutAfter, 'TimeoutAfter', 2)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NoTimeout, _coconut.typing.cast(NoTimeout, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #235 (line in Coconut source)
        if _coconut.is_instance(limit, _coconut_case_instance_0):  #235 (line in Coconut source)
            return io  #235 (line in Coconut source)
        if _coconut.isinstance(limit, TimeoutAfter):  #236 (line in Coconut source)
            micros = _coconut.data_fields_tuple(_coconut.fields_of(TimeoutAfter)(limit))[0]  #236 (line in Coconut source)
            shown = _coconut.data_fields_tuple(_coconut.fields_of(TimeoutAfter)(limit))[1]  #236 (line in Coconut source)
            return (fmap)(_coconut_partial(maybe,  #236 (line in Coconut source)
                Result(  #237 (line in Coconut source)
                    Failure(TestTimedOut(micros)),  #238 (line in Coconut source)
                    f"Timed out after {shown}",  #239 (line in Coconut source)
                    "TIMEOUT",  #240 (line in Coconut source)
                    micros / 10**6),  #241 (line in Coconut source)
                ident),  #243 (line in Coconut source)
                timeout(micros, io))  #236 (line in Coconut source)


        raise _coconut.NotImplementedError  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('1 limit, io', {"limit": 'Timeout', "io": 'IO[Result]', "return": 'IO[Result]'})  #233 (line in Coconut source)
    def _with_timeout(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_3:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("io" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("io")  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, NoTimeout if TYPE_CHECKING or _coconut_type(NoTimeout) is _coconut_type else _coconut_checkable(NoTimeout)):  #235 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, NoTimeout, 'NoTimeout', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_26  #235 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_3 = True  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #235 (line in Coconut source)
                        _coconut_match_check_3 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, NoTimeout, 'NoTimeout', 0, ())  #235 (line in Coconut source)
            if _coconut_match_check_3:  #235 (line in Coconut source)
                io = _coconut_match_set_name_io  #235 (line in Coconut source)

                return io  #235 (line in Coconut source)

        if not _coconut_match_check_3:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("io" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("io")  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, TimeoutAfter if TYPE_CHECKING or _coconut_type(TimeoutAfter) is _coconut_type else _coconut_checkable(TimeoutAfter)):  #236 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, TimeoutAfter, 'TimeoutAfter', 2)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_29  #236 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_micros = _coconut_match_temp_30[0]  #236 (line in Coconut source)
                        _coconut_match_set_name_shown = _coconut_match_temp_30[1]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_3 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #236 (line in Coconut source)
                        _coconut_match_check_3 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, TimeoutAfter, 'TimeoutAfter', 2, ())  #236 (line in Coconut source)
            if _coconut_match_check_3:  #236 (line in Coconut source)
                micros = _coconut_match_set_name_micros  #236 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #236 (line in Coconut source)
                io = _coconut_match_set_name_io  #236 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(maybe,  #236 (line in Coconut source)
                    Result(  #237 (line in Coconut source)
                        Failure(TestTimedOut(micros)),  #238 (line in Coconut source)
                        f"Timed out after {shown}",  #239 (line in Coconut source)
                        "TIMEOUT",  #240 (line in Coconut source)
                        micros / 10**6),  #241 (line in Coconut source)
                    ident),  #243 (line in Coconut source)
                    timeout(micros, io))  #236 (line in Coconut source)



        if not _coconut_match_check_3:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_timeout', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #233 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #248 (line in Coconut source)
def _wait_for(running: Async[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #247 (line in Coconut source)
    """wait, except that the test's exceptions are the test's, and not from waiting for it."""  #248 (line in Coconut source)
    return _coconut_tail_call_of((bind))(patiently(waitCatch(running)), _coconut_partial(either, throwIO, pure))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for)  #247 (line in Coconut source)


@do  #252 (line in Coconut source)
@_coconut_lazy_annotated  #253 (line in Coconut source)
async def _execute(  #253 (line in Coconut source)
    run: _Run,  #254 (line in Coconut source)
    status: TVar[T.Any],  #255 (line in Coconut source)
    limit: Timeout,  #256 (line in Coconut source)
    hide: HideProgress,  #257 (line in Coconut source)
    resources: _coconut.typing.Sequence[_Resource],  #258 (line in Coconut source)
    restore: _Restore  #259 (line in Coconut source)
    ) -> IO[Unit]:  #260 (line in Coconut source)
    """
    Runs a test, after acquiring the resources it needs, and then releases
    those that no other test needs any more. The test has a thread of its
    own, so that it can be left behind if it can't be interrupted.
    """  #265 (line in Coconut source)

    @do  #267 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Time": lambda: not TYPE_CHECKING and Time, "Result": lambda: not TYPE_CHECKING and Result})  #268 (line in Coconut source)
    async def attempt() -> IO[(_coconut.typing.Tuple[Time, Result])]:  #268 (line in Coconut source)
        await mapM_(_acquire, resources)  #269 (line in Coconut source)
        started = (seqM)(atomically(writeTVar(status, Executing(emptyProgress))), run(  #270 (line in Coconut source)
            _coconut_partial(_report, status, hide)))  #271 (line in Coconut source)
        return withAsync(  #273 (line in Coconut source)
            started, lambda running: timed(_with_timeout(limit, _wait_for(running))))  #274 (line in Coconut source)


    outcome: Either[BaseException, (_coconut.typing.Tuple[Time, Result])] = await try_(  #277 (line in Coconut source)
        restore(attempt()), BaseException)  #278 (line in Coconut source)
    problems: _coconut.typing.Sequence[Maybe[BaseException]] = await mapM(  #280 (line in Coconut source)
        _coconut_partial(_release_if_last, restore), resources[::-1])  #281 (line in Coconut source)
    return atomically(  #283 (line in Coconut source)
        writeTVar(  #284 (line in Coconut source)
            status, Done(_result(outcome, [exc for found in problems for exc in found]))))  #285 (line in Coconut source)



if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def _result(outcome: Either[BaseException, (_coconut.typing.Tuple[Time, Result])], problems: _coconut.typing.Sequence[BaseException]) -> Result:  #290 (line in Coconut source)
        """A test's result, given any exceptions from releasing its resources."""  #290 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
        if _coconut.isinstance(outcome, Left):  #296 (line in Coconut source)
            _coconut_case_exc_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(outcome))[0]  #296 (line in Coconut source)
            return exceptionResult(_coconut_case_exc_0)  #296 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((problems,)))  #297 (line in Coconut source)
        _coconut_case_item_0 = problems  #297 (line in Coconut source)
        if _coconut.bool():  #297 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #297 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #297 (line in Coconut source)
            _coconut_case_exc_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #297 (line in Coconut source)
            return exceptionResult(_coconut_case_exc_1)  #297 (line in Coconut source)
        if _coconut.isinstance(outcome, Right) and _coconut.bool():  #298 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(outcome))[0]  #298 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #298 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #298 (line in Coconut source)
            time = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #298 (line in Coconut source)
            result = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #298 (line in Coconut source)
            return result._replace(resultTime=time)  #298 (line in Coconut source)


        raise _coconut.NotImplementedError  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('2 outcome, problems', {"outcome": 'Either[BaseException, (_coconut.typing.Tuple[Time, Result])]', "problems": '_coconut.typing.Sequence[BaseException]', "return": 'Result'})  #290 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
        """A test's result, given any exceptions from releasing its resources."""  #290 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_4:  #296 (line in Coconut source)
            if _coconut_match_args_len == 2:  #296 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #296 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Left, 'Left', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #296 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_32[0]  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_4 = True  #296 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #296 (line in Coconut source)
                        _coconut_match_check_4 = None  #296 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, Left, 'Left', 1, ())  #296 (line in Coconut source)
            if _coconut_match_check_4:  #296 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #296 (line in Coconut source)

                return _coconut_tail_call_of(exceptionResult)(exc)  #296 (line in Coconut source)

        if not _coconut_match_check_4:  #297 (line in Coconut source)
            if _coconut_match_args_len == 2:  #297 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #297 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut.list(_coconut_match_args[1]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #297 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_33) >= 1:  #297 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_33[0]  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_4 = True  #297 (line in Coconut source)
            if _coconut_match_check_4:  #297 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #297 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #297 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [exc, *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #297 (line in Coconut source)

                return _coconut_tail_call_of(exceptionResult)(exc)  #297 (line in Coconut source)

        if not _coconut_match_check_4:  #298 (line in Coconut source)
            if _coconut_match_args_len == 2:  #298 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #298 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Right, 'Right', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #298 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #298 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #298 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_36[0]  #298 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_36[1]  #298 (line in Coconut source)
                            if not _coconut_match_kwargs:  #298 (line in Coconut source)
                                _coconut_match_check_4 = True  #298 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #298 (line in Coconut source)
                        _coconut_match_check_4 = None  #298 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, Right, 'Right', 1, ())  #298 (line in Coconut source)
            if _coconut_match_check_4:  #298 (line in Coconut source)
                time = _coconut_match_set_name_time  #298 (line in Coconut source)
                result = _coconut_match_set_name_result  #298 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #298 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((time, result)), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #298 (line in Coconut source)

                return _coconut_tail_call_of(result._replace)(resultTime=time)  #298 (line in Coconut source)



        if not _coconut_match_check_4:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #290 (line in Coconut source)




@do  #301 (line in Coconut source)
@_coconut_lazy_annotated  #302 (line in Coconut source)
async def _release_if_last(  #302 (line in Coconut source)
    restore: _Restore,  #303 (line in Coconut source)
    resource: _Resource  #304 (line in Coconut source)
    ) -> IO[Maybe[BaseException]]:  #305 (line in Coconut source)
    @do  #306 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"STM": lambda: not TYPE_CHECKING and STM, "bool": lambda: not TYPE_CHECKING and bool})  #307 (line in Coconut source)
    async def leave() -> STM[bool]:  #307 (line in Coconut source)
        users = await readTVar(resource.users)  #308 (line in Coconut source)
        await writeTVar(resource.users, users - 1)  #309 (line in Coconut source)
        return pure(users == 1)  #310 (line in Coconut source)


    is_last = await atomically(leave())  #312 (line in Coconut source)
    return _destroy(restore, resource) if is_last else pure(nothing)  #313 (line in Coconut source)


# Dependencies:



class DependencyLoop(Exception):  #319 (line in Coconut source)
    """
    newtype DependencyException = DependencyLoop [[Path]]
    """  #322 (line in Coconut source)

    def __init__(self, cycles: _coconut.typing.Sequence[_coconut.typing.Sequence[Path]]) -> None:  #324 (line in Coconut source)
        super().__init__("Test dependencies have cycles:\n" + "\n".join(  #325 (line in Coconut source)
            ["- " + ", ".join([".".join(path) for path in [*loop, *loop[:1]]])  #326 (line in Coconut source)
            for loop in cycles]))  #327 (line in Coconut source)
        self.cycles = cycles  # NOQA (setting an attribute of a new exception)  #329 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (setting an attribute of a new exception)  #329 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting an attribute of a new exception)  #329 (line in Coconut source)

if TYPE_CHECKING:  #332 (line in Coconut source)
    DependencyException = _coconut.TypeAliasType("DependencyException", 'DependencyLoop')  # type: _coconut.typing.TypeAlias  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    DependencyException = _coconut_type_alias('DependencyException', 'DependencyLoop', _coconut.globals())  #332 (line in Coconut source)



class _coconut_union__Spec(_coconut.union_base):  #335 (line in Coconut source)
    """What a test depends on."""  #336 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    if TYPE_CHECKING:  #335 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Exactly], _coconut.typing.Type[_Matching]], ...]]'  #335 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Spec]]'  #335 (line in Coconut source)
    else:  #335 (line in Coconut source)
        _coconut_union_variants = ('_Exactly', '_Matching')  #335 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Spec = _coconut.class_named(_coconut_py_str('_Spec'))(_coconut_union__Spec)  #335 (line in Coconut source)
class _Exactly(_coconut_union__Spec, _coconut.NamedTuple("_Exactly", [("path", 'Path'), ("status", 'TVar[T.Any]')]), _coconut.union_variant):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ('path', 'status')  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        path: Path  #337 (line in Coconut source)
        status: TVar[T.Any]  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, status,) = _coconut.data_field_getters(2)  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'status'))  #337 (line in Coconut source)
class _Matching(_coconut_union__Spec, _coconut.NamedTuple("_Matching", [("pattern", 'Expr')]), _coconut.union_variant):  #338 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ('pattern',)  #338 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        pattern: Expr  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #338 (line in Coconut source)


if TYPE_CHECKING:  #335 (line in Coconut source)
    _Spec: _coconut.typing.TypeAlias = _Exactly | _Matching  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    _coconut_union__Spec.__union_variants__ = (_Exactly, _Matching)  #335 (line in Coconut source)
    _coconut_union__Spec.__union__ = _coconut_union__Spec  #335 (line in Coconut source)
    _Spec = _coconut_union__Spec  #335 (line in Coconut source)

if TYPE_CHECKING:  #341 (line in Coconut source)
    _Dependency = _coconut.TypeAliasType("_Dependency", '(_coconut.typing.Tuple[DependencyType, _Spec])')  # type: _coconut.typing.TypeAlias  #341 (line in Coconut source)
else:  #341 (line in Coconut source)
    _Dependency = _coconut_type_alias('_Dependency', '(_coconut.typing.Tuple[DependencyType, _Spec])', _coconut.globals())  #341 (line in Coconut source)



class _Test(_coconut.NamedTuple("_Test", [("run", '_coconut.typing.Callable[[_Restore], IO[Unit]]'), ("path", 'Path'), ("dependencies", '_coconut.typing.Sequence[_Dependency]'), ("status", 'TVar[T.Any]')])):  #344 (line in Coconut source)
    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ('run', 'path', 'dependencies', 'status')  #344 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        run: _coconut.typing.Callable[[_Restore], IO[Unit]]  #344 (line in Coconut source)
        path: Path  #344 (line in Coconut source)
        dependencies: _coconut.typing.Sequence[_Dependency]  #344 (line in Coconut source)
        status: TVar[T.Any]  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, path, dependencies, status,) = _coconut.data_field_getters(4)  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'path', 'dependencies', 'status'))  #344 (line in Coconut source)


class _Plan(_coconut.NamedTuple("_Plan", [("tests", '_coconut.typing.Sequence[_Test]'), ("resources", '_coconut.typing.Sequence[_Resource]')])):  #352 (line in Coconut source)
    """The tests in a tree, and the resources they use."""  #353 (line in Coconut source)

    __slots__ = ()  #352 (line in Coconut source)
    _coconut_is_data = True  #352 (line in Coconut source)
    __match_args__ = ('tests', 'resources')  #352 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #352 (line in Coconut source)
    def __eq__(self, other):  #352 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #352 (line in Coconut source)
    def __hash__(self):  #352 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #352 (line in Coconut source)
    if not TYPE_CHECKING:  #352 (line in Coconut source)
        tests: _coconut.typing.Sequence[_Test]  #352 (line in Coconut source)
        resources: _coconut.typing.Sequence[_Resource]  #352 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #352 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #352 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #352 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #352 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #352 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, resources,) = _coconut.data_field_getters(2)  #352 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #352 (line in Coconut source)
    def __new__(cls, tests: _coconut.typing.Sequence[_Test]=(), resources: _coconut.typing.Sequence[_Resource]=()):  #352 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tests, resources))  #352 (line in Coconut source)
    if not TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #352 (line in Coconut source)
        _field_defaults = {"tests": __new__.__defaults__[0], "resources": __new__.__defaults__[1]}  #352 (line in Coconut source)

    def __mappend__(self, other: _Plan) -> _Plan:  #355 (line in Coconut source)
        return _Plan(  #355 (line in Coconut source)
            (*self.tests, *other.tests), (*self.resources, *other.resources))  #356 (line in Coconut source)


    #: what a tree is folded into: it's given its path, what it depends on, and
    #: the resources it can use

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'resources'))  #355 (line in Coconut source)

if TYPE_CHECKING:  #362 (line in Coconut source)
    _Planner = _coconut.TypeAliasType("_Planner", '_coconut.typing.Callable[[Path, _coconut.typing.Sequence[_Dependency], _coconut.typing.Sequence[_Resource]], IO[_Plan]]')  # type: _coconut.typing.TypeAlias  #362 (line in Coconut source)
else:  #362 (line in Coconut source)
    _Planner = _coconut_type_alias('_Planner', '_coconut.typing.Callable[[Path, _coconut.typing.Sequence[_Dependency], _coconut.typing.Sequence[_Resource]], IO[_Plan]]', _coconut.globals())  #362 (line in Coconut source)



def _plan_test(options: OptionSet, name: str, test: T.Any) -> _Planner:  #365 (line in Coconut source)
    return lambda path, dependencies, resources: (fmap)(lambda status: _Plan([_Test(  #366 (line in Coconut source)
        _coconut_partial(_execute,  #367 (line in Coconut source)
            _coconut_partial(test.__run__, options),  #368 (line in Coconut source)
            status,  #369 (line in Coconut source)
            lookupOption(Timeout, options),  #370 (line in Coconut source)
            lookupOption(HideProgress, options),  #371 (line in Coconut source)
            resources),  #372 (line in Coconut source)
        (*path, name),  #374 (line in Coconut source)
        dependencies,  #375 (line in Coconut source)
        status),]),  #376 (line in Coconut source)
        newTVarIO(T.cast(T.Any, NotStarted())))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_test)  #365 (line in Coconut source)


def _plan_resource(  #380 (line in Coconut source)
    options: OptionSet,  #381 (line in Coconut source)
    spec: ResourceSpec,  #382 (line in Coconut source)
    tree: _coconut.typing.Callable[[IO[T.Any]], _Planner]  #383 (line in Coconut source)
    ) -> _Planner:  #384 (line in Coconut source)
    @do  #385 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Path": lambda: not TYPE_CHECKING and  #386 (line in Coconut source)
        Path, "_coconut": lambda: not TYPE_CHECKING and _coconut, "_Dependency": lambda: not TYPE_CHECKING and  #387 (line in Coconut source)
        _Dependency, "_Resource": lambda: not TYPE_CHECKING and  #388 (line in Coconut source)
        _Resource, "IO": lambda: not TYPE_CHECKING and  #389 (line in Coconut source)
        IO, "_Plan": lambda: not TYPE_CHECKING and _Plan})  #390 (line in Coconut source)
    async def plan(  #386 (line in Coconut source)
        path: Path,  #387 (line in Coconut source)
        dependencies: _coconut.typing.Sequence[_Dependency],  #388 (line in Coconut source)
        resources: _coconut.typing.Sequence[_Resource]  #389 (line in Coconut source)
        ) -> IO[_Plan]:  #390 (line in Coconut source)
        state = await newTVarIO(T.cast(T.Any, _NotCreated()))  #391 (line in Coconut source)
        users = await newTVarIO(0)  #392 (line in Coconut source)
        resource = _Resource(spec, state, users)  #393 (line in Coconut source)
        inside = await tree(_get(state))(path, dependencies, (*resources, resource))  #394 (line in Coconut source)
        await atomically(writeTVar(users, len(inside.tests)))  #395 (line in Coconut source)
        return pure(_Plan(inside.tests, (*inside.resources, resource)))  #396 (line in Coconut source)


    return plan  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_resource)  #380 (line in Coconut source)


def _plan_after(  #401 (line in Coconut source)
    options: OptionSet,  #402 (line in Coconut source)
    dependency: DependencyType,  #403 (line in Coconut source)
    pattern: Expr,  #404 (line in Coconut source)
    tree: _Planner  #405 (line in Coconut source)
    ) -> _Planner:  #406 (line in Coconut source)
    return lambda path, dependencies, resources: tree(  #407 (line in Coconut source)
        path, [(dependency, _Matching(pattern)), *dependencies], resources)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_after)  #401 (line in Coconut source)


def _plan_group(options: OptionSet, name: str, trees: _coconut.typing.Sequence[_Planner]) -> _Planner:  #412 (line in Coconut source)
    return lambda path, dependencies, resources: (  #413 (line in Coconut source)
        _plan_trees(  #414 (line in Coconut source)
            lookupOption(ExecutionMode, options),  #415 (line in Coconut source)
            trees,  #416 (line in Coconut source)
            (*path, name),  #417 (line in Coconut source)
            dependencies,  #418 (line in Coconut source)
            resources))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_group)  #412 (line in Coconut source)


if TYPE_CHECKING:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    def _plan_trees(mode: ExecutionMode, trees: _coconut.typing.Sequence[_Planner], path: Path, dependencies: _coconut.typing.Sequence[_Dependency], resources: _coconut.typing.Sequence[_Resource]) -> IO[_Plan]:  #424 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #424 (line in Coconut source)
            if _coconut.isinstance(mode, _coconut.unhandled_data_type(Dependent, 1)[0] or Dependent):  #424 (line in Coconut source)
                pass  #424 (line in Coconut source)
            elif _coconut.isinstance(mode, _coconut.unhandled_data_type(Independent, 1)[0] or Independent):  #424 (line in Coconut source)
                _coconut.match_unhandled(mode)  #424 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Independent)(mode))[0]  #424 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(InParallel, 0)[0] or InParallel) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(NonParallel, 0)[0] or NonParallel):  #424 (line in Coconut source)
                    pass  #424 (line in Coconut source)
                else:  #424 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #424 (line in Coconut source)
            else:  #424 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #424 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Independent, 'Independent', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, InParallel, 'InParallel', 0)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Independent, 'Independent', 1)  # type: _coconut_matched_fields  #436 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, NonParallel, 'NonParallel', 0)  # type: _coconut_matched_fields  #436 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Dependent, 'Dependent', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(InParallel, _coconut.typing.cast(InParallel, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #432 (line in Coconut source)
        if _coconut.isinstance(mode, Independent) and _coconut.bool():  #432 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Independent)(mode))[0]  #432 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #432 (line in Coconut source)
            return (fmap)(  #433 (line in Coconut source)
                lambda plans: reduce(mappend, plans, _Plan()),  #434 (line in Coconut source)
                mapM(lambda tree: tree(path, dependencies, resources), trees))  #433 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(NonParallel, _coconut.typing.cast(NonParallel, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #436 (line in Coconut source)
        if _coconut.isinstance(mode, Independent) and _coconut.bool():  #436 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Independent)(mode))[0]  #436 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #436 (line in Coconut source)
            return _plan_in_order(AllFinish(), trees, path, dependencies, resources)  #437 (line in Coconut source)
        if _coconut.isinstance(mode, Dependent):  #438 (line in Coconut source)
            dependency = _coconut_sentinel  #438 (line in Coconut source)
            return _plan_in_order(dependency, trees, path, dependencies, resources)  #439 (line in Coconut source)


        raise _coconut.NotImplementedError  #424 (line in Coconut source)
else:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    @_coconut_match_params('1 mode, trees, path, dependencies, resources', {"mode": 'ExecutionMode', "trees": '_coconut.typing.Sequence[_Planner]', "path": 'Path', "dependencies": '_coconut.typing.Sequence[_Dependency]', "resources": '_coconut.typing.Sequence[_Resource]', "return": 'IO[_Plan]'})  #424 (line in Coconut source)
    def _plan_trees(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #424 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #424 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #424 (line in Coconut source)
        if not TYPE_CHECKING:  #424 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_sentinel  #424 (line in Coconut source)
        if not _coconut_match_check_5:  #432 (line in Coconut source)
            if not TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Independent if TYPE_CHECKING or _coconut_type(Independent) is _coconut_type else _coconut_checkable(Independent))) if 1 <= _coconut_match_args_len <= 5 else False  #432 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #432 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #432 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("trees" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("dependencies" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("resources" in _coconut_match_kwargs)):  #432 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #432 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trees")  #432 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #432 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("dependencies")  #432 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("resources")  #432 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, Independent if TYPE_CHECKING or _coconut_type(Independent) is _coconut_type else _coconut_checkable(Independent))):  #432 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_38, Independent, 'Independent', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_39  #432 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_40  #432 (line in Coconut source)
                        _coconut_match_set_name_dependencies = _coconut_match_temp_41  #432 (line in Coconut source)
                        _coconut_match_set_name_resources = _coconut_match_temp_42  #432 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #432 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_37[0]  #432 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_43, InParallel if TYPE_CHECKING or _coconut_type(InParallel) is _coconut_type else _coconut_checkable(InParallel)):  #432 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, InParallel, 'InParallel', 0)  # type: _coconut_matched_fields  #432 (line in Coconut source)
                                if _coconut_match_temp_44 is not None:  #432 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #432 (line in Coconut source)
                                        _coconut_match_check_5 = True  #432 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #432 (line in Coconut source)
                                    _coconut_match_check_5 = None  #432 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_43, InParallel, 'InParallel', 0, ())  #432 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #432 (line in Coconut source)
                            _coconut_match_check_5 = None  #432 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_38, Independent, 'Independent', 1, ())  #432 (line in Coconut source)
                if _coconut_match_check_5:  #432 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #432 (line in Coconut source)
                    path = _coconut_match_set_name_path  #432 (line in Coconut source)
                    dependencies = _coconut_match_set_name_dependencies  #432 (line in Coconut source)
                    resources = _coconut_match_set_name_resources  #432 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #433 (line in Coconut source)
                        lambda plans: reduce(mappend, plans, _Plan()),  #434 (line in Coconut source)
                        mapM(lambda tree: tree(path, dependencies, resources), trees))  #433 (line in Coconut source)

        if not _coconut_match_check_5:  #436 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #436 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #436 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("trees" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("dependencies" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("resources" in _coconut_match_kwargs)):  #436 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #436 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trees")  #436 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #436 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("dependencies")  #436 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("resources")  #436 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_45, Independent if TYPE_CHECKING or _coconut_type(Independent) is _coconut_type else _coconut_checkable(Independent))):  #436 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_45, Independent, 'Independent', 1) if TYPE_CHECKING or _coconut_match_temp_37 is not _coconut_match_temp_45 else _coconut_match_temp_45  # type: _coconut_matched_fields  #436 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_46  #436 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_47  #436 (line in Coconut source)
                        _coconut_match_set_name_dependencies = _coconut_match_temp_48  #436 (line in Coconut source)
                        _coconut_match_set_name_resources = _coconut_match_temp_49  #436 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #436 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_50[0]  #436 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_51, NonParallel if TYPE_CHECKING or _coconut_type(NonParallel) is _coconut_type else _coconut_checkable(NonParallel)):  #436 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, NonParallel, 'NonParallel', 0)  # type: _coconut_matched_fields  #436 (line in Coconut source)
                                if _coconut_match_temp_52 is not None:  #436 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #436 (line in Coconut source)
                                        _coconut_match_check_5 = True  #436 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #436 (line in Coconut source)
                                    _coconut_match_check_5 = None  #436 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_51, NonParallel, 'NonParallel', 0, ())  #436 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #436 (line in Coconut source)
                            _coconut_match_check_5 = None  #436 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_45, Independent, 'Independent', 1, ())  #436 (line in Coconut source)
                if _coconut_match_check_5:  #436 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #436 (line in Coconut source)
                    path = _coconut_match_set_name_path  #436 (line in Coconut source)
                    dependencies = _coconut_match_set_name_dependencies  #436 (line in Coconut source)
                    resources = _coconut_match_set_name_resources  #436 (line in Coconut source)

                    return _coconut_tail_call_of(_plan_in_order)(AllFinish(), trees, path, dependencies, resources)  #437 (line in Coconut source)

        if not _coconut_match_check_5:  #438 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #438 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("trees" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("dependencies" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("resources" in _coconut_match_kwargs)):  #438 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trees")  #438 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #438 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("dependencies")  #438 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("resources")  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Dependent if TYPE_CHECKING or _coconut_type(Dependent) is _coconut_type else _coconut_checkable(Dependent)):  #438 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_53, Dependent, 'Dependent', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_54  #438 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_55  #438 (line in Coconut source)
                    _coconut_match_set_name_dependencies = _coconut_match_temp_56  #438 (line in Coconut source)
                    _coconut_match_set_name_resources = _coconut_match_temp_57  #438 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #438 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_58[0]  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_5 = True  #438 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #438 (line in Coconut source)
                        _coconut_match_check_5 = None  #438 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_53, Dependent, 'Dependent', 1, ())  #438 (line in Coconut source)
            if _coconut_match_check_5:  #438 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #438 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #438 (line in Coconut source)
                path = _coconut_match_set_name_path  #438 (line in Coconut source)
                dependencies = _coconut_match_set_name_dependencies  #438 (line in Coconut source)
                resources = _coconut_match_set_name_resources  #438 (line in Coconut source)

                return _coconut_tail_call_of(_plan_in_order)(dependency, trees, path, dependencies, resources)  #439 (line in Coconut source)



        if not _coconut_match_check_5:  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plan_trees', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #424 (line in Coconut source)




@_coconut_tco  #442 (line in Coconut source)
def _plan_in_order(  #442 (line in Coconut source)
    dependency: DependencyType,  #443 (line in Coconut source)
    trees: _coconut.typing.Sequence[_Planner],  #444 (line in Coconut source)
    path: Path,  #445 (line in Coconut source)
    dependencies: _coconut.typing.Sequence[_Dependency],  #446 (line in Coconut source)
    resources: _coconut.typing.Sequence[_Resource]  #447 (line in Coconut source)
    ) -> IO[_Plan]:  #448 (line in Coconut source)
    """The plan for trees that each depend on the last one before them that has any tests."""  #449 (line in Coconut source)

    @do  #451 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "_Plan": lambda: not TYPE_CHECKING and  #452 (line in Coconut source)
        _Plan, "_Dependency": lambda: not TYPE_CHECKING and _Dependency, "_Planner": lambda: not TYPE_CHECKING and  #453 (line in Coconut source)
        _Planner, "IO": lambda: not TYPE_CHECKING and  #454 (line in Coconut source)
        IO})  #455 (line in Coconut source)
    async def add(  #452 (line in Coconut source)
        so_far: (_coconut.typing.Tuple[_Plan, _coconut.typing.Sequence[_Dependency]]),  #453 (line in Coconut source)
        tree: _Planner  #454 (line in Coconut source)
        ) -> IO[(_coconut.typing.Tuple[_Plan, _coconut.typing.Sequence[_Dependency]])]:  #455 (line in Coconut source)
        plan, previous = so_far  #456 (line in Coconut source)
        added = await tree(path, [*previous, *dependencies], resources)  #457 (line in Coconut source)
        return pure((  #458 (line in Coconut source)
            (mappend)(plan, added), [  #459 (line in Coconut source)
                (dependency, _Exactly(test.path, test.status)) for test in added.tests  #461 (line in Coconut source)
            ] or previous))  #462 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), foldM(add, (_Plan(), ()), trees))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_in_order)  #442 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def _make_plan(options: OptionSet, tree: TestTree) -> IO[_Plan]:  #468 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0(  #469 (line in Coconut source)
        lambda *_: IO.__pure__(_Plan()),  #470 (line in Coconut source)
        TreeFold(_plan_test, _plan_group, _plan_resource, _plan_after),  #471 (line in Coconut source)
        options,  #472 (line in Coconut source)
        tree)  #473 (line in Coconut source)
        )((), (), ())  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_plan)  #468 (line in Coconut source)


if TYPE_CHECKING:  #477 (line in Coconut source)
    _Resolved = _coconut.TypeAliasType("_Resolved", '(_coconut.typing.Tuple[DependencyType, Path, TVar[T.Any]])')  # type: _coconut.typing.TypeAlias  #477 (line in Coconut source)
else:  #477 (line in Coconut source)
    _Resolved = _coconut_type_alias('_Resolved', '(_coconut.typing.Tuple[DependencyType, Path, TVar[T.Any]])', _coconut.globals())  #477 (line in Coconut source)



if TYPE_CHECKING:  #480 (line in Coconut source)
    def _resolve(tests: _coconut.typing.Sequence[_Test], dependency: _Dependency) -> T.List[_Resolved]:  #480 (line in Coconut source)
        """The tests that a dependency is on."""  #480 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #480 (line in Coconut source)
            if _coconut.isinstance(dependency, _coconut.tuple) and _coconut.len(dependency) == 2:  #480 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = dependency[1]  #480 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _Exactly) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _Matching):  #480 (line in Coconut source)
                    pass  #480 (line in Coconut source)
                else:  #480 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #480 (line in Coconut source)
            else:  #480 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(dependency, dependency if not _coconut.isinstance(dependency, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #480 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((dependency,)))  #483 (line in Coconut source)
        if _coconut.isinstance(dependency, _coconut.abc.Sequence) and not _coconut.isinstance(dependency, (_coconut.str, _coconut.bytes)) and _coconut.len(dependency) == 2 and _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_item_4 = dependency[1]  # pyright: ignore[reportGeneralTypeIssues]  #483 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _Exactly)  #483 (line in Coconut source)
            _coconut_case_kind_0 = dependency[0]  # pyright: ignore[reportGeneralTypeIssues]  #483 (line in Coconut source)
            path = _coconut_case_item_4.path  #483 (line in Coconut source)
            status = _coconut_case_item_4.status  #483 (line in Coconut source)
            return [(_coconut_case_kind_0, path, status),]  #483 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((dependency,)))  #484 (line in Coconut source)
        if _coconut.isinstance(dependency, _coconut.abc.Sequence) and not _coconut.isinstance(dependency, (_coconut.str, _coconut.bytes)) and _coconut.len(dependency) == 2 and _coconut.bool():  #484 (line in Coconut source)
            _coconut_case_item_5 = dependency[1]  # pyright: ignore[reportGeneralTypeIssues]  #484 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Matching)  #484 (line in Coconut source)
            _coconut_case_kind_1 = dependency[0]  # pyright: ignore[reportGeneralTypeIssues]  #484 (line in Coconut source)
            pattern = _coconut_case_item_5.pattern  #484 (line in Coconut source)
            return [  #485 (line in Coconut source)
                (_coconut_case_kind_1, test.path, test.status)  #486 (line in Coconut source)
                for test in tests  #487 (line in Coconut source)
                if exprMatches(pattern, test.path)]  #488 (line in Coconut source)


        raise _coconut.NotImplementedError  #480 (line in Coconut source)
else:  #480 (line in Coconut source)
    @_coconut_match_params('2 tests, dependency', {"tests": '_coconut.typing.Sequence[_Test]', "dependency": '_Dependency', "return": 'T.List[_Resolved]'})  #480 (line in Coconut source)
    def _resolve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
        """The tests that a dependency is on."""  #480 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #480 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
        if not _coconut_match_check_6:  #483 (line in Coconut source)
            if not TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #483 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #483 (line in Coconut source)
                if _coconut_match_args_len == 2:  #483 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1]  #483 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_59, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_59) == 2):  #483 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_59[0]  #483 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_59[1]  #483 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_60, _Exactly):  #483 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is _Exactly and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, _Exactly, '_Exactly', 2)  #483 (line in Coconut source)
                            if _coconut_match_temp_61 is not None:  #483 (line in Coconut source)
                                _coconut_match_set_name_path = _coconut_match_temp_61[0]  #483 (line in Coconut source)
                                _coconut_match_set_name_status = _coconut_match_temp_61[1]  #483 (line in Coconut source)
                                if not _coconut_match_kwargs:  #483 (line in Coconut source)
                                    _coconut_match_check_6 = True  #483 (line in Coconut source)
                if _coconut_match_check_6:  #483 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #483 (line in Coconut source)
                    path = _coconut_match_set_name_path  #483 (line in Coconut source)
                    status = _coconut_match_set_name_status  #483 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #483 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (kind, _Exactly(path, status)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)

                    return [(kind, path, status),]  #483 (line in Coconut source)

        if not _coconut_match_check_6:  #484 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #484 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tests" not in _coconut_match_kwargs):  #484 (line in Coconut source)
                    _coconut_match_set_name_tests = _coconut_match_args[0]  #484 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1]  #484 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_62, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_62) == 2):  #484 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_62[0]  #484 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[1]  #484 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_63, _Matching):  #484 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is _Matching and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, _Matching, '_Matching', 1)  #484 (line in Coconut source)
                            if _coconut_match_temp_64 is not None:  #484 (line in Coconut source)
                                _coconut_match_set_name_pattern = _coconut_match_temp_64[0]  #484 (line in Coconut source)
                                if not _coconut_match_kwargs:  #484 (line in Coconut source)
                                    _coconut_match_check_6 = True  #484 (line in Coconut source)
                if _coconut_match_check_6:  #484 (line in Coconut source)
                    tests = _coconut_match_set_name_tests  #484 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #484 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #484 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)):  #484 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tests, (kind, _Matching(pattern)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #484 (line in Coconut source)

                    return [(kind, test.path, test.status)  #486 (line in Coconut source)
                        for test in tests  #487 (line in Coconut source)
                        if exprMatches(pattern, test.path)]  #488 (line in Coconut source)



        if _coconut_match_check_6 is False:  #480 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resolve', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)




class _Action(_coconut.NamedTuple("_Action", [("status", 'STM[_Readiness]'), ("run", '_coconut.typing.Callable[[_Restore], IO[Unit]]'), ("skip", 'STM[Unit]')])):  #492 (line in Coconut source)
    """A test that's waiting to run."""  #493 (line in Coconut source)


    __slots__ = ()  #492 (line in Coconut source)
    _coconut_is_data = True  #492 (line in Coconut source)
    __match_args__ = ('status', 'run', 'skip')  #492 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #492 (line in Coconut source)
    def __eq__(self, other):  #492 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #492 (line in Coconut source)
    def __hash__(self):  #492 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #492 (line in Coconut source)
    if not TYPE_CHECKING:  #492 (line in Coconut source)
        status: STM[_Readiness]  #492 (line in Coconut source)
        run: _coconut.typing.Callable[[_Restore], IO[Unit]]  #492 (line in Coconut source)
        skip: STM[Unit]  #492 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #492 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #492 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #492 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #492 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #492 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, run, skip,) = _coconut.data_field_getters(3)  #492 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #492 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'run', 'skip'))  #492 (line in Coconut source)

class _coconut_union__Readiness(_coconut.union_base):  #496 (line in Coconut source)
    __slots__ = ()  #496 (line in Coconut source)
    if TYPE_CHECKING:  #496 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ready], _coconut.typing.Type[_Skip], _coconut.typing.Type[_Wait]], ...]]'  #496 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Readiness]]'  #496 (line in Coconut source)
    else:  #496 (line in Coconut source)
        _coconut_union_variants = ('_Ready', '_Skip', '_Wait')  #496 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Readiness = _coconut.class_named(_coconut_py_str('_Readiness'))(_coconut_union__Readiness)  #496 (line in Coconut source)
class _Ready(_coconut_union__Readiness, _coconut.collections.namedtuple("_Ready", ()), _coconut.union_variant):  #497 (line in Coconut source)
    __slots__ = ()  #497 (line in Coconut source)
    _coconut_is_data = True  #497 (line in Coconut source)
    __match_args__ = ()  #497 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #497 (line in Coconut source)
    def __eq__(self, other):  #497 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #497 (line in Coconut source)
    def __hash__(self):  #497 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #497 (line in Coconut source)
    if not TYPE_CHECKING:  #497 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #497 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #497 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #497 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #497 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #497 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #497 (line in Coconut source)

class _Skip(_coconut_union__Readiness, _coconut.collections.namedtuple("_Skip", ()), _coconut.union_variant):  #498 (line in Coconut source)
    __slots__ = ()  #498 (line in Coconut source)
    _coconut_is_data = True  #498 (line in Coconut source)
    __match_args__ = ()  #498 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #498 (line in Coconut source)
    def __eq__(self, other):  #498 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #498 (line in Coconut source)
    def __hash__(self):  #498 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #498 (line in Coconut source)
    if not TYPE_CHECKING:  #498 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #498 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #498 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #498 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #498 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #498 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #498 (line in Coconut source)

class _Wait(_coconut_union__Readiness, _coconut.collections.namedtuple("_Wait", ()), _coconut.union_variant):  #499 (line in Coconut source)
    __slots__ = ()  #499 (line in Coconut source)
    _coconut_is_data = True  #499 (line in Coconut source)
    __match_args__ = ()  #499 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #499 (line in Coconut source)
    def __eq__(self, other):  #499 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #499 (line in Coconut source)
    def __hash__(self):  #499 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #499 (line in Coconut source)
    if not TYPE_CHECKING:  #499 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #499 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #499 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #499 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #499 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #499 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #499 (line in Coconut source)



if TYPE_CHECKING:  #496 (line in Coconut source)
    _Readiness: _coconut.typing.TypeAlias = _Ready | _Skip | _Wait  #496 (line in Coconut source)
else:  #496 (line in Coconut source)
    _coconut_union__Readiness.__union_variants__ = (_Ready, _Skip, _Wait)  #496 (line in Coconut source)
    _coconut_union__Readiness.__union__ = _coconut_union__Readiness  #496 (line in Coconut source)
    _Readiness = _coconut_union__Readiness  #496 (line in Coconut source)

@do  #502 (line in Coconut source)
@_coconut_lazy_annotated  #503 (line in Coconut source)
async def _readiness(dependencies: _coconut.typing.Sequence[_Resolved]) -> STM[_Readiness]:  #503 (line in Coconut source)
    """Whether a test can run, given what it depends on."""  #504 (line in Coconut source)
    if TYPE_CHECKING:  #505 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(readTVar(status)) for [_coconut_wildcard, _coconut_wildcard, status] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #506 (line in Coconut source)
    else:  #505 (line in Coconut source)
        @_coconut_tco  #505 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #505 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #505 (line in Coconut source)
            if TYPE_CHECKING:  #505 (line in Coconut source)
                _coconut_match_set_name_status = _coconut.unmatched  #505 (line in Coconut source)
                status = _coconut.unmatched  #506 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #506 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #505 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #505 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, status))', _coconut_match_args, _coconut_match_kwargs)  #505 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_args[0]  #505 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) == 3)):  #505 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, status))', _coconut_match_args, _coconut_match_kwargs)  #505 (line in Coconut source)
            _coconut_match_set_name_status = _coconut_match_temp_65[2]  #505 (line in Coconut source)
            if _coconut_match_kwargs:  #505 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, status))', _coconut_match_args, _coconut_match_kwargs)  #505 (line in Coconut source)
            status = _coconut_match_set_name_status  #505 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #505 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, status))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #505 (line in Coconut source)
            return _coconut_tail_call_of(readTVar)(status)  #506 (line in Coconut source)

    statuses: _coconut.typing.Sequence[Status] = await mapM(  #505 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(readTVar(status)) for [_coconut_wildcard, _coconut_wildcard, status] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), dependencies)  #506 (line in Coconut source)
    return pure(next((  #508 (line in Coconut source)
            state  #510 (line in Coconut source)
            for (kind, _, _), status in zip(dependencies, statuses)  #511 (line in Coconut source)
            for state in [_effect(kind, status),]  #512 (line in Coconut source)
            if not (_coconut.isinstance)(state, _Ready)),  #513 (line in Coconut source)
        _Ready()))  #515 (line in Coconut source)



if TYPE_CHECKING:  #519 (line in Coconut source)
    def _effect(kind: DependencyType, status: Status) -> _Readiness:  #519 (line in Coconut source)
        """What a dependency means for a test."""  #519 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, AllFinish, 'AllFinish', 0)  # type: _coconut_matched_fields  #522 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(AllFinish, _coconut.typing.cast(AllFinish, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #522 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_3) and _coconut.isinstance(status, Done):  #522 (line in Coconut source)
            return _Ready()  #522 (line in Coconut source)
        if _coconut.isinstance(status, Done):  #523 (line in Coconut source)
            result = status.result  #523 (line in Coconut source)
            return _Ready() if resultSuccessful(result) else _Skip()  #523 (line in Coconut source)
        return _Wait()  #524 (line in Coconut source)


else:  #519 (line in Coconut source)
    @_coconut_match_params('2 kind, status', {"kind": 'DependencyType', "status": 'Status', "return": '_Readiness'})  #519 (line in Coconut source)
    def _effect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #519 (line in Coconut source)
        """What a dependency means for a test."""  #519 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #519 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #519 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #519 (line in Coconut source)
        if not _coconut_match_check_7:  #522 (line in Coconut source)
            if _coconut_match_args_len == 2:  #522 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #522 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #522 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_66, AllFinish if TYPE_CHECKING or _coconut_type(AllFinish) is _coconut_type else _coconut_checkable(AllFinish))) and (_coconut.isinstance(_coconut_match_temp_67, Done)):  #522 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_66, AllFinish, 'AllFinish', 0)  # type: _coconut_matched_fields  #522 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Done and _coconut.len(_coconut_match_temp_67) == 1 else _coconut_match_data_fields(_coconut_match_temp_67, Done, 'Done', 1)  #522 (line in Coconut source)
                    if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_69 is not None):  #522 (line in Coconut source)
                        if not _coconut_match_kwargs:  #522 (line in Coconut source)
                            _coconut_match_check_7 = True  #522 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_68 is None:  #522 (line in Coconut source)
                        _coconut_match_check_7 = None  #522 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_66, AllFinish, 'AllFinish', 0, ())  #522 (line in Coconut source)
            if _coconut_match_check_7:  #522 (line in Coconut source)

                return _Ready()  #522 (line in Coconut source)

        if not _coconut_match_check_7:  #523 (line in Coconut source)
            if _coconut_match_args_len == 2:  #523 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #523 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Done):  #523 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is Done and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, Done, 'Done', 1)  #523 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #523 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_71[0]  #523 (line in Coconut source)
                        if not _coconut_match_kwargs:  #523 (line in Coconut source)
                            _coconut_match_check_7 = True  #523 (line in Coconut source)
            if _coconut_match_check_7:  #523 (line in Coconut source)
                result = _coconut_match_set_name_result  #523 (line in Coconut source)

                return _Ready() if resultSuccessful(result) else _Skip()  #523 (line in Coconut source)

        if not _coconut_match_check_7:  #524 (line in Coconut source)
            if _coconut_match_args_len == 2:  #524 (line in Coconut source)
                if not _coconut_match_kwargs:  #524 (line in Coconut source)
                    _coconut_match_check_7 = True  #524 (line in Coconut source)
            if _coconut_match_check_7:  #524 (line in Coconut source)

                return _Wait()  #524 (line in Coconut source)



        if not _coconut_match_check_7:  #519 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _effect', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_3)  #519 (line in Coconut source)




_skipped = Done(Result(Failure(TestDepFailed()), "", "SKIP"))  #527 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def _actions(tests: _coconut.typing.Sequence[_Test]) -> IO[T.List[_Action]]:  #530 (line in Coconut source)
    """The tests as actions, unless they depend on each other in circles."""  #531 (line in Coconut source)
    resolved = [  #532 (line in Coconut source)
        [r for d in test.dependencies for r in _resolve(tests, d)] for test in tests]  #533 (line in Coconut source)
    components = stronglyConnComp([  #535 (line in Coconut source)
            (test.path, test.path, [path for _, path, _ in found])  #537 (line in Coconut source)
            for test, found in zip(tests, resolved)]  #538 (line in Coconut source)
        ) if any(((_coconut.isinstance)(d[1], _Matching) for test in tests for d in test.dependencies)) else []  #540 (line in Coconut source)
    cycles = [c.vertices for c in components if (isinstance)(c, CyclicSCC)]  #541 (line in Coconut source)
    if cycles:  #542 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(DependencyLoop(cycles))  #542 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)([  #542 (line in Coconut source)
        _Action(_readiness(found), test.run, writeTVar(test.status, _skipped))  #543 (line in Coconut source)
        for test, found in zip(tests, resolved)])  #544 (line in Coconut source)


# Running them all:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_actions)  #530 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def _next_action(waiting: TVar[_coconut.typing.Sequence[_Action]]) -> STM[Maybe[_Action]]:  #551 (line in Coconut source)
    """
    Takes the first test that's ready, and skips those before it that never
    will be, for Nothing if there are no more tests.
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(waiting), _coconut_partial(_search, waiting, ()))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_action)  #551 (line in Coconut source)


if TYPE_CHECKING:  #559 (line in Coconut source)
    @_coconut_tco  #559 (line in Coconut source)
    def _search(waiting: TVar[_coconut.typing.Sequence[_Action]], passed: _coconut.typing.Sequence[_Action], rest: _coconut.typing.Sequence[_Action]) -> STM[T.Any]:  #559 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((passed,)))  #561 (line in Coconut source)
        _coconut_case_item_6 = passed  #561 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #561 (line in Coconut source)
        _coconut_case_item_7 = rest  #561 (line in Coconut source)
        if _coconut.bool():  #561 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #561 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 0  #561 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #561 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 0  #561 (line in Coconut source)
            return (seqM)(writeTVar(waiting, ()), pure(nothing))  #561 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #562 (line in Coconut source)
        if _coconut.isinstance(rest, _coconut.abc.Sequence) and not _coconut.isinstance(rest, (_coconut.str, _coconut.bytes)) and _coconut.len(rest) == 0:  #562 (line in Coconut source)
            return retry  #562 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((rest,)))  #563 (line in Coconut source)
        _coconut_case_item_8 = rest  #563 (line in Coconut source)
        if _coconut.bool():  #563 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #563 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) >= 1  #563 (line in Coconut source)
            action = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #563 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_8)[1:]  #563 (line in Coconut source)
            return (bind)(action.status, _coconut_partial(_take,  #563 (line in Coconut source)
                waiting, passed, action, _coconut_case_rest_0))  #564 (line in Coconut source)


        raise _coconut.NotImplementedError  #559 (line in Coconut source)
else:  #559 (line in Coconut source)
    @_coconut_tco  #559 (line in Coconut source)
    @_coconut_match_params('3 waiting, passed, rest', {"waiting": 'TVar[_coconut.typing.Sequence[_Action]]', "passed": '_coconut.typing.Sequence[_Action]', "rest": '_coconut.typing.Sequence[_Action]', "return": 'STM[T.Any]'})  #559 (line in Coconut source)
    def _search(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #559 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #559 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #559 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #559 (line in Coconut source)
        if not _coconut_match_check_8:  #561 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("waiting" not in _coconut_match_kwargs):  #561 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #561 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #561 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2]  #561 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_72, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_72) == 0) and ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_73, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_73) == 0):  #561 (line in Coconut source)
                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                        _coconut_match_check_8 = True  #561 (line in Coconut source)
            if _coconut_match_check_8:  #561 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #561 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #561 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(waiting, [], [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #561 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(waiting, ()), pure(nothing))  #561 (line in Coconut source)

        if not _coconut_match_check_8:  #562 (line in Coconut source)
            if _coconut_match_args_len == 3:  #562 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2]  #562 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_74, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_74) == 0):  #562 (line in Coconut source)
                    if not _coconut_match_kwargs:  #562 (line in Coconut source)
                        _coconut_match_check_8 = True  #562 (line in Coconut source)
            if _coconut_match_check_8:  #562 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #562 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #562 (line in Coconut source)

                return retry  #562 (line in Coconut source)

        if not _coconut_match_check_8:  #563 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs):  #563 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #563 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_args[0]  #563 (line in Coconut source)
                    _coconut_match_set_name_passed = _coconut_match_args[1]  #563 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.list(_coconut_match_args[2]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #563 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_75) >= 1:  #563 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_75[0]  #563 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75[1:]  #563 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_76  #563 (line in Coconut source)
                        if not _coconut_match_kwargs:  #563 (line in Coconut source)
                            _coconut_match_check_8 = True  #563 (line in Coconut source)
            if _coconut_match_check_8:  #563 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #563 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #563 (line in Coconut source)
                action = _coconut_match_set_name_action  #563 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #563 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #563 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(waiting, passed, [action, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #563 (line in Coconut source)

                return _coconut_tail_call_of((bind))(action.status, _coconut_partial(_take,  #563 (line in Coconut source)
                    waiting, passed, action, rest))  #564 (line in Coconut source)



        if _coconut_match_check_8 is False:  #559 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _search', _coconut_match_args, _coconut_match_kwargs)  #559 (line in Coconut source)




if TYPE_CHECKING:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def _take(waiting: TVar[_coconut.typing.Sequence[_Action]], passed: _coconut.typing.Sequence[_Action], action: _Action, rest: _coconut.typing.Sequence[_Action], state: _Readiness) -> STM[T.Any]:  #568 (line in Coconut source)
        """What to do with a test, or else those after it."""  #568 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #568 (line in Coconut source)
            if _coconut.isinstance(state, _Ready) or _coconut.isinstance(state, _Skip) or _coconut.isinstance(state, _Wait):  #568 (line in Coconut source)
                pass  #568 (line in Coconut source)
            else:  #568 (line in Coconut source)
                _coconut.match_must_be_total(state)  #568 (line in Coconut source)
        if _coconut.isinstance(state, _Ready):  #577 (line in Coconut source)
            return (seqM)(writeTVar(waiting, (*passed, *rest)), pure(Just(action)))  #578 (line in Coconut source)
        if _coconut.isinstance(state, _Skip):  #579 (line in Coconut source)
            return (seqM)(action.skip, _search(  #579 (line in Coconut source)
                waiting, passed, rest))  #580 (line in Coconut source)
        if _coconut.isinstance(state, _Wait):  #582 (line in Coconut source)
            return _search(  #582 (line in Coconut source)
                waiting, (*passed, action), rest)  #583 (line in Coconut source)


        raise _coconut.NotImplementedError  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    @_coconut_match_params('5 waiting, passed, action, rest, state', {"waiting": 'TVar[_coconut.typing.Sequence[_Action]]', "passed": '_coconut.typing.Sequence[_Action]', "action": '_Action', "rest": '_coconut.typing.Sequence[_Action]', "state": '_Readiness', "return": 'STM[T.Any]'})  #568 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """What to do with a test, or else those after it."""  #568 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #568 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
        if not _coconut_match_check_9:  #577 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs):  #577 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #577 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_match_args[1]  #577 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[2]  #577 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_args[3]  #577 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[4]  #577 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, _Ready):  #577 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is _Ready and _coconut.len(_coconut_match_temp_77) == 0 else _coconut_match_data_fields(_coconut_match_temp_77, _Ready, '_Ready', 0)  #577 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #577 (line in Coconut source)
                        if not _coconut_match_kwargs:  #577 (line in Coconut source)
                            _coconut_match_check_9 = True  #577 (line in Coconut source)
            if _coconut_match_check_9:  #577 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #577 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #577 (line in Coconut source)
                action = _coconut_match_set_name_action  #577 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #577 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(waiting, (*passed, *rest)), pure(Just(action)))  #578 (line in Coconut source)

        if not _coconut_match_check_9:  #579 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs):  #579 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #579 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_match_args[1]  #579 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[2]  #579 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_args[3]  #579 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[4]  #579 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, _Skip):  #579 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is _Skip and _coconut.len(_coconut_match_temp_79) == 0 else _coconut_match_data_fields(_coconut_match_temp_79, _Skip, '_Skip', 0)  #579 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #579 (line in Coconut source)
                        if not _coconut_match_kwargs:  #579 (line in Coconut source)
                            _coconut_match_check_9 = True  #579 (line in Coconut source)
            if _coconut_match_check_9:  #579 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #579 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #579 (line in Coconut source)
                action = _coconut_match_set_name_action  #579 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #579 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(action.skip, _search(  #579 (line in Coconut source)
                    waiting, passed, rest))  #580 (line in Coconut source)

        if not _coconut_match_check_9:  #582 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs):  #582 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #582 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_match_args[1]  #582 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[2]  #582 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_args[3]  #582 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[4]  #582 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, _Wait):  #582 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is _Wait and _coconut.len(_coconut_match_temp_81) == 0 else _coconut_match_data_fields(_coconut_match_temp_81, _Wait, '_Wait', 0)  #582 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #582 (line in Coconut source)
                        if not _coconut_match_kwargs:  #582 (line in Coconut source)
                            _coconut_match_check_9 = True  #582 (line in Coconut source)
            if _coconut_match_check_9:  #582 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #582 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #582 (line in Coconut source)
                action = _coconut_match_set_name_action  #582 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #582 (line in Coconut source)

                return _coconut_tail_call_of(_search)(  #582 (line in Coconut source)
                    waiting, (*passed, action), rest)  #583 (line in Coconut source)



        if _coconut_match_check_9 is False:  #568 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take', _coconut_match_args, _coconut_match_kwargs)  #568 (line in Coconut source)




@_coconut_tco  #587 (line in Coconut source)
def _work(waiting: TVar[_coconut.typing.Sequence[_Action]]) -> IO[Unit]:  #587 (line in Coconut source)
    """Runs tests until there are no more."""  #588 (line in Coconut source)
    return _coconut_tail_call_of((bind))(patiently(atomically(_next_action(waiting))), _coconut_lambda_partial(maybe,  #589 (line in Coconut source)
        pure(()),  #590 (line in Coconut source)
        lambda action: (bind)(mask(lambda restore: action.run(restore)), (lambda _: _work(waiting)))))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work)  #587 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def applyTopLevelPlusTestOptions(  #595 (line in Coconut source)
    options: OptionSet,  #596 (line in Coconut source)
    tree: TestTree) -> (  #597 (line in Coconut source)
    _coconut.typing.Tuple[OptionSet, TestTree]):  #598 (line in Coconut source)
    """
    applyTopLevelPlusTestOptions :: OptionSet -> TestTree -> (OptionSet, TestTree)
    -- applies the options at the top of a tree
    """  #602 (line in Coconut source)
    while True:  #595 (line in Coconut source)
        _coconut_case_match_to_2 = tree  #602 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #604 (line in Coconut source)
        if TYPE_CHECKING:  #604 (line in Coconut source)
            _coconut_match_set_name_change = _coconut.unmatched  #604 (line in Coconut source)
            _coconut_match_set_name_inside = _coconut.unmatched  #604 (line in Coconut source)
            change = _coconut.unmatched  #604 (line in Coconut source)
            inside = _coconut.unmatched  #604 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, PlusTestOptions if TYPE_CHECKING or _coconut_type(PlusTestOptions) is _coconut_type else _coconut_checkable(PlusTestOptions)):  #604 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_match_fields(_coconut_case_match_to_2, PlusTestOptions, 'PlusTestOptions', 2)  # type: _coconut_matched_fields  #604 (line in Coconut source)
            if _coconut_match_temp_83 is not None:  #604 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_83[0]  #604 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_83[1]  #604 (line in Coconut source)
                _coconut_case_match_check_2 = True  #604 (line in Coconut source)
        if _coconut_case_match_check_2:  #604 (line in Coconut source)
            change = _coconut_match_set_name_change  #604 (line in Coconut source)
            inside = _coconut_match_set_name_inside  #604 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #604 (line in Coconut source)
            try:  #604 (line in Coconut source)
                _coconut_tre_check_0 = applyTopLevelPlusTestOptions is _coconut_recursive_func_0  #604 (line in Coconut source)
            except _coconut.NameError:  #604 (line in Coconut source)
                _coconut_tre_check_0 = False  #604 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #604 (line in Coconut source)
                (options, tree,) = (  #604 (line in Coconut source)
                    change(options), inside,)  #605 (line in Coconut source)
                continue  #604 (line in Coconut source)
            else:  #604 (line in Coconut source)
                return _coconut_tail_call_of(applyTopLevelPlusTestOptions)(  #604 (line in Coconut source)
                    change(options), inside)  #605 (line in Coconut source)

        if TYPE_CHECKING:  #607 (line in Coconut source)
            assert not _coconut.isinstance(tree, _coconut.unhandled_data_type(PlusTestOptions, 2)[0] or PlusTestOptions)  #607 (line in Coconut source)
        return (options, tree)  #607 (line in Coconut source)
        return None  #595 (line in Coconut source)


_coconut_recursive_func_0 = applyTopLevelPlusTestOptions  #595 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyTopLevelPlusTestOptions)  #595 (line in Coconut source)


@do  #610 (line in Coconut source)
@_coconut_lazy_annotated  #611 (line in Coconut source)
async def launchTestTree(  #611 (line in Coconut source)
    options: OptionSet,  #612 (line in Coconut source)
    tree: TestTree,  #613 (line in Coconut source)
    watch: _coconut.typing.Callable[[StatusMap], IO[_coconut.typing.Callable[[Time], IO[T.Any]]]]  #614 (line in Coconut source)
    ) -> IO[T.Any]:  #615 (line in Coconut source)
    """
    launchTestTree :: OptionSet -> TestTree -> (StatusMap -> IO (Time -> IO a)) -> IO a
    -- runs the tests in other threads while watch, given their statuses,
    --  reports them, and then calls what it gives with the time they took.
    --  When watch is over, any tests that are still running are stopped
    """  #621 (line in Coconut source)
    used_options, used_tree = applyTopLevelPlusTestOptions(options, tree)  #622 (line in Coconut source)
    plan = await _make_plan(used_options, used_tree)  #623 (line in Coconut source)
    actions = await _actions(plan.tests)  #624 (line in Coconut source)
    waiting = await newTVarIO(T.cast(T.Any, tuple(actions)))  #625 (line in Coconut source)
    threads = lookupOption(NumThreads, used_options).getNumThreads  #626 (line in Coconut source)

    @do  #628 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "T": lambda: not TYPE_CHECKING and T, "_Restore": lambda: not TYPE_CHECKING and _Restore, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #629 (line in Coconut source)
    async def clean_up(workers: _coconut.typing.Sequence[T.Any], restore: _Restore) -> IO[Unit]:  #629 (line in Coconut source)
        await atomically(writeTVar(waiting, ()))  #630 (line in Coconut source)
        await mapM_(cancel, workers)  #631 (line in Coconut source)
        await mapM_(_coconut_partial(_destroy, restore), plan.resources)  #632 (line in Coconut source)
        return restore(patiently(atomically(mapM_(  #633 (line in Coconut source)
            lambda resource: (bind)(readTVar(resource.state),  #634 (line in Coconut source)
                (lambda state: check(not _is_alive(state)))),  #635 (line in Coconut source)
            plan.resources))))  #637 (line in Coconut source)


    @do  #640 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_Restore": lambda: not TYPE_CHECKING and _Restore, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #641 (line in Coconut source)
    async def running(restore: _Restore) -> IO[T.Any]:  #641 (line in Coconut source)
        workers = await mapM(  #642 (line in Coconut source)
            lambda _: async_(restore(_work(waiting))), range(min(threads, len(actions))))  #643 (line in Coconut source)
        statuses = {i: test.status for i, test in enumerate(plan.tests)}  #645 (line in Coconut source)
        finish = await (  #646 (line in Coconut source)
            (onException)(restore(watch(statuses)), clean_up(workers, restore)))  #647 (line in Coconut source)
        await clean_up(workers, restore)  #649 (line in Coconut source)
        return pure(finish)  #650 (line in Coconut source)


    time, finish = await timed(mask(running))  #652 (line in Coconut source)
    return finish(time)  #653 (line in Coconut source)



__all__ = [  #656 (line in Coconut source)
    "Status",  #657 (line in Coconut source)
    "NotStarted",  #658 (line in Coconut source)
    "Executing",  #659 (line in Coconut source)
    "Done",  #660 (line in Coconut source)
    "StatusMap",  #661 (line in Coconut source)
    "patiently",  #662 (line in Coconut source)
    "timed",  #663 (line in Coconut source)
    "getTime",  #664 (line in Coconut source)
    "DependencyLoop",  #665 (line in Coconut source)
    "DependencyException",  #666 (line in Coconut source)
    "applyTopLevelPlusTestOptions",  #667 (line in Coconut source)
    "launchTestTree"]  #668 (line in Coconut source)
