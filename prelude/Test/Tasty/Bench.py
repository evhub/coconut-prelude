#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc42b3486

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../prelude-source/Test/Tasty/Bench.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Bench (the tasty-bench package): benchmarks, as tests for tasty.

    def fibo(n: int) -> int = n if n < 2 else fibo(n - 1) + fibo(n - 2)

    main = defaultMain([
        bgroup("fibonacci", [
            bench("tenth", nf(fibo, 10)),
            bcompare("tenth", bench("twentieth", nf(fibo, 20))),
        ]),
    ])

prints something like

    All
      fibonacci
        tenth:     OK
          9.52 μs ± 410 ns
        twentieth: OK
          1.21 ms ±  63 μs, 127.10x

Each is run for more and more iterations until the time is known to within 5%
(--stdev changes that), or until its --timeout. --csv saves the results, --svg
draws them, and --baseline compares them with some that were saved, failing if
any are slower by more than --fail-if-slower percent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #28 (line in Coconut source)
import collections  #29 (line in Coconut source)
import gc as _gc  #30 (line in Coconut source)
import itertools as _it  #31 (line in Coconut source)
import math as _math  #32 (line in Coconut source)
import time as _time  #33 (line in Coconut source)
from html import escape as _escape  #34 (line in Coconut source)

from prelude.base.classes import fmap  #36 (line in Coconut source)
from prelude.base.classes import bind  #36 (line in Coconut source)
from prelude.base.classes import pure  #36 (line in Coconut source)
from prelude.base.classes import seqM  #36 (line in Coconut source)
from prelude.base.do_notation import do  #37 (line in Coconut source)
from prelude.base.io import IO  #38 (line in Coconut source)
from prelude.base.io import readFile  #38 (line in Coconut source)
from prelude.base.io import writeFile  #38 (line in Coconut source)
from prelude.base.show import show  #39 (line in Coconut source)
from prelude.base.types import Just  #40 (line in Coconut source)
from prelude.base.types import Maybe  #40 (line in Coconut source)
from prelude.base.types import Nothing  #40 (line in Coconut source)
from prelude.base.types import Unit  #40 (line in Coconut source)
from prelude.base.types import either  #40 (line in Coconut source)
from prelude.base.types import error  #40 (line in Coconut source)
from prelude.base.types import maybe  #40 (line in Coconut source)
from prelude.base.types import nothing  #40 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #41 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #42 (line in Coconut source)
from prelude.Control.DeepSeq import force  #43 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #43 (line in Coconut source)
from prelude.Control.Monad import mapM  #44 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #44 (line in Coconut source)
from prelude.Data.Csv import HasHeader  #45 (line in Coconut source)
from prelude.Data.Csv import decode as _decode_csv  #45 (line in Coconut source)
from prelude.Data.Csv import encode as _encode_csv  #45 (line in Coconut source)
from prelude.System.Exit import exitFailure  #46 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #46 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #47 (line in Coconut source)
from prelude.System.IO import stderr  #47 (line in Coconut source)
from prelude.Test.Tasty import withResource  #48 (line in Coconut source)
from prelude.Test.Tasty.CmdLine import parseOptions  #49 (line in Coconut source)
from prelude.Test.Tasty.Core import After  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import AllSucceed  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import AskOptions  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import PlusTestOptions  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import SingleTest  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import TestGroup  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import WithResource  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import after_  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import trivialFold  #50 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Ingredient  #54 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Reporter  #54 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import TestReporter  #54 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import composeReporters  #54 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import ingredientOptions  #54 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import tryIngredients  #54 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ConsoleReporter import MinDurationToReport  #57 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ConsoleReporter import consoleTestReporter  #57 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import listingTests  #58 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import testsNames  #58 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #59 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #59 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #59 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #59 (line in Coconut source)
from prelude.Test.Tasty.Options import setOption  #59 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NoTimeout  #60 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #60 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import Timeout  #60 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #60 (line in Coconut source)
from prelude.Test.Tasty.Patterns import exprMatches  #61 (line in Coconut source)
from prelude.Test.Tasty.Patterns import parseExpr  #61 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NF  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Path  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Sub  #62 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #63 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #63 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #63 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #63 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #63 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #63 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #63 (line in Coconut source)
from prelude.Test.Tasty.Run import Done  #64 (line in Coconut source)
from prelude.Test.Tasty.Run import NotStarted  #64 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #64 (line in Coconut source)
from prelude.Text.Read import readMaybe  #65 (line in Coconut source)
from prelude.util import deriving  #66 (line in Coconut source)


#: a TestTree, with a Benchmarkable at each of its leaves
if TYPE_CHECKING:  #70 (line in Coconut source)
    Benchmark: _coconut.typing.TypeAlias = 'TestTree'  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    Benchmark = _coconut_type_alias('Benchmark', 'TestTree', _coconut.globals())  #70 (line in Coconut source)



# Options:


@_coconut_tco  #76 (line in Coconut source)
def _percents(text: str) -> Maybe[float]:  #76 (line in Coconut source)
    """A positive number of percents, as a fraction."""  #77 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readMaybe(text, float), (lambda x: Just(x / 100) if x > 0 else nothing))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percents)  #76 (line in Coconut source)


class RelStDev(_coconut.typing.NamedTuple("RelStDev", [("relStDev", 'float')]), IsOption):  #81 (line in Coconut source)
    """
    newtype RelStDev = RelStDev Double
    -- how exact a time has to be: the standard deviation, relative to it. If
    --  it's infinite, benchmarks are only run once
    """  #86 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('relStDev',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        relStDev: float  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (relStDev,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    __optionName__ = "stdev"  #87 (line in Coconut source)
    __optionHelp__ = (  #88 (line in Coconut source)
        "Target relative standard deviation of measurements in percents (5 by default). Large values correspond to"  #89 (line in Coconut source)
        + " fast and loose benchmarks, and small ones to long and precise. If it takes far too long, consider setting"  #90 (line in Coconut source)
        + " --timeout, which will interrupt benchmarks, potentially before reaching the target deviation.")  #91 (line in Coconut source)

    @staticmethod  #94 (line in Coconut source)
    def __defaultValue__() -> RelStDev:  #95 (line in Coconut source)
        return RelStDev(0.05)  #95 (line in Coconut source)


    @staticmethod  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[RelStDev]:  #98 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(RelStDev, _percents(text))  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('relStDev',))  #98 (line in Coconut source)

class FailIfSlower(_coconut.typing.NamedTuple("FailIfSlower", [("bound", 'float')]), IsOption):  #101 (line in Coconut source)
    """
    newtype FailIfSlower = FailIfSlower Double
    -- how much slower than the baseline a benchmark can be
    """  #105 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('bound',)  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        bound: float  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bound,) = _coconut.data_field_getters(1)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    __optionName__ = "fail-if-slower"  #106 (line in Coconut source)
    __optionHelp__ = (  #107 (line in Coconut source)
        "Upper bound of acceptable slow down in percents. If a benchmark is unacceptably slower than baseline"  #108 (line in Coconut source)
        + " (see --baseline), it will be reported as failed.")  #109 (line in Coconut source)

    @staticmethod  #112 (line in Coconut source)
    def __defaultValue__() -> FailIfSlower:  #113 (line in Coconut source)
        return FailIfSlower(_math.inf)  #113 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[FailIfSlower]:  #116 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(FailIfSlower, _percents(text))  #116 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bound',))  #116 (line in Coconut source)

class FailIfFaster(_coconut.typing.NamedTuple("FailIfFaster", [("bound", 'float')]), IsOption):  #119 (line in Coconut source)
    """
    newtype FailIfFaster = FailIfFaster Double
    -- how much faster than the baseline a benchmark can be
    """  #123 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('bound',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        bound: float  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bound,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    __optionName__ = "fail-if-faster"  #124 (line in Coconut source)
    __optionHelp__ = (  #125 (line in Coconut source)
        "Upper bound of acceptable speed up in percents. If a benchmark is unacceptably faster than baseline"  #126 (line in Coconut source)
        + " (see --baseline), it will be reported as failed.")  #127 (line in Coconut source)

    @staticmethod  #130 (line in Coconut source)
    def __defaultValue__() -> FailIfFaster:  #131 (line in Coconut source)
        return FailIfFaster(_math.inf)  #131 (line in Coconut source)


    @staticmethod  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[FailIfFaster]:  #134 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(FailIfFaster, _percents(text))  #134 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bound',))  #134 (line in Coconut source)

class _coconut_union_TimeMode(_coconut.union_base, IsOption):  #137 (line in Coconut source)
    """
    data TimeMode = CpuTime | WallTime
    -- which clock to use
    """  #141 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CpuTime], _coconut.typing.Type[WallTime]], ...]]'  #137 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TimeMode]]'  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        _coconut_union_variants = ('CpuTime', 'WallTime')  #137 (line in Coconut source)
    __optionName__ = "time-mode"  #146 (line in Coconut source)
    __optionHelp__ = 'Whether to measure CPU time ("cpu") or wall-clock time ("wall") (default: cpu)'  #147 (line in Coconut source)

    @staticmethod  #149 (line in Coconut source)
    def __defaultValue__() -> TimeMode:  #150 (line in Coconut source)
        return CpuTime()  #150 (line in Coconut source)


    @staticmethod  #152 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[TimeMode]:  #153 (line in Coconut source)
        if text == "cpu":  #154 (line in Coconut source)
            return _coconut_tail_call_of(Just)(CpuTime())  #154 (line in Coconut source)
        if text == "wall":  #154 (line in Coconut source)
            return _coconut_tail_call_of(Just)(WallTime())  #154 (line in Coconut source)
        return nothing  #154 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #137 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TimeMode'))(_coconut_union_TimeMode)  #137 (line in Coconut source)
class CpuTime(_coconut_union_TimeMode, _coconut.collections.namedtuple("CpuTime", ()), _coconut.union_variant, IsOption):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ()  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

class WallTime(_coconut_union_TimeMode, _coconut.collections.namedtuple("WallTime", ()), _coconut.union_variant, IsOption):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ()  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    TimeMode = CpuTime | WallTime  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    _coconut_union_TimeMode.__union_variants__ = (CpuTime, WallTime)  #137 (line in Coconut source)
    _coconut_union_TimeMode.__union__ = _coconut_union_TimeMode  #137 (line in Coconut source)
    TimeMode = _coconut_union_TimeMode  #137 (line in Coconut source)

class CsvPath(_coconut.typing.NamedTuple("CsvPath", [("path", 'Maybe[str]')]), IsOption):  #157 (line in Coconut source)
    """
    newtype CsvPath = CsvPath FilePath
    -- the option is a Maybe CsvPath in Haskell
    """  #161 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('path',)  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        path: Maybe[str]  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    __optionName__ = "csv"  #162 (line in Coconut source)
    __optionHelp__ = "File to write results in CSV format"  #163 (line in Coconut source)

    @staticmethod  #165 (line in Coconut source)
    def __defaultValue__() -> CsvPath:  #166 (line in Coconut source)
        return CsvPath(nothing)  #166 (line in Coconut source)


    @staticmethod  #168 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[CsvPath]:  #169 (line in Coconut source)
        return _coconut_tail_call_of(Just)(CsvPath(Just(text)))  #169 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #169 (line in Coconut source)

class SvgPath(_coconut.typing.NamedTuple("SvgPath", [("path", 'Maybe[str]')]), IsOption):  #172 (line in Coconut source)
    """
    newtype SvgPath = SvgPath FilePath
    """  #175 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('path',)  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        path: Maybe[str]  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    __optionName__ = "svg"  #176 (line in Coconut source)
    __optionHelp__ = "File to plot results in SVG format"  #177 (line in Coconut source)

    @staticmethod  #179 (line in Coconut source)
    def __defaultValue__() -> SvgPath:  #180 (line in Coconut source)
        return SvgPath(nothing)  #180 (line in Coconut source)


    @staticmethod  #182 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[SvgPath]:  #183 (line in Coconut source)
        return _coconut_tail_call_of(Just)(SvgPath(Just(text)))  #183 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #183 (line in Coconut source)

class BaselinePath(_coconut.typing.NamedTuple("BaselinePath", [("path", 'Maybe[str]')]), IsOption):  #186 (line in Coconut source)
    """
    newtype BaselinePath = BaselinePath FilePath
    """  #189 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('path',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        path: Maybe[str]  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
    __optionName__ = "baseline"  #190 (line in Coconut source)
    __optionHelp__ = "File with baseline results in CSV format to compare against"  #191 (line in Coconut source)

    @staticmethod  #193 (line in Coconut source)
    def __defaultValue__() -> BaselinePath:  #194 (line in Coconut source)
        return BaselinePath(nothing)  #194 (line in Coconut source)


    @staticmethod  #196 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[BaselinePath]:  #197 (line in Coconut source)
        return _coconut_tail_call_of(Just)(BaselinePath(Just(text)))  #197 (line in Coconut source)


# Measuring. (Times are in picoseconds.)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #197 (line in Coconut source)

class Estimate(_coconut.typing.NamedTuple("Estimate", [("estMean", 'int'), ("estStdev", 'int')])):  #203 (line in Coconut source)
    """
    data Estimate = Estimate {estMean :: Measurement, estStdev :: Word64}
    -- how long something takes, on average, and the standard deviation
    """  #207 (line in Coconut source)


    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('estMean', 'estStdev')  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        estMean: int  #203 (line in Coconut source)
        estStdev: int  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (estMean, estStdev,) = _coconut.data_field_getters(2)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('estMean', 'estStdev'))  #203 (line in Coconut source)

class WithLoHi(_coconut.typing.NamedTuple("WithLoHi", [("estimate", 'Estimate'), ("low", 'float'), ("high", 'float')])):  #210 (line in Coconut source)
    """
    data WithLoHi a = WithLoHi a Double Double
    -- how much faster or slower than another it can be. A benchmark's result
    --  is one, shown as the description, which the reporters read
    """  #215 (line in Coconut source)


    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('estimate', 'low', 'high')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        estimate: Estimate  #210 (line in Coconut source)
        low: float  #210 (line in Coconut source)
        high: float  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (estimate, low, high,) = _coconut.data_field_getters(3)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('estimate', 'low', 'high'))  #210 (line in Coconut source)

deriving("Read")(Estimate)  #218 (line in Coconut source)
deriving("Read")(WithLoHi)  #219 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def _clock(mode: TimeMode) -> int:  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(mode: TimeMode) -> None:  #222 (line in Coconut source)
        if _coconut.isinstance(mode, CpuTime) or _coconut.isinstance(mode, WallTime):  #222 (line in Coconut source)
            pass  #222 (line in Coconut source)
        else:  #222 (line in Coconut source)
            _coconut.match_must_be_total(mode)  #222 (line in Coconut source)

else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'TimeMode', "return": 'int'})  #223 (line in Coconut source)
    def _clock(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #222 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CpuTime):  #224 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, CpuTime, 'CpuTime', 0)  #224 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)

                return _coconut_tail_call_of(_time.process_time_ns)()  #224 (line in Coconut source)

        if not _coconut_match_check_0:  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WallTime):  #225 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WallTime, 'WallTime', 0)  #225 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_0 = True  #225 (line in Coconut source)
            if _coconut_match_check_0:  #225 (line in Coconut source)

                return _coconut_tail_call_of(_time.perf_counter_ns)()  #225 (line in Coconut source)



        if _coconut_match_check_0 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clock:', _coconut_match_args)  #222 (line in Coconut source)




class Benchmarkable(_coconut.typing.NamedTuple("Benchmarkable", [("unBenchmarkable", '_coconut.typing.Callable[[int], IO[T.Any]]')]), IsTest):  #228 (line in Coconut source)
    """
    newtype Benchmarkable = Benchmarkable {unBenchmarkable :: Word64 -> IO ()}
    -- runs something a number of times. Make one with nf, whnf, nfIO, ...
    """  #232 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('unBenchmarkable',)  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        unBenchmarkable: _coconut.typing.Callable[[int], IO[T.Any]]  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unBenchmarkable,) = _coconut.data_field_getters(1)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)
    __testOptions__ = [Option(RelStDev), Option(FailIfSlower), Option(FailIfFaster), Option(TimeMode)]  #233 (line in Coconut source)

    @_coconut_tco  #235 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #235 (line in Coconut source)
        if lookupOption(NumThreads, options).getNumThreads != 1:  #236 (line in Coconut source)
            return _coconut_tail_call_of(pure)(testFailed("Benchmarks must not be run concurrently. Please pass -j1."))  #237 (line in Coconut source)
        low, high = 1 - lookupOption(FailIfFaster, options).bound, 1 + lookupOption(FailIfSlower, options).bound  #238 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda est: testPassed(show(WithLoHi(est, low, high))),  #242 (line in Coconut source)
            _measure_until(  #239 (line in Coconut source)
            lambda est: report(Progress(prettyEstimate(est), 0.0)),  #240 (line in Coconut source)
            lookupOption(TimeMode, options), lookupOption(Timeout, options), lookupOption(RelStDev, options), self))  #241 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unBenchmarkable',))  #239 (line in Coconut source)

@do  #245 (line in Coconut source)
async def _measure(mode: TimeMode, n: int, b: Benchmarkable) -> IO[int]:  #246 (line in Coconut source)
    """How long n iterations take."""  #247 (line in Coconut source)
    _gc.collect()  #248 (line in Coconut source)
    start = _clock(mode)  #249 (line in Coconut source)
    await b.unBenchmarkable(n)  #250 (line in Coconut source)
    return pure((_clock(mode) - start) * 1000)  #251 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measure)  #245 (line in Coconut source)


def _predict(t1: float, t2: float) -> Estimate:  #254 (line in Coconut source)
    """The time of an iteration, given the times of one and of two of them."""  #255 (line in Coconut source)
    _coconut_where_t_0 = t1 / 5 + 2 * (t2 / 5)  #258 (line in Coconut source)


#: how far off the clock can be
    return Estimate(int(_coconut_where_t_0), int(_math.hypot(t1 - _coconut_where_t_0, t2 - 2 * _coconut_where_t_0)))  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_predict)  #254 (line in Coconut source)


_precision = 10**9  #262 (line in Coconut source)


def _predict_perturbed(t1: int, t2: int) -> Estimate:  #265 (line in Coconut source)
    """_predict, but with the worst standard deviation that the clock's precision allows."""  #266 (line in Coconut source)
    return Estimate(_predict(t1, t2).estMean, max(  #267 (line in Coconut source)
        _predict(t1 - _precision, t2 + _precision).estStdev, _predict(t1 + _precision, t2 - _precision).estStdev))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_predict_perturbed)  #265 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    def _is_out_of_time(timeout: Timeout, so_far: int) -> bool:  #272 (line in Coconut source)
        """Whether running the next batch would take too long."""  #272 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #272 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(timeout: Timeout, so_far: int) -> None:  #272 (line in Coconut source)
        if _coconut.isinstance(timeout, NoTimeout) or _coconut.isinstance(timeout, TimeoutAfter):  #272 (line in Coconut source)
            pass  #272 (line in Coconut source)
        else:  #272 (line in Coconut source)
            _coconut.match_must_be_total(timeout)  #272 (line in Coconut source)

else:  #272 (line in Coconut source)
    @_coconut_match_params('1 timeout, so_far', {"timeout": 'Timeout', "so_far": 'int', "return": 'bool'})  #272 (line in Coconut source)
    def _is_out_of_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        """Whether running the next batch would take too long."""  #272 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        if TYPE_CHECKING:  #272 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #272 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        if not _coconut_match_check_1:  #275 (line in Coconut source)
            if _coconut_match_args_len == 2:  #275 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoTimeout):  #275 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, NoTimeout, 'NoTimeout', 0)  #275 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)

                return False  #275 (line in Coconut source)

        if not _coconut_match_check_1:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                _coconut_match_set_name_micros = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_so_far = _coconut_sentinel  #276 (line in Coconut source)
                micros = _coconut_sentinel  #276 (line in Coconut source)
                so_far = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("so_far" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("so_far")  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TimeoutAfter):  #276 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, TimeoutAfter, 'TimeoutAfter', 2)  #276 (line in Coconut source)
                    _coconut_match_set_name_so_far = _coconut_match_temp_7  #276 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_micros = _coconut_match_temp_8[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_1 = True  #276 (line in Coconut source)
            if _coconut_match_check_1:  #276 (line in Coconut source)
                micros = _coconut_match_set_name_micros  #276 (line in Coconut source)
                so_far = _coconut_match_set_name_so_far  #276 (line in Coconut source)

                return so_far * 12 // (10 * 10**6) >= micros  #276 (line in Coconut source)



        if _coconut_match_check_1 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_out_of_time:', _coconut_match_args)  #272 (line in Coconut source)




@do  #279 (line in Coconut source)
async def _measure_until(  #280 (line in Coconut source)
    report: _coconut.typing.Callable[[Estimate], IO[T.Any]], mode: TimeMode, timeout: Timeout, target: RelStDev, b: Benchmarkable  #281 (line in Coconut source)
    ) -> IO[Estimate]:  #282 (line in Coconut source)
    """Runs batches of twice as many iterations each time, until two of them are consistent."""  #283 (line in Coconut source)
    first = await _measure(mode, 1, b)  #284 (line in Coconut source)

    @do  #286 (line in Coconut source)
    async def go(n: int, t1: int, so_far: int) -> IO[Estimate]:  #287 (line in Coconut source)
        t2 = await _measure(mode, 2 * n, b)  #288 (line in Coconut source)
        batch = _predict_perturbed(t1, t2)  #289 (line in Coconut source)
        est = Estimate(batch.estMean // n, batch.estStdev // n)  #290 (line in Coconut source)
        await report(est)  #291 (line in Coconut source)
        is_exact = batch.estStdev < target.relStDev * batch.estMean  #292 (line in Coconut source)
        return pure(est) if is_exact or _is_out_of_time(timeout, so_far + t1 + 3 * t2) else go(2 * n, t2, so_far + t1)  #293 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"int": lambda: int, "IO": lambda: IO, "Estimate": lambda: Estimate})  #286 (line in Coconut source)


    return pure(Estimate(first, 0)) if target.relStDev == _math.inf else go(1, first, 0)  #295 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measure_until)  #279 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def measureCpuTimeAndStDev(timeout: Timeout, target: RelStDev, b: Benchmarkable) -> IO[(_coconut.typing.Tuple[float, float])]:  #298 (line in Coconut source)
    """
    measureCpuTimeAndStDev :: Timeout -> RelStDev -> Benchmarkable -> IO (Double, Double)
    -- in seconds
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #303 (line in Coconut source)
        lambda est: (est.estMean / 1e12, est.estStdev / 1e12),  #304 (line in Coconut source)
        _measure_until(lambda _: IO.__pure__(()), CpuTime(), timeout, target, b))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measureCpuTimeAndStDev)  #298 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def measureCpuTime(timeout: Timeout, target: RelStDev, b: Benchmarkable) -> IO[float]:  #308 (line in Coconut source)
    """
    measureCpuTime :: Timeout -> RelStDev -> Benchmarkable -> IO Double
    -- how long something takes, in seconds, without running it as a test:
    --  measureCpuTime(mkTimeout(10**6), RelStDev(0.05), nf(fibo, 10))
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), measureCpuTimeAndStDev(timeout, target, b))  #314 (line in Coconut source)


# What to run:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measureCpuTime)  #308 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #320 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #327 (line in Coconut source)
if TYPE_CHECKING:  #320 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #320 (line in Coconut source)
        __match_args__ = ('getEnv',)  #320 (line in Coconut source)
        def __new__(cls, getEnv: 'IO[_coconut_typevar_A_0]'):  #320 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #320 (line in Coconut source)
        @_coconut.property  #320 (line in Coconut source)
        def getEnv(self) -> 'IO[_coconut_typevar_A_0]':  #320 (line in Coconut source)
            raise _coconut.NotImplementedError()  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.typing.NamedTuple("Env", [("getEnv", 'IO[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #320 (line in Coconut source)
        __slots__ = ()  #320 (line in Coconut source)
class Env(_coconut_data_fields_Env[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #320 (line in Coconut source)
    """
    What env gives its function: an environment that doesn't exist until its
    benchmarks are run, for nf and the others to be given as the argument. fmap
    gets something out of it.
    """  #325 (line in Coconut source)

    __slots__ = ()  #320 (line in Coconut source)
    _coconut_is_data = True  #320 (line in Coconut source)
    __match_args__ = ('getEnv',)  #320 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #320 (line in Coconut source)
    def __eq__(self, other):  #320 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #320 (line in Coconut source)
    def __hash__(self):  #320 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #320 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        getEnv: IO[_coconut_typevar_A_0]  #320 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #320 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #320 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #320 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #320 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #320 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getEnv,) = _coconut.data_field_getters(1)  #320 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #320 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Env[_coconut_typevar_B_0]:  #327 (line in Coconut source)
# (pyright takes the B of IO's fmap for another type than this one)
        return Env(T.cast(T.Any, fmap(func, self.getEnv)))  #329 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getEnv',))  #329 (line in Coconut source)

if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def _with_argument(func: _coconut.typing.Callable[[T.Any], Benchmarkable], x: T.Any) -> Benchmarkable:  #332 (line in Coconut source)
        """Benchmarks something that needs an argument, which might be in an Env."""  #332 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[T.Any], Benchmarkable]', "x": 'T.Any', "return": 'Benchmarkable'})  #333 (line in Coconut source)
    def _with_argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """Benchmarks something that needs an argument, which might be in an Env."""  #332 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #332 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        if not _coconut_match_check_2:  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #335 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_sentinel  #335 (line in Coconut source)
                func = _coconut_sentinel  #335 (line in Coconut source)
                io = _coconut_sentinel  #335 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #335 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #335 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Env):  #335 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Env and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Env, 'Env', 1)  #335 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_io = _coconut_match_temp_10[0]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_2 = True  #335 (line in Coconut source)
            if _coconut_match_check_2:  #335 (line in Coconut source)
                func = _coconut_match_set_name_func  #335 (line in Coconut source)
                io = _coconut_match_set_name_io  #335 (line in Coconut source)

                return Benchmarkable(lambda n: (bind)(io, (lambda x: func(x).unBenchmarkable(n))))  #335 (line in Coconut source)

        if not _coconut_match_check_2:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #336 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #336 (line in Coconut source)
                func = _coconut_sentinel  #336 (line in Coconut source)
                x = _coconut_sentinel  #336 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #336 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #336 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_2 = True  #336 (line in Coconut source)
            if _coconut_match_check_2:  #336 (line in Coconut source)
                func = _coconut_match_set_name_func  #336 (line in Coconut source)
                x = _coconut_match_set_name_x  #336 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #336 (line in Coconut source)



        if _coconut_match_check_2 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_argument:', _coconut_match_args)  #332 (line in Coconut source)




def _of_function(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], Benchmarkable]):  #339 (line in Coconut source)
    return lambda x: Benchmarkable(lambda n: IO(lambda: consume(map(func, _it.repeat(x, n)))))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_function)  #339 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def nf(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: _coconut.typing.Union[_coconut_typevar_A_1, Env[_coconut_typevar_A_1]]) -> Benchmarkable:  #343 (line in Coconut source)
    """
    nf :: NFData b => (a -> b) -> a -> Benchmarkable
    -- func(x), and evaluating all of what it returns (see Control.DeepSeq)
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(_of_function(_coconut_base_compose(func, (rnf, 0, False))), x)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nf)  #343 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def whnf(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: _coconut.typing.Union[_coconut_typevar_A_2, Env[_coconut_typevar_A_2]]) -> Benchmarkable:  #351 (line in Coconut source)
    """
    whnf :: (a -> b) -> a -> Benchmarkable
    -- only func(x), which might return something lazy
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(_of_function(func), x)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnf)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def nfIO(io: IO[T.Any]) -> Benchmarkable:  #359 (line in Coconut source)
    """
    nfIO :: NFData a => IO a -> Benchmarkable
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(whnfIO)((fmap)(rnf, io))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfIO)  #359 (line in Coconut source)


def whnfIO(io: IO[T.Any]) -> Benchmarkable:  #366 (line in Coconut source)
    """
    whnfIO :: IO a -> Benchmarkable
    """  #369 (line in Coconut source)
    return Benchmarkable(lambda n: replicateM_(n, io))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfIO)  #366 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def nfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_3], IO[T.Any]], x: _coconut.typing.Union[_coconut_typevar_A_3, Env[_coconut_typevar_A_3]]) -> Benchmarkable:  #373 (line in Coconut source)
    """
    nfAppIO :: NFData b => (a -> IO b) -> a -> Benchmarkable
    -- nfIO(func(x)), calling func each time
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(lambda x: nfIO((bind)(IO.__pure__(x), func)), x)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfAppIO)  #373 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #381 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def whnfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[T.Any]], x: _coconut.typing.Union[_coconut_typevar_A_4, Env[_coconut_typevar_A_4]]) -> Benchmarkable:  #381 (line in Coconut source)
    """
    whnfAppIO :: (a -> IO b) -> a -> Benchmarkable
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(lambda x: whnfIO((bind)(IO.__pure__(x), func)), x)  #385 (line in Coconut source)


# Trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfAppIO)  #381 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def bench(name: str, b: Benchmarkable) -> Benchmark:  #391 (line in Coconut source)
    """
    bench :: String -> Benchmarkable -> Benchmark
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, b)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bench)  #391 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def bgroup(name: str, benchmarks: _coconut.typing.Iterable[Benchmark]) -> Benchmark:  #398 (line in Coconut source)
    """
    bgroup :: String -> [Benchmark] -> Benchmark
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(name, benchmarks)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgroup)  #398 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def env(setup: IO[_coconut_typevar_A_5], func: _coconut.typing.Callable[[Env[_coconut_typevar_A_5]], Benchmark]) -> Benchmark:  #405 (line in Coconut source)
    """
    env :: NFData env => IO env -> (env -> Benchmark) -> Benchmark
    -- benchmarks that need something that shouldn't be timed. func is given
    --  an Env (a lazy pattern, in Haskell), to pass to nf and the like:

        env(readFile("words"), words => bgroup("words", [
            bench("sort", nf(sorted, words)),
            bench("length", nf(len, words)),
        ]))
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(envWithCleanup)(setup, lambda _: IO.__pure__(()), func)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #405 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #419 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def envWithCleanup(setup: IO[_coconut_typevar_A_6], cleanup: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[T.Any]], func: _coconut.typing.Callable[[Env[_coconut_typevar_A_6]], Benchmark]) -> Benchmark:  #419 (line in Coconut source)
    """
    envWithCleanup :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(withResource)((fmap)(force, setup), cleanup, _coconut_base_compose(Env, (func, 0, False)))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envWithCleanup)  #419 (line in Coconut source)


_bcompare_prefix = "tasty-bench"  #426 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def bcompare(pattern: str, benchmark: Benchmark) -> Benchmark:  #429 (line in Coconut source)
    """
    bcompare :: String -> Benchmark -> Benchmark
    -- also shows how many times slower it is than the benchmark that a pattern
    --  selects (such as its name; see Test.Tasty.Patterns)
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(bcompareWithin)(-_math.inf, _math.inf, pattern, benchmark)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcompare)  #429 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def bcompareWithin(low: float, high: float, pattern: str, benchmark: Benchmark) -> Benchmark:  #438 (line in Coconut source)
    """
    bcompareWithin :: Double -> Double -> String -> Benchmark -> Benchmark
    -- bcompare, failing unless it takes from low to high times as long:
    --  bcompareWithin(2, 3, "first", ...) has to be two or three times slower
    """  #443 (line in Coconut source)
    _coconut_case_match_to_0 = parseExpr(pattern)  #444 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #445 (line in Coconut source)
    if TYPE_CHECKING:  #445 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #445 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #445 (line in Coconut source)
        e = _coconut_sentinel  #445 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #445 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #445 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #445 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_13[0]  #445 (line in Coconut source)
            _coconut_case_match_check_0 = True  #445 (line in Coconut source)
    if _coconut_case_match_check_0:  #445 (line in Coconut source)
        e = _coconut_match_set_name_e  #445 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #445 (line in Coconut source)
        return _coconut_tail_call_of(after_)(AllSucceed(), And(StringLit("{_coconut_format_0} {_coconut_format_1} {_coconut_format_2}".format(_coconut_format_0=(_bcompare_prefix), _coconut_format_1=(low), _coconut_format_2=(high))), e), benchmark)  #445 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #446 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #446 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  #446 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #446 (line in Coconut source)
                _coconut_case_match_check_0 = True  #446 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #446 (line in Coconut source)
            return _coconut_tail_call_of(error)("Could not parse bcompare pattern {_coconut_format_0}".format(_coconut_format_0=(pattern)))  #446 (line in Coconut source)


# Finding benchmarks:


    if _coconut_case_match_check_0 is False:  #444 (line in Coconut source)
        if TYPE_CHECKING:  #444 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #444 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just) or _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #444 (line in Coconut source)
                _coconut.match_already_handled()  #444 (line in Coconut source)
            else:  #444 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #444 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #444 (line in Coconut source)

    raise _coconut_MatchError('match parseExpr(pattern):', _coconut_case_match_to_0)  #444 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcompareWithin)  #438 (line in Coconut source)


def locateBenchmark(path: _coconut.typing.Sequence[str]) -> Expr:  #452 (line in Coconut source)
    """
    locateBenchmark :: [String] -> Expr
    -- what selects the benchmark with a name and those of the groups it's in,
    --  from the inside out: bcompare(printAwkExpr(locateBenchmark(path)), ...)
    """  #457 (line in Coconut source)
    return reduce(And, [EQ(Field(Sub(NF(), IntLit(i))), StringLit(name)) for i, name in enumerate(path)] or [IntLit(1),])  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locateBenchmark)  #452 (line in Coconut source)


if TYPE_CHECKING:  #461 (line in Coconut source)
    @_coconut_tco  #461 (line in Coconut source)
    def mapLeafBenchmarks(func: _coconut.typing.Callable[[_coconut.typing.Sequence[str], Benchmark], Benchmark], tree: Benchmark, path: _coconut.typing.Sequence[str]=...) -> Benchmark:  #461 (line in Coconut source)
        """
    mapLeafBenchmarks :: ([String] -> Benchmark -> Benchmark) -> Benchmark -> Benchmark
    -- changes each bench, given its name and those of its groups, from the
    --  inside out, such as to bcompare them all with those of another group
    """  #461 (line in Coconut source)

        ...  #461 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(func: _coconut.typing.Callable[[_coconut.typing.Sequence[str], Benchmark], Benchmark], tree: Benchmark, path: _coconut.typing.Sequence[str]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> None:  #461 (line in Coconut source)
        if _coconut.isinstance(tree, SingleTest) or _coconut.isinstance(tree, TestGroup) or _coconut.isinstance(tree, PlusTestOptions) or _coconut.isinstance(tree, WithResource) or _coconut.isinstance(tree, AskOptions) or _coconut.isinstance(tree, After):  #461 (line in Coconut source)
            pass  #461 (line in Coconut source)
        else:  #461 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #461 (line in Coconut source)

else:  #461 (line in Coconut source)
    @_coconut_tco  #461 (line in Coconut source)
    @_coconut_match_params('2 func, tree, path=()', {"func": '_coconut.typing.Callable[[_coconut.typing.Sequence[str], Benchmark], Benchmark]', "tree": 'Benchmark', "path": '_coconut.typing.Sequence[str]', "return": 'Benchmark'})  #466 (line in Coconut source)
    def mapLeafBenchmarks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #461 (line in Coconut source)
        """
    mapLeafBenchmarks :: ([String] -> Benchmark -> Benchmark) -> Benchmark -> Benchmark
    -- changes each bench, given its name and those of its groups, from the
    --  inside out, such as to bcompare them all with those of another group
    """  #461 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #461 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #461 (line in Coconut source)

        if TYPE_CHECKING:  #461 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #461 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #461 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #461 (line in Coconut source)
        if not _coconut_match_check_3:  #468 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #468 (line in Coconut source)
            if TYPE_CHECKING:  #468 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #468 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_sentinel  #468 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #468 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #468 (line in Coconut source)
                func = _coconut_sentinel  #468 (line in Coconut source)
                leaf = _coconut_sentinel  #468 (line in Coconut source)
                name = _coconut_sentinel  #468 (line in Coconut source)
                path = _coconut_sentinel  #468 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #468 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #468 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #468 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #468 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, SingleTest):  #468 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_15  #468 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_16  #468 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, SingleTest, 'SingleTest', 2)  #468 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #468 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[0]  #468 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_sentinel:  #468 (line in Coconut source)
                            _coconut_match_temp_17 = ()  #468 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_17  #468 (line in Coconut source)
                        if not _coconut_match_kwargs:  #468 (line in Coconut source)
                            _coconut_match_check_3 = True  #468 (line in Coconut source)
            if _coconut_match_check_3:  #468 (line in Coconut source)
                func = _coconut_match_set_name_func  #468 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #468 (line in Coconut source)
                name = _coconut_match_set_name_name  #468 (line in Coconut source)
                path = _coconut_match_set_name_path  #468 (line in Coconut source)

                return _coconut_tail_call_of(func)([name, *path], leaf)  #468 (line in Coconut source)

        if not _coconut_match_check_3:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #469 (line in Coconut source)
            if TYPE_CHECKING:  #469 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #469 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #469 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #469 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #469 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #469 (line in Coconut source)
                func = _coconut_sentinel  #469 (line in Coconut source)
                name = _coconut_sentinel  #469 (line in Coconut source)
                trees = _coconut_sentinel  #469 (line in Coconut source)
                path = _coconut_sentinel  #469 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #469 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #469 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #469 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TestGroup):  #469 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, TestGroup, 'TestGroup', 2)  #469 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #469 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[0]  #469 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_21[1]  #469 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_20 is _coconut_sentinel:  #469 (line in Coconut source)
                            _coconut_match_temp_20 = ()  #469 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_20  #469 (line in Coconut source)
                        if not _coconut_match_kwargs:  #469 (line in Coconut source)
                            _coconut_match_check_3 = True  #469 (line in Coconut source)
            if _coconut_match_check_3:  #469 (line in Coconut source)
                func = _coconut_match_set_name_func  #469 (line in Coconut source)
                name = _coconut_match_set_name_name  #469 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #469 (line in Coconut source)
                path = _coconut_match_set_name_path  #469 (line in Coconut source)

                return _coconut_tail_call_of(TestGroup)(name, [mapLeafBenchmarks(func, tree, [name, *path]) for tree in trees])  #470 (line in Coconut source)

        if not _coconut_match_check_3:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #471 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #471 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_sentinel  #471 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #471 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #471 (line in Coconut source)
                func = _coconut_sentinel  #471 (line in Coconut source)
                change = _coconut_sentinel  #471 (line in Coconut source)
                tree = _coconut_sentinel  #471 (line in Coconut source)
                path = _coconut_sentinel  #471 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #471 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #471 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #471 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #471 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, PlusTestOptions):  #471 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, PlusTestOptions, 'PlusTestOptions', 2)  #471 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #471 (line in Coconut source)
                        _coconut_match_set_name_change = _coconut_match_temp_24[0]  #471 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_24[1]  #471 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_sentinel:  #471 (line in Coconut source)
                            _coconut_match_temp_23 = ()  #471 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_23  #471 (line in Coconut source)
                        if not _coconut_match_kwargs:  #471 (line in Coconut source)
                            _coconut_match_check_3 = True  #471 (line in Coconut source)
            if _coconut_match_check_3:  #471 (line in Coconut source)
                func = _coconut_match_set_name_func  #471 (line in Coconut source)
                change = _coconut_match_set_name_change  #471 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #471 (line in Coconut source)
                path = _coconut_match_set_name_path  #471 (line in Coconut source)

                return _coconut_tail_call_of(PlusTestOptions)(change, mapLeafBenchmarks(func, tree, path))  #471 (line in Coconut source)

        if not _coconut_match_check_3:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #472 (line in Coconut source)
            if TYPE_CHECKING:  #472 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #472 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #472 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_sentinel  #472 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #472 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #472 (line in Coconut source)
                func = _coconut_sentinel  #472 (line in Coconut source)
                spec = _coconut_sentinel  #472 (line in Coconut source)
                tree = _coconut_sentinel  #472 (line in Coconut source)
                path = _coconut_sentinel  #472 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #472 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #472 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, WithResource):  #472 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, WithResource, 'WithResource', 2)  #472 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #472 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_27[0]  #472 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_27[1]  #472 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_sentinel:  #472 (line in Coconut source)
                            _coconut_match_temp_26 = ()  #472 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_26  #472 (line in Coconut source)
                        if not _coconut_match_kwargs:  #472 (line in Coconut source)
                            _coconut_match_check_3 = True  #472 (line in Coconut source)
            if _coconut_match_check_3:  #472 (line in Coconut source)
                func = _coconut_match_set_name_func  #472 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #472 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #472 (line in Coconut source)
                path = _coconut_match_set_name_path  #472 (line in Coconut source)

                return _coconut_tail_call_of(WithResource)(spec, _coconut_base_compose(tree, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #472 (line in Coconut source)

        if not _coconut_match_check_3:  #473 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #473 (line in Coconut source)
            if TYPE_CHECKING:  #473 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #473 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #473 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #473 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #473 (line in Coconut source)
                func = _coconut_sentinel  #473 (line in Coconut source)
                tree = _coconut_sentinel  #473 (line in Coconut source)
                path = _coconut_sentinel  #473 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #473 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #473 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #473 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #473 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, AskOptions):  #473 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, AskOptions, 'AskOptions', 1)  #473 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #473 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_30[0]  #473 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_sentinel:  #473 (line in Coconut source)
                            _coconut_match_temp_29 = ()  #473 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_29  #473 (line in Coconut source)
                        if not _coconut_match_kwargs:  #473 (line in Coconut source)
                            _coconut_match_check_3 = True  #473 (line in Coconut source)
            if _coconut_match_check_3:  #473 (line in Coconut source)
                func = _coconut_match_set_name_func  #473 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #473 (line in Coconut source)
                path = _coconut_match_set_name_path  #473 (line in Coconut source)

                return _coconut_tail_call_of(AskOptions)(_coconut_base_compose(tree, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #473 (line in Coconut source)

        if not _coconut_match_check_3:  #474 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #474 (line in Coconut source)
            if TYPE_CHECKING:  #474 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #474 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_dependency = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #474 (line in Coconut source)
                func = _coconut_sentinel  #474 (line in Coconut source)
                dependency = _coconut_sentinel  #474 (line in Coconut source)
                pattern = _coconut_sentinel  #474 (line in Coconut source)
                tree = _coconut_sentinel  #474 (line in Coconut source)
                path = _coconut_sentinel  #474 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #474 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #474 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #474 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, After):  #474 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, After, 'After', 3)  #474 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #474 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_33[0]  #474 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[1]  #474 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_33[2]  #474 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_32 is _coconut_sentinel:  #474 (line in Coconut source)
                            _coconut_match_temp_32 = ()  #474 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_32  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_3 = True  #474 (line in Coconut source)
            if _coconut_match_check_3:  #474 (line in Coconut source)
                func = _coconut_match_set_name_func  #474 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #474 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #474 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #474 (line in Coconut source)
                path = _coconut_match_set_name_path  #474 (line in Coconut source)

                return _coconut_tail_call_of(After)(dependency, pattern, mapLeafBenchmarks(func, tree, path))  #475 (line in Coconut source)



        if _coconut_match_check_3 is False:  #461 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapLeafBenchmarks:', _coconut_match_args)  #461 (line in Coconut source)




class _Leaf(_coconut.typing.NamedTuple("_Leaf", [("path", 'Path'), ("baseline", 'Maybe[(_coconut.typing.Tuple[float, float, Expr])]')])):  #478 (line in Coconut source)
    """A benchmark, and what bcompare compares it with."""  #479 (line in Coconut source)


    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('path', 'baseline')  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        path: Path  #478 (line in Coconut source)
        baseline: Maybe[(_coconut.typing.Tuple[float, float, Expr])]  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, baseline,) = _coconut.data_field_getters(2)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'baseline'))  #478 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def _leaves(options: OptionSet, tree: Benchmark) -> T.List[_Leaf]:  #482 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0)([], trivialFold._replace(  #483 (line in Coconut source)
        foldSingle=lambda _options, name, _test: [_Leaf((name,), nothing),],  #484 (line in Coconut source)
        foldGroup=lambda _options, group, leaves: [  #485 (line in Coconut source)
            leaf._replace(path=(group, *leaf.path)) for leaf in flatten(leaves)],  #486 (line in Coconut source)
        foldAfter=lambda _options, _dependency, pattern, leaves: _compared(pattern, leaves))  #488 (line in Coconut source)
        , options, tree)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #482 (line in Coconut source)


if TYPE_CHECKING:  #492 (line in Coconut source)
    def _compared(pattern: Expr, leaves: T.List[_Leaf]) -> T.List[_Leaf]:  #492 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #492 (line in Coconut source)
else:  #492 (line in Coconut source)
    @_coconut_match_params('1 pattern, leaves', {"pattern": 'Expr', "leaves": 'T.List[_Leaf]', "return": 'T.List[_Leaf]'})  #492 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #492 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #492 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #492 (line in Coconut source)

        if TYPE_CHECKING:  #492 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #492 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #492 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #492 (line in Coconut source)
        if not _coconut_match_check_4:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #494 (line in Coconut source)
            if TYPE_CHECKING:  #494 (line in Coconut source)
                _coconut_match_set_name_bounds = _coconut_sentinel  #494 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #494 (line in Coconut source)
                _coconut_match_set_name_leaves = _coconut_sentinel  #494 (line in Coconut source)
                bounds = _coconut_sentinel  #494 (line in Coconut source)
                pattern = _coconut_sentinel  #494 (line in Coconut source)
                leaves = _coconut_sentinel  #494 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaves" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #494 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaves")  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, And):  #494 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, And, 'And', 2)  #494 (line in Coconut source)
                    _coconut_match_set_name_leaves = _coconut_match_temp_35  #494 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #494 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36[0]  #494 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_36[1]  #494 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, StringLit):  #494 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, StringLit, 'StringLit', 1)  #494 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #494 (line in Coconut source)
                                _coconut_match_set_name_bounds = _coconut_match_temp_38[0]  #494 (line in Coconut source)
                                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                                    _coconut_match_check_4 = True  #494 (line in Coconut source)
            if _coconut_match_check_4:  #494 (line in Coconut source)
                bounds = _coconut_match_set_name_bounds  #494 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #494 (line in Coconut source)
                leaves = _coconut_match_set_name_leaves  #494 (line in Coconut source)
                if bounds.startswith(_bcompare_prefix):  #494 (line in Coconut source)

                    return [leaf._replace(baseline=Just((*map(float, bounds.split()[1:]), pattern))) for leaf in leaves]  #495 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    _coconut_match_check_4 = False  #494 (line in Coconut source)

        if not _coconut_match_check_4:  #496 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #496 (line in Coconut source)
                _coconut_match_set_name_leaves = _coconut_sentinel  #496 (line in Coconut source)
                leaves = _coconut_sentinel  #496 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaves" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaves")  #496 (line in Coconut source)
                _coconut_match_set_name_leaves = _coconut_match_temp_39  #496 (line in Coconut source)
                if not _coconut_match_kwargs:  #496 (line in Coconut source)
                    _coconut_match_check_4 = True  #496 (line in Coconut source)
            if _coconut_match_check_4:  #496 (line in Coconut source)
                leaves = _coconut_match_set_name_leaves  #496 (line in Coconut source)

                return leaves  #496 (line in Coconut source)


# Results:



        if _coconut_match_check_4 is False:  #492 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared:', _coconut_match_args)  #492 (line in Coconut source)




@_coconut_tco  #502 (line in Coconut source)
def _estimated(result: Result) -> Maybe[WithLoHi]:  #502 (line in Coconut source)
    """What a benchmark found, unless it's another kind of test, or it failed."""  #503 (line in Coconut source)
    return _coconut_tail_call_of(readMaybe)(result.resultDescription, WithLoHi)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimated)  #502 (line in Coconut source)


_wait_for: _coconut.typing.Callable[[TVar[T.Any]], STM[Result]] = lambda status: (  #507 (line in Coconut source)
    (bind)(readTVar(status), (lambda s: STM.__pure__(s.result) if (isinstance)(s, Done) else retry)))  #508 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #507 (line in Coconut source)


def _units(t: float) -> (_coconut.typing.Tuple[float, str]):  #512 (line in Coconut source)
    """A number of picoseconds in a unit that makes it less than 1000 (995, since it will be rounded)."""  #513 (line in Coconut source)
    return next(  #514 (line in Coconut source)
        ((t / size, unit) for size, unit in [(1, "ps"), (1e3, "ns"), (1e6, "μs"), (1e9, "ms")] if t < 995 * size),  #515 (line in Coconut source)
        (t / 1e12, "s"))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_units)  #512 (line in Coconut source)


def _show_time(t: float) -> str:  #520 (line in Coconut source)
    """In four characters, and a unit: 9.52 μs."""  #521 (line in Coconut source)
    _coconut_where_n_0, _coconut_where_unit_0 = _units(t)  #525 (line in Coconut source)


    return "{_coconut_format_0:4.3f} s".format(_coconut_format_0=(_coconut_where_n_0)) if _coconut_where_unit_0 == "s" else "{_coconut_format_0:4.2f} {_coconut_format_1}".format(_coconut_format_0=(_coconut_where_n_0), _coconut_format_1=(_coconut_where_unit_0)) if _coconut_where_n_0 < 9.95 and _coconut_where_unit_0 != "ps" else (  #522 (line in Coconut source)
        "{_coconut_format_0:4.1f} {_coconut_format_1}".format(_coconut_format_0=(_coconut_where_n_0), _coconut_format_1=(_coconut_where_unit_0)) if _coconut_where_n_0 < 99.5 and _coconut_where_unit_0 != "ps" else "{_coconut_format_0:3.0f}  {_coconut_format_1}".format(_coconut_format_0=(_coconut_where_n_0), _coconut_format_1=(_coconut_where_unit_0)))  #523 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_time)  #520 (line in Coconut source)


def _show_deviation(t: float) -> str:  #528 (line in Coconut source)
    """In three characters, and a unit: 410 ns."""  #529 (line in Coconut source)
    _coconut_where_n_1, _coconut_where_unit_1 = _units(t)  #531 (line in Coconut source)


    return "{_coconut_format_0:4.2f} s".format(_coconut_format_0=(_coconut_where_n_1)) if _coconut_where_unit_1 == "s" else "{_coconut_format_0:3.1f} {_coconut_format_1}".format(_coconut_format_0=(_coconut_where_n_1), _coconut_format_1=(_coconut_where_unit_1)) if _coconut_where_n_1 < 9.95 and _coconut_where_unit_1 != "ps" else "{_coconut_format_0:3.0f} {_coconut_format_1}".format(_coconut_format_0=(_coconut_where_n_1), _coconut_format_1=(_coconut_where_unit_1))  #530 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_deviation)  #528 (line in Coconut source)


def prettyEstimate(est: Estimate) -> str:  #534 (line in Coconut source)
    """
    prettyEstimate :: Estimate -> String
    -- such as "9.52 μs ± 410 ns", which is two standard deviations either way
    """  #538 (line in Coconut source)
    return _show_time(est.estMean) + (" ± " + _show_deviation(2 * est.estStdev) if est.estStdev else "")  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyEstimate)  #534 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def _described(baseline: _Baseline, name: str, compared: Maybe[(_coconut.typing.Tuple[float, float, Result])], result: Result) -> Result:  #542 (line in Coconut source)
    """A benchmark's result as it should be shown, and failed if it's too fast or slow."""  #543 (line in Coconut source)
    _coconut_case_match_to_1 = _estimated(result)  #544 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #545 (line in Coconut source)
    if TYPE_CHECKING:  #545 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #545 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #545 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  #545 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #545 (line in Coconut source)
            _coconut_case_match_check_1 = True  #545 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #545 (line in Coconut source)
        return result  #546 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #547 (line in Coconut source)
        if TYPE_CHECKING:  #547 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #547 (line in Coconut source)
            _coconut_match_set_name_est = _coconut_sentinel  #547 (line in Coconut source)
            _coconut_match_set_name_low = _coconut_sentinel  #547 (line in Coconut source)
            _coconut_match_set_name_high = _coconut_sentinel  #547 (line in Coconut source)
            est = _coconut_sentinel  #547 (line in Coconut source)
            low = _coconut_sentinel  #547 (line in Coconut source)
            high = _coconut_sentinel  #547 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #547 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  #547 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #547 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_temp_41[0]  #547 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, WithLoHi):  #547 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is WithLoHi and _coconut.len(_coconut_match_temp_42) == 3 else _coconut_match_data_fields(_coconut_match_temp_42, WithLoHi, 'WithLoHi', 3)  #547 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #547 (line in Coconut source)
                        _coconut_match_set_name_est = _coconut_match_temp_43[0]  #547 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_43[1]  #547 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_43[2]  #547 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #547 (line in Coconut source)
        if _coconut_case_match_check_1:  #547 (line in Coconut source)
            est = _coconut_match_set_name_est  #547 (line in Coconut source)
            low = _coconut_match_set_name_low  #547 (line in Coconut source)
            high = _coconut_match_set_name_high  #547 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #547 (line in Coconut source)
            slowdown = (lambda old: None if old is None else _slowdown(est, *old))(baseline.get(name))  #548 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_ratio(est, lo, hi, other)) for [lo, hi, other] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #549 (line in Coconut source)
            else:  #549 (line in Coconut source)
                @_coconut_tco  #549 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #549 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)
                    _coconut_match_check_5 = False  #549 (line in Coconut source)
                    if TYPE_CHECKING:  #549 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_sentinel  #549 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_sentinel  #549 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_sentinel  #549 (line in Coconut source)
                        lo = _coconut_sentinel  #549 (line in Coconut source)
                        hi = _coconut_sentinel  #549 (line in Coconut source)
                        other = _coconut_sentinel  #549 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #549 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #549 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_args[0]  #549 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 3):  #549 (line in Coconut source)
                            _coconut_match_set_name_lo = _coconut_match_temp_44[0]  #549 (line in Coconut source)
                            _coconut_match_set_name_hi = _coconut_match_temp_44[1]  #549 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_match_temp_44[2]  #549 (line in Coconut source)
                            if not _coconut_match_kwargs:  #549 (line in Coconut source)
                                _coconut_match_check_5 = True  #549 (line in Coconut source)
                    if _coconut_match_check_5:  #549 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #549 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #549 (line in Coconut source)
                        other = _coconut_match_set_name_other  #549 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #549 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'ratio, is_ratio_right = maybe((None, True), (def ((lo, hi, other)) => _ratio(est, lo, hi, other)), compared)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #549 (line in Coconut source)
                    if _coconut_match_check_5 is False:  #549 (line in Coconut source)
                        raise _coconut_FunctionMatchError('ratio, is_ratio_right = maybe((None, True), (def ((lo, hi, other)) => _ratio(est, lo, hi, other)), compared)', _coconut_match_args)  #549 (line in Coconut source)
                    return _coconut_tail_call_of(_ratio)(est, lo, hi, other)  #549 (line in Coconut source)

            ratio, is_ratio_right = maybe((None, True), (((lambda _coconut_lambda_arg_0: ([(_ratio(est, lo, hi, other)) for [lo, hi, other] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), compared)  #549 (line in Coconut source)
            shown = "".join([  #550 (line in Coconut source)
                prettyEstimate(est),  #551 (line in Coconut source)
                "" if ratio is None else ", {_coconut_format_0:.2f}x".format(_coconut_format_0=(ratio)),  #552 (line in Coconut source)
                "" if slowdown is None else _show_slowdown(slowdown)])  #553 (line in Coconut source)
            is_fine = is_ratio_right and (slowdown is None or low <= slowdown <= high)  #555 (line in Coconut source)
            return _coconut_tail_call_of((result if is_fine else testFailed(""))._replace)(  #556 (line in Coconut source)
                resultDescription=shown, resultTime=result.resultTime)  #557 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #544 (line in Coconut source)
        if TYPE_CHECKING:  #544 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #544 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #544 (line in Coconut source)
                _coconut.match_already_handled()  #544 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, Just):  #544 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #544 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_1)[0]  #544 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, WithLoHi):  #544 (line in Coconut source)
                    _coconut.match_already_handled()  #544 (line in Coconut source)
                else:  #544 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #544 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #544 (line in Coconut source)
            else:  #544 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #544 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #544 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #542 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def _ratio(est: Estimate, low: float, high: float, other: Result) -> (_coconut.typing.Tuple[_coconut.typing.Optional[float], bool]):  #561 (line in Coconut source)
    """How many times as long as another benchmark it takes, and whether that's acceptable."""  #562 (line in Coconut source)
    return _coconut_tail_call_of(maybe)((None, True), lambda found:  #563 (line in Coconut source)
        ((lambda ratio: (ratio, low <= ratio <= high))((est.estMean / max(1, found.estimate.estMean))))  #564 (line in Coconut source)
        , _estimated(other))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #561 (line in Coconut source)


def _slowdown(est: Estimate, old: int, deviation: int) -> float:  #568 (line in Coconut source)
    """How many times as long as it used to take, or 1 if that could be chance."""  #569 (line in Coconut source)
    return 1.0 if abs(est.estMean - old) < max(2 * est.estStdev, deviation) else est.estMean / max(1, old)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slowdown)  #568 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def _show_slowdown(ratio: float) -> str:  #573 (line in Coconut source)
    _coconut_where_percents_0 = int((ratio - 1) * 100)  #575 (line in Coconut source)
    _coconut_where_word_0 = "more" if _coconut_where_percents_0 > 0 else "less"  #576 (line in Coconut source)


# Reporters:

#: the mean time that each benchmark had, and two standard deviations
    if not _coconut_where_percents_0:  #574 (line in Coconut source)
        return ",       same as baseline"  #574 (line in Coconut source)
    return _coconut_tail_call_of(", {_coconut_format_0:2} % {_coconut_format_1} than baseline".format(_coconut_format_0=(abs(_coconut_where_percents_0)), _coconut_format_1=(_coconut_where_word_0)).replace)(" %", "%")  #574 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_slowdown)  #573 (line in Coconut source)


if TYPE_CHECKING:  #582 (line in Coconut source)
    _Baseline: _coconut.typing.TypeAlias = 'T.Mapping[str, (_coconut.typing.Tuple[int, int])]'  #582 (line in Coconut source)
else:  #582 (line in Coconut source)
    _Baseline = _coconut_type_alias('_Baseline', 'T.Mapping[str, (_coconut.typing.Tuple[int, int])]', _coconut.globals())  #582 (line in Coconut source)

if TYPE_CHECKING:  #583 (line in Coconut source)
    _Row: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, int, int])'  #583 (line in Coconut source)
else:  #583 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[str, int, int])', _coconut.globals())  #583 (line in Coconut source)



@_coconut_tco  #586 (line in Coconut source)
def _read_baseline(contents: str) -> _Baseline:  #586 (line in Coconut source)
    """The results that --csv saved, but for any whose names aren't unique."""  #587 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #588 (line in Coconut source)
        lambda problem: error("The baseline isn't one that --csv saved: {_coconut_format_0}".format(_coconut_format_0=(problem))),  #589 (line in Coconut source)
        lambda rows:  #590 (line in Coconut source)
            _coconut_frozendict({name: found[0] for name, found in collectby(_coconut.operator.itemgetter((0)), rows, value_func=_coconut.operator.itemgetter((_coconut.slice(1, None)))).items() if len(found) == 1}),  #591 (line in Coconut source)
        _decode_csv(_Row, HasHeader(), contents))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_baseline)  #586 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def _path_reporter(tp: T.Any, write: _coconut.typing.Callable[[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]], IO[T.Any]]) -> Ingredient:  #597 (line in Coconut source)
    """Writes the benchmarks' results to the file that an option gives, if it does."""  #598 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)([Option(tp),], lambda options, tree: (fmap)(  #599 (line in Coconut source)
        lambda path: _coconut_partial(_write_results, _coconut_partial(write, path), testsNames(options, tree)),  #600 (line in Coconut source)
        lookupOption(tp, options).path))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_reporter)  #597 (line in Coconut source)


@do  #604 (line in Coconut source)
async def _write_results(  #605 (line in Coconut source)
    write: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]], IO[T.Any]], names: _coconut.typing.Sequence[TestName], statuses: StatusMap  #606 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #607 (line in Coconut source)
    results = await mapM(_coconut_base_compose(_wait_for, (atomically, 0, False)), statuses.values())  #608 (line in Coconut source)
    await write([  #609 (line in Coconut source)
        (name, found.estimate) for name, result in zip(names, results) for found in _estimated(result)])  #610 (line in Coconut source)
    return pure(lambda _: IO.__pure__(all((resultSuccessful(result) for result in results))))  #612 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_results)  #604 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def _write_csv(path: str, results: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]) -> IO[Unit]:  #615 (line in Coconut source)
    repeated = [name for name, times in collections.Counter((name for name, _ in results)).items() if times > 1]  #616 (line in Coconut source)
    if repeated:  #617 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(hPutStrLn(stderr, (  #618 (line in Coconut source)
            "CSV report cannot proceed, because name '{_coconut_format_0}' corresponds to two or more benchmarks.".format(_coconut_format_0=(repeated[0]))  #619 (line in Coconut source)
            + " Please disambiguate them.")),  #620 (line in Coconut source)
            exitFailure)  #621 (line in Coconut source)
    rows = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [("Name", "Mean (ps)", "2*Stdev (ps)"),], lambda: ((name, est.estMean, 2 * est.estStdev) for name, est in results))))  #622 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _encode_csv(rows).decode().replace("\r\n", "\n"))  #623 (line in Coconut source)


#: csvReporter :: Ingredient
#: -- for --csv, which saves the results for a spreadsheet, or for --baseline
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_csv)  #615 (line in Coconut source)


csvReporter: Ingredient = _path_reporter(CsvPath, _write_csv)  #628 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #628 (line in Coconut source)

#: svgReporter :: Ingredient
#: -- for --svg, which draws a bar for each result
svgReporter: Ingredient = _path_reporter(SvgPath, lambda path, results: writeFile(path, _svg(results)))  #632 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #632 (line in Coconut source)


def _svg(results: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]) -> str:  #635 (line in Coconut source)
    _coconut_where_longest_0 = max([1, *(est.estMean + 2 * est.estStdev for _, est in results)])  #642 (line in Coconut source)


    return "".join([  #636 (line in Coconut source)
        '<svg xmlns="http://www.w3.org/2000/svg" height="{_coconut_format_0}" width="960" font-size="16"'.format(_coconut_format_0=(55 * len(results) + 7))  #637 (line in Coconut source)
        + ' font-family="sans-serif" stroke-width="2">\n<g transform="translate(10 0)">\n',  #638 (line in Coconut source)
        *(_svg_bar(i, 360 * i // len(results), 940 / _coconut_where_longest_0, name, est) for i, (name, est) in enumerate(results)),  #639 (line in Coconut source)
        "</g>\n</svg>\n"])  #640 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg)  #635 (line in Coconut source)


def _svg_bar(i: int, hue: int, scale: float, name: str, est: Estimate) -> str:  #645 (line in Coconut source)
    _coconut_where_y_0 = 22 + 55 * i  #653 (line in Coconut source)
    _coconut_where_end_0, _coconut_where_spread_0 = scale * est.estMean, scale * 2 * est.estStdev  #654 (line in Coconut source)
    _coconut_where_dark_0 = "hsl({_coconut_format_0}, 100%, 40%)".format(_coconut_format_0=(hue))  #655 (line in Coconut source)


#: consoleBenchReporter :: Ingredient
#: -- tasty's reporter, for benchmarks
    return '''<g>
<title>{_coconut_format_0}</title>
<text fill="{_coconut_format_1}" y="{_coconut_format_2}">{_coconut_format_3} {_coconut_format_4}</text>
<rect y="{_coconut_format_5}" rx="5" height="22" width="{_coconut_format_6:.2f}" fill="hsl({_coconut_format_7}, 100%, 80%)" stroke="hsl({_coconut_format_8}, 100%, 55%)" />
<path stroke="{_coconut_format_9}" d="M{_coconut_format_10:.2f} {_coconut_format_11}v12m0 -6H{_coconut_format_12:.2f}m0 -6v12" />
</g>
'''.format(_coconut_format_0=(prettyEstimate(est)), _coconut_format_1=(_coconut_where_dark_0), _coconut_format_2=(_coconut_where_y_0), _coconut_format_3=(_escape(name.removeprefix("All."))), _coconut_format_4=(_show_time(est.estMean)), _coconut_format_5=(_coconut_where_y_0 + 6), _coconut_format_6=(_coconut_where_end_0), _coconut_format_7=(hue), _coconut_format_8=(hue), _coconut_format_9=(_coconut_where_dark_0), _coconut_format_10=(_coconut_where_end_0 - _coconut_where_spread_0), _coconut_format_11=(_coconut_where_y_0 + 11), _coconut_format_12=(_coconut_where_end_0 + _coconut_where_spread_0))  #652 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg_bar)  #645 (line in Coconut source)


consoleBenchReporter: Ingredient = TestReporter(  #660 (line in Coconut source)
    [*ingredientOptions(consoleTestReporter), Option(BaselinePath)],  #661 (line in Coconut source)
    lambda options, tree: (fmap)(  #662 (line in Coconut source)
        lambda report: _coconut_partial(_report_benchmarks, options, tree, report),  #663 (line in Coconut source)
    _console(options, tree)))  #662 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #660 (line in Coconut source)


if TYPE_CHECKING:  #668 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    def _console_report(reporter: Ingredient) -> _coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]:  #668 (line in Coconut source)
        """What tasty's reporter does."""  #668 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #668 (line in Coconut source)
else:  #668 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    @_coconut_match_params('1 reporter', {"reporter": 'Ingredient', "return": '_coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]'})  #669 (line in Coconut source)
    def _console_report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #668 (line in Coconut source)
        """What tasty's reporter does."""  #668 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #668 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #668 (line in Coconut source)

        if TYPE_CHECKING:  #668 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #668 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #668 (line in Coconut source)
        if not _coconut_match_check_6:  #671 (line in Coconut source)
            if TYPE_CHECKING:  #671 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #671 (line in Coconut source)
                report = _coconut_sentinel  #671 (line in Coconut source)
            if _coconut_match_args_len == 1:  #671 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #671 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TestReporter):  #671 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, TestReporter, 'TestReporter', 2)  #671 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #671 (line in Coconut source)
                        _coconut_match_set_name_report = _coconut_match_temp_46[1]  #671 (line in Coconut source)
                        if not _coconut_match_kwargs:  #671 (line in Coconut source)
                            _coconut_match_check_6 = True  #671 (line in Coconut source)
            if _coconut_match_check_6:  #671 (line in Coconut source)
                report = _coconut_match_set_name_report  #671 (line in Coconut source)

                return report  #671 (line in Coconut source)

        if not _coconut_match_check_6:  #672 (line in Coconut source)
            if TYPE_CHECKING:  #672 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #672 (line in Coconut source)
            if _coconut_match_args_len == 1:  #672 (line in Coconut source)
                if not _coconut_match_kwargs:  #672 (line in Coconut source)
                    _coconut_match_check_6 = True  #672 (line in Coconut source)
            if _coconut_match_check_6:  #672 (line in Coconut source)

                return _coconut_tail_call_of(error)("consoleTestReporter must be a TestReporter")  #672 (line in Coconut source)



        if _coconut_match_check_6 is False:  #668 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _console_report:', _coconut_match_args)  #668 (line in Coconut source)




_console = _console_report(consoleTestReporter)  #675 (line in Coconut source)


@do  #678 (line in Coconut source)
async def _report_benchmarks(  #679 (line in Coconut source)
    options: OptionSet, tree: Benchmark, report: Reporter, statuses: StatusMap  #680 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #681 (line in Coconut source)
    leaves = _leaves(options, tree)  #682 (line in Coconut source)
    baseline: _Baseline = await maybe(  #683 (line in Coconut source)
        IO.__pure__(_coconut_frozendict()), _coconut_base_compose(readFile, (_coconut_partial(fmap, _read_baseline), 0, False)), lookupOption(BaselinePath, options).path)  #684 (line in Coconut source)
    shown: _coconut.typing.Sequence[TVar[T.Any]] = await mapM(lambda _: newTVarIO(NotStarted()), leaves)  #686 (line in Coconut source)
# the statuses that tasty will report, which follow the real ones until the tests are done
    await forkIO(_follow(list(zip(statuses.values(), shown)), [  #688 (line in Coconut source)
        _coconut_complex_partial(_described, {0: baseline, 1: ".".join(leaf.path)}, 4, ()) for leaf in leaves]  #689 (line in Coconut source)
        , [_compared_status(leaves, list(statuses.values()), leaf.baseline) for leaf in leaves]))  #690 (line in Coconut source)
    return report(dict(zip(statuses, shown)))  #691 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report_benchmarks)  #678 (line in Coconut source)


if TYPE_CHECKING:  #694 (line in Coconut source)
    _Compared: _coconut.typing.TypeAlias = 'Maybe[(_coconut.typing.Tuple[float, float, TVar[T.Any]])]'  #694 (line in Coconut source)
else:  #694 (line in Coconut source)
    _Compared = _coconut_type_alias('_Compared', 'Maybe[(_coconut.typing.Tuple[float, float, TVar[T.Any]])]', _coconut.globals())  #694 (line in Coconut source)



@_coconut_tco  #697 (line in Coconut source)
def _compared_status(leaves: _coconut.typing.Sequence[_Leaf], statuses: _coconut.typing.Sequence[TVar[T.Any]], baseline: Maybe[(_coconut.typing.Tuple[float, float, Expr])]) -> _Compared:  #697 (line in Coconut source)
    """The status of the benchmark that one is compared with, if there's exactly one."""  #698 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #699 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #699 (line in Coconut source)
        _coconut_match_check_7 = False  #699 (line in Coconut source)
        if TYPE_CHECKING:  #699 (line in Coconut source)
            _coconut_match_set_name_low = _coconut_sentinel  #699 (line in Coconut source)
            _coconut_match_set_name_high = _coconut_sentinel  #699 (line in Coconut source)
            _coconut_match_set_name_pattern = _coconut_sentinel  #699 (line in Coconut source)
            low = _coconut_sentinel  #699 (line in Coconut source)
            high = _coconut_sentinel  #699 (line in Coconut source)
            pattern = _coconut_sentinel  #699 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #699 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #699 (line in Coconut source)
        if _coconut_match_args_len == 1:  #699 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_args[0]  #699 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 3):  #699 (line in Coconut source)
                _coconut_match_set_name_low = _coconut_match_temp_47[0]  #699 (line in Coconut source)
                _coconut_match_set_name_high = _coconut_match_temp_47[1]  #699 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_47[2]  #699 (line in Coconut source)
                if not _coconut_match_kwargs:  #699 (line in Coconut source)
                    _coconut_match_check_7 = True  #699 (line in Coconut source)
        if _coconut_match_check_7:  #699 (line in Coconut source)
            low = _coconut_match_set_name_low  #699 (line in Coconut source)
            high = _coconut_match_set_name_high  #699 (line in Coconut source)
            pattern = _coconut_match_set_name_pattern  #699 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #699 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'baseline `bind` (def ((low, high, pattern)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #699 (line in Coconut source)
        if _coconut_match_check_7 is False:  #699 (line in Coconut source)
            raise _coconut_FunctionMatchError('baseline `bind` (def ((low, high, pattern)) => (', _coconut_match_args)  #699 (line in Coconut source)
        return ((lambda found: Just((low, high, found[0])) if len(found) == 1 else nothing)(  #701 (line in Coconut source)
            [status for leaf, status in zip(leaves, statuses) if exprMatches(pattern, leaf.path)]))  #700 (line in Coconut source)

    return _coconut_tail_call_of((bind))(baseline, (_coconut_lambda_1))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared_status)  #697 (line in Coconut source)


@do  #705 (line in Coconut source)
async def _follow(  #706 (line in Coconut source)
    pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[TVar[T.Any], TVar[T.Any]])], describe: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any, Result], Result])], compared: _coconut.typing.Sequence[_Compared]  #707 (line in Coconut source)
    ) -> IO[Unit]:  #708 (line in Coconut source)
    is_done = await atomically((bind)(mapM(_update, list(zip(pairs, describe, compared))), _all_done))  #709 (line in Coconut source)
    return pure(()) if is_done else _follow(pairs, describe, compared)  #710 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #705 (line in Coconut source)


@_coconut_tco  #713 (line in Coconut source)
def _all_done(updates: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, bool])]) -> STM[bool]:  #713 (line in Coconut source)
    """Whether every test is, or waits if none of them have changed."""  #714 (line in Coconut source)
    if all((done for _, done in updates)):  #715 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(True)  #715 (line in Coconut source)
    if any((changed for changed, _ in updates)):  #716 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(False)  #716 (line in Coconut source)
    return retry  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_done)  #713 (line in Coconut source)


@do  #720 (line in Coconut source)
async def _update(  #721 (line in Coconut source)
    item: (_coconut.typing.Tuple[(_coconut.typing.Tuple[TVar[T.Any], TVar[T.Any]]), _coconut.typing.Callable[[T.Any, Result], Result], _Compared])  #722 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[bool, bool])]:  #723 (line in Coconut source)
    """Brings a test's shown status up to date, for whether that changed anything, and whether the test is done."""  #724 (line in Coconut source)
    (status, shown), describe, compared = item  #725 (line in Coconut source)
    new, old = await readTVar(status), await readTVar(shown)  #726 (line in Coconut source)
    if (isinstance)(old, Done):  #727 (line in Coconut source)
        return pure((False, True))  #728 (line in Coconut source)
    elif (isinstance)(new, Done):  #729 (line in Coconut source)
# (it wasn't run until the one it's compared with was done)
        if TYPE_CHECKING:  #731 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(((fmap)(lambda result: Just((low, high, result)), _wait_for(tv)))) for  #732 (line in Coconut source)
                [low, high, tv] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #731 (line in Coconut source)
        else:  #731 (line in Coconut source)
            @_coconut_tco  #731 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #731 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #731 (line in Coconut source)
                _coconut_match_check_8 = False  #731 (line in Coconut source)
                if TYPE_CHECKING:  #731 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_sentinel  #731 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_sentinel  #731 (line in Coconut source)
                    _coconut_match_set_name_tv = _coconut_sentinel  #731 (line in Coconut source)
                    low = _coconut_sentinel  #731 (line in Coconut source)
                    high = _coconut_sentinel  #731 (line in Coconut source)
                    tv = _coconut_sentinel  #731 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #731 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #731 (line in Coconut source)
                if _coconut_match_args_len == 1:  #731 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #731 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 3):  #731 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_48[0]  #731 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_48[1]  #731 (line in Coconut source)
                        _coconut_match_set_name_tv = _coconut_match_temp_48[2]  #731 (line in Coconut source)
                        if not _coconut_match_kwargs:  #731 (line in Coconut source)
                            _coconut_match_check_8 = True  #731 (line in Coconut source)
                if _coconut_match_check_8:  #731 (line in Coconut source)
                    low = _coconut_match_set_name_low  #731 (line in Coconut source)
                    high = _coconut_match_set_name_high  #731 (line in Coconut source)
                    tv = _coconut_match_set_name_tv  #731 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #731 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'other = await maybe(STM.__pure__(nothing), (def ((low, high, tv)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #731 (line in Coconut source)
                if _coconut_match_check_8 is False:  #731 (line in Coconut source)
                    raise _coconut_FunctionMatchError('other = await maybe(STM.__pure__(nothing), (def ((low, high, tv)) => (', _coconut_match_args)  #731 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda result: Just((low, high, result)), _wait_for(tv))  #732 (line in Coconut source)

        other = await maybe(STM.__pure__(nothing), (  #731 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(((fmap)(lambda result: Just((low, high, result)), _wait_for(tv)))) for  #732 (line in Coconut source)
            [low, high, tv] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #731 (line in Coconut source)
            , compared)  #733 (line in Coconut source)
        await writeTVar(shown, Done(describe(other, new.result)))  #734 (line in Coconut source)
        return pure((True, True))  #735 (line in Coconut source)
    elif new == old:  #736 (line in Coconut source)
        return pure((False, False))  #737 (line in Coconut source)
    else:  #738 (line in Coconut source)
        await writeTVar(shown, new)  #739 (line in Coconut source)
        return pure((True, False))  #740 (line in Coconut source)


#: benchIngredients :: [Ingredient]
#: -- listing the benchmarks, or running them

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update)  #720 (line in Coconut source)


benchIngredients: _coconut.typing.Sequence[Ingredient] = [  #745 (line in Coconut source)
    listingTests, composeReporters(consoleBenchReporter, composeReporters(csvReporter, svgReporter))]  #746 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #745 (line in Coconut source)


@do  #750 (line in Coconut source)
async def defaultMain(benchmarks: _coconut.typing.Iterable[Benchmark]) -> IO[Unit]:  #751 (line in Coconut source)
    """
    defaultMain :: [Benchmark] -> IO ()
    -- runs benchmarks, one at a time, and exits
    """  #755 (line in Coconut source)
    tree = testGroup("All", benchmarks)  #756 (line in Coconut source)
    options = await parseOptions(benchIngredients, tree)  #757 (line in Coconut source)
# (tasty would show how long it took to do each benchmark)
    alone = setOption(NumThreads(1), setOption(MinDurationToReport(10**12), options))  #759 (line in Coconut source)
    went_well = await maybe(IO.__pure__(False), ident, tryIngredients(benchIngredients, alone, tree))  #760 (line in Coconut source)
    return exitSuccess if went_well else exitFailure  #761 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #750 (line in Coconut source)


__all__ = [  #764 (line in Coconut source)
    "RelStDev",  #765 (line in Coconut source)
    "FailIfSlower",  #766 (line in Coconut source)
    "FailIfFaster",  #767 (line in Coconut source)
    "TimeMode",  #768 (line in Coconut source)
    "CsvPath",  #769 (line in Coconut source)
    "SvgPath",  #770 (line in Coconut source)
    "BaselinePath",  #771 (line in Coconut source)
    "Estimate",  #772 (line in Coconut source)
    "WithLoHi",  #773 (line in Coconut source)
    "Benchmarkable",  #774 (line in Coconut source)
    "measureCpuTimeAndStDev",  #775 (line in Coconut source)
    "measureCpuTime",  #776 (line in Coconut source)
    "Env",  #777 (line in Coconut source)
    "nf",  #778 (line in Coconut source)
    "whnf",  #779 (line in Coconut source)
    "nfIO",  #780 (line in Coconut source)
    "whnfIO",  #781 (line in Coconut source)
    "nfAppIO",  #782 (line in Coconut source)
    "whnfAppIO",  #783 (line in Coconut source)
    "bench",  #784 (line in Coconut source)
    "bgroup",  #785 (line in Coconut source)
    "env",  #786 (line in Coconut source)
    "envWithCleanup",  #787 (line in Coconut source)
    "bcompare",  #788 (line in Coconut source)
    "bcompareWithin",  #789 (line in Coconut source)
    "locateBenchmark",  #790 (line in Coconut source)
    "mapLeafBenchmarks",  #791 (line in Coconut source)
    "prettyEstimate",  #792 (line in Coconut source)
    "csvReporter",  #793 (line in Coconut source)
    "svgReporter",  #794 (line in Coconut source)
    "consoleBenchReporter",  #795 (line in Coconut source)
    "benchIngredients",  #796 (line in Coconut source)
    "Benchmark",  #797 (line in Coconut source)
    "CpuTime",  #798 (line in Coconut source)
    "WallTime"]  #799 (line in Coconut source)
