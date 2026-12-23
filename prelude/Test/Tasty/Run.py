#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf86d0186

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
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
from prelude.Control.Concurrent import threadDelay  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #22 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #22 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #22 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #22 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #22 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnSTM  #23 (line in Coconut source)
from prelude.Control.Exception import mask  #23 (line in Coconut source)
from prelude.Control.Exception import onException  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Control.Exception import try_  #23 (line in Coconut source)
from prelude.Control.Monad import forever  #24 (line in Coconut source)
from prelude.Control.Monad import foldM  #24 (line in Coconut source)
from prelude.Control.Monad import join  #24 (line in Coconut source)
from prelude.Control.Monad.Extra import untilJustM  #25 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #26 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #26 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #26 (line in Coconut source)
from prelude.Control.Monad.STM import check  #26 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #26 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #26 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #26 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #26 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #26 (line in Coconut source)
from prelude.Data.Graph import CyclicSCC  #29 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #29 (line in Coconut source)
from prelude.System.Timeout import timeout  #30 (line in Coconut source)
from prelude.Test.Tasty.Core import AllFinish  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import Dependent  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import DependencyType  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import ExecutionMode  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import Failure  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import Independent  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import InParallel  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import NonParallel  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import Progress  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import ResourceSpec  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import Result  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import TestDepFailed  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTimedOut  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import PlusTestOptions  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import TreeFold  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import UnexpectedState  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import UseOutsideOfTest  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import emptyProgress  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import exceptionResult  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #31 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #31 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #36 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import HideProgress  #37 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NoTimeout  #37 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #37 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import Timeout  #37 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #37 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Expr  #38 (line in Coconut source)
from prelude.Test.Tasty.Patterns import Path  #38 (line in Coconut source)
from prelude.Test.Tasty.Patterns import exprMatches  #38 (line in Coconut source)


class _coconut_union_Status(_coconut.union_base):  #41 (line in Coconut source)
    """
    data Status = NotStarted | Executing Progress | Done Result
    """  #44 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NotStarted], _coconut.typing.Type[Executing], _coconut.typing.Type[Done]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Status]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('NotStarted', 'Executing', 'Done')  #41 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Status'))(_coconut_union_Status)  #41 (line in Coconut source)
class NotStarted(_coconut_union_Status, _coconut.collections.namedtuple("NotStarted", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class Executing(_coconut_union_Status, _coconut.typing.NamedTuple("Executing", [("progress", 'Progress')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('progress',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        progress: Progress  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (progress,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('progress',))  #46 (line in Coconut source)
class Done(_coconut_union_Status, _coconut.typing.NamedTuple("Done", [("result", 'Result')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('result',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        result: Result  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #47 (line in Coconut source)


#: type StatusMap = IntMap (TVar Status), by the order of the tests in the tree
if TYPE_CHECKING:  #41 (line in Coconut source)
    Status = NotStarted | Executing | Done  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Status.__union_variants__ = (NotStarted, Executing, Done)  #41 (line in Coconut source)
    _coconut_union_Status.__union__ = _coconut_union_Status  #41 (line in Coconut source)
    Status = _coconut_union_Status  #41 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    StatusMap = _coconut.TypeAliasType("StatusMap", 'T.Mapping[int, TVar[T.Any]]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    StatusMap = _coconut_type_alias('StatusMap', 'T.Mapping[int, TVar[T.Any]]', _coconut.globals())  #51 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def patiently(io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #54 (line in Coconut source)
    """
    Waits for a test: if it's blocked forever, that's for the test to find
    out, so this tries again (not in Haskell).
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(untilJustM)((fmap)(_coconut_partial(either, const(nothing), Just), try_(io, BlockedIndefinitelyOnSTM)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patiently)  #54 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #62 (line in Coconut source)

@do  #62 (line in Coconut source)
async def timed(io: IO[_coconut_typevar_A_1]) -> IO[(_coconut.typing.Tuple[Time, _coconut_typevar_A_1])]:  #63 (line in Coconut source)
    """
    timed :: IO a -> IO (Time, a)
    """  #66 (line in Coconut source)
    start = await getTime  #67 (line in Coconut source)
    result = await io  #68 (line in Coconut source)
    end = await getTime  #69 (line in Coconut source)
    return pure((end - start, result))  #70 (line in Coconut source)


#: getTime :: IO Time

if not TYPE_CHECKING: _coconut_lazy_annotate_def(timed)  #62 (line in Coconut source)


getTime: IO[Time] = IO(_time.monotonic)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


# Resources:


class _coconut_union__State(_coconut.union_base):  #80 (line in Coconut source)
    """The state of a resource."""  #81 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_NotCreated], _coconut.typing.Type[_BeingCreated], _coconut.typing.Type[_FailedToCreate], _coconut.typing.Type[_Created], _coconut.typing.Type[_BeingDestroyed], _coconut.typing.Type[_Destroyed]], ...]]'  #80 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__State]]'  #80 (line in Coconut source)
    else:  #80 (line in Coconut source)
        _coconut_union_variants = ('_NotCreated', '_BeingCreated', '_FailedToCreate', '_Created', '_BeingDestroyed', '_Destroyed')  #80 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_State'))(_coconut_union__State)  #80 (line in Coconut source)
class _NotCreated(_coconut_union__State, _coconut.collections.namedtuple("_NotCreated", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class _BeingCreated(_coconut_union__State, _coconut.collections.namedtuple("_BeingCreated", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class _FailedToCreate(_coconut_union__State, _coconut.typing.NamedTuple("_FailedToCreate", [("exception", 'BaseException')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('exception',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        exception: BaseException  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #84 (line in Coconut source)
class _Created(_coconut_union__State, _coconut.typing.NamedTuple("_Created", [("value", 'T.Any')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('value',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        value: T.Any  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #85 (line in Coconut source)
class _BeingDestroyed(_coconut_union__State, _coconut.collections.namedtuple("_BeingDestroyed", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class _Destroyed(_coconut_union__State, _coconut.collections.namedtuple("_Destroyed", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)



if TYPE_CHECKING:  #80 (line in Coconut source)
    _State = _NotCreated | _BeingCreated | _FailedToCreate | _Created | _BeingDestroyed | _Destroyed  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _coconut_union__State.__union_variants__ = (_NotCreated, _BeingCreated, _FailedToCreate, _Created, _BeingDestroyed, _Destroyed)  #80 (line in Coconut source)
    _coconut_union__State.__union__ = _coconut_union__State  #80 (line in Coconut source)
    _State = _coconut_union__State  #80 (line in Coconut source)

class _Resource(_coconut.typing.NamedTuple("_Resource", [("spec", 'ResourceSpec'), ("state", 'TVar[T.Any]'), ("users", 'TVar[int]')])):  #90 (line in Coconut source)
    """A resource, and how many tests will still use it."""  #91 (line in Coconut source)


    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('spec', 'state', 'users')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        spec: ResourceSpec  #90 (line in Coconut source)
        state: TVar[T.Any]  #90 (line in Coconut source)
        users: TVar[int]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec, state, users,) = _coconut.data_field_getters(3)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec', 'state', 'users'))  #90 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def _acquire(resource: _Resource) -> IO[T.Any]:  #94 (line in Coconut source)
    """Creates a resource if it hasn't been, or waits for it if another test is creating it."""  #95 (line in Coconut source)
    return _coconut_tail_call_of(join)(atomically((bind)(readTVar(resource.state), _coconut_partial(_next_step, resource))))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acquire)  #94 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def _next_step(resource: _Resource, state: _State) -> STM[T.Any]:  #99 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('2 resource, state', {"resource": '_Resource', "state": '_State', "return": 'STM[T.Any]'})  #100 (line in Coconut source)
    def _next_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #99 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_sentinel  #101 (line in Coconut source)
                resource = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("resource" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _NotCreated):  #101 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _NotCreated and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _NotCreated, '_NotCreated', 0)  #101 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #101 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(resource.state, _BeingCreated()), pure(_create(resource)))  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
            if _coconut_match_args_len == 2:  #102 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _BeingCreated):  #102 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _BeingCreated and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _BeingCreated, '_BeingCreated', 0)  #102 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)

                return retry  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
            if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Created):  #103 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Created and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Created, '_Created', 1)  #103 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)

                return _coconut_tail_call_of(pure)(IO.__pure__(()))  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #104 (line in Coconut source)
                exc = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2:  #104 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _FailedToCreate):  #104 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _FailedToCreate and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _FailedToCreate, '_FailedToCreate', 1)  #104 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_7[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #104 (line in Coconut source)
# (the tests are being stopped)
                return _coconut_tail_call_of(pure)(throwIO(exc))  #104 (line in Coconut source)


        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
            if _coconut_match_args_len == 2:  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)

                return _coconut_tail_call_of(pure)(forever(threadDelay(10**7)))  #106 (line in Coconut source)



        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_step:', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




@do  #109 (line in Coconut source)
async def _create(resource: _Resource) -> IO[Unit]:  #110 (line in Coconut source)
    result = await try_(resource.spec.acquire, BaseException)  #111 (line in Coconut source)
    _coconut_case_match_to_0 = result  #112 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #113 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #113 (line in Coconut source)
        value = _coconut_sentinel  #113 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #113 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #113 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_8[0]  #113 (line in Coconut source)
            _coconut_case_match_check_0 = True  #113 (line in Coconut source)
    if _coconut_case_match_check_0:  #113 (line in Coconut source)
        value = _coconut_match_set_name_value  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
        return atomically(writeTVar(resource.state, _Created(value)))  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #115 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #115 (line in Coconut source)
            exc = _coconut_sentinel  #115 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #115 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #115 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_9[0]  #115 (line in Coconut source)
                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
        if _coconut_case_match_check_0:  #115 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #115 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
            await atomically(writeTVar(resource.state, _FailedToCreate(exc)))  #116 (line in Coconut source)
            return throwIO(exc)  #117 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #112 (line in Coconut source)
                _coconut.match_already_handled()  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #112 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #112 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #112 (line in Coconut source)
            finally: pass  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create)  #109 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _get(state: TVar[T.Any]) -> IO[T.Any]:  #120 (line in Coconut source)
    """The value of a resource, for a test."""  #121 (line in Coconut source)
    return _coconut_tail_call_of(atomically)((bind)(readTVar(state), _value))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #120 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _value(state: _State) -> STM[T.Any]:  #125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 state', {"state": '_State', "return": 'STM[T.Any]'})  #126 (line in Coconut source)
    def _value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #125 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #127 (line in Coconut source)
                value = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Created):  #127 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Created and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, _Created, '_Created', 1)  #127 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_11[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                value = _coconut_match_set_name_value  #127 (line in Coconut source)

                return _coconut_tail_call_of(pure)(value)  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Destroyed):  #128 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Destroyed and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _Destroyed, '_Destroyed', 0)  #128 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)

                return _coconut_tail_call_of(throwSTM)(UseOutsideOfTest())  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #129 (line in Coconut source)
                state = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #129 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_14  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                state = _coconut_match_set_name_state  #129 (line in Coconut source)

                return _coconut_tail_call_of(throwSTM)(UnexpectedState("getResource", type(state).__name__.strip("_")))  #129 (line in Coconut source)



        if _coconut_match_check_1 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value:', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




if TYPE_CHECKING:  #132 (line in Coconut source)
    _Restore = _coconut.TypeAliasType("_Restore", '_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    _Restore = _coconut_type_alias('_Restore', '_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]', _coconut.globals())  #132 (line in Coconut source)



@_coconut_tco  #135 (line in Coconut source)
def _destroy(restore: _Restore, resource: _Resource) -> IO[Maybe[BaseException]]:  #135 (line in Coconut source)
    """Releases a resource, if it was ever acquired, for the exception if that fails."""  #136 (line in Coconut source)
    return _coconut_tail_call_of(join)(patiently(atomically((bind)(readTVar(resource.state), _coconut_partial(_last_step, restore, resource)))))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_destroy)  #135 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _last_step(restore: _Restore, resource: _Resource, state: _State) -> STM[T.Any]:  #140 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('3 restore, resource, state', {"restore": '_Restore', "resource": '_Resource', "state": '_State', "return": 'STM[T.Any]'})  #141 (line in Coconut source)
    def _last_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #140 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        if not _coconut_match_check_2:  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #142 (line in Coconut source)
                restore = _coconut_sentinel  #142 (line in Coconut source)
                resource = _coconut_sentinel  #142 (line in Coconut source)
                value = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("restore" not in _coconut_match_kwargs) and ("resource" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_match_args[1]  #142 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Created):  #142 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Created and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Created, '_Created', 1)  #142 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_16[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                restore = _coconut_match_set_name_restore  #142 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #142 (line in Coconut source)
                value = _coconut_match_set_name_value  #142 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(resource.state, _BeingDestroyed()), pure(_release(restore, resource, value)))  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 3:  #144 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                _coconut_match_check_2 = False  #144 (line in Coconut source)
                if not _coconut_match_check_2:  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _BeingCreated):  #144 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _BeingCreated and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, _BeingCreated, '_BeingCreated', 0)  #144 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)

                if not _coconut_match_check_2:  #144 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _BeingDestroyed):  #144 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _BeingDestroyed and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _BeingDestroyed, '_BeingDestroyed', 0)  #144 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)


            if _coconut_match_check_2:  #144 (line in Coconut source)

                return retry  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_sentinel  #145 (line in Coconut source)
                resource = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("resource" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_set_name_resource = _coconut_match_args[1]  #145 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _NotCreated):  #145 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _NotCreated and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, _NotCreated, '_NotCreated', 0)  #145 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                resource = _coconut_match_set_name_resource  #145 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(resource.state, _Destroyed()), pure(IO.__pure__(nothing)))  #145 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
            if _coconut_match_args_len == 3:  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)

                return _coconut_tail_call_of(pure)(IO.__pure__(nothing))  #146 (line in Coconut source)



        if _coconut_match_check_2 is False:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _last_step:', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)




@do  #149 (line in Coconut source)
async def _release(restore: _Restore, resource: _Resource, value: T.Any) -> IO[Maybe[BaseException]]:  #150 (line in Coconut source)
    result = await try_(restore(resource.spec.release(value)), BaseException)  #151 (line in Coconut source)
    await atomically(writeTVar(resource.state, _Destroyed()))  #152 (line in Coconut source)
    _coconut_case_match_to_1 = result  #153 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #154 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #154 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut_sentinel  #154 (line in Coconut source)
        exc = _coconut_sentinel  #154 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #154 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #154 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_match_temp_23[0]  #154 (line in Coconut source)
            _coconut_case_match_check_1 = True  #154 (line in Coconut source)
    if _coconut_case_match_check_1:  #154 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #154 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #154 (line in Coconut source)
        return pure(Just(exc))  #155 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #156 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #156 (line in Coconut source)
                _coconut_case_match_check_1 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
            return pure(nothing)  #157 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #153 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #153 (line in Coconut source)
                _coconut.match_already_handled()  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #153 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #153 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #153 (line in Coconut source)
            finally: pass  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release)  #149 (line in Coconut source)


def _is_alive(state: _State) -> bool:  #160 (line in Coconut source)
    return (isinstance)(state, (_BeingCreated, _Created, _BeingDestroyed))  #160 (line in Coconut source)


# Running a test:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_alive)  #160 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    _Run = _coconut.TypeAliasType("_Run", '_coconut.typing.Callable[[_coconut.typing.Callable[[Progress], IO[T.Any]]], IO[Result]]')  # type: _coconut.typing.TypeAlias  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    _Run = _coconut_type_alias('_Run', '_coconut.typing.Callable[[_coconut.typing.Callable[[Progress], IO[T.Any]]], IO[Result]]', _coconut.globals())  #166 (line in Coconut source)



@_coconut_tco  #169 (line in Coconut source)
def _report(status: TVar[T.Any], hide: HideProgress, progress: Progress) -> IO[Unit]:  #169 (line in Coconut source)
    if hide.getHideProgress or progress == emptyProgress:  #170 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #170 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(writeTVar(status, Executing(progress)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #169 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _with_timeout(limit: Timeout, io: IO[Result]) -> IO[Result]:  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(limit: Timeout, io: IO[Result]) -> None:  #175 (line in Coconut source)
        if _coconut.isinstance(limit, _coconut.unhandled_data_type(NoTimeout, 0)[0] or NoTimeout) or _coconut.isinstance(limit, _coconut.unhandled_data_type(TimeoutAfter, 2)[0] or TimeoutAfter):  #175 (line in Coconut source)
            pass  #175 (line in Coconut source)
        else:  #175 (line in Coconut source)
            _coconut.match_must_be_total(limit)  #175 (line in Coconut source)

else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('1 limit, io', {"limit": 'Timeout', "io": 'IO[Result]', "return": 'IO[Result]'})  #176 (line in Coconut source)
    def _with_timeout(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #175 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_3:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_sentinel  #177 (line in Coconut source)
                io = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("io" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("io")  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, NoTimeout):  #177 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, NoTimeout, 'NoTimeout', 0)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_26  #177 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_3 = True  #177 (line in Coconut source)
            if _coconut_match_check_3:  #177 (line in Coconut source)
                io = _coconut_match_set_name_io  #177 (line in Coconut source)

                return io  #177 (line in Coconut source)

        if not _coconut_match_check_3:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                _coconut_match_set_name_micros = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_sentinel  #178 (line in Coconut source)
                micros = _coconut_sentinel  #178 (line in Coconut source)
                shown = _coconut_sentinel  #178 (line in Coconut source)
                io = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("io" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("io")  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, TimeoutAfter):  #178 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, TimeoutAfter, 'TimeoutAfter', 2)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_29  #178 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_micros = _coconut_match_temp_30[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_shown = _coconut_match_temp_30[1]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_3 = True  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)
                micros = _coconut_match_set_name_micros  #178 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #178 (line in Coconut source)
                io = _coconut_match_set_name_io  #178 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(maybe,  #178 (line in Coconut source)
                    Result(Failure(TestTimedOut(micros)), f"Timed out after {shown}", "TIMEOUT", micros / 10**6), ident),  #179 (line in Coconut source)
                    timeout(micros, io))  #178 (line in Coconut source)



        if _coconut_match_check_3 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_timeout:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def _wait_for(running: Async[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #183 (line in Coconut source)
    """wait, except that the test's exceptions are the test's, and not from waiting for it."""  #184 (line in Coconut source)
    return _coconut_tail_call_of((bind))(patiently(waitCatch(running)), _coconut_partial(either, throwIO, pure))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for)  #183 (line in Coconut source)


@do  #188 (line in Coconut source)
async def _execute(  #189 (line in Coconut source)
    run: _Run, status: TVar[T.Any], limit: Timeout, hide: HideProgress, resources: _coconut.typing.Sequence[_Resource], restore: _Restore  #190 (line in Coconut source)
    ) -> IO[Unit]:  #191 (line in Coconut source)
    """
    Runs a test, after acquiring the resources it needs, and then releases
    those that no other test needs any more. The test has a thread of its
    own, so that it can be left behind if it can't be interrupted.
    """  #196 (line in Coconut source)

    @do  #198 (line in Coconut source)
    async def attempt() -> IO[(_coconut.typing.Tuple[Time, Result])]:  #199 (line in Coconut source)
        await mapM_(_acquire, resources)  #200 (line in Coconut source)
        started = (seqM)(atomically(writeTVar(status, Executing(emptyProgress))), run(_coconut_partial(_report, status, hide)))  #201 (line in Coconut source)
        return withAsync(started, lambda running: timed(_with_timeout(limit, _wait_for(running))))  #202 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"IO": lambda: IO, "_coconut": lambda: _coconut, "Time": lambda: Time, "Result": lambda: Result})  #198 (line in Coconut source)


    outcome: Either[BaseException, (_coconut.typing.Tuple[Time, Result])] = await try_(restore(attempt()), BaseException)  #204 (line in Coconut source)
    problems: _coconut.typing.Sequence[Maybe[BaseException]] = await mapM(_coconut_partial(_release_if_last, restore), resources[::-1])  #205 (line in Coconut source)
    return atomically(writeTVar(status, Done(_result(outcome, [exc for found in problems for exc in found]))))  #206 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute)  #188 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _result(outcome: Either[BaseException, (_coconut.typing.Tuple[Time, Result])], problems: _coconut.typing.Sequence[BaseException]) -> Result:  #209 (line in Coconut source)
        """A test's result, given any exceptions from releasing its resources."""  #209 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('2 outcome, problems', {"outcome": 'Either[BaseException, (_coconut.typing.Tuple[Time, Result])]', "problems": '_coconut.typing.Sequence[BaseException]', "return": 'Result'})  #210 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        """A test's result, given any exceptions from releasing its resources."""  #209 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #209 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_4:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #212 (line in Coconut source)
                exc = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 2:  #212 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Left):  #212 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Left, 'Left', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_32[0]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_4 = True  #212 (line in Coconut source)
            if _coconut_match_check_4:  #212 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #212 (line in Coconut source)

                return _coconut_tail_call_of(exceptionResult)(exc)  #212 (line in Coconut source)

        if not _coconut_match_check_4:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #213 (line in Coconut source)
                exc = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2:  #213 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #213 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut.list(_coconut_match_args[1])  #213 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_33) >= 1:  #213 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_33[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_4 = True  #213 (line in Coconut source)
            if _coconut_match_check_4:  #213 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #213 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)

                return _coconut_tail_call_of(exceptionResult)(exc)  #213 (line in Coconut source)

        if not _coconut_match_check_4:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_time = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #214 (line in Coconut source)
                time = _coconut_sentinel  #214 (line in Coconut source)
                result = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 2:  #214 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Right):  #214 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Right, 'Right', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #214 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #214 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2):  #214 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_36[0]  #214 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_36[1]  #214 (line in Coconut source)
                            if not _coconut_match_kwargs:  #214 (line in Coconut source)
                                _coconut_match_check_4 = True  #214 (line in Coconut source)
            if _coconut_match_check_4:  #214 (line in Coconut source)
                time = _coconut_match_set_name_time  #214 (line in Coconut source)
                result = _coconut_match_set_name_result  #214 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #214 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)

                return _coconut_tail_call_of(result._replace)(resultTime=time)  #214 (line in Coconut source)



        if _coconut_match_check_4 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result:', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




@do  #217 (line in Coconut source)
async def _release_if_last(restore: _Restore, resource: _Resource) -> IO[Maybe[BaseException]]:  #218 (line in Coconut source)
    @do  #219 (line in Coconut source)
    async def leave() -> STM[bool]:  #220 (line in Coconut source)
        users = await readTVar(resource.users)  #221 (line in Coconut source)
        await writeTVar(resource.users, users - 1)  #222 (line in Coconut source)
        return pure(users == 1)  #223 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(leave, None, lambda: {"STM": lambda: STM, "bool": lambda: bool})  #219 (line in Coconut source)


    is_last = await atomically(leave())  #225 (line in Coconut source)
    return _destroy(restore, resource) if is_last else pure(nothing)  #226 (line in Coconut source)


# Dependencies:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_release_if_last)  #217 (line in Coconut source)


class DependencyLoop(Exception):  #232 (line in Coconut source)
    """
    newtype DependencyException = DependencyLoop [[Path]]
    """  #235 (line in Coconut source)

    def __init__(self, cycles: _coconut.typing.Sequence[_coconut.typing.Sequence[Path]]) -> None:  #237 (line in Coconut source)
        super().__init__("Test dependencies have cycles:\n" + "\n".join(  #238 (line in Coconut source)
            ("- " + ", ".join((".".join(path) for path in [*loop, *loop[:1]])) for loop in cycles)))  #239 (line in Coconut source)
        self.cycles = cycles  # NOQA (setting an attribute of a new exception)  #241 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting an attribute of a new exception)  #241 (line in Coconut source)

if TYPE_CHECKING:  #244 (line in Coconut source)
    DependencyException = _coconut.TypeAliasType("DependencyException", 'DependencyLoop')  # type: _coconut.typing.TypeAlias  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    DependencyException = _coconut_type_alias('DependencyException', 'DependencyLoop', _coconut.globals())  #244 (line in Coconut source)



class _coconut_union__Spec(_coconut.union_base):  #247 (line in Coconut source)
    """What a test depends on."""  #248 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Exactly], _coconut.typing.Type[_Matching]], ...]]'  #247 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Spec]]'  #247 (line in Coconut source)
    else:  #247 (line in Coconut source)
        _coconut_union_variants = ('_Exactly', '_Matching')  #247 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Spec'))(_coconut_union__Spec)  #247 (line in Coconut source)
class _Exactly(_coconut_union__Spec, _coconut.typing.NamedTuple("_Exactly", [("path", 'Path'), ("status", 'TVar[T.Any]')]), _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('path', 'status')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        path: Path  #249 (line in Coconut source)
        status: TVar[T.Any]  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, status,) = _coconut.data_field_getters(2)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'status'))  #249 (line in Coconut source)
class _Matching(_coconut_union__Spec, _coconut.typing.NamedTuple("_Matching", [("pattern", 'Expr')]), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('pattern',)  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        pattern: Expr  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #250 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    _Spec = _Exactly | _Matching  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    _coconut_union__Spec.__union_variants__ = (_Exactly, _Matching)  #247 (line in Coconut source)
    _coconut_union__Spec.__union__ = _coconut_union__Spec  #247 (line in Coconut source)
    _Spec = _coconut_union__Spec  #247 (line in Coconut source)

if TYPE_CHECKING:  #253 (line in Coconut source)
    _Dependency = _coconut.TypeAliasType("_Dependency", '(_coconut.typing.Tuple[DependencyType, _Spec])')  # type: _coconut.typing.TypeAlias  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    _Dependency = _coconut_type_alias('_Dependency', '(_coconut.typing.Tuple[DependencyType, _Spec])', _coconut.globals())  #253 (line in Coconut source)



class _Test(_coconut.typing.NamedTuple("_Test", [("run", '_coconut.typing.Callable[[_Restore], IO[Unit]]'), ("path", 'Path'), ("dependencies", '_coconut.typing.Sequence[_Dependency]'), ("status", 'TVar[T.Any]')])):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('run', 'path', 'dependencies', 'status')  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        run: _coconut.typing.Callable[[_Restore], IO[Unit]]  #256 (line in Coconut source)
        path: Path  #256 (line in Coconut source)
        dependencies: _coconut.typing.Sequence[_Dependency]  #256 (line in Coconut source)
        status: TVar[T.Any]  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, path, dependencies, status,) = _coconut.data_field_getters(4)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'path', 'dependencies', 'status'))  #256 (line in Coconut source)


class _Plan(_coconut.typing.NamedTuple("_Plan", [("tests", '_coconut.typing.Sequence[_Test]'), ("resources", '_coconut.typing.Sequence[_Resource]')])):  #259 (line in Coconut source)
    """The tests in a tree, and the resources they use."""  #260 (line in Coconut source)

    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('tests', 'resources')  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        tests: _coconut.typing.Sequence[_Test]  #259 (line in Coconut source)
        resources: _coconut.typing.Sequence[_Resource]  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, resources,) = _coconut.data_field_getters(2)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    def __new__(cls, tests: _coconut.typing.Sequence[_Test]=(), resources: _coconut.typing.Sequence[_Resource]=()):  #259 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tests, resources))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #259 (line in Coconut source)
        _field_defaults = {"tests": __new__.__defaults__[0], "resources": __new__.__defaults__[1]}  #259 (line in Coconut source)

    def __mappend__(self, other: _Plan) -> _Plan:  #262 (line in Coconut source)
        return _Plan(  #262 (line in Coconut source)
            (*self.tests, *other.tests), (*self.resources, *other.resources))  #263 (line in Coconut source)


#: what a tree is folded into: it's given its path, what it depends on, and
#: the resources it can use

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'resources'))  #262 (line in Coconut source)

if TYPE_CHECKING:  #269 (line in Coconut source)
    _Planner = _coconut.TypeAliasType("_Planner", '_coconut.typing.Callable[[Path, _coconut.typing.Sequence[_Dependency], _coconut.typing.Sequence[_Resource]], IO[_Plan]]')  # type: _coconut.typing.TypeAlias  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    _Planner = _coconut_type_alias('_Planner', '_coconut.typing.Callable[[Path, _coconut.typing.Sequence[_Dependency], _coconut.typing.Sequence[_Resource]], IO[_Plan]]', _coconut.globals())  #269 (line in Coconut source)



def _plan_test(options: OptionSet, name: str, test: T.Any) -> _Planner:  #272 (line in Coconut source)
    return lambda path, dependencies, resources: (fmap)(lambda status: _Plan([_Test(  #273 (line in Coconut source)
        _coconut_partial(_execute,  #274 (line in Coconut source)
            _coconut_partial(test.__run__, options),  #275 (line in Coconut source)
            status,  #276 (line in Coconut source)
            lookupOption(Timeout, options),  #277 (line in Coconut source)
            lookupOption(HideProgress, options),  #278 (line in Coconut source)
            resources),  #279 (line in Coconut source)
        (*path, name),  #281 (line in Coconut source)
        dependencies,  #282 (line in Coconut source)
        status),]),  #283 (line in Coconut source)
        newTVarIO(T.cast(T.Any, NotStarted())))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_test)  #272 (line in Coconut source)


def _plan_resource(options: OptionSet, spec: ResourceSpec, tree: _coconut.typing.Callable[[IO[T.Any]], _Planner]) -> _Planner:  #287 (line in Coconut source)
    @do  #288 (line in Coconut source)
    async def plan(path: Path, dependencies: _coconut.typing.Sequence[_Dependency], resources: _coconut.typing.Sequence[_Resource]) -> IO[_Plan]:  #289 (line in Coconut source)
        state = await newTVarIO(T.cast(T.Any, _NotCreated()))  #290 (line in Coconut source)
        users = await newTVarIO(0)  #291 (line in Coconut source)
        resource = _Resource(spec, state, users)  #292 (line in Coconut source)
        inside = await tree(_get(state))(path, dependencies, (*resources, resource))  #293 (line in Coconut source)
        await atomically(writeTVar(users, len(inside.tests)))  #294 (line in Coconut source)
        return pure(_Plan(inside.tests, (*inside.resources, resource)))  #295 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(plan, None, lambda: {"Path": lambda: Path, "_coconut": lambda: _coconut, "_Dependency": lambda: _Dependency, "_Resource": lambda: _Resource, "IO": lambda: IO, "_Plan": lambda: _Plan})  #288 (line in Coconut source)


    return plan  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_resource)  #287 (line in Coconut source)


def _plan_after(options: OptionSet, dependency: DependencyType, pattern: Expr, tree: _Planner) -> _Planner:  #300 (line in Coconut source)
    return lambda path, dependencies, resources: tree(path, [(dependency, _Matching(pattern)), *dependencies], resources)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_after)  #300 (line in Coconut source)


def _plan_group(options: OptionSet, name: str, trees: _coconut.typing.Sequence[_Planner]) -> _Planner:  #304 (line in Coconut source)
    return lambda path, dependencies, resources: (  #305 (line in Coconut source)
        _plan_trees(lookupOption(ExecutionMode, options), trees, (*path, name), dependencies, resources))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_group)  #304 (line in Coconut source)


if TYPE_CHECKING:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def _plan_trees(mode: ExecutionMode, trees: _coconut.typing.Sequence[_Planner], path: Path, dependencies: _coconut.typing.Sequence[_Dependency], resources: _coconut.typing.Sequence[_Resource]) -> IO[_Plan]:  #310 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #310 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(mode: ExecutionMode, trees: _coconut.typing.Sequence[_Planner], path: Path, dependencies: _coconut.typing.Sequence[_Dependency], resources: _coconut.typing.Sequence[_Resource]) -> None:  #310 (line in Coconut source)
        if _coconut.isinstance(mode, _coconut.unhandled_data_type(Dependent, 1)[0] or Dependent):  #310 (line in Coconut source)
            pass  #310 (line in Coconut source)
        elif _coconut.isinstance(mode, _coconut.unhandled_data_type(Independent, 1)[0] or Independent):  #310 (line in Coconut source)
            _coconut.match_unhandled(mode)  #310 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Independent)(mode)[0]  #310 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(InParallel, 0)[0] or InParallel) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(NonParallel, 0)[0] or NonParallel):  #310 (line in Coconut source)
                pass  #310 (line in Coconut source)
            else:  #310 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #310 (line in Coconut source)
        else:  #310 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #310 (line in Coconut source)

else:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    @_coconut_match_params('1 mode, trees, path, dependencies, resources', {"mode": 'ExecutionMode', "trees": '_coconut.typing.Sequence[_Planner]', "path": 'Path', "dependencies": '_coconut.typing.Sequence[_Dependency]', "resources": '_coconut.typing.Sequence[_Resource]', "return": 'IO[_Plan]'})  #311 (line in Coconut source)
    def _plan_trees(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #310 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #310 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #310 (line in Coconut source)
        if not _coconut_match_check_5:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_dependencies = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_resources = _coconut_sentinel  #314 (line in Coconut source)
                trees = _coconut_sentinel  #314 (line in Coconut source)
                path = _coconut_sentinel  #314 (line in Coconut source)
                dependencies = _coconut_sentinel  #314 (line in Coconut source)
                resources = _coconut_sentinel  #314 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("trees" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("dependencies" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("resources" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trees")  #314 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #314 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("dependencies")  #314 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("resources")  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Independent):  #314 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_37, Independent, 'Independent', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_38  #314 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_39  #314 (line in Coconut source)
                    _coconut_match_set_name_dependencies = _coconut_match_temp_40  #314 (line in Coconut source)
                    _coconut_match_set_name_resources = _coconut_match_temp_41  #314 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #314 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42[0]  #314 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_43, InParallel):  #314 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, InParallel, 'InParallel', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #314 (line in Coconut source)
                                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                    _coconut_match_check_5 = True  #314 (line in Coconut source)
            if _coconut_match_check_5:  #314 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #314 (line in Coconut source)
                path = _coconut_match_set_name_path  #314 (line in Coconut source)
                dependencies = _coconut_match_set_name_dependencies  #314 (line in Coconut source)
                resources = _coconut_match_set_name_resources  #314 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda plans: reduce(mappend, plans, _Plan()), mapM(lambda tree: tree(path, dependencies, resources), trees))  #315 (line in Coconut source)

        if not _coconut_match_check_5:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #316 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #316 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #316 (line in Coconut source)
                _coconut_match_set_name_dependencies = _coconut_sentinel  #316 (line in Coconut source)
                _coconut_match_set_name_resources = _coconut_sentinel  #316 (line in Coconut source)
                trees = _coconut_sentinel  #316 (line in Coconut source)
                path = _coconut_sentinel  #316 (line in Coconut source)
                dependencies = _coconut_sentinel  #316 (line in Coconut source)
                resources = _coconut_sentinel  #316 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("trees" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("dependencies" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("resources" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trees")  #316 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #316 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("dependencies")  #316 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("resources")  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Independent):  #316 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_45, Independent, 'Independent', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_46  #316 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_47  #316 (line in Coconut source)
                    _coconut_match_set_name_dependencies = _coconut_match_temp_48  #316 (line in Coconut source)
                    _coconut_match_set_name_resources = _coconut_match_temp_49  #316 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #316 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50[0]  #316 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_51, NonParallel):  #316 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, NonParallel, 'NonParallel', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                            if _coconut_match_temp_52 is not None:  #316 (line in Coconut source)
                                if not _coconut_match_kwargs:  #316 (line in Coconut source)
                                    _coconut_match_check_5 = True  #316 (line in Coconut source)
            if _coconut_match_check_5:  #316 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #316 (line in Coconut source)
                path = _coconut_match_set_name_path  #316 (line in Coconut source)
                dependencies = _coconut_match_set_name_dependencies  #316 (line in Coconut source)
                resources = _coconut_match_set_name_resources  #316 (line in Coconut source)

                return _coconut_tail_call_of(_plan_in_order)(AllFinish(), trees, path, dependencies, resources)  #317 (line in Coconut source)

        if not _coconut_match_check_5:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #318 (line in Coconut source)
                _coconut_match_set_name_dependency = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_dependencies = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_resources = _coconut_sentinel  #318 (line in Coconut source)
                dependency = _coconut_sentinel  #318 (line in Coconut source)
                trees = _coconut_sentinel  #318 (line in Coconut source)
                path = _coconut_sentinel  #318 (line in Coconut source)
                dependencies = _coconut_sentinel  #318 (line in Coconut source)
                resources = _coconut_sentinel  #318 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("trees" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("dependencies" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("resources" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #318 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trees")  #318 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #318 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("dependencies")  #318 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("resources")  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Dependent):  #318 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_53, Dependent, 'Dependent', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_54  #318 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_55  #318 (line in Coconut source)
                    _coconut_match_set_name_dependencies = _coconut_match_temp_56  #318 (line in Coconut source)
                    _coconut_match_set_name_resources = _coconut_match_temp_57  #318 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #318 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_58[0]  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_5 = True  #318 (line in Coconut source)
            if _coconut_match_check_5:  #318 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #318 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #318 (line in Coconut source)
                path = _coconut_match_set_name_path  #318 (line in Coconut source)
                dependencies = _coconut_match_set_name_dependencies  #318 (line in Coconut source)
                resources = _coconut_match_set_name_resources  #318 (line in Coconut source)

                return _coconut_tail_call_of(_plan_in_order)(dependency, trees, path, dependencies, resources)  #319 (line in Coconut source)



        if _coconut_match_check_5 is False:  #310 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plan_trees:', _coconut_match_args, _coconut_match_kwargs)  #310 (line in Coconut source)




@_coconut_tco  #322 (line in Coconut source)
def _plan_in_order(  #322 (line in Coconut source)
    dependency: DependencyType, trees: _coconut.typing.Sequence[_Planner], path: Path, dependencies: _coconut.typing.Sequence[_Dependency], resources: _coconut.typing.Sequence[_Resource]  #323 (line in Coconut source)
    ) -> IO[_Plan]:  #324 (line in Coconut source)
    """The plan for trees that each depend on the last one before them that has any tests."""  #325 (line in Coconut source)

    @do  #327 (line in Coconut source)
    async def add(so_far: (_coconut.typing.Tuple[_Plan, _coconut.typing.Sequence[_Dependency]]), tree: _Planner) -> IO[(_coconut.typing.Tuple[_Plan, _coconut.typing.Sequence[_Dependency]])]:  #328 (line in Coconut source)
        plan, previous = so_far  #329 (line in Coconut source)
        added = await tree(path, [*previous, *dependencies], resources)  #330 (line in Coconut source)
        return pure((  #331 (line in Coconut source)
            (mappend)(plan, added),  #332 (line in Coconut source)
            [(dependency, _Exactly(test.path, test.status)) for test in added.tests] or previous))  #333 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"_coconut": lambda: _coconut, "_Plan": lambda: _Plan, "_Dependency": lambda: _Dependency, "_Planner": lambda: _Planner, "IO": lambda: IO})  #327 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), foldM(add, (_Plan(), ()), trees))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plan_in_order)  #322 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _make_plan(options: OptionSet, tree: TestTree) -> IO[_Plan]:  #339 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0(  #340 (line in Coconut source)
        lambda *_: IO.__pure__(_Plan()), TreeFold(_plan_test, _plan_group, _plan_resource, _plan_after), options, tree)  #341 (line in Coconut source)
        )((), (), ())  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_plan)  #339 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    _Resolved = _coconut.TypeAliasType("_Resolved", '(_coconut.typing.Tuple[DependencyType, Path, TVar[T.Any]])')  # type: _coconut.typing.TypeAlias  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    _Resolved = _coconut_type_alias('_Resolved', '(_coconut.typing.Tuple[DependencyType, Path, TVar[T.Any]])', _coconut.globals())  #345 (line in Coconut source)



if TYPE_CHECKING:  #348 (line in Coconut source)
    def _resolve(tests: _coconut.typing.Sequence[_Test], dependency: _Dependency) -> T.List[_Resolved]:  #348 (line in Coconut source)
        """The tests that a dependency is on."""  #348 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #348 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(tests: _coconut.typing.Sequence[_Test], dependency: _Dependency) -> None:  #348 (line in Coconut source)
        if _coconut.isinstance(dependency, _coconut.tuple) and _coconut.len(dependency) == 2:  #348 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = dependency[1]  #348 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _Exactly) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _Matching):  #348 (line in Coconut source)
                pass  #348 (line in Coconut source)
            else:  #348 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #348 (line in Coconut source)
        else:  #348 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(dependency, dependency if not _coconut.isinstance(dependency, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #348 (line in Coconut source)

else:  #348 (line in Coconut source)
    @_coconut_match_params('2 tests, dependency', {"tests": '_coconut.typing.Sequence[_Test]', "dependency": '_Dependency', "return": 'T.List[_Resolved]'})  #348 (line in Coconut source)
    def _resolve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)
        """The tests that a dependency is on."""  #348 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #348 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #348 (line in Coconut source)

        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #348 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
        if not _coconut_match_check_6:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #351 (line in Coconut source)
                kind = _coconut_sentinel  #351 (line in Coconut source)
                path = _coconut_sentinel  #351 (line in Coconut source)
                status = _coconut_sentinel  #351 (line in Coconut source)
            if _coconut_match_args_len == 2:  #351 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #351 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2):  #351 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_59[0]  #351 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59[1]  #351 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, _Exactly):  #351 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is _Exactly and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, _Exactly, '_Exactly', 2)  #351 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #351 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_61[0]  #351 (line in Coconut source)
                            _coconut_match_set_name_status = _coconut_match_temp_61[1]  #351 (line in Coconut source)
                            if not _coconut_match_kwargs:  #351 (line in Coconut source)
                                _coconut_match_check_6 = True  #351 (line in Coconut source)
            if _coconut_match_check_6:  #351 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #351 (line in Coconut source)
                path = _coconut_match_set_name_path  #351 (line in Coconut source)
                status = _coconut_match_set_name_status  #351 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #351 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _resolve:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)

                return [(kind, path, status),]  #351 (line in Coconut source)

        if not _coconut_match_check_6:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #352 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_sentinel  #352 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #352 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #352 (line in Coconut source)
                tests = _coconut_sentinel  #352 (line in Coconut source)
                kind = _coconut_sentinel  #352 (line in Coconut source)
                pattern = _coconut_sentinel  #352 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tests" not in _coconut_match_kwargs):  #352 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_match_args[0]  #352 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #352 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_62) == 2):  #352 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_62[0]  #352 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62[1]  #352 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, _Matching):  #352 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is _Matching and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, _Matching, '_Matching', 1)  #352 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #352 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_64[0]  #352 (line in Coconut source)
                            if not _coconut_match_kwargs:  #352 (line in Coconut source)
                                _coconut_match_check_6 = True  #352 (line in Coconut source)
            if _coconut_match_check_6:  #352 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #352 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #352 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #352 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)):  #352 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _resolve:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #352 (line in Coconut source)

                return [(kind, test.path, test.status) for test in tests if exprMatches(pattern, test.path)]  #353 (line in Coconut source)



        if _coconut_match_check_6 is False:  #348 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resolve:', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)




class _Action(_coconut.typing.NamedTuple("_Action", [("status", 'STM[_Readiness]'), ("run", '_coconut.typing.Callable[[_Restore], IO[Unit]]'), ("skip", 'STM[Unit]')])):  #356 (line in Coconut source)
    """A test that's waiting to run."""  #357 (line in Coconut source)


    __slots__ = ()  #356 (line in Coconut source)
    _coconut_is_data = True  #356 (line in Coconut source)
    __match_args__ = ('status', 'run', 'skip')  #356 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #356 (line in Coconut source)
    def __eq__(self, other):  #356 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #356 (line in Coconut source)
    def __hash__(self):  #356 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #356 (line in Coconut source)
    if not TYPE_CHECKING:  #356 (line in Coconut source)
        status: STM[_Readiness]  #356 (line in Coconut source)
        run: _coconut.typing.Callable[[_Restore], IO[Unit]]  #356 (line in Coconut source)
        skip: STM[Unit]  #356 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #356 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #356 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #356 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #356 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #356 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, run, skip,) = _coconut.data_field_getters(3)  #356 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #356 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'run', 'skip'))  #356 (line in Coconut source)

class _coconut_union__Readiness(_coconut.union_base):  #360 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ready], _coconut.typing.Type[_Skip], _coconut.typing.Type[_Wait]], ...]]'  #360 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Readiness]]'  #360 (line in Coconut source)
    else:  #360 (line in Coconut source)
        _coconut_union_variants = ('_Ready', '_Skip', '_Wait')  #360 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Readiness'))(_coconut_union__Readiness)  #360 (line in Coconut source)
class _Ready(_coconut_union__Readiness, _coconut.collections.namedtuple("_Ready", ()), _coconut.union_variant):  #361 (line in Coconut source)
    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ()  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)

class _Skip(_coconut_union__Readiness, _coconut.collections.namedtuple("_Skip", ()), _coconut.union_variant):  #362 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ()  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)

class _Wait(_coconut_union__Readiness, _coconut.collections.namedtuple("_Wait", ()), _coconut.union_variant):  #363 (line in Coconut source)
    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ()  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)



if TYPE_CHECKING:  #360 (line in Coconut source)
    _Readiness = _Ready | _Skip | _Wait  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    _coconut_union__Readiness.__union_variants__ = (_Ready, _Skip, _Wait)  #360 (line in Coconut source)
    _coconut_union__Readiness.__union__ = _coconut_union__Readiness  #360 (line in Coconut source)
    _Readiness = _coconut_union__Readiness  #360 (line in Coconut source)

@do  #366 (line in Coconut source)
async def _readiness(dependencies: _coconut.typing.Sequence[_Resolved]) -> STM[_Readiness]:  #367 (line in Coconut source)
    """Whether a test can run, given what it depends on."""  #368 (line in Coconut source)
    if TYPE_CHECKING:  #369 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(readTVar(status)) for [_coconut_wildcard, _coconut_wildcard, status] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #369 (line in Coconut source)
    else:  #369 (line in Coconut source)
        @_coconut_tco  #369 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #369 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)
            _coconut_match_check_7 = False  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #369 (line in Coconut source)
                status = _coconut_sentinel  #369 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #369 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 3):  #369 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_65[2]  #369 (line in Coconut source)
                    if not _coconut_match_kwargs:  #369 (line in Coconut source)
                        _coconut_match_check_7 = True  #369 (line in Coconut source)
            if _coconut_match_check_7:  #369 (line in Coconut source)
                status = _coconut_match_set_name_status  #369 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #369 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'statuses: Status[] = await mapM((def ((_, _, status)) => readTVar(status)), dependencies)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #369 (line in Coconut source)
            if _coconut_match_check_7 is False:  #369 (line in Coconut source)
                raise _coconut_FunctionMatchError('statuses: Status[] = await mapM((def ((_, _, status)) => readTVar(status)), dependencies)', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)
            return _coconut_tail_call_of(readTVar)(status)  #369 (line in Coconut source)

    statuses: _coconut.typing.Sequence[Status] = await mapM((((lambda _coconut_lambda_arg_0: ([(readTVar(status)) for [_coconut_wildcard, _coconut_wildcard, status] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), dependencies)  #369 (line in Coconut source)
    return pure(next((  #370 (line in Coconut source)
            state  #372 (line in Coconut source)
            for (kind, _, _), status in zip(dependencies, statuses)  #373 (line in Coconut source)
            for state in [_effect(kind, status),] if  #374 (line in Coconut source)
            not (isinstance)(state, _Ready)),  #375 (line in Coconut source)
        _Ready()))  #377 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_readiness)  #366 (line in Coconut source)


if TYPE_CHECKING:  #381 (line in Coconut source)
    def _effect(kind: DependencyType, status: Status) -> _Readiness:  #381 (line in Coconut source)
        """What a dependency means for a test."""  #381 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #381 (line in Coconut source)
else:  #381 (line in Coconut source)
    @_coconut_match_params('2 kind, status', {"kind": 'DependencyType', "status": 'Status', "return": '_Readiness'})  #381 (line in Coconut source)
    def _effect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)
        """What a dependency means for a test."""  #381 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #381 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

        if TYPE_CHECKING:  #381 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #381 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
        if not _coconut_match_check_8:  #384 (line in Coconut source)
            if _coconut_match_args_len == 2:  #384 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #384 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_66, AllFinish)) and (_coconut.isinstance(_coconut_match_temp_67, Done)):  #384 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_66, AllFinish, 'AllFinish', 0)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Done and _coconut.len(_coconut_match_temp_67) == 1 else _coconut_match_data_fields(_coconut_match_temp_67, Done, 'Done', 1)  #384 (line in Coconut source)
                    if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_69 is not None):  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_8 = True  #384 (line in Coconut source)
            if _coconut_match_check_8:  #384 (line in Coconut source)

                return _Ready()  #384 (line in Coconut source)

        if not _coconut_match_check_8:  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #385 (line in Coconut source)
                result = _coconut_sentinel  #385 (line in Coconut source)
            if _coconut_match_args_len == 2:  #385 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Done):  #385 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is Done and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, Done, 'Done', 1)  #385 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_71[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_8 = True  #385 (line in Coconut source)
            if _coconut_match_check_8:  #385 (line in Coconut source)
                result = _coconut_match_set_name_result  #385 (line in Coconut source)

                return _Ready() if resultSuccessful(result) else _Skip()  #385 (line in Coconut source)

        if not _coconut_match_check_8:  #386 (line in Coconut source)
            if TYPE_CHECKING:  #386 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #386 (line in Coconut source)
            if _coconut_match_args_len == 2:  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_8 = True  #386 (line in Coconut source)
            if _coconut_match_check_8:  #386 (line in Coconut source)

                return _Wait()  #386 (line in Coconut source)



        if _coconut_match_check_8 is False:  #381 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _effect:', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)




_skipped = Done(Result(Failure(TestDepFailed()), "", "SKIP"))  #389 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _actions(tests: _coconut.typing.Sequence[_Test]) -> IO[T.List[_Action]]:  #392 (line in Coconut source)
    """The tests as actions, unless they depend on each other in circles."""  #393 (line in Coconut source)
    resolved = [[r for d in test.dependencies for r in _resolve(tests, d)] for test in tests]  #394 (line in Coconut source)
    components = stronglyConnComp(  #395 (line in Coconut source)
        [(test.path, test.path, [path for _, path, _ in found]) for test, found in zip(tests, resolved)]  #396 (line in Coconut source)
        ) if any(((isinstance)(d[1], _Matching) for test in tests for d in test.dependencies)) else []  #397 (line in Coconut source)
    cycles = [c.vertices for c in components if (isinstance)(c, CyclicSCC)]  #398 (line in Coconut source)
    if cycles:  #399 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(DependencyLoop(cycles))  #399 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)([  #399 (line in Coconut source)
        _Action(_readiness(found), test.run, writeTVar(test.status, _skipped)) for test, found in zip(tests, resolved)])  #400 (line in Coconut source)


# Running them all:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_actions)  #392 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _next_action(waiting: TVar[_coconut.typing.Sequence[_Action]]) -> STM[Maybe[_Action]]:  #407 (line in Coconut source)
    """
    Takes the first test that's ready, and skips those before it that never
    will be, for Nothing if there are no more tests.
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(waiting), _coconut_partial(_search, waiting, ()))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_action)  #407 (line in Coconut source)


if TYPE_CHECKING:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    def _search(waiting: TVar[_coconut.typing.Sequence[_Action]], passed: _coconut.typing.Sequence[_Action], rest: _coconut.typing.Sequence[_Action]) -> STM[T.Any]:  #415 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #415 (line in Coconut source)
else:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    @_coconut_match_params('3 waiting, passed, rest', {"waiting": 'TVar[_coconut.typing.Sequence[_Action]]', "passed": '_coconut.typing.Sequence[_Action]', "rest": '_coconut.typing.Sequence[_Action]', "return": 'STM[T.Any]'})  #416 (line in Coconut source)
    def _search(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #415 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #415 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
        if not _coconut_match_check_9:  #417 (line in Coconut source)
            if TYPE_CHECKING:  #417 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #417 (line in Coconut source)
                waiting = _coconut_sentinel  #417 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("waiting" not in _coconut_match_kwargs):  #417 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #417 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #417 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2]  #417 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_72) == 0) and ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) == 0):  #417 (line in Coconut source)
                    if not _coconut_match_kwargs:  #417 (line in Coconut source)
                        _coconut_match_check_9 = True  #417 (line in Coconut source)
            if _coconut_match_check_9:  #417 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #417 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #417 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _search:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(waiting, ()), pure(nothing))  #417 (line in Coconut source)

        if not _coconut_match_check_9:  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #418 (line in Coconut source)
            if _coconut_match_args_len == 3:  #418 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2]  #418 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 0):  #418 (line in Coconut source)
                    if not _coconut_match_kwargs:  #418 (line in Coconut source)
                        _coconut_match_check_9 = True  #418 (line in Coconut source)
            if _coconut_match_check_9:  #418 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #418 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _search:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #418 (line in Coconut source)

                return retry  #418 (line in Coconut source)

        if not _coconut_match_check_9:  #419 (line in Coconut source)
            if TYPE_CHECKING:  #419 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #419 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #419 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_sentinel  #419 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #419 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #419 (line in Coconut source)
                waiting = _coconut_sentinel  #419 (line in Coconut source)
                passed = _coconut_sentinel  #419 (line in Coconut source)
                action = _coconut_sentinel  #419 (line in Coconut source)
                rest = _coconut_sentinel  #419 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable)):  #419 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_args[0]  #419 (line in Coconut source)
                    _coconut_match_set_name_passed = _coconut_match_args[1]  #419 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.list(_coconut_match_args[2])  #419 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_75) >= 1:  #419 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_75[0]  #419 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75[1:]  #419 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_76  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_9 = True  #419 (line in Coconut source)
            if _coconut_match_check_9:  #419 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #419 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #419 (line in Coconut source)
                action = _coconut_match_set_name_action  #419 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #419 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #419 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _search:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #419 (line in Coconut source)

                return _coconut_tail_call_of((bind))(action.status, _coconut_partial(_take, waiting, passed, action, rest))  #419 (line in Coconut source)



        if _coconut_match_check_9 is False:  #415 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _search:', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)




if TYPE_CHECKING:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    def _take(waiting: TVar[_coconut.typing.Sequence[_Action]], passed: _coconut.typing.Sequence[_Action], action: _Action, rest: _coconut.typing.Sequence[_Action], state: _Readiness) -> STM[T.Any]:  #422 (line in Coconut source)
        """What to do with a test, or else those after it."""  #422 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #422 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(waiting: TVar[_coconut.typing.Sequence[_Action]], passed: _coconut.typing.Sequence[_Action], action: _Action, rest: _coconut.typing.Sequence[_Action], state: _Readiness) -> None:  #422 (line in Coconut source)
        if _coconut.isinstance(state, _Ready) or _coconut.isinstance(state, _Skip) or _coconut.isinstance(state, _Wait):  #422 (line in Coconut source)
            pass  #422 (line in Coconut source)
        else:  #422 (line in Coconut source)
            _coconut.match_must_be_total(state)  #422 (line in Coconut source)

else:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    @_coconut_match_params('5 waiting, passed, action, rest, state', {"waiting": 'TVar[_coconut.typing.Sequence[_Action]]', "passed": '_coconut.typing.Sequence[_Action]', "action": '_Action', "rest": '_coconut.typing.Sequence[_Action]', "state": '_Readiness', "return": 'STM[T.Any]'})  #423 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
        """What to do with a test, or else those after it."""  #422 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #422 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        if not _coconut_match_check_10:  #427 (line in Coconut source)
            if TYPE_CHECKING:  #427 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #427 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_sentinel  #427 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #427 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #427 (line in Coconut source)
                waiting = _coconut_sentinel  #427 (line in Coconut source)
                passed = _coconut_sentinel  #427 (line in Coconut source)
                action = _coconut_sentinel  #427 (line in Coconut source)
                rest = _coconut_sentinel  #427 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #427 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_match_args[1]  #427 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[2]  #427 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_args[3]  #427 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[4]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, _Ready):  #427 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is _Ready and _coconut.len(_coconut_match_temp_77) == 0 else _coconut_match_data_fields(_coconut_match_temp_77, _Ready, '_Ready', 0)  #427 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_10 = True  #427 (line in Coconut source)
            if _coconut_match_check_10:  #427 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #427 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #427 (line in Coconut source)
                action = _coconut_match_set_name_action  #427 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #427 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(waiting, (*passed, *rest)), pure(Just(action)))  #428 (line in Coconut source)

        if not _coconut_match_check_10:  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #429 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #429 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_sentinel  #429 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #429 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #429 (line in Coconut source)
                waiting = _coconut_sentinel  #429 (line in Coconut source)
                passed = _coconut_sentinel  #429 (line in Coconut source)
                action = _coconut_sentinel  #429 (line in Coconut source)
                rest = _coconut_sentinel  #429 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs):  #429 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #429 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_match_args[1]  #429 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[2]  #429 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_args[3]  #429 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[4]  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, _Skip):  #429 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is _Skip and _coconut.len(_coconut_match_temp_79) == 0 else _coconut_match_data_fields(_coconut_match_temp_79, _Skip, '_Skip', 0)  #429 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #429 (line in Coconut source)
                        if not _coconut_match_kwargs:  #429 (line in Coconut source)
                            _coconut_match_check_10 = True  #429 (line in Coconut source)
            if _coconut_match_check_10:  #429 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #429 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #429 (line in Coconut source)
                action = _coconut_match_set_name_action  #429 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #429 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(action.skip, _search(waiting, passed, rest))  #429 (line in Coconut source)

        if not _coconut_match_check_10:  #430 (line in Coconut source)
            if TYPE_CHECKING:  #430 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #430 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #430 (line in Coconut source)
                waiting = _coconut_sentinel  #430 (line in Coconut source)
                passed = _coconut_sentinel  #430 (line in Coconut source)
                action = _coconut_sentinel  #430 (line in Coconut source)
                rest = _coconut_sentinel  #430 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("waiting" not in _coconut_match_kwargs) and ("passed" not in _coconut_match_kwargs) and ("action" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_set_name_passed = _coconut_match_args[1]  #430 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[2]  #430 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_args[3]  #430 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[4]  #430 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, _Wait):  #430 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is _Wait and _coconut.len(_coconut_match_temp_81) == 0 else _coconut_match_data_fields(_coconut_match_temp_81, _Wait, '_Wait', 0)  #430 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #430 (line in Coconut source)
                        if not _coconut_match_kwargs:  #430 (line in Coconut source)
                            _coconut_match_check_10 = True  #430 (line in Coconut source)
            if _coconut_match_check_10:  #430 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #430 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #430 (line in Coconut source)
                action = _coconut_match_set_name_action  #430 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #430 (line in Coconut source)

                return _coconut_tail_call_of(_search)(waiting, (*passed, action), rest)  #430 (line in Coconut source)



        if _coconut_match_check_10 is False:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take:', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)




@_coconut_tco  #433 (line in Coconut source)
def _work(waiting: TVar[_coconut.typing.Sequence[_Action]]) -> IO[Unit]:  #433 (line in Coconut source)
    """Runs tests until there are no more."""  #434 (line in Coconut source)
    return _coconut_tail_call_of((bind))(patiently(atomically(_next_action(waiting))), _coconut_lambda_partial(maybe,  #435 (line in Coconut source)
        pure(()), lambda action: (bind)(mask(lambda restore: action.run(restore)), (lambda _: _work(waiting)))))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work)  #433 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def applyTopLevelPlusTestOptions(options: OptionSet, tree: TestTree) -> (_coconut.typing.Tuple[OptionSet, TestTree]):  #440 (line in Coconut source)
    """
    applyTopLevelPlusTestOptions :: OptionSet -> TestTree -> (OptionSet, TestTree)
    -- applies the options at the top of a tree
    """  #444 (line in Coconut source)
    while True:  #440 (line in Coconut source)
        _coconut_case_match_to_2 = tree  #444 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_match_set_name_change = _coconut_sentinel  #446 (line in Coconut source)
            _coconut_match_set_name_inside = _coconut_sentinel  #446 (line in Coconut source)
            change = _coconut_sentinel  #446 (line in Coconut source)
            inside = _coconut_sentinel  #446 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, PlusTestOptions):  #446 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_match_fields(_coconut_case_match_to_2, PlusTestOptions, 'PlusTestOptions', 2)  # type: _coconut_matched_fields  #446 (line in Coconut source)
            if _coconut_match_temp_83 is not None:  #446 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_83[0]  #446 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_83[1]  #446 (line in Coconut source)
                _coconut_case_match_check_2 = True  #446 (line in Coconut source)
        if _coconut_case_match_check_2:  #446 (line in Coconut source)
            change = _coconut_match_set_name_change  #446 (line in Coconut source)
            inside = _coconut_match_set_name_inside  #446 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #446 (line in Coconut source)
            try:  #446 (line in Coconut source)
                _coconut_tre_check_0 = applyTopLevelPlusTestOptions is _coconut_recursive_func_0  #446 (line in Coconut source)
            except _coconut.NameError:  #446 (line in Coconut source)
                _coconut_tre_check_0 = False  #446 (line in Coconut source)
            if _coconut_tre_check_0:  #446 (line in Coconut source)
                (options, tree,) = (change(options), inside,)  #446 (line in Coconut source)
                continue  #446 (line in Coconut source)
            else:  #446 (line in Coconut source)
                return _coconut_tail_call_of(applyTopLevelPlusTestOptions)(change(options), inside)  #446 (line in Coconut source)

        if TYPE_CHECKING:  #447 (line in Coconut source)
            try: assert not _coconut.isinstance(tree, _coconut.unhandled_data_type(PlusTestOptions, 2)[0] or PlusTestOptions)  #447 (line in Coconut source)
            finally: pass  #447 (line in Coconut source)
        return (options, tree)  #447 (line in Coconut source)
        return None  #440 (line in Coconut source)


_coconut_recursive_func_0 = applyTopLevelPlusTestOptions  #440 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyTopLevelPlusTestOptions)  #440 (line in Coconut source)


@do  #450 (line in Coconut source)
async def launchTestTree(options: OptionSet, tree: TestTree, watch: _coconut.typing.Callable[[StatusMap], IO[_coconut.typing.Callable[[Time], IO[T.Any]]]]) -> IO[T.Any]:  #451 (line in Coconut source)
    """
    launchTestTree :: OptionSet -> TestTree -> (StatusMap -> IO (Time -> IO a)) -> IO a
    -- runs the tests in other threads while watch, given their statuses,
    --  reports them, and then calls what it gives with the time they took.
    --  When watch is over, any tests that are still running are stopped
    """  #457 (line in Coconut source)
    used_options, used_tree = applyTopLevelPlusTestOptions(options, tree)  #458 (line in Coconut source)
    plan = await _make_plan(used_options, used_tree)  #459 (line in Coconut source)
    actions = await _actions(plan.tests)  #460 (line in Coconut source)
    waiting = await newTVarIO(T.cast(T.Any, tuple(actions)))  #461 (line in Coconut source)
    threads = lookupOption(NumThreads, used_options).getNumThreads  #462 (line in Coconut source)

    @do  #464 (line in Coconut source)
    async def clean_up(workers: _coconut.typing.Sequence[T.Any], restore: _Restore) -> IO[Unit]:  #465 (line in Coconut source)
        await atomically(writeTVar(waiting, ()))  #466 (line in Coconut source)
        await mapM_(cancel, workers)  #467 (line in Coconut source)
        await mapM_(_coconut_partial(_destroy, restore), plan.resources)  #468 (line in Coconut source)
        return restore(patiently(atomically(mapM_(  #469 (line in Coconut source)
            lambda resource: (bind)(readTVar(resource.state), (lambda state: check(not _is_alive(state)))), plan.resources))))  #470 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clean_up, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "_Restore": lambda: _Restore, "IO": lambda: IO, "Unit": lambda: Unit})  #464 (line in Coconut source)


    @do  #473 (line in Coconut source)
    async def running(restore: _Restore) -> IO[T.Any]:  #474 (line in Coconut source)
        workers = await mapM(lambda _: async_(restore(_work(waiting))), range(min(threads, len(actions))))  #475 (line in Coconut source)
        statuses = {i: test.status for i, test in enumerate(plan.tests)}  #476 (line in Coconut source)
        finish = await ((onException)(restore(watch(statuses)), clean_up(workers, restore)))  #477 (line in Coconut source)
        await clean_up(workers, restore)  #478 (line in Coconut source)
        return pure(finish)  #479 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(running, None, lambda: {"_Restore": lambda: _Restore, "IO": lambda: IO, "T": lambda: T})  #473 (line in Coconut source)


    time, finish = await timed(mask(running))  #481 (line in Coconut source)
    return finish(time)  #482 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(launchTestTree)  #450 (line in Coconut source)


__all__ = [  #485 (line in Coconut source)
    "Status",  #486 (line in Coconut source)
    "NotStarted",  #487 (line in Coconut source)
    "Executing",  #488 (line in Coconut source)
    "Done",  #489 (line in Coconut source)
    "StatusMap",  #490 (line in Coconut source)
    "patiently",  #491 (line in Coconut source)
    "timed",  #492 (line in Coconut source)
    "getTime",  #493 (line in Coconut source)
    "DependencyLoop",  #494 (line in Coconut source)
    "DependencyException",  #495 (line in Coconut source)
    "applyTopLevelPlusTestOptions",  #496 (line in Coconut source)
    "launchTestTree"]  #497 (line in Coconut source)
