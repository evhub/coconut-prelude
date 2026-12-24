#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdbb4808e

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.deriving import deriving  #37 (line in Coconut source)
from prelude.base.deriving import Read  #37 (line in Coconut source)
from prelude.base.do_notation import do  #38 (line in Coconut source)
from prelude.base.io import IO  #39 (line in Coconut source)
from prelude.base.io import readFile  #39 (line in Coconut source)
from prelude.base.io import writeFile  #39 (line in Coconut source)
from prelude.base.show import show  #40 (line in Coconut source)
from prelude.base.types import Just  #41 (line in Coconut source)
from prelude.base.types import Maybe  #41 (line in Coconut source)
from prelude.base.types import Nothing  #41 (line in Coconut source)
from prelude.base.types import Unit  #41 (line in Coconut source)
from prelude.base.types import either  #41 (line in Coconut source)
from prelude.base.types import error  #41 (line in Coconut source)
from prelude.base.types import maybe  #41 (line in Coconut source)
from prelude.base.types import nothing  #41 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #43 (line in Coconut source)
from prelude.Control.DeepSeq import force  #44 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #44 (line in Coconut source)
from prelude.Control.Monad import mapM  #45 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #45 (line in Coconut source)
from prelude.Data.Csv import HasHeader  #46 (line in Coconut source)
from prelude.Data.Csv import decode as _decode_csv  #46 (line in Coconut source)
from prelude.Data.Csv import encode as _encode_csv  #46 (line in Coconut source)
from prelude.System.Exit import exitFailure  #47 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #47 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #48 (line in Coconut source)
from prelude.System.IO import stderr  #48 (line in Coconut source)
from prelude.Test.Tasty import withResource  #49 (line in Coconut source)
from prelude.Test.Tasty.CmdLine import parseOptions  #50 (line in Coconut source)
from prelude.Test.Tasty.Core import After  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import AllSucceed  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import AskOptions  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import PlusTestOptions  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import SingleTest  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import TestGroup  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import WithResource  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import after_  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import testGroup  #51 (line in Coconut source)
from prelude.Test.Tasty.Core import trivialFold  #51 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Ingredient  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Reporter  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import TestReporter  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import composeReporters  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import ingredientOptions  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import tryIngredients  #55 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ConsoleReporter import MinDurationToReport  #58 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ConsoleReporter import consoleTestReporter  #58 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import listingTests  #59 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import testsNames  #59 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #60 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #60 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #60 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #60 (line in Coconut source)
from prelude.Test.Tasty.Options import setOption  #60 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NoTimeout  #61 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import NumThreads  #61 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import Timeout  #61 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import TimeoutAfter  #61 (line in Coconut source)
from prelude.Test.Tasty.Patterns import exprMatches  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns import parseExpr  #62 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NF  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Path  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #63 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Sub  #63 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #64 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #64 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #64 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #64 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #64 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #64 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #64 (line in Coconut source)
from prelude.Test.Tasty.Run import Done  #65 (line in Coconut source)
from prelude.Test.Tasty.Run import NotStarted  #65 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #65 (line in Coconut source)
from prelude.Text.Read import readMaybe  #66 (line in Coconut source)


#: a TestTree, with a Benchmarkable at each of its leaves
if TYPE_CHECKING:  #70 (line in Coconut source)
    Benchmark = _coconut.TypeAliasType("Benchmark", 'TestTree')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #101 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #101 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #101 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #119 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #142 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #143 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #143 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #143 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #157 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #157 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #157 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #172 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #172 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #172 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #186 (line in Coconut source)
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

@deriving(Read)  #203 (line in Coconut source)
class Estimate(_coconut.typing.NamedTuple("Estimate", [("estMean", 'int'), ("estStdev", 'int')])):  #204 (line in Coconut source)
    """
    data Estimate = Estimate {estMean :: Measurement, estStdev :: Word64}
    -- how long something takes, on average, and the standard deviation
    """  #208 (line in Coconut source)


    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('estMean', 'estStdev')  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        estMean: int  #204 (line in Coconut source)
        estStdev: int  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (estMean, estStdev,) = _coconut.data_field_getters(2)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('estMean', 'estStdev'))  #204 (line in Coconut source)

@deriving(Read)  #211 (line in Coconut source)
class WithLoHi(_coconut.typing.NamedTuple("WithLoHi", [("estimate", 'Estimate'), ("low", 'float'), ("high", 'float')])):  #212 (line in Coconut source)
    """
    data WithLoHi a = WithLoHi a Double Double
    -- how much faster or slower than another it can be. A benchmark's result
    --  is one, shown as the description, which the reporters read
    """  #217 (line in Coconut source)


    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('estimate', 'low', 'high')  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        estimate: Estimate  #212 (line in Coconut source)
        low: float  #212 (line in Coconut source)
        high: float  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (estimate, low, high,) = _coconut.data_field_getters(3)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('estimate', 'low', 'high'))  #212 (line in Coconut source)

if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _clock(mode: TimeMode) -> int:  #220 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #220 (line in Coconut source)
            if _coconut.isinstance(mode, CpuTime) or _coconut.isinstance(mode, WallTime):  #220 (line in Coconut source)
                pass  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #220 (line in Coconut source)
        if _coconut.isinstance(mode, CpuTime):  #222 (line in Coconut source)
            return _time.process_time_ns()  #222 (line in Coconut source)
        if _coconut.isinstance(mode, WallTime):  #223 (line in Coconut source)
            return _time.perf_counter_ns()  #223 (line in Coconut source)


        raise _coconut.NotImplementedError  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'TimeMode', "return": 'int'})  #221 (line in Coconut source)
    def _clock(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not _coconut_match_check_0:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CpuTime):  #222 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, CpuTime, 'CpuTime', 0)  #222 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_0 = True  #222 (line in Coconut source)
            if _coconut_match_check_0:  #222 (line in Coconut source)

                return _coconut_tail_call_of(_time.process_time_ns)()  #222 (line in Coconut source)

        if not _coconut_match_check_0:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WallTime):  #223 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WallTime, 'WallTime', 0)  #223 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_0 = True  #223 (line in Coconut source)
            if _coconut_match_check_0:  #223 (line in Coconut source)

                return _coconut_tail_call_of(_time.perf_counter_ns)()  #223 (line in Coconut source)



        if _coconut_match_check_0 is False:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clock:', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




class Benchmarkable(_coconut.typing.NamedTuple("Benchmarkable", [("unBenchmarkable", '_coconut.typing.Callable[[int], IO[T.Any]]')]), IsTest):  #226 (line in Coconut source)
    """
    newtype Benchmarkable = Benchmarkable {unBenchmarkable :: Word64 -> IO ()}
    -- runs something a number of times. Make one with nf, whnf, nfIO, ...
    """  #230 (line in Coconut source)
    __slots__ = ()  #226 (line in Coconut source)
    _coconut_is_data = True  #226 (line in Coconut source)
    __match_args__ = ('unBenchmarkable',)  #226 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #226 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #226 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #226 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #226 (line in Coconut source)
    def __eq__(self, other):  #226 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #226 (line in Coconut source)
    def __hash__(self):  #226 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #226 (line in Coconut source)
    if not TYPE_CHECKING:  #226 (line in Coconut source)
        unBenchmarkable: _coconut.typing.Callable[[int], IO[T.Any]]  #226 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #226 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #226 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #226 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #226 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #226 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unBenchmarkable,) = _coconut.data_field_getters(1)  #226 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #226 (line in Coconut source)
    __testOptions__ = [Option(RelStDev), Option(FailIfSlower), Option(FailIfFaster), Option(TimeMode)]  #231 (line in Coconut source)

    @_coconut_tco  #233 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #233 (line in Coconut source)
        if lookupOption(NumThreads, options).getNumThreads != 1:  #234 (line in Coconut source)
            return _coconut_tail_call_of(pure)(testFailed("Benchmarks must not be run concurrently. Please pass -j1."))  #235 (line in Coconut source)
        low, high = 1 - lookupOption(FailIfFaster, options).bound, 1 + lookupOption(FailIfSlower, options).bound  #236 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda est: testPassed(show(WithLoHi(est, low, high))),  #240 (line in Coconut source)
            _measure_until(  #237 (line in Coconut source)
            lambda est: report(Progress(prettyEstimate(est), 0.0)),  #238 (line in Coconut source)
            lookupOption(TimeMode, options), lookupOption(Timeout, options), lookupOption(RelStDev, options), self))  #239 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unBenchmarkable',))  #237 (line in Coconut source)

@do  #243 (line in Coconut source)
async def _measure(mode: TimeMode, n: int, b: Benchmarkable) -> IO[int]:  #244 (line in Coconut source)
    """How long n iterations take."""  #245 (line in Coconut source)
    _gc.collect()  #246 (line in Coconut source)
    start = _clock(mode)  #247 (line in Coconut source)
    await b.unBenchmarkable(n)  #248 (line in Coconut source)
    return pure((_clock(mode) - start) * 1000)  #249 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measure)  #243 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _predict(t1: float, t2: float) -> Estimate:  #252 (line in Coconut source)
    """The time of an iteration, given the times of one and of two of them."""  #253 (line in Coconut source)
    _coconut_where_t_0 = t1 / 5 + 2 * (t2 / 5)  #256 (line in Coconut source)


#: how far off the clock can be
    return _coconut_tail_call_of(Estimate)(int(_coconut_where_t_0), int(_math.hypot(t1 - _coconut_where_t_0, t2 - 2 * _coconut_where_t_0)))  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_predict)  #252 (line in Coconut source)


_precision = 10**9  #260 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _predict_perturbed(t1: int, t2: int) -> Estimate:  #263 (line in Coconut source)
    """_predict, but with the worst standard deviation that the clock's precision allows."""  #264 (line in Coconut source)
    return _coconut_tail_call_of(Estimate)(_predict(t1, t2).estMean, max(  #265 (line in Coconut source)
        _predict(t1 - _precision, t2 + _precision).estStdev, _predict(t1 + _precision, t2 - _precision).estStdev))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_predict_perturbed)  #263 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    def _is_out_of_time(timeout: Timeout, so_far: int) -> bool:  #270 (line in Coconut source)
        """Whether running the next batch would take too long."""  #270 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #270 (line in Coconut source)
            if _coconut.isinstance(timeout, _coconut.unhandled_data_type(NoTimeout, 0)[0] or NoTimeout) or _coconut.isinstance(timeout, _coconut.unhandled_data_type(TimeoutAfter, 2)[0] or TimeoutAfter):  #270 (line in Coconut source)
                pass  #270 (line in Coconut source)
            else:  #270 (line in Coconut source)
                _coconut.match_must_be_total(timeout)  #270 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NoTimeout, 'NoTimeout', 0)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TimeoutAfter, 'TimeoutAfter', 2)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NoTimeout, _coconut.typing.cast(NoTimeout, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #273 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_0):  #273 (line in Coconut source)
            return False  #273 (line in Coconut source)
        if _coconut.isinstance(timeout, TimeoutAfter):  #274 (line in Coconut source)
            micros = _coconut.fields_of(TimeoutAfter)(timeout)[0]  #274 (line in Coconut source)
            return so_far * 12 // (10 * 10**6) >= micros  #274 (line in Coconut source)


        raise _coconut.NotImplementedError  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    @_coconut_match_params('1 timeout, so_far', {"timeout": 'Timeout', "so_far": 'int', "return": 'bool'})  #270 (line in Coconut source)
    def _is_out_of_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """Whether running the next batch would take too long."""  #270 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        if not _coconut_match_check_1:  #273 (line in Coconut source)
            if _coconut_match_args_len == 2:  #273 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoTimeout):  #273 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, NoTimeout, 'NoTimeout', 0)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)

                return False  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("so_far" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("so_far")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TimeoutAfter):  #274 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, TimeoutAfter, 'TimeoutAfter', 2)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    _coconut_match_set_name_so_far = _coconut_match_temp_7  #274 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_micros = _coconut_match_temp_8[0]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_1 = True  #274 (line in Coconut source)
            if _coconut_match_check_1:  #274 (line in Coconut source)
                micros = _coconut_match_set_name_micros  #274 (line in Coconut source)
                so_far = _coconut_match_set_name_so_far  #274 (line in Coconut source)

                return so_far * 12 // (10 * 10**6) >= micros  #274 (line in Coconut source)



        if _coconut_match_check_1 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_out_of_time:', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




@do  #277 (line in Coconut source)
async def _measure_until(  #278 (line in Coconut source)
    report: _coconut.typing.Callable[[Estimate], IO[T.Any]], mode: TimeMode, timeout: Timeout, target: RelStDev, b: Benchmarkable  #279 (line in Coconut source)
    ) -> IO[Estimate]:  #280 (line in Coconut source)
    """Runs batches of twice as many iterations each time, until two of them are consistent."""  #281 (line in Coconut source)
    first = await _measure(mode, 1, b)  #282 (line in Coconut source)

    @do  #284 (line in Coconut source)
    async def go(n: int, t1: int, so_far: int) -> IO[Estimate]:  #285 (line in Coconut source)
        t2 = await _measure(mode, 2 * n, b)  #286 (line in Coconut source)
        batch = _predict_perturbed(t1, t2)  #287 (line in Coconut source)
        est = Estimate(batch.estMean // n, batch.estStdev // n)  #288 (line in Coconut source)
        await report(est)  #289 (line in Coconut source)
        is_exact = batch.estStdev < target.relStDev * batch.estMean  #290 (line in Coconut source)
        return pure(est) if is_exact or _is_out_of_time(timeout, so_far + t1 + 3 * t2) else go(2 * n, t2, so_far + t1)  #291 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"int": lambda: int, "IO": lambda: IO, "Estimate": lambda: Estimate})  #284 (line in Coconut source)


    return pure(Estimate(first, 0)) if target.relStDev == _math.inf else go(1, first, 0)  #293 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measure_until)  #277 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def measureCpuTimeAndStDev(timeout: Timeout, target: RelStDev, b: Benchmarkable) -> IO[(_coconut.typing.Tuple[float, float])]:  #296 (line in Coconut source)
    """
    measureCpuTimeAndStDev :: Timeout -> RelStDev -> Benchmarkable -> IO (Double, Double)
    -- in seconds
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #301 (line in Coconut source)
        lambda est: (est.estMean / 1e12, est.estStdev / 1e12),  #302 (line in Coconut source)
        _measure_until(lambda _: IO.__pure__(()), CpuTime(), timeout, target, b))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measureCpuTimeAndStDev)  #296 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def measureCpuTime(timeout: Timeout, target: RelStDev, b: Benchmarkable) -> IO[float]:  #306 (line in Coconut source)
    """
    measureCpuTime :: Timeout -> RelStDev -> Benchmarkable -> IO Double
    -- how long something takes, in seconds, without running it as a test:
    --  measureCpuTime(mkTimeout(10**6), RelStDev(0.05), nf(fibo, 10))
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), measureCpuTimeAndStDev(timeout, target, b))  #312 (line in Coconut source)


# What to run:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measureCpuTime)  #306 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #325 (line in Coconut source)
if TYPE_CHECKING:  #318 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #318 (line in Coconut source)
        __match_args__ = ('getEnv',)  #318 (line in Coconut source)
        def __new__(cls, getEnv: 'IO[_coconut_typevar_A_0]'):  #318 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #318 (line in Coconut source)
        @_coconut.property  #318 (line in Coconut source)
        def getEnv(self) -> 'IO[_coconut_typevar_A_0]':  #318 (line in Coconut source)
            raise _coconut.NotImplementedError()  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.typing.NamedTuple("Env", [("getEnv", 'IO[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #318 (line in Coconut source)
        __slots__ = ()  #318 (line in Coconut source)
class Env(_coconut_data_fields_Env[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #318 (line in Coconut source)
    """
    What env gives its function: an environment that doesn't exist until its
    benchmarks are run, for nf and the others to be given as the argument. fmap
    gets something out of it.
    """  #323 (line in Coconut source)

    __slots__ = ()  #318 (line in Coconut source)
    _coconut_is_data = True  #318 (line in Coconut source)
    __match_args__ = ('getEnv',)  #318 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #318 (line in Coconut source)
    def __eq__(self, other):  #318 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #318 (line in Coconut source)
    def __hash__(self):  #318 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #318 (line in Coconut source)
    if not TYPE_CHECKING:  #318 (line in Coconut source)
        getEnv: IO[_coconut_typevar_A_0]  #318 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #318 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #318 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #318 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #318 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #318 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getEnv,) = _coconut.data_field_getters(1)  #318 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #318 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Env[_coconut_typevar_B_0]:  #325 (line in Coconut source)
# (pyright takes the B of IO's fmap for another type than this one)
        return Env(T.cast(T.Any, fmap(func, self.getEnv)))  #327 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getEnv',))  #327 (line in Coconut source)

if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def _with_argument(func: _coconut.typing.Callable[[T.Any], Benchmarkable], x: T.Any) -> Benchmarkable:  #330 (line in Coconut source)
        """Benchmarks something that needs an argument, which might be in an Env."""  #330 (line in Coconut source)

        if _coconut.isinstance(x, Env):  #333 (line in Coconut source)
            io = x.getEnv  #333 (line in Coconut source)
            return Benchmarkable(lambda n: (bind)(io, (lambda x: func(x).unBenchmarkable(n))))  #333 (line in Coconut source)
        return func(x)  #334 (line in Coconut source)


else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[T.Any], Benchmarkable]', "x": 'T.Any', "return": 'Benchmarkable'})  #331 (line in Coconut source)
    def _with_argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)
        """Benchmarks something that needs an argument, which might be in an Env."""  #330 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #330 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
        if not _coconut_match_check_2:  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Env):  #333 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Env and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Env, 'Env', 1)  #333 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_io = _coconut_match_temp_10[0]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_match_check_2:  #333 (line in Coconut source)
                func = _coconut_match_set_name_func  #333 (line in Coconut source)
                io = _coconut_match_set_name_io  #333 (line in Coconut source)

                return Benchmarkable(lambda n: (bind)(io, (lambda x: func(x).unBenchmarkable(n))))  #333 (line in Coconut source)

        if not _coconut_match_check_2:  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #334 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #334 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #334 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_2 = True  #334 (line in Coconut source)
            if _coconut_match_check_2:  #334 (line in Coconut source)
                func = _coconut_match_set_name_func  #334 (line in Coconut source)
                x = _coconut_match_set_name_x  #334 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #334 (line in Coconut source)



        if _coconut_match_check_2 is False:  #330 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_argument:', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)




def _of_function(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], Benchmarkable]):  #337 (line in Coconut source)
    return lambda x: Benchmarkable(lambda n: IO(lambda: consume(map(func, _it.repeat(x, n)))))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_function)  #337 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def nf(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: _coconut.typing.Union[_coconut_typevar_A_1, Env[_coconut_typevar_A_1]]) -> Benchmarkable:  #341 (line in Coconut source)
    """
    nf :: NFData b => (a -> b) -> a -> Benchmarkable
    -- func(x), and evaluating all of what it returns (see Control.DeepSeq)
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(_of_function(_coconut_base_compose(func, (rnf, 0, False))), x)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nf)  #341 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def whnf(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: _coconut.typing.Union[_coconut_typevar_A_2, Env[_coconut_typevar_A_2]]) -> Benchmarkable:  #349 (line in Coconut source)
    """
    whnf :: (a -> b) -> a -> Benchmarkable
    -- only func(x), which might return something lazy
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(_of_function(func), x)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnf)  #349 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def nfIO(io: IO[T.Any]) -> Benchmarkable:  #357 (line in Coconut source)
    """
    nfIO :: NFData a => IO a -> Benchmarkable
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(whnfIO)((fmap)(rnf, io))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfIO)  #357 (line in Coconut source)


def whnfIO(io: IO[T.Any]) -> Benchmarkable:  #364 (line in Coconut source)
    """
    whnfIO :: IO a -> Benchmarkable
    """  #367 (line in Coconut source)
    return Benchmarkable(lambda n: replicateM_(n, io))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfIO)  #364 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def nfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_3], IO[T.Any]], x: _coconut.typing.Union[_coconut_typevar_A_3, Env[_coconut_typevar_A_3]]) -> Benchmarkable:  #371 (line in Coconut source)
    """
    nfAppIO :: NFData b => (a -> IO b) -> a -> Benchmarkable
    -- nfIO(func(x)), calling func each time
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(lambda x: nfIO((bind)(IO.__pure__(x), func)), x)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfAppIO)  #371 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #379 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def whnfAppIO(func: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[T.Any]], x: _coconut.typing.Union[_coconut_typevar_A_4, Env[_coconut_typevar_A_4]]) -> Benchmarkable:  #379 (line in Coconut source)
    """
    whnfAppIO :: (a -> IO b) -> a -> Benchmarkable
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(_with_argument)(lambda x: whnfIO((bind)(IO.__pure__(x), func)), x)  #383 (line in Coconut source)


# Trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whnfAppIO)  #379 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def bench(name: str, b: Benchmarkable) -> Benchmark:  #389 (line in Coconut source)
    """
    bench :: String -> Benchmarkable -> Benchmark
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, b)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bench)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def bgroup(name: str, benchmarks: _coconut.typing.Iterable[Benchmark]) -> Benchmark:  #396 (line in Coconut source)
    """
    bgroup :: String -> [Benchmark] -> Benchmark
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(name, benchmarks)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgroup)  #396 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def env(setup: IO[_coconut_typevar_A_5], func: _coconut.typing.Callable[[Env[_coconut_typevar_A_5]], Benchmark]) -> Benchmark:  #403 (line in Coconut source)
    """
    env :: NFData env => IO env -> (env -> Benchmark) -> Benchmark
    -- benchmarks that need something that shouldn't be timed. func is given
    --  an Env (a lazy pattern, in Haskell), to pass to nf and the like:

        env(readFile("words"), words => bgroup("words", [
            bench("sort", nf(sorted, words)),
            bench("length", nf(len, words)),
        ]))
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(envWithCleanup)(setup, lambda _: IO.__pure__(()), func)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #403 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def envWithCleanup(setup: IO[_coconut_typevar_A_6], cleanup: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[T.Any]], func: _coconut.typing.Callable[[Env[_coconut_typevar_A_6]], Benchmark]) -> Benchmark:  #417 (line in Coconut source)
    """
    envWithCleanup :: NFData env => IO env -> (env -> IO a) -> (env -> Benchmark) -> Benchmark
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(withResource)((fmap)(force, setup), cleanup, _coconut_base_compose(Env, (func, 0, False)))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envWithCleanup)  #417 (line in Coconut source)


_bcompare_prefix = "tasty-bench"  #424 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def bcompare(pattern: str, benchmark: Benchmark) -> Benchmark:  #427 (line in Coconut source)
    """
    bcompare :: String -> Benchmark -> Benchmark
    -- also shows how many times slower it is than the benchmark that a pattern
    --  selects (such as its name; see Test.Tasty.Patterns)
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(bcompareWithin)(-_math.inf, _math.inf, pattern, benchmark)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcompare)  #427 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def bcompareWithin(low: float, high: float, pattern: str, benchmark: Benchmark) -> Benchmark:  #436 (line in Coconut source)
    """
    bcompareWithin :: Double -> Double -> String -> Benchmark -> Benchmark
    -- bcompare, failing unless it takes from low to high times as long:
    --  bcompareWithin(2, 3, "first", ...) has to be two or three times slower
    """  #441 (line in Coconut source)
    _coconut_case_match_to_0 = parseExpr(pattern)  #442 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #443 (line in Coconut source)
    if TYPE_CHECKING:  #443 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #443 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #443 (line in Coconut source)
        e = _coconut_sentinel  #443 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #443 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #443 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #443 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_13[0]  #443 (line in Coconut source)
            _coconut_case_match_check_0 = True  #443 (line in Coconut source)
    if _coconut_case_match_check_0:  #443 (line in Coconut source)
        e = _coconut_match_set_name_e  #443 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #443 (line in Coconut source)
        return _coconut_tail_call_of(after_)(AllSucceed(), And(StringLit(f"{_bcompare_prefix} {low} {high}"), e), benchmark)  #443 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #444 (line in Coconut source)
        if TYPE_CHECKING:  #444 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #444 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #444 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #444 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #444 (line in Coconut source)
                _coconut_case_match_check_0 = True  #444 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #444 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Could not parse bcompare pattern {pattern}")  #444 (line in Coconut source)


# Finding benchmarks:


    if _coconut_case_match_check_0 is False:  #442 (line in Coconut source)
        if TYPE_CHECKING:  #442 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #442 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #442 (line in Coconut source)
                _coconut.match_already_handled()  #442 (line in Coconut source)
            else:  #442 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #442 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #442 (line in Coconut source)

    raise _coconut_MatchError('match parseExpr(pattern):', _coconut_case_match_to_0)  #442 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcompareWithin)  #436 (line in Coconut source)


def locateBenchmark(path: _coconut.typing.Sequence[str]) -> Expr:  #450 (line in Coconut source)
    """
    locateBenchmark :: [String] -> Expr
    -- what selects the benchmark with a name and those of the groups it's in,
    --  from the inside out: bcompare(printAwkExpr(locateBenchmark(path)), ...)
    """  #455 (line in Coconut source)
    return reduce(And, [EQ(Field(Sub(NF(), IntLit(i))), StringLit(name)) for i, name in enumerate(path)] or [IntLit(1),])  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locateBenchmark)  #450 (line in Coconut source)


if TYPE_CHECKING:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    def mapLeafBenchmarks(func: _coconut.typing.Callable[[_coconut.typing.Sequence[str], Benchmark], Benchmark], tree: Benchmark, path: _coconut.typing.Sequence[str]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> Benchmark:  #459 (line in Coconut source)
        """
    mapLeafBenchmarks :: ([String] -> Benchmark -> Benchmark) -> Benchmark -> Benchmark
    -- changes each bench, given its name and those of its groups, from the
    --  inside out, such as to bcompare them all with those of another group
    """  #459 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #459 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(SingleTest, 2)[0] or SingleTest) or _coconut.isinstance(tree, _coconut.unhandled_data_type(TestGroup, 2)[0] or TestGroup) or _coconut.isinstance(tree, _coconut.unhandled_data_type(PlusTestOptions, 2)[0] or PlusTestOptions) or _coconut.isinstance(tree, _coconut.unhandled_data_type(WithResource, 2)[0] or WithResource) or _coconut.isinstance(tree, _coconut.unhandled_data_type(AskOptions, 1)[0] or AskOptions) or _coconut.isinstance(tree, _coconut.unhandled_data_type(After, 3)[0] or After):  #459 (line in Coconut source)
                pass  #459 (line in Coconut source)
            else:  #459 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #459 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SingleTest, 'SingleTest', 2)  # type: _coconut_matched_fields  #466 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TestGroup, 'TestGroup', 2)  # type: _coconut_matched_fields  #467 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PlusTestOptions, 'PlusTestOptions', 2)  # type: _coconut_matched_fields  #469 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WithResource, 'WithResource', 2)  # type: _coconut_matched_fields  #470 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, AskOptions, 'AskOptions', 1)  # type: _coconut_matched_fields  #471 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, After, 'After', 3)  # type: _coconut_matched_fields  #472 (line in Coconut source)
        if _coconut.isinstance(tree, SingleTest):  #466 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(SingleTest)(tree)[0]  #466 (line in Coconut source)
            leaf = tree  #466 (line in Coconut source)
            return func([_coconut_case_name_0, *path], leaf)  #466 (line in Coconut source)
        if _coconut.isinstance(tree, TestGroup):  #467 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(TestGroup)(tree)[0]  #467 (line in Coconut source)
            trees = _coconut.fields_of(TestGroup)(tree)[1]  #467 (line in Coconut source)
            return TestGroup(_coconut_case_name_1, [mapLeafBenchmarks(func, tree, [_coconut_case_name_1, *path]) for tree in trees])  #468 (line in Coconut source)
        if _coconut.isinstance(tree, PlusTestOptions):  #469 (line in Coconut source)
            change = _coconut.fields_of(PlusTestOptions)(tree)[0]  #469 (line in Coconut source)
            _coconut_case_tree_0 = _coconut.fields_of(PlusTestOptions)(tree)[1]  #469 (line in Coconut source)
            return PlusTestOptions(change, mapLeafBenchmarks(func, _coconut_case_tree_0, path))  #469 (line in Coconut source)
        if _coconut.isinstance(tree, WithResource):  #470 (line in Coconut source)
            spec = _coconut.fields_of(WithResource)(tree)[0]  #470 (line in Coconut source)
            _coconut_case_tree_1 = _coconut.fields_of(WithResource)(tree)[1]  #470 (line in Coconut source)
            return WithResource(spec, _coconut_base_compose(_coconut_case_tree_1, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #470 (line in Coconut source)
        if _coconut.isinstance(tree, AskOptions):  #471 (line in Coconut source)
            _coconut_case_tree_2 = _coconut.fields_of(AskOptions)(tree)[0]  #471 (line in Coconut source)
            return AskOptions(_coconut_base_compose(_coconut_case_tree_2, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #471 (line in Coconut source)
        if _coconut.isinstance(tree, After):  #472 (line in Coconut source)
            dependency = _coconut.fields_of(After)(tree)[0]  #472 (line in Coconut source)
            pattern = _coconut.fields_of(After)(tree)[1]  #472 (line in Coconut source)
            _coconut_case_tree_3 = _coconut.fields_of(After)(tree)[2]  #472 (line in Coconut source)
            return After(dependency, pattern, mapLeafBenchmarks(func, _coconut_case_tree_3, path))  #473 (line in Coconut source)


        raise _coconut.NotImplementedError  #459 (line in Coconut source)
else:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    @_coconut_match_params('2 func, tree, path=()', {"func": '_coconut.typing.Callable[[_coconut.typing.Sequence[str], Benchmark], Benchmark]', "tree": 'Benchmark', "path": '_coconut.typing.Sequence[str]', "return": 'Benchmark'})  #464 (line in Coconut source)
    def mapLeafBenchmarks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #459 (line in Coconut source)
        """
    mapLeafBenchmarks :: ([String] -> Benchmark -> Benchmark) -> Benchmark -> Benchmark
    -- changes each bench, given its name and those of its groups, from the
    --  inside out, such as to bcompare them all with those of another group
    """  #459 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #459 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #459 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #459 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #459 (line in Coconut source)
        if not _coconut_match_check_3:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #466 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #466 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #466 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, SingleTest):  #466 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_15  #466 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_16  #466 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, SingleTest, 'SingleTest', 2)  # type: _coconut_matched_fields  #466 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #466 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[0]  #466 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_sentinel:  #466 (line in Coconut source)
                            _coconut_match_temp_17 = ()  #466 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_17  #466 (line in Coconut source)
                        if not _coconut_match_kwargs:  #466 (line in Coconut source)
                            _coconut_match_check_3 = True  #466 (line in Coconut source)
            if _coconut_match_check_3:  #466 (line in Coconut source)
                func = _coconut_match_set_name_func  #466 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #466 (line in Coconut source)
                name = _coconut_match_set_name_name  #466 (line in Coconut source)
                path = _coconut_match_set_name_path  #466 (line in Coconut source)

                return _coconut_tail_call_of(func)([name, *path], leaf)  #466 (line in Coconut source)

        if not _coconut_match_check_3:  #467 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #467 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #467 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #467 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #467 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #467 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TestGroup):  #467 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, TestGroup, 'TestGroup', 2)  # type: _coconut_matched_fields  #467 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #467 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[0]  #467 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_21[1]  #467 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_20 is _coconut_sentinel:  #467 (line in Coconut source)
                            _coconut_match_temp_20 = ()  #467 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_20  #467 (line in Coconut source)
                        if not _coconut_match_kwargs:  #467 (line in Coconut source)
                            _coconut_match_check_3 = True  #467 (line in Coconut source)
            if _coconut_match_check_3:  #467 (line in Coconut source)
                func = _coconut_match_set_name_func  #467 (line in Coconut source)
                name = _coconut_match_set_name_name  #467 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #467 (line in Coconut source)
                path = _coconut_match_set_name_path  #467 (line in Coconut source)

                return _coconut_tail_call_of(TestGroup)(name, [mapLeafBenchmarks(func, tree, [name, *path]) for tree in trees])  #468 (line in Coconut source)

        if not _coconut_match_check_3:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #469 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #469 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #469 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #469 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, PlusTestOptions):  #469 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, PlusTestOptions, 'PlusTestOptions', 2)  # type: _coconut_matched_fields  #469 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #469 (line in Coconut source)
                        _coconut_match_set_name_change = _coconut_match_temp_24[0]  #469 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_24[1]  #469 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_sentinel:  #469 (line in Coconut source)
                            _coconut_match_temp_23 = ()  #469 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_23  #469 (line in Coconut source)
                        if not _coconut_match_kwargs:  #469 (line in Coconut source)
                            _coconut_match_check_3 = True  #469 (line in Coconut source)
            if _coconut_match_check_3:  #469 (line in Coconut source)
                func = _coconut_match_set_name_func  #469 (line in Coconut source)
                change = _coconut_match_set_name_change  #469 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #469 (line in Coconut source)
                path = _coconut_match_set_name_path  #469 (line in Coconut source)

                return _coconut_tail_call_of(PlusTestOptions)(change, mapLeafBenchmarks(func, tree, path))  #469 (line in Coconut source)

        if not _coconut_match_check_3:  #470 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #470 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #470 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #470 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #470 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #470 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, WithResource):  #470 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, WithResource, 'WithResource', 2)  # type: _coconut_matched_fields  #470 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #470 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_27[0]  #470 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_27[1]  #470 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_sentinel:  #470 (line in Coconut source)
                            _coconut_match_temp_26 = ()  #470 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_26  #470 (line in Coconut source)
                        if not _coconut_match_kwargs:  #470 (line in Coconut source)
                            _coconut_match_check_3 = True  #470 (line in Coconut source)
            if _coconut_match_check_3:  #470 (line in Coconut source)
                func = _coconut_match_set_name_func  #470 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #470 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #470 (line in Coconut source)
                path = _coconut_match_set_name_path  #470 (line in Coconut source)

                return _coconut_tail_call_of(WithResource)(spec, _coconut_base_compose(tree, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #470 (line in Coconut source)

        if not _coconut_match_check_3:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #471 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #471 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #471 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #471 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #471 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, AskOptions):  #471 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, AskOptions, 'AskOptions', 1)  # type: _coconut_matched_fields  #471 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #471 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_30[0]  #471 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_sentinel:  #471 (line in Coconut source)
                            _coconut_match_temp_29 = ()  #471 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_29  #471 (line in Coconut source)
                        if not _coconut_match_kwargs:  #471 (line in Coconut source)
                            _coconut_match_check_3 = True  #471 (line in Coconut source)
            if _coconut_match_check_3:  #471 (line in Coconut source)
                func = _coconut_match_set_name_func  #471 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #471 (line in Coconut source)
                path = _coconut_match_set_name_path  #471 (line in Coconut source)

                return _coconut_tail_call_of(AskOptions)(_coconut_base_compose(tree, (_coconut_complex_partial(mapLeafBenchmarks, {0: func, 2: path}, 3, ()), 0, False)))  #471 (line in Coconut source)

        if not _coconut_match_check_3:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #472 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #472 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, After):  #472 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, After, 'After', 3)  # type: _coconut_matched_fields  #472 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #472 (line in Coconut source)
                        _coconut_match_set_name_dependency = _coconut_match_temp_33[0]  #472 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[1]  #472 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_33[2]  #472 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_32 is _coconut_sentinel:  #472 (line in Coconut source)
                            _coconut_match_temp_32 = ()  #472 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_32  #472 (line in Coconut source)
                        if not _coconut_match_kwargs:  #472 (line in Coconut source)
                            _coconut_match_check_3 = True  #472 (line in Coconut source)
            if _coconut_match_check_3:  #472 (line in Coconut source)
                func = _coconut_match_set_name_func  #472 (line in Coconut source)
                dependency = _coconut_match_set_name_dependency  #472 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #472 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #472 (line in Coconut source)
                path = _coconut_match_set_name_path  #472 (line in Coconut source)

                return _coconut_tail_call_of(After)(dependency, pattern, mapLeafBenchmarks(func, tree, path))  #473 (line in Coconut source)



        if _coconut_match_check_3 is False:  #459 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapLeafBenchmarks:', _coconut_match_args, _coconut_match_kwargs)  #459 (line in Coconut source)




class _Leaf(_coconut.typing.NamedTuple("_Leaf", [("path", 'Path'), ("baseline", 'Maybe[(_coconut.typing.Tuple[float, float, Expr])]')])):  #476 (line in Coconut source)
    """A benchmark, and what bcompare compares it with."""  #477 (line in Coconut source)


    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('path', 'baseline')  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        path: Path  #476 (line in Coconut source)
        baseline: Maybe[(_coconut.typing.Tuple[float, float, Expr])]  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, baseline,) = _coconut.data_field_getters(2)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'baseline'))  #476 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def _leaves(options: OptionSet, tree: Benchmark) -> T.List[_Leaf]:  #480 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0)([], trivialFold._replace(  #481 (line in Coconut source)
        foldSingle=lambda _options, name, _test: [_Leaf((name,), nothing),],  #482 (line in Coconut source)
        foldGroup=lambda _options, group, leaves: [  #483 (line in Coconut source)
            leaf._replace(path=(group, *leaf.path)) for leaf in flatten(leaves)],  #484 (line in Coconut source)
        foldAfter=lambda _options, _dependency, pattern, leaves: _compared(pattern, leaves))  #486 (line in Coconut source)
        , options, tree)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #480 (line in Coconut source)


if TYPE_CHECKING:  #490 (line in Coconut source)
    def _compared(pattern: Expr, leaves: T.List[_Leaf]) -> T.List[_Leaf]:  #490 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, And, 'And', 2)  # type: _coconut_matched_fields  #492 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
        if _coconut.isinstance(pattern, And) and _coconut.bool():  #492 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(And)(pattern)[0]  #492 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, StringLit)  #492 (line in Coconut source)
            bounds = _coconut.fields_of(StringLit)(_coconut_case_item_0)[0]  #492 (line in Coconut source)
            _coconut_case_pattern_0 = _coconut.fields_of(And)(pattern)[1]  #492 (line in Coconut source)
            if bounds.startswith(_bcompare_prefix):  #492 (line in Coconut source)
                return [leaf._replace(baseline=Just((*map(float, bounds.split()[1:]), _coconut_case_pattern_0))) for leaf in leaves]  #493 (line in Coconut source)
        return leaves  #494 (line in Coconut source)


# Results:


else:  #490 (line in Coconut source)
    @_coconut_match_params('1 pattern, leaves', {"pattern": 'Expr', "leaves": 'T.List[_Leaf]', "return": 'T.List[_Leaf]'})  #490 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #490 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #490 (line in Coconut source)
        if not _coconut_match_check_4:  #492 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #492 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaves" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #492 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaves")  #492 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, And):  #492 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, And, 'And', 2)  # type: _coconut_matched_fields  #492 (line in Coconut source)
                    _coconut_match_set_name_leaves = _coconut_match_temp_35  #492 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #492 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36[0]  #492 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_36[1]  #492 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, StringLit):  #492 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #492 (line in Coconut source)
                                _coconut_match_set_name_bounds = _coconut_match_temp_38[0]  #492 (line in Coconut source)
                                if not _coconut_match_kwargs:  #492 (line in Coconut source)
                                    _coconut_match_check_4 = True  #492 (line in Coconut source)
            if _coconut_match_check_4:  #492 (line in Coconut source)
                bounds = _coconut_match_set_name_bounds  #492 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #492 (line in Coconut source)
                leaves = _coconut_match_set_name_leaves  #492 (line in Coconut source)
                if bounds.startswith(_bcompare_prefix):  #492 (line in Coconut source)

                    return [leaf._replace(baseline=Just((*map(float, bounds.split()[1:]), pattern))) for leaf in leaves]  #493 (line in Coconut source)
                else:  #492 (line in Coconut source)
                    _coconut_match_check_4 = False  #492 (line in Coconut source)

        if not _coconut_match_check_4:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #494 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("leaves" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaves")  #494 (line in Coconut source)
                _coconut_match_set_name_leaves = _coconut_match_temp_39  #494 (line in Coconut source)
                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                    _coconut_match_check_4 = True  #494 (line in Coconut source)
            if _coconut_match_check_4:  #494 (line in Coconut source)
                leaves = _coconut_match_set_name_leaves  #494 (line in Coconut source)

                return leaves  #494 (line in Coconut source)






        if _coconut_match_check_4 is False:  #490 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared:', _coconut_match_args, _coconut_match_kwargs)  #490 (line in Coconut source)




@_coconut_tco  #500 (line in Coconut source)
def _estimated(result: Result) -> Maybe[WithLoHi]:  #500 (line in Coconut source)
    """What a benchmark found, unless it's another kind of test, or it failed."""  #501 (line in Coconut source)
    return _coconut_tail_call_of(readMaybe)(result.resultDescription, WithLoHi)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimated)  #500 (line in Coconut source)


_wait_for: _coconut.typing.Callable[[TVar[T.Any]], STM[Result]] = lambda status: (  #505 (line in Coconut source)
    (bind)(readTVar(status), (lambda s: STM.__pure__(s.result) if (isinstance)(s, Done) else retry)))  #506 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #505 (line in Coconut source)


def _units(t: float) -> (_coconut.typing.Tuple[float, str]):  #510 (line in Coconut source)
    """A number of picoseconds in a unit that makes it less than 1000 (995, since it will be rounded)."""  #511 (line in Coconut source)
    return next(  #512 (line in Coconut source)
        ((t / size, unit) for size, unit in [(1, "ps"), (1e3, "ns"), (1e6, "μs"), (1e9, "ms")] if t < 995 * size),  #513 (line in Coconut source)
        (t / 1e12, "s"))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_units)  #510 (line in Coconut source)


def _show_time(t: float) -> str:  #518 (line in Coconut source)
    """In four characters, and a unit: 9.52 μs."""  #519 (line in Coconut source)
    _coconut_where_n_0, _coconut_where_unit_0 = _units(t)  #523 (line in Coconut source)


    return f"{_coconut_where_n_0:4.3f} s" if _coconut_where_unit_0 == "s" else f"{_coconut_where_n_0:4.2f} {_coconut_where_unit_0}" if _coconut_where_n_0 < 9.95 and _coconut_where_unit_0 != "ps" else (  #520 (line in Coconut source)
        f"{_coconut_where_n_0:4.1f} {_coconut_where_unit_0}" if _coconut_where_n_0 < 99.5 and _coconut_where_unit_0 != "ps" else f"{_coconut_where_n_0:3.0f}  {_coconut_where_unit_0}")  #521 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_time)  #518 (line in Coconut source)


def _show_deviation(t: float) -> str:  #526 (line in Coconut source)
    """In three characters, and a unit: 410 ns."""  #527 (line in Coconut source)
    _coconut_where_n_1, _coconut_where_unit_1 = _units(t)  #529 (line in Coconut source)


    return f"{_coconut_where_n_1:4.2f} s" if _coconut_where_unit_1 == "s" else f"{_coconut_where_n_1:3.1f} {_coconut_where_unit_1}" if _coconut_where_n_1 < 9.95 and _coconut_where_unit_1 != "ps" else f"{_coconut_where_n_1:3.0f} {_coconut_where_unit_1}"  #528 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_deviation)  #526 (line in Coconut source)


def prettyEstimate(est: Estimate) -> str:  #532 (line in Coconut source)
    """
    prettyEstimate :: Estimate -> String
    -- such as "9.52 μs ± 410 ns", which is two standard deviations either way
    """  #536 (line in Coconut source)
    return _show_time(est.estMean) + (" ± " + _show_deviation(2 * est.estStdev) if est.estStdev else "")  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyEstimate)  #532 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def _described(baseline: _Baseline, name: str, compared: Maybe[(_coconut.typing.Tuple[float, float, Result])], result: Result) -> Result:  #540 (line in Coconut source)
    """A benchmark's result as it should be shown, and failed if it's too fast or slow."""  #541 (line in Coconut source)
    _coconut_case_match_to_1 = _estimated(result)  #542 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #543 (line in Coconut source)
    if TYPE_CHECKING:  #543 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #543 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #543 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #543 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #543 (line in Coconut source)
            _coconut_case_match_check_1 = True  #543 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #543 (line in Coconut source)
        return result  #544 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #545 (line in Coconut source)
        if TYPE_CHECKING:  #545 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #545 (line in Coconut source)
            _coconut_match_set_name_est = _coconut_sentinel  #545 (line in Coconut source)
            _coconut_match_set_name_low = _coconut_sentinel  #545 (line in Coconut source)
            _coconut_match_set_name_high = _coconut_sentinel  #545 (line in Coconut source)
            est = _coconut_sentinel  #545 (line in Coconut source)
            low = _coconut_sentinel  #545 (line in Coconut source)
            high = _coconut_sentinel  #545 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #545 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #545 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #545 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_temp_41[0]  #545 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, WithLoHi):  #545 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, WithLoHi, 'WithLoHi', 3)  #545 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #545 (line in Coconut source)
                        _coconut_match_set_name_est = _coconut_match_temp_43[0]  #545 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_43[1]  #545 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_43[2]  #545 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #545 (line in Coconut source)
        if _coconut_case_match_check_1:  #545 (line in Coconut source)
            est = _coconut_match_set_name_est  #545 (line in Coconut source)
            low = _coconut_match_set_name_low  #545 (line in Coconut source)
            high = _coconut_match_set_name_high  #545 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #545 (line in Coconut source)
            slowdown = (lambda old: None if old is None else _slowdown(est, *old))(baseline.get(name))  #546 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_ratio(est, lo, hi, other)) for [lo, hi, other] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #547 (line in Coconut source)
            else:  #547 (line in Coconut source)
                @_coconut_tco  #547 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #547 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #547 (line in Coconut source)
                    _coconut_match_check_5 = False  #547 (line in Coconut source)
                    if TYPE_CHECKING:  #547 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_sentinel  #547 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_sentinel  #547 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_sentinel  #547 (line in Coconut source)
                        lo = _coconut_sentinel  #547 (line in Coconut source)
                        hi = _coconut_sentinel  #547 (line in Coconut source)
                        other = _coconut_sentinel  #547 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #547 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #547 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #547 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_args[0]  #547 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 3):  #547 (line in Coconut source)
                            _coconut_match_set_name_lo = _coconut_match_temp_44[0]  #547 (line in Coconut source)
                            _coconut_match_set_name_hi = _coconut_match_temp_44[1]  #547 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_match_temp_44[2]  #547 (line in Coconut source)
                            if not _coconut_match_kwargs:  #547 (line in Coconut source)
                                _coconut_match_check_5 = True  #547 (line in Coconut source)
                    if _coconut_match_check_5:  #547 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #547 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #547 (line in Coconut source)
                        other = _coconut_match_set_name_other  #547 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #547 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'ratio, is_ratio_right = maybe((None, True), (def ((lo, hi, other)) => _ratio(est, lo, hi, other)), compared)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #547 (line in Coconut source)
                    if _coconut_match_check_5 is False:  #547 (line in Coconut source)
                        raise _coconut_FunctionMatchError('ratio, is_ratio_right = maybe((None, True), (def ((lo, hi, other)) => _ratio(est, lo, hi, other)), compared)', _coconut_match_args, _coconut_match_kwargs)  #547 (line in Coconut source)
                    return _coconut_tail_call_of(_ratio)(est, lo, hi, other)  #547 (line in Coconut source)

            ratio, is_ratio_right = maybe((None, True), (((lambda _coconut_lambda_arg_0: ([(_ratio(est, lo, hi, other)) for [lo, hi, other] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), compared)  #547 (line in Coconut source)
            shown = "".join([  #548 (line in Coconut source)
                prettyEstimate(est),  #549 (line in Coconut source)
                "" if ratio is None else f", {ratio:.2f}x",  #550 (line in Coconut source)
                "" if slowdown is None else _show_slowdown(slowdown)])  #551 (line in Coconut source)
            is_fine = is_ratio_right and (slowdown is None or low <= slowdown <= high)  #553 (line in Coconut source)
            return _coconut_tail_call_of((result if is_fine else testFailed(""))._replace)(  #554 (line in Coconut source)
                resultDescription=shown, resultTime=result.resultTime)  #555 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #542 (line in Coconut source)
        if TYPE_CHECKING:  #542 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #542 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #542 (line in Coconut source)
                _coconut.match_already_handled()  #542 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #542 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #542 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_1)[0]  #542 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, WithLoHi):  #542 (line in Coconut source)
                    _coconut.match_already_handled()  #542 (line in Coconut source)
                else:  #542 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #542 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #542 (line in Coconut source)
            else:  #542 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #542 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #542 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #540 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def _ratio(est: Estimate, low: float, high: float, other: Result) -> (_coconut.typing.Tuple[_coconut.typing.Optional[float], bool]):  #559 (line in Coconut source)
    """How many times as long as another benchmark it takes, and whether that's acceptable."""  #560 (line in Coconut source)
    return _coconut_tail_call_of(maybe)((None, True), lambda found:  #561 (line in Coconut source)
        ((lambda ratio: (ratio, low <= ratio <= high))((est.estMean / max(1, found.estimate.estMean))))  #562 (line in Coconut source)
        , _estimated(other))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #559 (line in Coconut source)


def _slowdown(est: Estimate, old: int, deviation: int) -> float:  #566 (line in Coconut source)
    """How many times as long as it used to take, or 1 if that could be chance."""  #567 (line in Coconut source)
    return 1.0 if abs(est.estMean - old) < max(2 * est.estStdev, deviation) else est.estMean / max(1, old)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slowdown)  #566 (line in Coconut source)


def _show_slowdown(ratio: float) -> str:  #571 (line in Coconut source)
    _coconut_where_percents_0 = int((ratio - 1) * 100)  #573 (line in Coconut source)
    _coconut_where_word_0 = "more" if _coconut_where_percents_0 > 0 else "less"  #574 (line in Coconut source)


# Reporters:

#: the mean time that each benchmark had, and two standard deviations
    return ",       same as baseline" if not _coconut_where_percents_0 else f", {abs(_coconut_where_percents_0):2} % {_coconut_where_word_0} than baseline".replace(" %", "%")  #572 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_slowdown)  #571 (line in Coconut source)


if TYPE_CHECKING:  #580 (line in Coconut source)
    _Baseline = _coconut.TypeAliasType("_Baseline", 'T.Mapping[str, (_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    _Baseline = _coconut_type_alias('_Baseline', 'T.Mapping[str, (_coconut.typing.Tuple[int, int])]', _coconut.globals())  #580 (line in Coconut source)

if TYPE_CHECKING:  #581 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", '(_coconut.typing.Tuple[str, int, int])')  # type: _coconut.typing.TypeAlias  #581 (line in Coconut source)
else:  #581 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[str, int, int])', _coconut.globals())  #581 (line in Coconut source)



@_coconut_tco  #584 (line in Coconut source)
def _read_baseline(contents: str) -> _Baseline:  #584 (line in Coconut source)
    """The results that --csv saved, but for any whose names aren't unique."""  #585 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #586 (line in Coconut source)
        lambda problem: error(f"The baseline isn't one that --csv saved: {problem}"),  #587 (line in Coconut source)
        lambda rows:  #588 (line in Coconut source)
            _coconut_frozendict({name: found[0] for name, found in collectby(_coconut.operator.itemgetter((0)), rows, value_func=_coconut.operator.itemgetter((_coconut.slice(1, None)))).items() if len(found) == 1}),  #589 (line in Coconut source)
        _decode_csv(_Row, HasHeader(), contents))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_baseline)  #584 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def _path_reporter(tp: T.Any, write: _coconut.typing.Callable[[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]], IO[T.Any]]) -> Ingredient:  #595 (line in Coconut source)
    """Writes the benchmarks' results to the file that an option gives, if it does."""  #596 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)([Option(tp),], lambda options, tree: (fmap)(  #597 (line in Coconut source)
        lambda path: _coconut_partial(_write_results, _coconut_partial(write, path), testsNames(options, tree)),  #598 (line in Coconut source)
        lookupOption(tp, options).path))  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_reporter)  #595 (line in Coconut source)


@do  #602 (line in Coconut source)
async def _write_results(  #603 (line in Coconut source)
    write: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]], IO[T.Any]], names: _coconut.typing.Sequence[TestName], statuses: StatusMap  #604 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #605 (line in Coconut source)
    results = await mapM(_coconut_base_compose(_wait_for, (atomically, 0, False)), statuses.values())  #606 (line in Coconut source)
    await write([  #607 (line in Coconut source)
        (name, found.estimate) for name, result in zip(names, results) for found in _estimated(result)])  #608 (line in Coconut source)
    return pure(lambda _: IO.__pure__(all((resultSuccessful(result) for result in results))))  #610 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_results)  #602 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _write_csv(path: str, results: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]) -> IO[Unit]:  #613 (line in Coconut source)
    repeated = [name for name, times in collections.Counter((name for name, _ in results)).items() if times > 1]  #614 (line in Coconut source)
    if repeated:  #615 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(hPutStrLn(stderr, (  #616 (line in Coconut source)
            f"CSV report cannot proceed, because name '{repeated[0]}' corresponds to two or more benchmarks."  #617 (line in Coconut source)
            + " Please disambiguate them.")),  #618 (line in Coconut source)
            exitFailure)  #619 (line in Coconut source)
    rows = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [("Name", "Mean (ps)", "2*Stdev (ps)"),], lambda: ((name, est.estMean, 2 * est.estStdev) for name, est in results))))  #620 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _encode_csv(rows).decode().replace("\r\n", "\n"))  #621 (line in Coconut source)


#: csvReporter :: Ingredient
#: -- for --csv, which saves the results for a spreadsheet, or for --baseline
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_csv)  #613 (line in Coconut source)


csvReporter: Ingredient = _path_reporter(CsvPath, _write_csv)  #626 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #626 (line in Coconut source)

#: svgReporter :: Ingredient
#: -- for --svg, which draws a bar for each result
svgReporter: Ingredient = _path_reporter(SvgPath, lambda path, results: writeFile(path, _svg(results)))  #630 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #630 (line in Coconut source)


def _svg(results: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Estimate])]) -> str:  #633 (line in Coconut source)
    _coconut_where_longest_0 = max([1, *(est.estMean + 2 * est.estStdev for _, est in results)])  #640 (line in Coconut source)


    return "".join([  #634 (line in Coconut source)
        f'<svg xmlns="http://www.w3.org/2000/svg" height="{55 * len(results) + 7}" width="960" font-size="16"'  #635 (line in Coconut source)
        + ' font-family="sans-serif" stroke-width="2">\n<g transform="translate(10 0)">\n',  #636 (line in Coconut source)
        *(_svg_bar(i, 360 * i // len(results), 940 / _coconut_where_longest_0, name, est) for i, (name, est) in enumerate(results)),  #637 (line in Coconut source)
        "</g>\n</svg>\n"])  #638 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg)  #633 (line in Coconut source)


def _svg_bar(i: int, hue: int, scale: float, name: str, est: Estimate) -> str:  #643 (line in Coconut source)
    _coconut_where_y_0 = 22 + 55 * i  #651 (line in Coconut source)
    _coconut_where_end_0, _coconut_where_spread_0 = scale * est.estMean, scale * 2 * est.estStdev  #652 (line in Coconut source)
    _coconut_where_dark_0 = f"hsl({hue}, 100%, 40%)"  #653 (line in Coconut source)


#: consoleBenchReporter :: Ingredient
#: -- tasty's reporter, for benchmarks
    return f'''<g>
<title>{prettyEstimate(est)}</title>
<text fill="{_coconut_where_dark_0}" y="{_coconut_where_y_0}">{_escape(name.removeprefix("All."))} {_show_time(est.estMean)}</text>
<rect y="{_coconut_where_y_0 + 6}" rx="5" height="22" width="{_coconut_where_end_0:.2f}" fill="hsl({hue}, 100%, 80%)" stroke="hsl({hue}, 100%, 55%)" />
<path stroke="{_coconut_where_dark_0}" d="M{_coconut_where_end_0 - _coconut_where_spread_0:.2f} {_coconut_where_y_0 + 11}v12m0 -6H{_coconut_where_end_0 + _coconut_where_spread_0:.2f}m0 -6v12" />
</g>
'''  #650 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg_bar)  #643 (line in Coconut source)


consoleBenchReporter: Ingredient = TestReporter(  #658 (line in Coconut source)
    [*ingredientOptions(consoleTestReporter), Option(BaselinePath)],  #659 (line in Coconut source)
    lambda options, tree: (fmap)(  #660 (line in Coconut source)
        lambda report: _coconut_partial(_report_benchmarks, options, tree, report),  #661 (line in Coconut source)
    _console(options, tree)))  #660 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #658 (line in Coconut source)


if TYPE_CHECKING:  #666 (line in Coconut source)
    @_coconut_tco  #666 (line in Coconut source)
    def _console_report(reporter: Ingredient) -> _coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]:  #666 (line in Coconut source)
        """What tasty's reporter does."""  #666 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, TestReporter, 'TestReporter', 2)  # type: _coconut_matched_fields  #669 (line in Coconut source)
        if _coconut.isinstance(reporter, TestReporter):  #669 (line in Coconut source)
            report = _coconut.fields_of(TestReporter)(reporter)[1]  #669 (line in Coconut source)
            return report  #669 (line in Coconut source)
        return error("consoleTestReporter must be a TestReporter")  #670 (line in Coconut source)


else:  #666 (line in Coconut source)
    @_coconut_tco  #666 (line in Coconut source)
    @_coconut_match_params('1 reporter', {"reporter": 'Ingredient', "return": '_coconut.typing.Callable[[OptionSet, TestTree], Maybe[Reporter]]'})  #667 (line in Coconut source)
    def _console_report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #666 (line in Coconut source)
        """What tasty's reporter does."""  #666 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #666 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #666 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #666 (line in Coconut source)
        if not _coconut_match_check_6:  #669 (line in Coconut source)
            if _coconut_match_args_len == 1:  #669 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #669 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TestReporter):  #669 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, TestReporter, 'TestReporter', 2)  # type: _coconut_matched_fields  #669 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #669 (line in Coconut source)
                        _coconut_match_set_name_report = _coconut_match_temp_46[1]  #669 (line in Coconut source)
                        if not _coconut_match_kwargs:  #669 (line in Coconut source)
                            _coconut_match_check_6 = True  #669 (line in Coconut source)
            if _coconut_match_check_6:  #669 (line in Coconut source)
                report = _coconut_match_set_name_report  #669 (line in Coconut source)

                return report  #669 (line in Coconut source)

        if not _coconut_match_check_6:  #670 (line in Coconut source)
            if _coconut_match_args_len == 1:  #670 (line in Coconut source)
                if not _coconut_match_kwargs:  #670 (line in Coconut source)
                    _coconut_match_check_6 = True  #670 (line in Coconut source)
            if _coconut_match_check_6:  #670 (line in Coconut source)

                return _coconut_tail_call_of(error)("consoleTestReporter must be a TestReporter")  #670 (line in Coconut source)



        if _coconut_match_check_6 is False:  #666 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _console_report:', _coconut_match_args, _coconut_match_kwargs)  #666 (line in Coconut source)




_console = _console_report(consoleTestReporter)  #673 (line in Coconut source)


@do  #676 (line in Coconut source)
async def _report_benchmarks(  #677 (line in Coconut source)
    options: OptionSet, tree: Benchmark, report: Reporter, statuses: StatusMap  #678 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #679 (line in Coconut source)
    leaves = _leaves(options, tree)  #680 (line in Coconut source)
    baseline: _Baseline = await maybe(  #681 (line in Coconut source)
        IO.__pure__(_coconut_frozendict()), _coconut_base_compose(readFile, (_coconut_partial(fmap, _read_baseline), 0, False)), lookupOption(BaselinePath, options).path)  #682 (line in Coconut source)
    shown: _coconut.typing.Sequence[TVar[T.Any]] = await mapM(lambda _: newTVarIO(NotStarted()), leaves)  #684 (line in Coconut source)
# the statuses that tasty will report, which follow the real ones until the tests are done
    await forkIO(_follow(list(zip(statuses.values(), shown)), [  #686 (line in Coconut source)
        _coconut_complex_partial(_described, {0: baseline, 1: ".".join(leaf.path)}, 4, ()) for leaf in leaves]  #687 (line in Coconut source)
        , [_compared_status(leaves, list(statuses.values()), leaf.baseline) for leaf in leaves]))  #688 (line in Coconut source)
    return report(dict(zip(statuses, shown)))  #689 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report_benchmarks)  #676 (line in Coconut source)


if TYPE_CHECKING:  #692 (line in Coconut source)
    _Compared = _coconut.TypeAliasType("_Compared", 'Maybe[(_coconut.typing.Tuple[float, float, TVar[T.Any]])]')  # type: _coconut.typing.TypeAlias  #692 (line in Coconut source)
else:  #692 (line in Coconut source)
    _Compared = _coconut_type_alias('_Compared', 'Maybe[(_coconut.typing.Tuple[float, float, TVar[T.Any]])]', _coconut.globals())  #692 (line in Coconut source)



@_coconut_tco  #695 (line in Coconut source)
def _compared_status(leaves: _coconut.typing.Sequence[_Leaf], statuses: _coconut.typing.Sequence[TVar[T.Any]], baseline: Maybe[(_coconut.typing.Tuple[float, float, Expr])]) -> _Compared:  #695 (line in Coconut source)
    """The status of the benchmark that one is compared with, if there's exactly one."""  #696 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #697 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #697 (line in Coconut source)
        _coconut_match_check_7 = False  #697 (line in Coconut source)
        if TYPE_CHECKING:  #697 (line in Coconut source)
            _coconut_match_set_name_low = _coconut_sentinel  #697 (line in Coconut source)
            _coconut_match_set_name_high = _coconut_sentinel  #697 (line in Coconut source)
            _coconut_match_set_name_pattern = _coconut_sentinel  #697 (line in Coconut source)
            low = _coconut_sentinel  #697 (line in Coconut source)
            high = _coconut_sentinel  #697 (line in Coconut source)
            pattern = _coconut_sentinel  #697 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #697 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #697 (line in Coconut source)
        if _coconut_match_args_len == 1:  #697 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_args[0]  #697 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 3):  #697 (line in Coconut source)
                _coconut_match_set_name_low = _coconut_match_temp_47[0]  #697 (line in Coconut source)
                _coconut_match_set_name_high = _coconut_match_temp_47[1]  #697 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_47[2]  #697 (line in Coconut source)
                if not _coconut_match_kwargs:  #697 (line in Coconut source)
                    _coconut_match_check_7 = True  #697 (line in Coconut source)
        if _coconut_match_check_7:  #697 (line in Coconut source)
            low = _coconut_match_set_name_low  #697 (line in Coconut source)
            high = _coconut_match_set_name_high  #697 (line in Coconut source)
            pattern = _coconut_match_set_name_pattern  #697 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #697 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'baseline `bind` (def ((low, high, pattern)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #697 (line in Coconut source)
        if _coconut_match_check_7 is False:  #697 (line in Coconut source)
            raise _coconut_FunctionMatchError('baseline `bind` (def ((low, high, pattern)) => (', _coconut_match_args, _coconut_match_kwargs)  #697 (line in Coconut source)
        return ((lambda found: Just((low, high, found[0])) if len(found) == 1 else nothing)(  #699 (line in Coconut source)
            [status for leaf, status in zip(leaves, statuses) if exprMatches(pattern, leaf.path)]))  #698 (line in Coconut source)

    return _coconut_tail_call_of((bind))(baseline, (_coconut_lambda_1))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared_status)  #695 (line in Coconut source)


@do  #703 (line in Coconut source)
async def _follow(  #704 (line in Coconut source)
    pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[TVar[T.Any], TVar[T.Any]])], describe: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any, Result], Result])], compared: _coconut.typing.Sequence[_Compared]  #705 (line in Coconut source)
    ) -> IO[Unit]:  #706 (line in Coconut source)
    is_done = await atomically((bind)(mapM(_update, list(zip(pairs, describe, compared))), _all_done))  #707 (line in Coconut source)
    return pure(()) if is_done else _follow(pairs, describe, compared)  #708 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #703 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def _all_done(updates: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, bool])]) -> STM[bool]:  #711 (line in Coconut source)
    """Whether every test is, or waits if none of them have changed."""  #712 (line in Coconut source)
    if all((done for _, done in updates)):  #713 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(True)  #713 (line in Coconut source)
    if any((changed for changed, _ in updates)):  #714 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(False)  #714 (line in Coconut source)
    return retry  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_done)  #711 (line in Coconut source)


@do  #718 (line in Coconut source)
async def _update(  #719 (line in Coconut source)
    item: (_coconut.typing.Tuple[(_coconut.typing.Tuple[TVar[T.Any], TVar[T.Any]]), _coconut.typing.Callable[[T.Any, Result], Result], _Compared])  #720 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[bool, bool])]:  #721 (line in Coconut source)
    """Brings a test's shown status up to date, for whether that changed anything, and whether the test is done."""  #722 (line in Coconut source)
    (status, shown), describe, compared = item  #723 (line in Coconut source)
    new, old = await readTVar(status), await readTVar(shown)  #724 (line in Coconut source)
    if (isinstance)(old, Done):  #725 (line in Coconut source)
        return pure((False, True))  #726 (line in Coconut source)
    elif (isinstance)(new, Done):  #727 (line in Coconut source)
# (it wasn't run until the one it's compared with was done)
        if TYPE_CHECKING:  #729 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(((fmap)(lambda result: Just((low, high, result)), _wait_for(tv)))) for  #730 (line in Coconut source)
                [low, high, tv] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #729 (line in Coconut source)
        else:  #729 (line in Coconut source)
            @_coconut_tco  #729 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #729 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #729 (line in Coconut source)
                _coconut_match_check_8 = False  #729 (line in Coconut source)
                if TYPE_CHECKING:  #729 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_sentinel  #729 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_sentinel  #729 (line in Coconut source)
                    _coconut_match_set_name_tv = _coconut_sentinel  #729 (line in Coconut source)
                    low = _coconut_sentinel  #729 (line in Coconut source)
                    high = _coconut_sentinel  #729 (line in Coconut source)
                    tv = _coconut_sentinel  #729 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #729 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #729 (line in Coconut source)
                if _coconut_match_args_len == 1:  #729 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #729 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 3):  #729 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_48[0]  #729 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_48[1]  #729 (line in Coconut source)
                        _coconut_match_set_name_tv = _coconut_match_temp_48[2]  #729 (line in Coconut source)
                        if not _coconut_match_kwargs:  #729 (line in Coconut source)
                            _coconut_match_check_8 = True  #729 (line in Coconut source)
                if _coconut_match_check_8:  #729 (line in Coconut source)
                    low = _coconut_match_set_name_low  #729 (line in Coconut source)
                    high = _coconut_match_set_name_high  #729 (line in Coconut source)
                    tv = _coconut_match_set_name_tv  #729 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #729 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'other = await maybe(STM.__pure__(nothing), (def ((low, high, tv)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #729 (line in Coconut source)
                if _coconut_match_check_8 is False:  #729 (line in Coconut source)
                    raise _coconut_FunctionMatchError('other = await maybe(STM.__pure__(nothing), (def ((low, high, tv)) => (', _coconut_match_args, _coconut_match_kwargs)  #729 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda result: Just((low, high, result)), _wait_for(tv))  #730 (line in Coconut source)

        other = await maybe(STM.__pure__(nothing), (  #729 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(((fmap)(lambda result: Just((low, high, result)), _wait_for(tv)))) for  #730 (line in Coconut source)
            [low, high, tv] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #729 (line in Coconut source)
            , compared)  #731 (line in Coconut source)
        await writeTVar(shown, Done(describe(other, new.result)))  #732 (line in Coconut source)
        return pure((True, True))  #733 (line in Coconut source)
    elif new == old:  #734 (line in Coconut source)
        return pure((False, False))  #735 (line in Coconut source)
    else:  #736 (line in Coconut source)
        await writeTVar(shown, new)  #737 (line in Coconut source)
        return pure((True, False))  #738 (line in Coconut source)


#: benchIngredients :: [Ingredient]
#: -- listing the benchmarks, or running them

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update)  #718 (line in Coconut source)


benchIngredients: _coconut.typing.Sequence[Ingredient] = [  #743 (line in Coconut source)
    listingTests, composeReporters(consoleBenchReporter, composeReporters(csvReporter, svgReporter))]  #744 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #743 (line in Coconut source)


@do  #748 (line in Coconut source)
async def defaultMain(benchmarks: _coconut.typing.Iterable[Benchmark]) -> IO[Unit]:  #749 (line in Coconut source)
    """
    defaultMain :: [Benchmark] -> IO ()
    -- runs benchmarks, one at a time, and exits
    """  #753 (line in Coconut source)
    tree = testGroup("All", benchmarks)  #754 (line in Coconut source)
    options = await parseOptions(benchIngredients, tree)  #755 (line in Coconut source)
# (tasty would show how long it took to do each benchmark)
    alone = setOption(NumThreads(1), setOption(MinDurationToReport(10**12), options))  #757 (line in Coconut source)
    went_well = await maybe(IO.__pure__(False), ident, tryIngredients(benchIngredients, alone, tree))  #758 (line in Coconut source)
    return exitSuccess if went_well else exitFailure  #759 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #748 (line in Coconut source)


__all__ = [  #762 (line in Coconut source)
    "RelStDev",  #763 (line in Coconut source)
    "FailIfSlower",  #764 (line in Coconut source)
    "FailIfFaster",  #765 (line in Coconut source)
    "TimeMode",  #766 (line in Coconut source)
    "CsvPath",  #767 (line in Coconut source)
    "SvgPath",  #768 (line in Coconut source)
    "BaselinePath",  #769 (line in Coconut source)
    "Estimate",  #770 (line in Coconut source)
    "WithLoHi",  #771 (line in Coconut source)
    "Benchmarkable",  #772 (line in Coconut source)
    "measureCpuTimeAndStDev",  #773 (line in Coconut source)
    "measureCpuTime",  #774 (line in Coconut source)
    "Env",  #775 (line in Coconut source)
    "nf",  #776 (line in Coconut source)
    "whnf",  #777 (line in Coconut source)
    "nfIO",  #778 (line in Coconut source)
    "whnfIO",  #779 (line in Coconut source)
    "nfAppIO",  #780 (line in Coconut source)
    "whnfAppIO",  #781 (line in Coconut source)
    "bench",  #782 (line in Coconut source)
    "bgroup",  #783 (line in Coconut source)
    "env",  #784 (line in Coconut source)
    "envWithCleanup",  #785 (line in Coconut source)
    "bcompare",  #786 (line in Coconut source)
    "bcompareWithin",  #787 (line in Coconut source)
    "locateBenchmark",  #788 (line in Coconut source)
    "mapLeafBenchmarks",  #789 (line in Coconut source)
    "prettyEstimate",  #790 (line in Coconut source)
    "csvReporter",  #791 (line in Coconut source)
    "svgReporter",  #792 (line in Coconut source)
    "consoleBenchReporter",  #793 (line in Coconut source)
    "benchIngredients",  #794 (line in Coconut source)
    "Benchmark",  #795 (line in Coconut source)
    "CpuTime",  #796 (line in Coconut source)
    "WallTime"]  #797 (line in Coconut source)
